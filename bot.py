import configparser
import logging
import time

from telebot import TeleBot, types, util


logging.basicConfig(
    format="%(asctime)s - %(name)s - %(levelname)s - %(message)s", level=logging.INFO
)
# set higher logging level for httpx to avoid all GET and POST requests being logged
logging.getLogger("httpx").setLevel(logging.WARNING)

logger = logging.getLogger(__name__)



config = configparser.ConfigParser()
config.read("settings.ini")
TELEGRAM_TOKEN = config["Telegram"]["TELEGRAM_TOKEN"]

bot = TeleBot(TELEGRAM_TOKEN)


@bot.message_handler(content_types=util.content_type_service)
def foo(message):
    print(message.text)
    bot.delete_message(message.chat.id, message.message_id)


if __name__=='__main__':
    while True:
        try:
            bot.polling(non_stop=True, interval=0)
        except Exception as e:
            print(e)
            time.sleep(5)
            continue