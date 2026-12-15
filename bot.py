import os

import telebot
from dotenv import load_dotenv


def create_bot():
    load_dotenv()
    token = os.getenv("BOT_TOKEN")
    if not token:
        raise SystemExit("Токен не знайдено. Додайте BOT_TOKEN у файл .env")
    return telebot.TeleBot(token)


def register_handlers(bot):
    @bot.message_handler(commands=["start"])
    def start(message):
        bot.reply_to(message, "Привіт! Напиши мені щось, і я повторю.")

    @bot.message_handler(commands=["help"])
    def help_command(message):
        bot.reply_to(message, "Я ехо-бот. Надішли текст, і я поверну його назад.")

    @bot.message_handler(content_types=["text"])
    def echo(message):
        bot.reply_to(message, message.text)


def main():
    bot = create_bot()
    register_handlers(bot)
    print("Бот запущено...")
    bot.infinity_polling()


if __name__ == "__main__":
    main()
