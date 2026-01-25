import os
import logging
from threading import Thread
from flask import Flask
from telegram import Update, InlineKeyboardButton, InlineKeyboardMarkup
from telegram.ext import Application, CommandHandler, CallbackQueryHandler, ContextTypes
from dotenv import load_dotenv

# -----------------------------------------------------------------
#                          ТОХИРГОО
# -----------------------------------------------------------------
load_dotenv() 

# Render дээр Environment Variable-аар токеноо авна
TOKEN = os.environ.get("TELEGRAM_TOKEN")
# Хэрэв компьютер дээрээ тестлэх бол шууд энд бичиж болно, гэхдээ Render дээр заавал Env Var тохируулна.

CHANNEL_INVITE_LINK = "https://t.me/+1MGoFSBaG4FiZDQ1"
ADMIN_USERNAME = "tuka2395"
BANK_ACCOUNT_INFO = "81000500 5217232497"
PAYMENT_AMOUNT = "15,000₮"

# -----------------------------------------------------------------
#           RENDER-Т ЗОРИУЛСАН "KEEP ALIVE" СЕРВЕР (ШИНЭ ХЭСЭГ)
# -----------------------------------------------------------------

app = Flask(__name__)

@app.route('/')
def home():
    return "Bot is alive! Happy watching Family Guy."

def run_web_server():
    # Render-ээс өгсөн PORT дээр ажиллана. Байхгүй бол 8080
    port = int(os.environ.get('PORT', 8080))
    app.run(host='0.0.0.0', port=port)

def keep_alive():
    t = Thread(target=run_web_server)
    t.start()

# -----------------------------------------------------------------
#                          БОТЫН ҮНДСЭН КОД
# -----------------------------------------------------------------

logging.basicConfig(
    format="%(asctime)s - %(name)s - %(levelname)s - %(message)s", level=logging.INFO
)
logger = logging.getLogger(__name__)

# /start ФУНКЦ (Шинэчлэгдсэн хувилбар)
async def start(update: Update, context: ContextTypes.DEFAULT_TYPE):
    user = update.effective_user
    logger.info(f"'{user.first_name}' хэрэглэгч /start дарлаа.")
    
    group_info_text = (
        "👋 hi, манай төлбөртэй телеграм группт нэгдээд цувралаа бүтнээр нь монгол орчуулга өндөр чанартай үзээрэй. группт одоогоор орсон байгаа ангиуд:\n\n"
        "S09 (18eps)\nS10 (23eps)\nS11 (22eps)\n"
        "S12 (21eps)\nS13 (11eps)\nS14 (20eps)\n"
        "S15 (20eps)\nS16 (20eps)\nS17 (20eps)\n"
        "S18 (20eps)\nS19 (20eps)\nS22 (15eps)\nS23 (20eps)\n\n"
        "🔸нийт орсон анги: 200+\n"
        "🔸татаж авах, оффлайн тоглуулах\n"
        "🔸төлбөр: 15,000₮\n\n"
        "нэг удаа төлөөд группт орж буй ангиудыг хязгааргүй үзнэ дахин мөнгө төлөх шаардлагагүй учир групптээ насан туршдаа үлдэх боломжтой шүү 🙂"
    )
    
    keyboard = [
        [InlineKeyboardButton("✅ ОК оръё", callback_data="request_join")],
        [InlineKeyboardButton("👤 Админ холбогдох", url=f"https://t.me/{ADMIN_USERNAME}")]
    ]
    reply_markup = InlineKeyboardMarkup(keyboard)
    
    await update.message.reply_text(group_info_text, reply_markup=reply_markup)

async def join_info(update: Update, context: ContextTypes.DEFAULT_TYPE):
    user = update.effective_user
    logger.info(f"'{user.first_name}' хэрэглэгч /join дарлаа.")
    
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

async def help_command(update: Update, context: ContextTypes.DEFAULT_TYPE):
    user = update.effective_user
    logger.info(f"'{user.first_name}' хэрэглэгч /help дарлаа.")
    
    help_text = (
        "Асуух зүйл, санал хүсэлт, эсвэл төлбөрийн асуудал гарвал админтай шууд холбогдоно уу:\n\n"
        f"👤 [Админтай холбогдох](https://t.me/{ADMIN_USERNAME})"
    )
    await update.message.reply_text(help_text, parse_mode='Markdown')

async def button_handler(update: Update, context: ContextTypes.DEFAULT_TYPE):
    query = update.callback_query
    await query.answer()
    
    if query.data == "request_join":
        user = query.from_user
        user_tg_name = user.full_name
        if user.username:
            user_tg_name = f"{user.full_name} (@{user.username})"

        logger.info(f"'{user.first_name}' хэрэглэгч 'OK, оръё' товчийг дарлаа.")
        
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
    if not TOKEN:
        print("Error: TELEGRAM_TOKEN олдохгүй байна! Render Environment Variable-аа шалгана уу.")
        return

    # 1. Вэб серверийг эхлүүлнэ (Render унтраахгүйн тулд)
    keep_alive()
    
    print("Бот ажиллаж эхэллээ... (Polling + Web Server)")
    
    # 2. Ботоо эхлүүлнэ
    application = Application.builder().token(TOKEN).build()
    
    application.add_handler(CommandHandler("start", start))
    application.add_handler(CommandHandler("join", join_info))
    application.add_handler(CommandHandler("help", help_command))
    application.add_handler(CallbackQueryHandler(button_handler))
    
    application.run_polling()

if __name__ == "__main__":
    main()
