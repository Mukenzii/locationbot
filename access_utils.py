from loader import bot, db
from keyboards import location_button, send_contact
from inline_keyboards import channel_button


def sub_checking(user_id, chat_id):
    if db.check_users(user_id):
        bot.send_message(chat_id, "Добро пожаловать обратно! Пожалуйста, отправьте свою геолокацию 📍",
                         reply_markup=location_button())
        return

    channel_username = '@Strawberry_house_uz'
    member = bot.get_chat_member(chat_id=channel_username, user_id=user_id)
    if member.status in ['member', 'creator', 'administrator']:
        bot.send_message(chat_id,
                         "✅ Спасибо за подписку!\n📱 Пожалуйста, отправьте свой номер телефона, нажав на кнопку ниже",
                         reply_markup=send_contact())
        print("DEBUG:", member.status, member.user.id, member.user.username)
    else:
        bot.send_message(chat_id,
                         "❗️Чтобы продолжить, пожалуйста, подпишитесь на наш канал:\n@Strawberry_house_uz",
                         reply_markup=channel_button())
