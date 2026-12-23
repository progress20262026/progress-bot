from datetime import datetime, timedelta
import os
import json
import random
import asyncio
import threading
from http.server import HTTPServer, BaseHTTPRequestHandler
from telegram import Update
from telegram.ext import Application, CommandHandler, ContextTypes

TOKEN = os.environ.get("BOT_TOKEN")
DATA_FILE = "data.json"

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

def load_data():
    global USERS
    try:
        with open(DATA_FILE, "r", encoding="utf-8") as f:
            raw = json.load(f)
        USERS = {int(k): v for k, v in raw.items()}
    except Exception:
        USERS = {}

def save_data():
    try:
        with open(DATA_FILE, "w", encoding="utf-8") as f:
            json.dump({str(k): v for k, v in USERS.items()}, f, ensure_ascii=False)
    except Exception:
        pass

def get_user(user_id):
    if user_id not in USERS:
        USERS[user_id] = {"balance": 0, "last_daily": None, "last_game": None}
        save_data()
    return USERS[user_id]

def check_cooldown(user):
    now = datetime.utcnow()
    if user.get("last_game"):
        last = datetime.fromisoformat(user["last_game"])
        left = 10 - int((now - last).total_seconds())
        if left > 0:
            return left
    return 0

def set_cooldown(user):
    user["last_game"] = datetime.utcnow().isoformat()
    save_data()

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
    await update.message.reply_text(f"У тебя {user['balance']} прав на любить сильнее ❤️")

async def daily(update: Update, context: ContextTypes.DEFAULT_TYPE):
    user = get_user(update.effective_user.id)
    today = (datetime.utcnow() + timedelta(hours=4)).date().isoformat()
    if user.get("last_daily") == today:
        await update.message.reply_text("Ты уже получал сегодняшний бонус ❤️ Приходи завтра.")
        return
    user["balance"] += 5
    user["last_daily"] = today
    save_data()
    await update.message.reply_text(
        f"Ежедневный бонус: +5 прав на любить сильнее ❤️\n"
        f"Теперь у тебя {user['balance']} прав."
    )

async def dice(update: Update, context: ContextTypes.DEFAULT_TYPE):
    user = get_user(update.effective_user.id)
    left = check_cooldown(user)
    if left > 0:
        await update.message.reply_text(f"Тихо тихо куда ты летишь, жди💋\nДо конца КД осталось: {left} сек.")
        return
    set_cooldown(user)
    dice_msg = await update.message.reply_dice(emoji="🎲")
    roll = dice_msg.dice.value
    await asyncio.sleep(3)
    if roll > 3:
        user["balance"] += 3
        result = f"🎲 Выпало {roll} — победа! Ты получаешь +3 права любить сильнее ❤️"
    elif roll < 3:
        user["balance"] = max(0, user["balance"] - 10)
        result = f"🎲 Выпало {roll} — проигрыш. Ты теряешь 10 прав любить сильнее 💔"
    else:
        result = "🎲 Выпало 3 — ничья. Ничего не меняется 🤝"
    save_data()
    await update.message.reply_text(f"{result}\nТеперь у тебя {user['balance']} прав на любить сильнее.")

async def coin(update: Update, context: ContextTypes.DEFAULT_TYPE):
    user = get_user(update.effective_user.id)
    left = check_cooldown(user)
    if left > 0:
        await update.message.reply_text(f"Тихо тихо куда ты летишь, жди💋\nДо конца КД осталось: {left} сек.")
        return
    set_cooldown(user)
    result = random.choice(["орел", "решка"])
    photo_path = "IMG_8069.png" if result == "орел" else "IMG_8070.png"
    try:
        with open(photo_path, "rb") as f:
            await update.message.reply_photo(photo=f)
    except FileNotFoundError:
        await update.message.reply_text("Картинка не найдена, но вот результат:")
    await asyncio.sleep(1.5)
    if result == "орел":
        user["balance"] += 3
        text = "Орёл — победа! Ты получаешь +3 права любить сильнее ❤️"
    else:
        user["balance"] = max(0, user["balance"] - 10)
        text = "Решка — проигрыш. Ты теряешь 10 прав любить сильнее 💔"
    save_data()
    await update.message.reply_text(f"{text}\nТеперь у тебя {user['balance']} прав на любить сильнее.")

async def roulette(update: Update, context: ContextTypes.DEFAULT_TYPE):
    user = get_user(update.effective_user.id)
    left = check_cooldown(user)
    if left > 0:
        await update.message.reply_text(f"Тихо тихо куда ты летишь, жди💋\nДо конца КД осталось: {left} сек.")
        return
    set_cooldown(user)
    n = random.randint(1, 10)
    if n % 2 == 0:
        user["balance"] += 3
        text = f"🎰 Рулетка: {n} — чётное! Ты получаешь +3 права любить сильнее ❤️"
    else:
        user["balance"] = max(0, user["balance"] - 10)
        text = f"🎰 Рулетка: {n} — нечётное. Ты теряешь 10 прав любить сильнее 💔"
    save_data()
    await update.message.reply_text(f"{text}\nТеперь у тебя {user['balance']} прав на любить сильнее.")

async def level(update: Update, context: ContextTypes.DEFAULT_TYPE):
    now = datetime.utcnow() + timedelta(hours=4)
    delta = now - TOGETHER_START
    if delta.total_seconds() < 0:
        await update.message.reply_text("Вы ещё не начали встречаться.")
        return
    days = delta.days
    level_num = days // 100 + 1
    next_level_days = level_num * 100
    left_days = next_level_days - days
    await update.message.reply_text(
        f"❤️ Уровень ваших отношений: {level_num}\n"
        f"Вы вместе уже {days} дней.\n"
        f"До следующего уровня осталось: {left_days} дней 💋"
    )

async def meet(update: Update, context: ContextTypes.DEFAULT_TYPE):
    now = datetime.utcnow() + timedelta(hours=4)
    delta = END - now
    if delta.total_seconds() <= 0:
        await update.message.reply_text("Встреча уже состоялась! ❤️")
        return
    days = delta.days
    hours, rem = divmod(delta.seconds, 3600)
    minutes, seconds = divmod(rem, 60)
    await update.message.reply_text(
        f"⏳ До встречи 30 декабря 11:32 осталось:\n"
        f"{days} д. {hours} ч. {minutes} мин.\n\n"
        f"Жду не дождусь 💋"
    )

async def help_cmd(update: Update, context: ContextTypes.DEFAULT_TYPE):
    text = (
        "❤️ Команды бота:\n\n"
        "/progress — проценты до 30 декабря\n"
        "/meet — сколько осталось до встречи\n"
        "/together — сколько вы вместе\n"
        "/kiss — первый поцелуй\n"
        "/love — милая фраза\n"
        "/compliment — комплимент\n"
        "/balance — сколько прав\n"
        "/daily — ежедневный бонус\n"
        "/dice — кубик\n"
        "/coin — монетка\n"
        "/roulette — рулетка\n"
        "/level — уровень отношений"
    )
    await update.message.reply_text(text)

def main():
    load_data()
    threading.Thread(target=run_web, daemon=True).start()
    app = Application.builder().token(TOKEN).build()
    app.add_handler(CommandHandler("progress", progress))
    app.add_handler(CommandHandler("meet", meet))
    app.add_handler(CommandHandler("together", together))
    app.add_handler(CommandHandler("kiss", kiss))
    app.add_handler(CommandHandler("love", love))
    app.add_handler(CommandHandler("compliment", compliment))
    app.add_handler(CommandHandler("balance", balance))
    app.add_handler(CommandHandler("daily", daily))
    app.add_handler(CommandHandler("dice", dice))
    app.add_handler(CommandHandler("coin", coin))
    app.add_handler(CommandHandler("roulette", roulette))
    app.add_handler(CommandHandler("level", level))
    app.add_handler(CommandHandler("help", help_cmd))
    app.run_polling()

if __name__ == "__main__":
    main()
