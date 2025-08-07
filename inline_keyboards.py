from telebot.types import InlineKeyboardButton, InlineKeyboardMarkup



def channel_button():
    markup = InlineKeyboardMarkup(row_width=1)

    markup.add(InlineKeyboardButton('Канал',url='https://t.me/Strawberry_house_uz',callback_data='subscribe_channel'),
                     InlineKeyboardButton('Проверять',callback_data='subs_check'))

    return markup

