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
        [{"text": "💰 Tuition & khoroch", "callback_data": "cost"}],
        [{"text": "🧑‍🍳 Part-time job", "callback_data": "job"}],
        [{"text": "🗣️ Korean vasha", "callback_data": "language"}],
        [{"text": "📩 Jahid-ke message", "callback_data": "contact"}],
    ]
}

TEXTS = {
    "welcome": (
        "Assalamu alaikum! 🇰🇷\n"
        "Study in Korea bot-e shagotom. Ami Jahid, Seoul theke "
        "International Business porchi.\n\n"
        "Nicher menu theke jeta jante chao select koro:"
    ),
    "study": (
        "🎓 Korea-te porashuna\n\n"
        "Bachelor-e sadharonoto IELTS 5.5+ lage English track-e. "
        "University onujayi tuition alada. "
        "Details jante Jahid-er Instagram follow koro."
    ),
    "cost": (
        "💰 Tuition & khoroch\n\n"
        "Seoul-e student life-e mashik khoroch, basha vara, khawa "
        "shob miliye hisab kore cholte hoy. "
        "Sothik hisab university ar elaka onujayi bodlay."
    ),
    "job": (
        "🧑‍🍳 Part-time job\n\n"
        "Student visa-te niyom mene part-time job kora jay. "
        "Restaurant, factory, shop — onek rokom kaj ache. "
        "Discipline-i shobcheye boro kotha: kokhono late kora jabe na."
    ),
    "language": (
        "🗣️ Korean vasha\n\n"
        "Prothome kothin lagleo basic shikhe fela jay. "
        "King Sejong Institute-er boi diye shuru korte paro."
    ),
    "contact": (
        "📩 Jahid-ke message\n\n"
        "Instagram: @jahidhasanfarabi\n"
        "Sekhane message korlei hobe."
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
