import os
from datetime import datetime

from telebot import TeleBot, StateMemoryStorage, custom_filters
from geopy.distance import geodesic
from telebot.types import Message, CallbackQuery
from database import DataBase
from keyboards import *
from dotenv import load_dotenv
from access_utils import sub_checking
from geo_location import get_locations


load_dotenv()
TOKEN = os.getenv('TOKEN')
DB_NAME = os.getenv('DB_NAME')
DB_PASSWORD = os.getenv('DB_PASSWORD')
DB_HOST = os.getenv('DB_HOST')
DB_USER = os.getenv('DB_USER')

GROUP_ID = os.getenv('GROUP_ID')

db = DataBase(DB_NAME, DB_PASSWORD, DB_HOST, DB_USER)

state_storage = StateMemoryStorage()

bot = TeleBot(TOKEN, state_storage=state_storage)

bot.add_custom_filter(custom_filters.StateFilter(bot))
bot.add_custom_filter(custom_filters.ChatFilter())


@bot.message_handler(commands=['start'])
def reaction_start(message: Message):
    chat_id = message.chat.id
    user_id = message.from_user.id
    db.create_users()

    sub_checking(user_id, chat_id)


@bot.message_handler(func=lambda message: message.text == '🍓 Найти ближайший магазин')
def reaction_main_menu(message: Message):
    chat_id = message.chat.id

    bot.send_message(chat_id, 'Пожалуйста, отправь свою геолокацию 📍', reply_markup=location_button())


@bot.callback_query_handler(func=lambda call: 'subs_check' in call.data)
def reaction_check_subs(call: CallbackQuery):
    chat_id = call.message.chat.id
    user_id = call.from_user.id

    sub_checking(user_id, chat_id)


@bot.message_handler(content_types=['contact'])
def reaction_number(message: Message):
    chat_id = message.chat.id
    user_id = message.from_user.id
    contact = message.contact.phone_number

    now = datetime.now()

    today_date = now.strftime("%Y-%m-%d")
    time = now.strftime("%H:%M:%S")

    db.insert_information(user_id, contact)

    print(user_id, contact)
    bot.send_message(chat_id, '✅ Спасибо!\nВы успешно зарегистрированы — теперь вы можете пользоваться ботом',
                     reply_markup=location_button())

    bot.send_message(GROUP_ID, f'Новый лид: {contact}\nДата: {today_date}\nВремя: {time}')


@bot.message_handler(content_types=["location"])
def handle_location(message):
    user_location = (message.location.latitude, message.location.longitude)
    locations = get_locations()

    nearest = []

    for loc in locations:
        try:
            store_loc = (float(loc["Широта (lat)"]), float(loc["Долгота (lon)"]))
            distance = geodesic(user_location, store_loc).meters
            loc["distance"] = distance
            nearest.append(loc)
        except Exception as e:
            print(f"Ошибка при расчёте расстояния: {e}")
            continue

    nearest = sorted(nearest, key=lambda x: x["distance"])[:3]

    if not nearest or nearest[0]["distance"] > 3000:
        bot.send_message(
            message.chat.id,
            "К сожалению, поблизости нет магазинов в радиусе 3 км.",
            reply_markup=main_menu()
        )
        return

    for loc in nearest:
        name = loc["Название магазина"]
        address = loc["Адрес"]
        lat = loc["Широта (lat)"]
        lon = loc["Долгота (lon)"]
        distance = int(loc["distance"])

        text = f"🏪 {name} — {distance} м"
        bot.send_message(message.chat.id, text)
        bot.send_location(message.chat.id, latitude=lat, longitude=lon, reply_markup=main_menu())


@bot.message_handler(func=lambda message: message.text == 'Главная меню')
def reaction_back_button(message: Message):
    chat_id = message.chat.id

    bot.send_message(chat_id, "Вы вернулись в главное меню 🍓\nВыберите, с чем я могу вам помочь:",
                     reply_markup=main_menu())


if __name__ == '__main__':
    print('Working...')
    bot.infinity_polling()
