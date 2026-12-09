import telebot
import os

TOKEN = os.getenv("BOT_TOKEN")

bot = telebot.TeleBot(TOKEN)

@bot.message_handler(commands=['start'])
def start(message):
    bot.reply_to(
        message,
        "مرحباً بك في بوت تحليل التداول 🤖\n"
        "أرسل صورة الشارت لتحليلها."
    )

@bot.message_handler(content_types=['photo'])
def photo(message):
    bot.reply_to(
        message,
        "تم استلام صورة الشارت 📊\n"
        "سنضيف محرك تحليل الذكاء الاصطناعي في المرحلة القادمة."
    )

bot.infinity_polling()
