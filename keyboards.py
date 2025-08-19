from telebot.types import KeyboardButton, ReplyKeyboardMarkup


def location_button():
    markup = ReplyKeyboardMarkup(resize_keyboard=True)

    markup.add(KeyboardButton('Отправить локация', request_location=True))

    return markup


def back_button():
    markup = ReplyKeyboardMarkup(resize_keyboard=True)

    markup.add(KeyboardButton('Главная меню'))


def send_contact():
    markup = ReplyKeyboardMarkup(resize_keyboard=True)

    markup.add(KeyboardButton('Отправить номер', request_contact=True))

    return markup


def main_menu():
    markup = ReplyKeyboardMarkup(resize_keyboard=True, row_width=1)

    markup.add(KeyboardButton('🍓 Найти ближайший магазин'))

    return markup
