#!/usr/bin/env python3
"""Study in Korea Telegram bot (@studyinkorea_jahid_bot).

Reads the bot token from the TELEGRAM_BOT_TOKEN environment variable.
Webhook mode for Render free tier: Telegram messages wake the service.
"""
import json
import os
import time
import urllib.request

TOKEN = os.environ["TELEGRAM_BOT_TOKEN"]
API = f"https://api.telegram.org/bot{TOKEN}"

MENU = {
    "inline_keyboard": [
        [{"text": "🎓 Korea-te porashuna", "callback_data": "study"}],
        [{"text": "📝 Apply korbo kivabe", "callback_data": "apply"}],
        [{"text": "💰 Tuition & mashik khoroch", "callback_data": "cost"}],
        [{"text": "🏆 Scholarship", "callback_data": "scholarship"}],
        [{"text": "🧑‍🍳 Part-time job", "callback_data": "job"}],
        [{"text": "🗣️ Korean vasha", "callback_data": "language"}],
        [{"text": "❓ Sadharon proshno (FAQ)", "callback_data": "faq"}],
        [{"text": "👤 Jahid somporke", "callback_data": "about"}],
        [{"text": "📩 Jahid-ke message", "callback_data": "contact"}],
    ]
}

TEXTS = {
    "welcome": (
        "Assalamu alaikum! 🇰🇷\n"
        "Study in Korea bot-e shagotom. Ami Jahid, Seoul-e "
        "International Business porchi.\n\n"
        "Bangladesh theke Korea-te porte ashte chao? "
        "Nicher menu theke jeta jante chao select koro:"
    ),
    "study": (
        "🎓 Korea-te porashuna\n\n"
        "• Bachelor: 4 bochor, March (Spring) ar September (Fall) intake\n"
        "• English track-e sadharonoto IELTS 5.5+ lage\n"
        "• Korean track-e TOPIK lage, university onujayi level alada\n"
        "• Masters: 2 bochor, English track onek university-te ache\n\n"
        "Subject bachhar age nijer interest ar future plan miliye nao. "
        "Shudhu shohoj bole subject nile pore koshto hobe."
    ),
    "apply": (
        "📝 Apply korbo kivabe\n\n"
        "1. University ar subject select koro\n"
        "2. IELTS / TOPIK score ready rakho\n"
        "3. Certificate, transcript, passport, bank statement sajao\n"
        "4. University-r online application-e apply koro\n"
        "5. Admission pele tuition fee diye COA (Certificate of Admission) nao\n"
        "6. COA diye Korean Embassy-te D-2 student visa-r apply koro\n\n"
        "Sothik document list university ar embassy-r official notice theke "
        "check kore nio, karon niyom bodlate pare."
    ),
    "cost": (
        "💰 Tuition & mashik khoroch\n\n"
        "Tuition university onujayi onek alada — national university kom, "
        "private university beshi. Scholarship pele onek kome jay.\n\n"
        "Seoul-e mashik khoroch (basha, khawa, transport) elaka ar "
        "lifestyle onujayi bodlay. Prothom dike taka-poysha niye koshto "
        "hote pare, tai ashar age ontoto koyek masher khoroch haate rakho.\n\n"
        "Karor kothay na, university-r official tuition page dekhe hisab koro."
    ),
    "scholarship": (
        "🏆 Scholarship\n\n"
        "• GKS (Global Korea Scholarship): shorkari scholarship, "
        "tuition + mashik vata, kintu competition onek beshi\n"
        "• University scholarship: IELTS/TOPIK score ar result valo hole "
        "tuition-e 30%-100% porjonto char pawa jay, university onujayi alada\n"
        "• Porer semester theke GPA valo rakhle scholarship cholte thake\n\n"
        "Tip: IELTS score joto valo, scholarship toto beshi."
    ),
    "job": (
        "🧑‍🍳 Part-time job\n\n"
        "Student visa-te niyom mene part-time job kora jay — "
        "university ar immigration-er permission lage, ghonta-r limit ache.\n\n"
        "Ami nije restaurant, factory, hanbok rental shop-e kaj korechi. "
        "Prothom kaj chilo hanger factory-te, khub porishromer chilo.\n\n"
        "Amar shikkha: discipline-i shob. Kokhono late kora jabe na, "
        "ar shob kaj-i boro kaj."
    ),
    "language": (
        "🗣️ Korean vasha\n\n"
        "Prothome onek jhamela hoy, kintu aste aste basic shikhe fela jay. "
        "Ami King Sejong Institute-er boi 3A porjonto porechi.\n\n"
        "• Protidin olpo olpo kore shikho\n"
        "• Kajer jaygay Korean bolte chesta koro\n"
        "• TOPIK thakle scholarship ar job, dutotei subidha"
    ),
    "faq": (
        "❓ Sadharon proshno\n\n"
        "Q: IELTS chara ki jawa jay?\n"
        "A: Korean track-e TOPIK diye jawa jay. English track-e IELTS lage.\n\n"
        "Q: Part-time job kore ki tuition chalano jay?\n"
        "A: Koshto kore somvob, kintu prothom dike haate taka rakha uchit.\n\n"
        "Q: Korea-te thanda kemon?\n"
        "A: Prothom snowfall sopner moto sundor. Kintu shit-e prochondo "
        "thanda pore, prostuti niye esho.\n\n"
        "Q: Porashuna seshe ki thaka jay?\n"
        "A: Job pele work visa-te jawar poth ache. Skill ar vasha, "
        "dutai lagbe."
    ),
    "about": (
        "👤 Jahid somporke\n\n"
        "Bangladesh-e pharmacy-te salesman hisebe kaj kortam. "
        "Kabi Nazrul Government College-e Geography and Environment-e "
        "honours portam, 3rd year-e thaka obosthay Korea-te ashi.\n\n"
        "Ekhon Daejin University-te International Business porchi, "
        "final year-e achi. Tin bochor sesh, duita semester baki.\n\n"
        "Ei tin bochore shobcheye gorber muhurto: nijer takay "
        "poribarer manusher shokh puron kora."
    ),
    "contact": (
        "📩 Jahid-ke message\n\n"
        "Instagram: @jahidhasanfarabi\n"
        "LinkedIn: Jahid Hasan\n\n"
        "Proshno thakle Instagram-e message koro. "
        "Study in Korea niye niyomito post kori sekhane."
    ),
}


def call(method, params=None):
    data = json.dumps(params or {}).encode()
    req = urllib.request.Request(
        f"{API}/{method}", data=data, headers={"Content-Type": "application/json"}
    )
    with urllib.request.urlopen(req, timeout=40) as resp:
        return json.loads(resp.read())


def send(chat_id, text, markup=None):
    params = {"chat_id": chat_id, "text": text}
    if markup:
        params["reply_markup"] = markup
    return call("sendMessage", params)


def handle(update):
    msg = update.get("message")
    if msg:
        chat_id = msg["chat"]["id"]
        text = (msg.get("text") or "").strip()
        if text.startswith("/start") or text.startswith("/menu"):
            send(chat_id, TEXTS["welcome"], MENU)
        else:
            send(chat_id, "Menu theke select koro:", MENU)
        return
    cb = update.get("callback_query")
    if cb:
        chat_id = cb["message"]["chat"]["id"]
        key = cb.get("data", "")
        call("answerCallbackQuery", {"callback_query_id": cb["id"]})
        send(chat_id, TEXTS.get(key, TEXTS["welcome"]), MENU)


def main():
    from http.server import BaseHTTPRequestHandler, HTTPServer

    external = os.environ.get("RENDER_EXTERNAL_URL", "").rstrip("/")
    if external:
        # Point Telegram at this service. Telegram retries webhook
        # deliveries, so a cold start delays the first reply instead
        # of losing the message.
        call("setWebhook", {"url": external + "/webhook",
                            "allowed_updates": ["message", "callback_query"]})
        print("Webhook set:", external + "/webhook", flush=True)
    me = call("getMe")["result"]
    print(f"Bot running: @{me['username']}", flush=True)

    class Handler(BaseHTTPRequestHandler):
        def do_GET(self):
            self.send_response(200)
            self.end_headers()
            self.wfile.write(b"Study in Korea bot is running")

        def do_POST(self):
            length = int(self.headers.get("Content-Length", 0))
            body = self.rfile.read(length) if length else b"{}"
            # Answer Telegram first, then handle, so it does not retry
            # while we send the reply.
            self.send_response(200)
            self.end_headers()
            try:
                handle(json.loads(body))
            except Exception as exc:
                print("webhook error:", exc, flush=True)

        def log_message(self, *args):
            pass

    port = int(os.environ.get("PORT", "10000"))
    HTTPServer(("0.0.0.0", port), Handler).serve_forever()


if __name__ == "__main__":
    main()
