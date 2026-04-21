import os
from telegram import Update, ReplyKeyboardMarkup, InlineKeyboardMarkup, InlineKeyboardButton
from telegram.ext import Application, CommandHandler, MessageHandler, ContextTypes, filters

TOKEN = os.getenv("TOKEN")

# 🧠 القائمة الرئيسية
main_keyboard = ReplyKeyboardMarkup([
    ["📦 باقات النت"],
    ["📞 تواصل معنا"]
], resize_keyboard=True)

# 📦 الباقات
packages_text = """📦 باقات النت:

💰 10 جنيه → 2 جيجا  
💰 25 جنيه → 5 جيجا  
💰 50 جنيه → 10 جيجا  
💰 60 جنيه → 15 جيجا  
💰 70 جنيه → 20 جيجا  
"""

# 📞 التواصل
contact_keyboard = InlineKeyboardMarkup([
    [InlineKeyboardButton("📱 واتساب", url="https://wa.me/201229945679")],
    [InlineKeyboardButton("💬 تيليجرام", url="https://t.me/Elbadwyy")]
])

async def start(update: Update, context: ContextTypes.DEFAULT_TYPE):
    await update.message.reply_text(
        "👋 أهلاً بيك في Kimo Net\nاختر من القائمة 👇",
        reply_markup=main_keyboard
    )

async def handle_message(update: Update, context: ContextTypes.DEFAULT_TYPE):
    text = update.message.text

    if text == "📦 باقات النت":
        await update.message.reply_text(packages_text)

    elif text == "📞 تواصل معنا":
        await update.message.reply_text(
            "📞 تواصل معنا عبر:",
            reply_markup=contact_keyboard
        )

app = Application.builder().token(TOKEN).build()

app.add_handler(CommandHandler("start", start))
app.add_handler(MessageHandler(filters.TEXT & ~filters.COMMAND, handle_message))

app.run_polling()