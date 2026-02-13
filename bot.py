import json
from telegram import Update
from telegram.ext import ApplicationBuilder, MessageHandler, filters, ContextTypes

# 🔴 اینجا توکن رباتت را بگذار
TOKEN = "8576091074:AAFMBtOuhnp3Blm8krSSPUYgdPcj95rcoZY"

# لود دیتابیس
with open("wrd.json", "r", encoding="utf-8") as f:
    data = json.load(f)

# گرفتن لیست فارسی
persian_words = data["Persian:  فارسی"]

# ساخت دیکشنری سریع جستجو
word_to_page = {
    item["word"].strip(): int(item["page"])
    for item in persian_words
}

async def search_word(update: Update, context: ContextTypes.DEFAULT_TYPE):
    word = update.message.text.strip()

    if word in word_to_page:
        page = word_to_page[word]
        image_url = f"https://d1lc50ulq8w9ei.cloudfront.net/PAGES/P{page:03}.png"
        await update.message.reply_photo(image_url)
    else:
        await update.message.reply_text("کلمه پیدا نشد.")

app = ApplicationBuilder().token(TOKEN).build()
app.add_handler(MessageHandler(filters.TEXT & ~filters.COMMAND, search_word))

print("Bot is running...")
app.run_polling()