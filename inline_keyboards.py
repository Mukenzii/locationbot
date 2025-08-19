from telebot.types import InlineKeyboardButton, InlineKeyboardMarkup


def channel_button():
    markup = InlineKeyboardMarkup(row_width=1)

    markup.add(InlineKeyboardButton('Канал', url='https://t.me/Strawberry_house_uz', callback_data='subscribe_channel'),
               InlineKeyboardButton('Проверять', callback_data='subs_check'))

    return markup


PAGE_SIZE = 3

def locations_pager_kb(start: int, total: int) -> InlineKeyboardMarkup:
    kb = InlineKeyboardMarkup(row_width=3)
    btns = []


    if start > 0:
        btns.append(InlineKeyboardButton("« Назад", callback_data=f"locprev|{start}"))

    current_page = start // PAGE_SIZE + 1
    total_pages = (total + PAGE_SIZE - 1) // PAGE_SIZE
    btns.append(InlineKeyboardButton(f"{current_page}/{total_pages}", callback_data="noop"))

    if start + PAGE_SIZE < total:
        btns.append(InlineKeyboardButton("Вперёд »", callback_data=f"locnext|{start}"))

    if btns:
        kb.add(*btns)
    return kb