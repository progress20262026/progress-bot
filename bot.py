from datetime import datetime, timedelta
import os
import threading
from http.server import HTTPServer, BaseHTTPRequestHandler
from telegram import Update
from telegram.ext import Application, CommandHandler, ContextTypes

TOKEN = os.environ.get("BOT_TOKEN")
START = datetime(2026, 12, 1, 0, 0, 0)
END   = datetime(2026, 12, 30, 11, 32, 0)

class Handler(BaseHTTPRequestHandler):
    def do_GET(self):
        self.send_response(200)
        self.end_headers()
        self.wfile.write(b"OK")
    def log_message(self, format, *args):
        pass

def run_web():
    port = int(os.environ.get("PORT", 10000))
    HTTPServer(("0.0.0.0", port), Handler).serve_forever()

async def progress(update: Update, context: ContextTypes.DEFAULT_TYPE):
    now = datetime.utcnow() + timedelta(hours=4)
    total = (END - START).total_seconds()
    passed = (now - START).total_seconds()
    if passed < 0:
        text = "Период ещё не начался."
    elif passed > total:
        text = "Период уже закончился. Прошло 100%."
    else:
        percent = passed / total * 100
        left = 100 - percent
        text = (
            f"Прошло: {percent:.2f}%\n"
            f"Осталось: {left:.2f}%\n"
            f"Сейчас: {now.strftime('%d.%m.%Y %H:%M')}\n\n"
            f"Эльдар любит сильнее Витулю❤️"
        )
    await update.message.reply_text(text)

def main():
    threading.Thread(target=run_web, daemon=True).start()
    app = Application.builder().token(TOKEN).build()
    app.add_handler(CommandHandler("progress", progress))
    app.run_polling()

if __name__ == "__main__":
    main()
