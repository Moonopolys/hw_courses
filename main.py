from data.loader import bot, db
import handlers

if __name__ == '__main__':
    db.add_courses()
    bot.infinity_polling()