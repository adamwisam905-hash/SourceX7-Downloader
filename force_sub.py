from telegram import Update
from telegram.constants import ChatMemberStatus
from config import CHANNEL_USERNAME

async def check_subscription(update: Update, context):

    user_id = update.effective_user.id

    try:
        member = await context.bot.get_chat_member(
            chat_id=CHANNEL_USERNAME,
            user_id=user_id
        )

        if member.status in [
            ChatMemberStatus.MEMBER,
            ChatMemberStatus.ADMINISTRATOR,
            ChatMemberStatus.OWNER,
        ]:
            return True

        return False

    except:
        return False
