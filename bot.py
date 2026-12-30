
import os
from telegram import Update, InlineKeyboardButton, InlineKeyboardMarkup
from telegram.ext import (
    Application,
    CommandHandler,
    CallbackQueryHandler,
    ContextTypes
)

TOKEN = os.environ["BOT_TOKEN"]
CHANNEL = "@khaleshiva2"
VIDEO_PATH = "video.mp4"

async def start(update: Update, context: ContextTypes.DEFAULT_TYPE):
    keyboard = [
        [InlineKeyboardButton(
            "عضویت در کانال",
            url="https://t.me/khaleshiva2"
        )],
        [InlineKeyboardButton(
            "عضو شدم ✅",
            callback_data="check"
        )]
    ]

    await update.message.reply_text(
        "سلام! برای دریافت ویدئو ابتدا عضو کانال شو.",
        reply_markup=InlineKeyboardMarkup(keyboard)
    )

async def check(update: Update, context: ContextTypes.DEFAULT_TYPE):
    query = update.callback_query
    await query.answer()

    member = await context.bot.get_chat_member(
        CHANNEL, query.from_user.id
    )

    if member.status in ("member", "administrator", "creator"):
        if os.path.exists(VIDEO_PATH):
            with open(VIDEO_PATH, "rb") as video:
                await query.message.reply_video(video)
        else:
            await query.message.reply_text("فایل ویدئو پیدا نشد.")
    else:
        await query.message.reply_text(
            "هنوز عضو کانال نشدی! ابتدا عضو شو."
        )

def main():
    app = Application.builder().token(TOKEN).build()
    app.add_handler(CommandHandler("start", start))
    app.add_handler(CallbackQueryHandler(check, pattern="^check$"))
    app.run_polling()

if __name__ == "__main__":
    main()
  
