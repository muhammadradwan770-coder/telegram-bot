import telebot

BOT_TOKEN = "8626803211:AAHqoj4eTF7Q0WfhGJhALNjUNBByojS-yJM"
ADMIN_ID = 8699844044

bot = telebot.TeleBot(BOT_TOKEN)

@bot.message_handler(commands=['start'])
def start(message):
    bot.reply_to(message, "مرحباً! أرسل رسالتك وسأوصلها 💌")

@bot.message_handler(func=lambda m: True)
def forward_to_admin(message):
    bot.forward_message(ADMIN_ID, message.chat.id, message.message_id)
    bot.reply_to(message, "✅ تم إرسال رسالتك!")

bot.polling()
