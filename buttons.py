from telegram import InlineKeyboardButton, InlineKeyboardMarkup

def start_buttons():
    keyboard = [
        [
            InlineKeyboardButton(
                "📥 تحميل فيديو",
                callback_data="video"
            )
        ],
        [
            InlineKeyboardButton(
                "📖 طريقة الاستخدام",
                callback_data="help"
            ),
            InlineKeyboardButton(
                "ℹ️ حول البوت",
                callback_data="about"
            )
        ],
        [
            InlineKeyboardButton(
                "📢 قناة البوت",
                url="https://t.me/x7_source"
            )
        ]
    ]

    return InlineKeyboardMarkup(keyboard)

