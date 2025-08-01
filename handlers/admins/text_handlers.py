from pyexpat.errors import messages
from telebot.types import Message, ReplyKeyboardRemove

from data.loader import bot, db
from keyboards.default import make_buttons
from config import ADMINS

admin_buttons_name = [
    "➕ Kurs qo'shish",
    "➕ Darsliklar qo'shish",
]

COURSE = {}

@bot.message_handler(regexp= "👮‍♂️Admin buyruqlari")
def reaction_to_admin_commands(message: Message):
    chat_id = message.chat.id
    from_user_id = message.from_user.id
    if from_user_id in ADMINS:
        bot.send_message(chat_id, "️👮‍♂️Admin buyruqlari",
                         reply_markup=make_buttons(admin_buttons_name, back=True))

@bot.message_handler(func=lambda message: message.text == "➕ Kurs qo'shish")
def reaction_to_admin_commands(message: Message):
    chat_id = message.chat.id
    from_user_id = message.from_user.id
    if from_user_id in ADMINS:
        msg = bot.send_message(chat_id, "Kurs nomini kiriting:",
                               reply_markup=ReplyKeyboardRemove())
        bot.register_next_step_handler(msg, get_course_name)

def get_course_name(message: Message):
    chat_id = message.chat.id
    from_user_id = message.from_user.id
    COURSE[from_user_id] = {
        "name": message.text
    }
    db.insert_course(COURSE[from_user_id]['name'])
    bot.send_message(chat_id, "Kurslar saqlandi!!!")

    msg = bot.send_message(chat_id, "Davom etasizmi? (Ha || Yoq)")
    bot.register_next_step_handler(msg, check_yes_no)

def check_yes_no(message: Message):
    chat_id = message.chat.id
    if message.text == "ha":
        msg = bot.send_message(chat_id, "Yangi kurs nomini kiriting:")
        bot.register_next_step_handler(msg, get_course_name)
    elif message.text == "yoq":
        bot.send_message(chat_id, "✅ Kurs qo‘shish yakunlandi.",
            reply_markup=make_buttons(admin_buttons_name, back=True))
    else:
        msg = bot.send_message(chat_id, "Ha yoki Yoq deb javob bering:")
        bot.register_next_step_handler(msg, check_yes_no)