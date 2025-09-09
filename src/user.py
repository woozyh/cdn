#!/usr/bin/python3.12.3

from . import (
    admin,
    dataBase,
    container,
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
    MessageHandler,
    ConversationHandler,
    CallbackQueryHandler,
)


class User(object):

    # user primary callbacks
    (
        USER_START_CLOSE,
        USER_START_ACTIONS,
        USER_START_CONTAINER,
    ) = map(chr, range(0, 3))

    # user container callbacks
    (
        USER_CONTAINER_GET,
        USER_CONTAINER_SET,
        USER_CONTAINER_BACK,
        USER_CONTAINER_CONFIRM,
        USER_CONTAINER_ACTIONS,
    ) = map(chr, range(3, 8))

    def __init__(self,) -> None:
        """initializing User class."""

        try:
            self.admin = admin.Admin()
            self.db = dataBase.DataBase()
            self.container = container.Container()
        except Exception as er:
            print(f"Error: error on User class -> {er}")

        self.user_start_handler = [
            CallbackQueryHandler(self.userCloseStart, pattern = "^" + str(self.USER_START_CLOSE) + "$"),
            CallbackQueryHandler(self.userContainerStart, pattern = "^" + str(self.USER_START_CONTAINER) + "$"),
        ]

        self.user_container_handler = [
            MessageHandler(filters.Regex("^-[0-9]*$") & ~ filters.COMMAND, self.userVerifyContainer),
            CallbackQueryHandler(self.userBackStart, pattern = "^" + str(self.USER_CONTAINER_BACK) + "$"),
            CallbackQueryHandler(self.userGetContainer, pattern = "^" + str(self.USER_CONTAINER_GET) + "$"),
            CallbackQueryHandler(self.userSetContainer, pattern = "^" + str(self.USER_CONTAINER_CONFIRM) + "_-[0-9]*$")
        ]

    def addUser(self, user: Update.effective_user) -> None:
        """adding new user."""       

        self.db.executeQuery(
            query = ["user", "addNew"],
            info = {
                "id": user.id,
                "name": user.full_name,
                "isAdmin": 0,
                "langCode": user.language_code,
            },
        )

    def isAdmin(self, userId: int) -> bool:
        """checking whether the user is admin or not."""

        isAdmin = self.db.executeQuery(
            query = ["user", "isAdmin"],
            info = {
                "userId": userId,
            },
        )

        return True if isAdmin else False

    def userGenerateMenue(self, menue: list, info: dict = dict()) -> InlineKeyboardMarkup:
        """generating the InlineKeyboardButton as a menue."""

        buttons: list[list] = list()

        match menue:

            case ["user", "start"]:
                buttons = [
                    [InlineKeyboardButton(text = "container", callback_data = str(self.USER_START_CONTAINER))],
                    [InlineKeyboardButton(text = "close", callback_data = str(self.USER_START_CLOSE))]
                ]

            case ["user", "container"]:
                buttons = [
                    [
                        InlineKeyboardButton(text = "add container", callback_data = str(self.USER_CONTAINER_GET)),
                        InlineKeyboardButton(text = "back", callback_data = str(self.USER_CONTAINER_BACK)),
                    ],
                ]

            case ["user", "verifyContainer"]:
                buttons = [
                    [
                        InlineKeyboardButton(text = info["containerName"], callback_data = "None"),
                        InlineKeyboardButton(text = "confirm", callback_data = str(self.USER_CONTAINER_CONFIRM) + f"_{info['containerId']}"),
                    ],
                ]
                
            case _:
                print(f"[userGenerateMenue] {menue}, This menue is not defined yet.")
                
        return InlineKeyboardMarkup(buttons)

    async def userContainerStart(self, update: Update, context: ContextTypes.DEFAULT_TYPE) -> str:
        """user choose container on start."""

        await update.callback_query.answer()
        await update.callback_query.edit_message_text(
            "ok, Press add container to continue.",
            reply_markup = self.userGenerateMenue(
                menue = ["user", "container"],
            )
        )

        return self.USER_CONTAINER_ACTIONS

    async def userCloseStart(self, update: Update, context: ContextTypes.DEFAULT_TYPE) -> int:
        """user choose close on start."""

        await update.callback_query.answer()
        await update.callback_query.edit_message_text("ok, try /start to restart.")

        return ConversationHandler.END
        
    async def userGetContainer(self, update: Update, context: ContextTypes.DEFAULT_TYPE) -> str:
        """getting the container id from user."""

        await update.callback_query.answer()
        await update.callback_query.edit_message_text("ok, send the container numeric id.")

        return self.USER_CONTAINER_ACTIONS
        
    async def userVerifyContainer(self, update: Update, context: ContextTypes.DEFAULT_TYPE) -> str:
        """adding the getted container id."""

        containerId: str = (update.effective_message.text).strip()

        try:
            container = await context.bot.get_chat(chat_id = containerId)

            await update.effective_message.reply_text(
                "do you confirm it?",
                reply_markup = self.userGenerateMenue(
                    menue = ["user", "verifyContainer"],
                    info = {
                        "containerId": container.id,
                        "containerName": container.title, 
                    },
                ),
            )

            return self.USER_CONTAINER_ACTIONS

        except error.TelegramError as er:
            await update.effective_message.reply_text(
                "something went wrongcheck whether the id is "
                "correct or bot is added to this container or not.",
                reply_markup = self.userGenerateMenue(
                    menue = ["user", "container"],
                ),
            )

            return self.USER_CONTAINER_ACTIONS

    async def userSetContainer(self, update: Update, context: ContextTypes.DEFAULT_TYPE) -> str:
        """adding the confirmed container id."""

        ownerId: int = update.effective_user.id
        containerId: str = (update.callback_query.data).split("_")
        containerInfo: context.bot = await context.bot.get_chat(chat_id = containerId[1])

        self.admin.addAdmin(adminId = ownerId)
        self.container.addCotainer(ownerId = ownerId, containerInfo = containerInfo)

        await update.callback_query.answer()
        await update.callback_query.edit_message_text(
            "now you are admin. try /start.",
        )
        
        return ConversationHandler.END

    async def userBackStart(self, update: Update, context: ContextTypes.DEFAULT_TYPE) -> str:
        """taking back user one level back to start menue."""

        await update.callback_query.answer()
        await update.callback_query.edit_message_text(
            "Try container to start distribute your contents",
            reply_markup = self.userGenerateMenue(
                menue = ["user", "start"],
            ),
        )

        return self.USER_START_ACTIONS

