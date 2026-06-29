from telegram.ext import (
    ApplicationBuilder,
    CommandHandler,
    MessageHandler,
    CallbackQueryHandler,
    ContextTypes,
    filters,
)

from config import TOKEN
from handlers import start
from downloader import download_video


app = ApplicationBuilder().token(TOKEN).build()


async def handle_message(update, context: ContextTypes.DEFAULT_TYPE):

    url = update.message.text

    msg = await update.message.reply_text(
        "⏳ جاري تجهيز الرابط..."
    )

    file = await download_video(url, msg)

    if file:

        await msg.edit_text(
            "📤 جاري إرسال الفيديو..."
        )

        await update.message.reply_video(
            open(file, "rb")
        )

    else:

        await msg.edit_text(
            "❌ تعذر تحميل الفيديو."
        )
app.add_handler(CommandHandler("start", start))

app.add_handler(
    MessageHandler(
        filters.TEXT & ~filters.COMMAND,
        handle_message,
    )
)

print("🤖 Source Adam Bot Started...")

app.run_polling()

