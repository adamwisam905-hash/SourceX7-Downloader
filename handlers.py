from telegram import Update
from telegram.ext import ContextTypes
from buttons import start_buttons

async def start(update: Update, context: ContextTypes.DEFAULT_TYPE):

    await update.message.reply_text(
        """
👋 <b>أهلاً بك في بوت تحميل تيك توك</b>

🚀 بواسطة <a href="https://t.me/x7_source">SourceX7</a>
""",
        parse_mode="HTML",
        disable_web_page_preview=True
    )

    await update.message.reply_text(
        """
يدعم البوت التحميل من:

• TikTok
• YouTube
• Instagram
• Facebook
• X (Twitter)
"""
    )

    await update.message.reply_text(
        """
أرسل رابط الفيديو فقط.

وسيتم تحميله وإرساله بأفضل جودة.
""",
        reply_markup=start_buttons()
    )

