import os
import yt_dlp


async def download_video(url, message):

    try:
        # رسالة بداية التحميل
        await message.edit_text("🔍 جاري فحص الرابط...")

        ydl_opts = {
            "format": "best",
            "outtmpl": "video.%(ext)s",
            "noplaylist": True,
            "quiet": True,
        }

        await message.edit_text("📥 جاري تحميل الفيديو...")

        with yt_dlp.YoutubeDL(ydl_opts) as ydl:
            ydl.download([url])

        # البحث عن الملف الذي تم تحميله
        for file in os.listdir():
            if file.startswith("video."):
                return file

        return None

    except Exception:
        return None
