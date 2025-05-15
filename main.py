#!/usr/bin/python3.12.3

import logging
from src import (
     user,
     admin,
     menue,
)
from telegram import (
    error,
    Update,
    InlineKeyboardButton,
    InlineKeyboardMarkup,
)
from telegram.ext import (
    filters,
    ContextTypes,
    CommandHandler,
    ApplicationBuilder,
    ConversationHandler,
)

class Bot(object):
    """The content deliverer bot."""
    
    def __init__(self) -> None:
        """initializing domains and bot."""

         logging.basicConfig(
             format="%(asctime)s - %(name)s - %(message)s", level=logging.INFO
        )
        logging.getLogger("httpx").setLevel(logging.WARNING)
        self.logger = logging.getLogger(__name__)
        
        self.user    = user.User()
        self.admin   = admin.Admin()
        # self.content = content.Content()
        # self.sponsor = sponsor.Sponsor()
        # self.linking = linking.Linking()

        try:
            self.application = ApplicationBuilder().token("TOKEN").build()
            self.start_handler = CommandHandler("start", self.start)
            self.application.add_handler(self.start_handler)
            self.application.add_handler(self.admin.conv_handler)
        except error.TelegramError as er:
            print(f"Error on telegram: {er}.\nResults: Termination of program.")
            exit()
        
    async def start(self, update: Update, context: ContextTypes.DEFAULT_TYPE):
        """start command responser."""

        userId: int = update.effective_user.id
        message: str = update.effective_message.text
        isAdmin: bool = self.db.executeQuery(query=["isAdmin"], info={"isAdmin": userId})

        if len(message) < 6: # if the start command just pressed singly with no querying responsibility.
            if isAdmin: # checking the current user is admin or not.
                await update.effective_message.reply_text(
                    text="choose your option",
                    reply_markup=self.admin.generateMenue(menue=["admin", "start"], info={"adminId": userId}),
                )
            else: # if it's not admin it means it's normal user.
                welcomeMessage: str = self.db.executeQuery(query=["boilerplate", "welcomeUser"])
                await update.effective_message.reply_text(
                    text="welcome to Content Delivery Network on telegram",
                    reply_markup=self.user.generateMenue(menue=["user", "start"], info={"userId": userId}),
                )
        else:
            contentId: str = (update.effective_message.text).split('_')[1]
            contentInfo: tuple[str, str] = self.db.executeQuery(query=["content", "forward"], info={"contentId": contentId})

            try:
                await context.bot.copy_message(
                    from_chat_id=contentInfo[0],
                    message_id=contentInfo[1],
                    chat_id=userId,
                )
            except error.TelegramError as er:
                await update.effective_message.reply_text(
                    text="your content not found, contact to owner of content.",
                )

    async def stop(self) -> int:
        """stop command routine."""

        await update.effective_message.reply_text(
            text="the conversation stopped.",
        )
        
        return ConversationHandler.END

if __name__ == "__main__":
    ins = Bot()
   
