from telebot.types import KeyboardButton, ReplyKeyboardMarkup


def location_button():
    markup = ReplyKeyboardMarkup(resize_keyboard=True,row_width=1)

    markup.add(KeyboardButton('Отправить локацию', request_location=True), KeyboardButton('Связаться с поддержкой'))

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

    markup.add(KeyboardButton('🍓 Найти ближайший магазин'), KeyboardButton('Связаться с поддержкой'))

    return markup
