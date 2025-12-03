import logging
from telegram import Update, ReplyKeyboardMarkup, InlineKeyboardMarkup, InlineKeyboardButton
from telegram.ext import (
    Application,
    CommandHandler,
    MessageHandler,
    CallbackQueryHandler,
    filters,
    ContextTypes
)

logging.basicConfig(format='%(asctime)s - %(name)s - %(levelname)s - %(message)s', level=logging.INFO)
logger = logging.getLogger(__name__)

TOKEN = 'ВАШ ТОКЕН'

async def start(update: Update, context: ContextTypes.DEFAULT_TYPE):
    keyboard = [
        ["🏫 Адрес техникума", "💰 Стоимость обучения"],
        ["🎓 Специальности" ,"📞 Контактный телефон"],
        ["✉️ Электронная почта", "📅 Дата создания техникума"],
        ["🏛 Наименование учредителя", "🌐 Сайт техникума"],
        ["📍 Адрес учредителя", "🕒 Режим работы"]
    ]
    
    reply_markup = ReplyKeyboardMarkup(keyboard, resize_keyboard=True)
    
    await update.message.reply_text(
        "Вас приветствует бот-секретарь Кооперативного техникума города Ижевск! Выберите информацию:",
        reply_markup=reply_markup
    )

async def handle_buttons(update: Update, context: ContextTypes.DEFAULT_TYPE):
    text = update.message.text
    
    if text == "🏫 Адрес техникума":
        await update.message.reply_text("Российская Федерация,Удмуртская Республика,город Ижевск,ул. Молодёжная,д. 109")
    elif text == "💰 Стоимость обучения":
        await update.message.reply_text("100000Р в год")
    elif text == "📞 Контактный телефон":
        await update.message.reply_text("+7 (3412) 37-02-88")
    elif text == "🎓 Специальности":
        await update.message.reply_text("Поварское и кондитерское дело, \nТуризм и гостеприимство, \nЮриспруденция, \nПравоохранительная деятельность, \nКомерция, \nФинансы, \nТорговое дело, \nДизайн, \nИнформационные системы и программирование")
    elif text == "✉️ Электронная почта":
        await update.message.reply_text("ikoopteh@mail.ru")
    elif text == "📅 Дата создания техникума":
        await update.message.reply_text("1930 год")
    elif text == "🏛 Наименование учредителя":
        await update.message.reply_text("Союз потребительских обществ Удмуртской Республики")
    elif text == "🌐 Сайт техникума":
        await update.message.reply_text("https://koopteh.ru")
    elif text == "📍 Адрес учредителя":
        await update.message.reply_text("Удмуртская Республика, г. Ижевск, ул. Революционная, 217")  
    elif text == "🕒 Режим работы":
        await update.message.reply_text("Понедельник: 8.30 - 17.00, \nВторник: 8.30 - 17.00, \nСреда: 8.30 - 17.00, \nЧетверг: 8.30 - 17.00, \n Пятница: 8.30 - 17.00, \nСуббота: 8.30 - 15.00, \nВоскресенье: выходной")         
    else:
        await update.message.reply_text("Неверная информация. Пожалуйста, выберите пункт из меню.")
async def handle_inline_buttons(update: Update, context: ContextTypes.DEFAULT_TYPE):
    query = update.callback_query
    await query.answer()
    
    

def main():
    application = Application.builder().token(TOKEN).build()
    
    application.add_handler(CommandHandler("start", start))
    application.add_handler(MessageHandler(filters.TEXT & ~filters.COMMAND, handle_buttons))
    application.add_handler(CallbackQueryHandler(handle_inline_buttons))
    
    application.run_polling()

if __name__ == '__main__':
    main()