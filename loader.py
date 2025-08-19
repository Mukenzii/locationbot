from telebot import TeleBot, StateMemoryStorage, custom_filters
import os
from database import DataBase
from dotenv import load_dotenv

load_dotenv()

TOKEN = os.getenv('TOKEN')
DB_NAME = os.getenv('DB_NAME')
DB_PASSWORD = os.getenv('DB_PASSWORD')
DB_HOST = os.getenv('DB_HOST')
DB_USER = os.getenv('DB_USER')
state_storage = StateMemoryStorage()

bot = TeleBot(TOKEN, state_storage=state_storage)
GROUP_ID = os.getenv('GROUP_ID')

db = DataBase(DB_NAME, DB_PASSWORD, DB_HOST, DB_USER)

bot.add_custom_filter(custom_filters.StateFilter(bot))
bot.add_custom_filter(custom_filters.ChatFilter())
