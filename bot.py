import os  # Энийг нэмнэ
from dotenv import load_dotenv # Энийг нэмнэ

import logging
from telegram import Update, InlineKeyboardButton, InlineKeyboardMarkup
from telegram.ext import Application, CommandHandler, CallbackQueryHandler, ContextTypes

# -----------------------------------------------------------------
#                          ТОХИРГООНЫ ХЭСЭГ
# -----------------------------------------------------------------
# ‼️‼️ ЭНД ӨӨРИЙНХӨӨ ХАМГИЙН СҮҮЛД АВСАН, НУУЦ (ГУРАВ ДАХЬ) ТОКЕНОО ХУУЛЖ ТАВИАРАЙ
load_dotenv() # .env файлаас нууц үгсийг унших
TOKEN = os.environ.get("TELEGRAM_TOKEN")

if not TOKEN:
    raise ValueError("TELEGRAM_TOKEN олдсонгүй! .env файлаа шалгана уу.")

CHANNEL_INVITE_LINK = "https://t.me/+1MGoFSBaG4FiZDQ1"
ADMIN_USERNAME = "tuka2395"
BANK_ACCOUNT_INFO = "81000500 5217232497"
PAYMENT_AMOUNT = "15,000₮"

# -----------------------------------------------------------------
#                          БОТЫН ҮНДСЭН КОД (Polling хувилбар)
# -----------------------------------------------------------------

logging.basicConfig(
    format="%(asctime)s - %(name)s - %(levelname)s - %(message)s", level=logging.INFO
)
logger = logging.getLogger(__name__)


# /start ФУНКЦ (Таны "гоё" хувилбар)
async def start(update: Update, context: ContextTypes.DEFAULT_TYPE):
    user = update.effective_user
    logger.info(f"'{user.first_name}' хэрэглэгч /start дарлаа.")
    
    group_info_text = (
        "👋 hi, манай төлбөртэй телеграм группт нэгдээд цувралаа бүтнээр нь монгол орчуулга өндөр чанартай үзээрэй. группт одоогоор орсон байгаа ангиуд:\n\n"
        "S09 (18eps)\nS10 (23eps)\nS11 (22eps)\n"
        "S12 (21eps)\nS13 (11eps)\nS14 (20eps)\n"
        "S15 (20eps)\nS16 (20eps)\nS17 (20eps)\n"
        "S18 (20eps)\nS22 (15eps)\nS23 (20eps)\n\n"
        "🔸нийт орсон анги: 200+\n🔸төлбөр: 15,000₮\n\n"
        "нэг удаа төлөөд группт орж буй ангиудыг хязгааргүй үзэх боломжтой шүү 🙂"
    )
    
    keyboard = [
        [InlineKeyboardButton("✅ ОК оръё", callback_data="request_join")],
        [InlineKeyboardButton("👤 Админ холбогдох", url=f"https://t.me/{ADMIN_USERNAME}")]
    ]
    reply_markup = InlineKeyboardMarkup(keyboard)
    
    await update.message.reply_text(group_info_text, reply_markup=reply_markup)


# /join ФУНКЦ
async def join_info(update: Update, context: ContextTypes.DEFAULT_TYPE):
    user = update.effective_user
    logger.info(f"'{user.first_name}' хэрэглэгч /join дарлаа (Мэдээлэл авах).")
    
    season_list = (
        "Группт одоогоор орсон байгаа ангиудын жагсаалт:\n\n"
        "S09 (18eps)\nS10 (23eps)\nS11 (22eps)\n"
        "S12 (21eps)\nS13 (11eps)\nS14 (20eps)\n"
        "S15 (20eps)\nS16 (20eps)\nS17 (20eps)\n"
        "S18 (20eps)\nS22 (15eps)\nS23 (20eps)\n\n"
        "🔸нийт орсон анги: 200+\n\n"
        "Бүртгүүлэхийг хүсвэл /start дарна уу."
    )
    await update.message.reply_text(season_list)


# /help ФУНКЦ
async def help_command(update: Update, context: ContextTypes.DEFAULT_TYPE):
    user = update.effective_user
    logger.info(f"'{user.first_name}' хэрэглэгч /help дарлаа (Админтай холбогдох).")
    
    help_text = (
        "Асуух зүйл, санал хүсэлт, эсвэл төлбөрийн асуудал гарвал админтай шууд холбогдоно уу:\n\n"
        f"👤 [Админтай холбогдох](https://t.me/{ADMIN_USERNAME})"
    )
    await update.message.reply_text(help_text, parse_mode='Markdown')


# ТОВЧЛУУРЫН ФУНКЦ (Таны "Enjoy 🥳" хувилбар)
async def button_handler(update: Update, context: ContextTypes.DEFAULT_TYPE):
    query = update.callback_query
    await query.answer()
    
    if query.data == "request_join":
        user = query.from_user
        user_tg_name = user.full_name
        if user.username:
            user_tg_name = f"{user.full_name} (@{user.username})"

        logger.info(f"'{user.first_name}' хэрэглэгч 'OK, оръё' товчийг дарлаа. Төлбөрийн заавар илгээв.")
        
        payment_text = (
            "🎉 **Группт нэгдэх заавар:**\n\n"
            f"1. **Төлбөр:** {PAYMENT_AMOUNT}\n"
            f"2. **Данс:** `{BANK_ACCOUNT_INFO}` (Хаан банк)\n"
            f"3. **Гүйлгээний утга:** Телеграм нэрээ бичнэ- `{user_tg_name}` \n\n"
            "--- \n"
            f"4. Төлбөрөө хийснийхээ дараа доорх линкээр хүсэлт илгээгээрэй 👇:\n\n"
            f"**{CHANNEL_INVITE_LINK}**\n"
            "--- \n\n"
            "**❗Анхаар:** Гүйлгээний утга болон таны нэр таарч байвал админ таны хүсэлтийг шалгаж 'APPROVE' хийх болно.\n\n"
            f"👤 [Админтай холбогдох](https://t.me/{ADMIN_USERNAME})\n"
            "💻 [Фэйсбүүк хуудас](https://www.facebook.com/rumi.v2)\n\n"
            "Enjoy 🥳"
        )
        
        await query.message.reply_text(payment_text, parse_mode='Markdown', disable_web_page_preview=True)
        
        await query.edit_message_text(
            text=f"{query.message.text}\n\n(✅ Доорх зааврын дагуу групптээ нэгдээрэй.)",
            reply_markup=None
        )


def main():
    """Ботыг ажиллуулах үндсэн функц."""
    
    print("Бот ажиллаж эхэллээ... (Polling горим)")
    print("Зогсоохыг хүсвэл CTRL+C дарна уу.")
    
    application = Application.builder().token(TOKEN).build()
    
    # Бүх комманд болон товчлуурыг бүртгэх
    application.add_handler(CommandHandler("start", start))
    application.add_handler(CommandHandler("join", join_info))
    application.add_handler(CommandHandler("help", help_command))
    application.add_handler(CallbackQueryHandler(button_handler))
    
    # 24/7 асуух горимыг эхлүүлэх
    application.run_polling()


if __name__ == "__main__":

    main()
