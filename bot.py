from datetime import datetime
from geopy.distance import geodesic
from telebot.types import Message, CallbackQuery
from keyboards import *
from access_utils import sub_checking
from loader import bot, db, GROUP_ID
from geo_location import get_locations
from inline_keyboards import locations_pager_kb

PAGE_SIZE = 3
LOC_CACHE = {}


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

    nearest = sorted(nearest, key=lambda x: x["distance"])
    LOC_CACHE[message.chat.id] = nearest

    if not nearest:
        bot.send_message(message.chat.id, "Магазины не найдены.", reply_markup=main_menu())
        return

    _send_locations_page(message.chat.id, start=0)


def _send_locations_page(chat_id: int, start: int):
    data = LOC_CACHE.get(chat_id, [])
    if not data:
        bot.send_message(chat_id, "Магазины не найдены.", reply_markup=main_menu())
        return

    total = len(data)
    start = max(0, min(start, total - 1))
    page = data[start:start + PAGE_SIZE]

    bot.send_message(
        chat_id,
        f"Ближайшие магазины ({start + 1}–{min(start + PAGE_SIZE, total)} из {total}):"
    )

    for i, loc in enumerate(page):
        name = loc["Название магазина"]
        address = loc.get("Адрес", "")
        lat = float(loc["Широта (lat)"])
        lon = float(loc["Долгота (lon)"])
        distance = int(loc["distance"])

        bot.send_message(chat_id, f"🏪 {name} — {distance} м\n{address}" if address else f"🏪 {name} — {distance} м")

        if i == len(page) - 1:
            kb = locations_pager_kb(start, total)
            bot.send_location(chat_id, latitude=lat, longitude=lon, reply_markup=kb)
        else:
            bot.send_location(chat_id, latitude=lat, longitude=lon)


@bot.callback_query_handler(func=lambda c: c.data.startswith("locnext|"))
def on_loc_next(call: CallbackQuery):
    try:
        start = int(call.data.split("|", 1)[1]) + PAGE_SIZE
    except ValueError:
        start = 0
    _send_locations_page(call.message.chat.id, start)
    bot.answer_callback_query(call.id)


@bot.callback_query_handler(func=lambda c: c.data.startswith("locprev|"))
def on_loc_prev(call: CallbackQuery):
    try:
        start = int(call.data.split("|", 1)[1]) - PAGE_SIZE
    except ValueError:
        start = 0
    _send_locations_page(call.message.chat.id, max(0, start))
    bot.answer_callback_query(call.id)


if __name__ == '__main__':
    print('Working...')
    bot.infinity_polling()
