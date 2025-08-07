from telebot import TeleBot, StateMemoryStorage, custom_filters

from database import DataBase


db = DataBase('locationbot_users', '123456', 'localhost', 'postgres')

state_storage = StateMemoryStorage()

TOKEN = '7502771652:AAGChvaKzNuvPsQ4DluonmSzq-0egih8yyM'

bot = TeleBot(TOKEN, state_storage=state_storage)

bot.add_custom_filter(custom_filters.StateFilter(bot))
bot.add_custom_filter(custom_filters.ChatFilter())




if __name__ == '__main__':
    print('Working...')
    bot.infinity_polling()