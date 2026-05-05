import telebot
import time

TOKEN = "[8788291957](8788291957):AAFBdK589d_666RE1bLrxcXhNyQyc1goLxs"
bot = telebot.TeleBot(TOKEN)

@bot.message_handler(commands=['start'])
def send_welcome(message):
    bot.reply_to(message, "🚀 Mestre Davi! Selfie ONLINE na VPS e rápido como um raio! 🦾🤖")

@bot.message_handler(func=lambda message: True)
def echo_all(message):
    bot.reply_to(message, "Estou te ouvindo, Mestre! Processamento Turbo ativado! ⚡️")

bot.remove_webhook()
bot.infinity_polling()

