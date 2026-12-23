from datetime import datetime, timedelta
import os
import random
import threading
from http.server import HTTPServer, BaseHTTPRequestHandler
from telegram import Update
from telegram.ext import Application, CommandHandler, ContextTypes

TOKEN = os.environ.get("BOT_TOKEN")

START = datetime(2026, 12, 1, 0, 0, 0)
END   = datetime(2026, 12, 30, 11, 32, 0)
TOGETHER_START = datetime(2026, 5, 12, 0, 0, 0)
KISS_START = datetime(2026, 7, 3, 0, 0, 0)

LOVE_PHRASES = [
    "Ты моё самое любимое место на земле ❤️",
    "С тобой даже обычный день становится особенным 💋",
    "Ты — моё сердце, моя улыбка и мой покой ❤️",
    "Я выбираю тебя. Снова и снова. Каждый день 💋",
    "Ты — лучшая часть каждого моего дня ❤️",
    "Люблю тебя больше, чем вчера, но меньше, чем завтра 💋",
    "Ты моя вселенная, в которой я хочу потеряться ❤️",
    "Моё сердце бьётся только для тебя 💋",
    "Ты — моё счастье, моя нежность и моя любовь ❤️",
    "С тобой я дома, где бы мы ни были ❤️",
]

COMPLIMENTS = [
    "Витуля, у тебя самая красивая улыбка на свете ❤️",
    "Витуля, ты умнее всех, кого я знаю ❤️",
    "Витуля, твои глаза — как звёзды 💋",
    "Витуля, с тобой всегда тепло и уютно ❤️",
    "Витуля, ты самая нежная и заботливая 💋",
    "Витуля, у тебя золотое сердце ❤️",
    "Витуля, ты — воплощение красоты и доброты 💋",
    "Витуля, твой смех — моя любимая мелодия ❤️",
    "Витуля, ты сильная и смелая, я восхищаюсь тобой ❤️",
    "Витуля, ты — лучшая девушка в мире 💋",
]

USERS = {}

def get_user(user_id):
    if user_id not in USERS:
        USERS[user_id] = {"balance": 0, "last_daily": None}
    return USERS[user_id]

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
            f"Любовь у нас одинаковая, угу💋"
        )
    await update.message.reply_text(text)

async def together(update: Update, context: ContextTypes.DEFAULT_TYPE):
    now = datetime.utcnow() + timedelta(hours=4)
    delta = now - TOGETHER_START
    if delta.total_seconds() < 0:
        text = "Вы ещё не начали встречаться."
    else:
        days = delta.days
        hours, rem = divmod(delta.seconds, 3600)
        minutes, seconds = divmod(rem, 60)
        year_total = 365 * 24 * 3600
        percent = min(delta.total_seconds() / year_total * 100, 100)
        text = (
            f"❤️ Вы вместе с 12 мая 2026 года\n"
            f"Прошло: {days} д. {hours} ч. {minutes} мин.\n"
            f"Это {percent:.2f}% от первого года вместе\n"
            f"Сейчас: {now.strftime('%d.%m.%Y %H:%M')}\n\n"
            f"Витуля ты всегда у меня в сердце❤️"
        )
    await update.message.reply_text(text)

async def kiss(update: Update, context: ContextTypes.DEFAULT_TYPE):
    now = datetime.utcnow() + timedelta(hours=4)
    delta = now - KISS_START
    if delta.total_seconds() < 0:
        text = "Первый поцелуй ещё впереди 💋"
    else:
        days = delta.days
        hours, rem = divmod(delta.seconds, 3600)
        minutes, seconds = divmod(rem, 60)
        text = (
            f"Наш первый поцелуй был 3 июля, и это был лучший день💋\n"
            f"Прошло: {days} д. {hours} ч. {minutes} мин.\n"
            f"Сейчас: {now.strftime('%d.%m.%Y %H:%M')}"
        )
    await update.message.reply_text(text)

async def love(update: Update, context: ContextTypes.DEFAULT_TYPE):
    await update.message.reply_text(random.choice(LOVE_PHRASES))

async def compliment(update: Update, context: ContextTypes.DEFAULT_TYPE):
    await update.message.reply_text(random.choice(COMPLIMENTS))

async def balance(update: Update, context: ContextTypes.DEFAULT_TYPE):
    user = get_user(update.effective_user.id)
    await update.message.reply_text(f"У тебя {user['balance']} поцелуев 💋")

async def daily(update: Update, context: ContextTypes.DEFAULT_TYPE):
    user = get_user(update.effective_user.id)
    today = (datetime.utcnow() + timedelta(hours=4)).date()
    if user["last_daily"] == today:
        await update.message.reply_text("Ты уже получал сегодняшний бонус 💋 Приходи завтра.")
        return
    user["balance"] += 5
    user["last_daily"] = today
    await update.message.reply_text(
        f"Ежедневный бонус: +5 поцелуев 💋\n"
        f"Теперь у тебя {user['balance']} поцелуев."
    )

async def dice(update: Update, context: ContextTypes.DEFAULT_TYPE):
    user = get_user(update.effective_user.id)
    roll = random.randint(1, 6)
    if roll > 3:
        reward = roll
        user["balance"] += reward
        result = f"🎲 Выпало {roll} — победа! Ты получаешь +{reward} поцелуев 💋"
    elif roll < 3:
        loss = roll
        user["balance"] = max(0, user["balance"] - loss)
        result = f"🎲 Выпало {roll} — проигрыш. Ты теряешь {loss} поцелуев 💔"
    else:
        result = "🎲 Выпало 3 — ничья. Ничего не меняется 🤝"
    await update.message.reply_text(
        f"{result}\n"
        f"Теперь у тебя {user['balance']} поцелуев."
    )

def main():
    threading.Thread(target=run_web, daemon=True).start()
    app = Application.builder().token(TOKEN).build()
    app.add_handler(CommandHandler("progress", progress))
    app.add_handler(CommandHandler("together", together))
    app.add_handler(CommandHandler("kiss", kiss))
    app.add_handler(CommandHandler("love", love))
    app.add_handler(CommandHandler("compliment", compliment))
    app.add_handler(CommandHandler("balance", balance))
    app.add_handler(CommandHandler("daily", daily))
    app.add_handler(CommandHandler("dice", dice))
    app.run_polling()

if __name__ == "__main__":
    main()
