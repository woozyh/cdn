#!/usr/bin/python3.12.3


import logging
from src import (
    user,
    admin,
    sponsor,
    content,
    container,
)
from telegram import (
    error,
    Update,
)
from telegram.ext import (
    filters,
    ContextTypes,
    CommandHandler,
    MessageHandler,
    PicklePersistence,
    ApplicationBuilder,
    ConversationHandler,
)


class Bot(object):

    """
    General purpose content delivery bot, which made on telegram.
    """

    def __init__(self, token: str) -> None:
        """initializing domains and bot."""

        logging.basicConfig(
             format="%(asctime)s - %(name)s - %(message)s", level=logging.INFO
        )
        logging.getLogger("httpx").setLevel(logging.WARNING)
        self.logger = logging.getLogger(__name__)

        try:
            self.user = user.User()
            self.admin = admin.Admin()
            self.sponsor = sponsor.Sponsor()
            self.content = content.Content()
            self.container = container.Container()
        except Exception as er:
            print(f"Error: error on src/ imports -> {er}")
            exit()

        try:
            self.persistence = PicklePersistence(filepath = "assets/cdnData")

            self.start_handler = [
                MessageHandler(filters.Regex("^/start$"), self.start),
                MessageHandler(filters.COMMAND & filters.Regex("^/start [a-z0-9]*$"), self.startSendContent),
            ]

            self.conv_handler = ConversationHandler(
                name = "ContentDelivery",
                entry_points = [
                    *self.start_handler,
                ],
                states = {
                    self.user.USER_START_ACTIONS: [
                        *self.start_handler,
                        *self.user.user_start_handler,
                    ],
                    self.user.USER_CONTAINER_ACTIONS: [
                        *self.start_handler,
                        *self.user.user_container_handler,
                    ],
                    self.admin.ADMIN_START_ACTIONS: [
                        *self.start_handler,
                        *self.content.content_handler,
                        *self.admin.admin_start_handler,
                    ],
                    self.admin.ADMIN_STATUS_ACTIONS: [
                        *self.start_handler,
                        *self.content.content_handler,
                        *self.admin.admin_status_handler,
                    ],
                    self.admin.ADMIN_SPONSOR_ACTIONS: [
                        *self.start_handler,
                        *self.content.content_handler,
                        *self.admin.admin_sponsor_handler,
                    ],
                    self.admin.ADMIN_CONTAINER_ACTIONS: [
                        *self.start_handler,
                        *self.content.content_handler,
                        *self.admin.admin_container_handler,
                    ],
                    self.content.CONTENT_SPONSOR_ACTIONS: [
                        *self.start_handler,
                        *self.content.content_handler,
                        *self.admin.admin_container_handler,
                    ],
                },
                fallbacks = [
                    CommandHandler("stop", self.stop),
                ],
                persistent = True,
            )

            self.application = ApplicationBuilder().token(token).persistence(self.persistence).build()

            self.application.add_handler(self.conv_handler)
            self.application.add_handler(*self.container.container_handler)

            self.application.run_polling()

        except error.TelegramError as er:
            print(f"Error: error on initializing the bot. {er}")
            exit()

    async def start(self, update: Update, context: ContextTypes.DEFAULT_TYPE) -> str:
        """start command response."""

        user = update.effective_user

        self.user.addUser(user = user)

        if not self.user.isAdmin(userId = user.id):
            await update.effective_message.reply_text(
                "if you want to be an admin choose container if not close.",
                reply_markup = self.user.userGenerateMenue(
                    menue = ["user", "start"],
                )
            )

            return self.user.USER_START_ACTIONS

        else:
            await update.effective_message.reply_text(
                "hi dear admin choose one to continue",
                reply_markup = self.admin.adminGenerateMenue(
                    menue = ["admin", "start"],
                ),
            )

            return self.admin.ADMIN_START_ACTIONS

    async def startSendContent(self, update: Update, context: ContextTypes.DEFAULT_TYPE) -> str:
        """start command to send content from bot response."""

        userId: int = update.effective_user.id
        contentId: str = (update.effective_message.text).split()[1]
        sponsorList: str = self.content.getContentSponsor(contentId = contentId)

        info = {
            "userId": userId,
            "contentId": contentId,
            "inviteLink": sponsorList,
        }

        await self.sponsor.sponsorIsUserJoined(
            info = info,
            context = context,
        )

    async def stop(self, update: Update, context: ContextTypes.DEFAULT_TYPE) -> None:
        """stop command routine."""

        await update.effective_message.reply_text(
            text="Try /start to restart.",
        )

if __name__ == "__main__":

    token: str = ""
    ins: Bot = Bot(token)

