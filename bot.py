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

def kb(rows):
    return {"inline_keyboard": [[{"text": text, "callback_data": data}] for text, data in rows]}

BACK = kb([("🏠 Main Menu", "home")])

MENU = kb([
    ("🎓 University & Admission", "university"),
    ("🛂 Visa & Documents", "visa"),
    ("💰 Tuition & Khoroch", "cost"),
    ("🏆 Scholarship", "scholarship"),
    ("🧑‍🍳 Part-time Job", "job"),
    ("🏠 Korea-te Jibon", "life"),
    ("🗣️ Korean Vasha & TOPIK", "language"),
    ("❓ FAQ", "faq"),
    ("📩 Contact", "contact"),
])

SUBMENUS = {
    "university": kb([
        ("Bachelor Admission", "uni_bachelor"),
        ("Masters Admission", "uni_masters"),
        ("English Track vs Korean Track", "uni_track"),
        ("Apply korar steps", "uni_apply"),
        ("🏠 Main Menu", "home"),
    ]),
    "visa": kb([
        ("D-2 Student Visa", "visa_d2"),
        ("Documents list", "visa_docs"),
        ("Bank statement", "visa_bank"),
        ("Visa extension & ARC", "visa_arc"),
        ("🏠 Main Menu", "home"),
    ]),
    "cost": kb([
        ("Tuition fee", "cost_tuition"),
        ("Mashik khoroch", "cost_monthly"),
        ("Basha vara", "cost_housing"),
        ("Prothom ashar khoroch", "cost_first"),
        ("🏠 Main Menu", "home"),
    ]),
    "job": kb([
        ("Job korar niyom", "job_rules"),
        ("Ki ki job pawa jay", "job_types"),
        ("Income kemon", "job_income"),
        ("🏠 Main Menu", "home"),
    ]),
    "life": kb([
        ("Thaka-khawa", "life_living"),
        ("Transport", "life_transport"),
        ("Weather & thanda", "life_weather"),
        ("Health insurance", "life_health"),
        ("🏠 Main Menu", "home"),
    ]),
}

TEXTS = {
    "welcome": (
        "Assalamu alaikum! 🇰🇷\n"
        "Study in Korea bot-e shagotom.\n\n"
        "Bangladesh theke Korea-te porte ashar shob tothyo ekhane pabe — "
        "university, visa, khoroch, scholarship, part-time job, shob.\n\n"
        "Nicher menu theke select koro:"
    ),
    "university": "🎓 University & Admission\n\nKonta jante chao?",
    "visa": "🛂 Visa & Documents\n\nKonta jante chao?",
    "cost": "💰 Tuition & Khoroch\n\nKonta jante chao?",
    "job": "🧑‍🍳 Part-time Job\n\nKonta jante chao?",
    "life": "🏠 Korea-te Jibon\n\nKonta jante chao?",
    "uni_bachelor": (
        "🎓 Bachelor Admission\n\n"
        "• Meyad: 4 bochor\n"
        "• Intake: March (Spring) ar September (Fall)\n"
        "• HSC / A-level sesh thakte hobe\n"
        "• English track: IELTS 5.5+ sadharonoto lage\n"
        "• Korean track: TOPIK lage, level university onujayi alada"
    ),
    "uni_masters": (
        "🎓 Masters Admission\n\n"
        "• Meyad: 2 bochor\n"
        "• Bachelor degree thakte hobe\n"
        "• English track onek university-te ache, IELTS 5.5-6.5 lage\n"
        "• Korean track-e TOPIK 3-4 lage sadharonoto"
    ),
    "uni_track": (
        "🎓 English Track vs Korean Track\n\n"
        "English track: class English-e, IELTS lage. "
        "Subject simito, beshirvag Business, Engineering, IT.\n\n"
        "Korean track: class Korean-e, TOPIK lage. "
        "Subject onek beshi, scholarship-o beshi pawa jay.\n\n"
        "Korea-te long-term thakte chaile Korean shikha khub joruri, "
        "track jeta-i hok."
    ),
    "uni_apply": (
        "📝 Apply korar steps\n\n"
        "1. University ar subject select koro\n"
        "2. IELTS / TOPIK score ready rakho\n"
        "3. Certificate, transcript, passport, bank statement sajao\n"
        "4. University-r online application-e apply koro\n"
        "5. Admission pele tuition diye COA nao\n"
        "6. COA diye Embassy-te D-2 visa apply koro\n\n"
        "Document list university ar embassy-r official notice theke "
        "check kore nio."
    ),
    "visa_d2": (
        "🛂 D-2 Student Visa\n\n"
        "University-te admission pawar por COA (Certificate of Admission) "
        "diye Korean Embassy, Dhaka-te D-2 visa-r apply korte hoy.\n\n"
        "Visa pele Korea eshe ARC (Alien Registration Card) banate hoy, "
        "eta-i tomar ID card Korea-te."
    ),
    "visa_docs": (
        "🛂 Documents list (sadharonoto)\n\n"
        "• Passport\n"
        "• Certificate & transcript (attested)\n"
        "• IELTS / TOPIK certificate\n"
        "• Bank statement\n"
        "• Family relation certificate\n"
        "• Photo\n\n"
        "Exact list university ar embassy onujayi bodlay. "
        "Official notice check kore sajio."
    ),
    "visa_bank": (
        "🏦 Bank statement\n\n"
        "Visa-r jonno bank-e nirdisto poriman taka dekhate hoy, "
        "poriman university ar visa type onujayi alada.\n\n"
        "Taka ta nijer ba baba-ma-r account-e thakte hoy sadharonoto. "
        "Apply korar age university theke exact amount jene nio."
    ),
    "visa_arc": (
        "🪪 Visa extension & ARC\n\n"
        "Korea ashar por 90 diner moddhe ARC banate hoy.\n\n"
        "Visa extension proti bochor ba semester onujayi korte hoy. "
        "Result, attendance ar bank balance valo thakle extension shohoj hoy."
    ),
    "cost_tuition": (
        "💰 Tuition fee\n\n"
        "National university-te tuition kom, private-e beshi. "
        "Semester onujayi dite hoy.\n\n"
        "Scholarship pele 30%-100% porjonto kome jete pare. "
        "University-r official tuition page dekhe hisab koro, "
        "karor mukher kothay na."
    ),
    "cost_monthly": (
        "💰 Mashik khoroch\n\n"
        "Basha, khawa, transport, phone — shob miliye Seoul-e "
        "mashik khoroch elaka ar lifestyle onujayi bodlay.\n\n"
        "Ranna kore khele khoroch onek kome. "
        "Prothom dike haate koyek masher khoroch rekhe esho."
    ),
    "cost_housing": (
        "🏠 Basha vara\n\n"
        "• Dormitory: university-r vitor, sosta, kintu seat simito\n"
        "• Goshiwon: choto room, ekjon er jonno, sosta\n"
        "• One-room: alada basha, deposit lage\n\n"
        "Seoul-e vara beshi, Seoul-er baire kom."
    ),
    "cost_first": (
        "✈️ Prothom ashar khoroch\n\n"
        "• Application fee\n"
        "• Prothom semester tuition\n"
        "• Visa fee\n"
        "• Plane ticket\n"
        "• Prothom koyek masher thaka-khawa\n\n"
        "Shob miliye boro ekta amount lage. "
        "Hisab kore, prostuti niye esho."
    ),
    "scholarship": (
        "🏆 Scholarship\n\n"
        "• GKS: Korean shorkarer scholarship, tuition + mashik vata. "
        "Competition onek beshi.\n"
        "• University scholarship: IELTS/TOPIK score ar result onujayi "
        "tuition-e char.\n"
        "• GPA valo rakhle porer semester-eo scholarship thake.\n\n"
        "Tip: IELTS score joto valo, scholarship toto beshi."
    ),
    "job_rules": (
        "🧑‍🍳 Job korar niyom\n\n"
        "D-2 visa-te part-time job korte university ar immigration-er "
        "permission lage. Saptahik ghonta-r limit ache, "
        "TOPIK thakle beshi ghonta pawa jay.\n\n"
        "Permission chara kaj korle visa batil hote pare. "
        "Niyom mene kaj koro."
    ),
    "job_types": (
        "🧑‍🍳 Ki ki job pawa jay\n\n"
        "• Restaurant / cafe\n"
        "• Convenience store\n"
        "• Factory\n"
        "• Delivery / warehouse\n"
        "• Shop / rental shop\n\n"
        "Korean vasha janle valo job pawa shohoj hoy."
    ),
    "job_income": (
        "💵 Income kemon\n\n"
        "Korea-te minimum wage proti bochor bare. "
        "Part-time job kore mashik khoroch chalano somvob, "
        "kintu porashuna ar kaj, dutai balance korte hobe.\n\n"
        "Discipline-i shob: kokhono late kora jabe na, "
        "shob kaj-i boro kaj."
    ),
    "life_living": (
        "🏠 Thaka-khawa\n\n"
        "Halal khabar Seoul-e pawa jay, Itaewon elakay onek halal shop ache. "
        "Ranna kore khele taka bache.\n\n"
        "Bangladeshi community-o ache, prothom dike help pabe."
    ),
    "life_transport": (
        "🚇 Transport\n\n"
        "Seoul-e metro ar bus khub valo. T-money card diye shob chole.\n"
        "Student-der jonno transport khoroch mashik hisabe dhore rakho."
    ),
    "life_weather": (
        "❄️ Weather & thanda\n\n"
        "Shit-e prochondo thanda, snowfall hoy — prothombar dekhle "
        "sopner moto lage. Gorom kapor prostuti niye esho.\n\n"
        "Grishmo gorom ar veja, borshay brishti beshi."
    ),
    "life_health": (
        "🏥 Health insurance\n\n"
        "Student-der jonno health insurance badhyotamulok, "
        "proti mashe bill ashe. Hospital-e gele insurance-e "
        "khoroch onek kome jay.\n\n"
        "Bill somoy moto diye dio, na hole visa extension-e problem hobe."
    ),
    "language": (
        "🗣️ Korean Vasha & TOPIK\n\n"
        "• TOPIK: Korean vasha porikkha, level 1-6\n"
        "• King Sejong Institute-er boi diye shuru korte paro\n"
        "• TOPIK thakle scholarship, job, visa — shob jaygay subidha\n\n"
        "Protidin olpo olpo kore shikho. Prothome kothin, "
        "aste aste shohoj hoye jay."
    ),
    "faq": (
        "❓ FAQ\n\n"
        "Q: IELTS chara jawa jay?\n"
        "A: Korean track-e TOPIK diye jawa jay.\n\n"
        "Q: Part-time kore tuition chalano jay?\n"
        "A: Koshto kore somvob, tobe haate taka rekhe asha uchit.\n\n"
        "Q: Porashuna seshe thaka jay?\n"
        "A: Job pele work visa-r poth ache. Skill ar vasha lagbe.\n\n"
        "Q: Family ana jay?\n"
        "A: Student visa-te sadharonoto na. Work visa pele somvob."
    ),
    "contact": (
        "📩 Contact\n\n"
        "Instagram: @jahidhasanfarabi\n"
        "Study in Korea niye niyomito post kori sekhane.\n\n"
        "Proshno thakle Instagram-e message koro."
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
        if key == "home":
            send(chat_id, TEXTS["welcome"], MENU)
        elif key in SUBMENUS:
            send(chat_id, TEXTS[key], SUBMENUS[key])
        else:
            send(chat_id, TEXTS.get(key, TEXTS["welcome"]), BACK)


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
