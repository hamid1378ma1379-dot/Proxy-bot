import logging
from datetime import datetime
import requests
from telegram import Update
from telegram.ext import Application, CommandHandler, ContextTypes

TOKEN = "8847926353:AAFlzY6C0NCw6JClaYn7ACmqoFKvz0n8yWg"
FIREBASE_URL = "https://hamid13proxy-default-rtdb.europe-west1.firebasedatabase.app/proxies.json"
ADMIN_ID = 620714146

logging.basicConfig(level=logging.INFO)

async def start(update: Update, context: ContextTypes.DEFAULT_TYPE):
    await update.message.reply_text("سلام 👋\n/proxies = لیست پروکسی\n/addproxy server port secret = اضافه کردن")

async def proxies(update: Update, context: ContextTypes.DEFAULT_TYPE):
    try:
        r = requests.get(FIREBASE_URL)
        data = r.json() if r.ok and r.text.strip() != "null" else None
        if not data:
            await update.message.reply_text("هنوز پروکسی اضافه نشده.")
            return
        text = "📋 لیست پروکسی‌ها:\n\n"
        for p in data.values():
            link = f"tg://proxy?server={p['server']}&port={p['port']}&secret={p['secret']}"
            text += f"🔹 {p['server']}:{p['port']}\n{link}\n\n"
        await update.message.reply_text(text)
    except:
        await update.message.reply_text("خطا در دریافت لیست")

async def add_proxy(update: Update, context: ContextTypes.DEFAULT_TYPE):
    if update.effective_user.id != ADMIN_ID:
        await update.message.reply_text("فقط ادمین!")
        return
    args = context.args
    if len(args) < 3:
        await update.message.reply_text("مثال:\n/addproxy server.com 443 ddxxxxxxxx")
        return
    try:
        proxy = {"server": args[0], "port": int(args[1]), "secret": args[2]}
        requests.post(FIREBASE_URL, json=proxy)
        await update.message.reply_text("✅ پروکسی اضافه شد!")
    except:
        await update.message.reply_text("خطا!")

app = Application.builder().token(TOKEN).build()
app.add_handler(CommandHandler("start", start))
app.add_handler(CommandHandler("proxies", proxies))
app.add_handler(CommandHandler("addproxy", add_proxy))

print("ربات روشن شد...")
app.run_polling()