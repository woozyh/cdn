#!/usr/bin/python3.12.3


from .        import dataBase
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
    MessageHandler,
    ConversationHandler,
    CallbackQueryHandler,
)


class Owner(object):
    """bot owner interface, By owner we mean who owns the token."""

    OWNER_IDS: list[int] = ["numeric id"]

    # owner start callbacks
    (
        OWNER_START_CLOSE,
        OWNER_START_STATUS,
        OWNER_START_ACTIONS,
        OWNER_START_BOILERPLATE,
    ) = map(chr, range(0, 4))

    # owner status callbacks
    (
        OWNER_STATUS_BACK,
        OWNER_STATUS_USERS,
        OWNER_STATUS_ADMINS,
        OWNER_STATUS_ACTIONS,
        OWNER_STATUS_CONTENTS,
        OWNER_STATUS_SPONSORS,
        OWNER_STATUS_CONTAINERS,
    ) = map(chr, range(4, 11))

    # owner boilerplate callbacks
    (
        OWNER_BOILERPLATE_ADD,
        ONWER_BOILERPLATE_EDIT,
        OWNER_BOILERPLATE_BACK,
        OWNER_BOILERPLATE_ACTIONS,
        OWNER_BOILERPLATE_GET_TEXT,
        OWNER_BOILERPLATE_SET_TEXT,
        OWNER_BOILERPLATE_GET_GENERE,
        OWNER_BOILERPLATE_SET_GENERE,
        OWNER_BOILERPLATE_LIST_GENERES,
        OWNER_BOILERPLATE_DELETE_GENERE,
    ) = map(chr, range(11, 21))

    def __init__(self,) -> None:
        """initializing the owner actions."""

        try:
            self.db = dataBase.DataBase()
        except Exception as er:
            print(f"Error: error on owner class -> {er}")

        self.owner_start_handler = [
            CallbackQueryHandler(self.ownerCloseStart, pattern = "^" + str(self.OWNER_START_CLOSE) + "$"),
            CallbackQueryHandler(self.ownerStartStatus, pattern = "^" + str(self.OWNER_START_STATUS) + "$"),
            CallbackQueryHandler(self.ownerStartBoilerplate, pattern = "^" + str(self.OWNER_START_BOILERPLATE) + "$"),
        ]

        self.owner_status_handler = [
            CallbackQueryHandler(self.backStatus, pattern = "^" + str(self.OWNER_STATUS_BACK) + "$"),
            CallbackQueryHandler(self.userStatus, pattern = "^" + str(self.OWNER_STATUS_USERS) + "$"),
            CallbackQueryHandler(self.adminStatus, pattern = "^" + str(self.OWNER_STATUS_ADMINS) + "$"),
            CallbackQueryHandler(self.sponsorStatus, pattern = "^" + str(self.OWNER_STATUS_SPONSORS) + "$"),
            CallbackQueryHandler(self.contentStatus, pattern = "^" + str(self.OWNER_STATUS_CONTENTS) + "$"),
            CallbackQueryHandler(self.containerStatus, pattern = "^" + str(self.OWNER_STATUS_CONTAINERS) + "$"),
        ]

        self.owner_boilerplate_handler = [
            CallbackQueryHandler(self.addBoilerplate, pattern = "^" + str(self.OWNER_BOILERPLATE_ADD) + "$"),
            CallbackQueryHandler(self.backBoilerplate, pattern = "^" + str(self.OWNER_BOILERPLATE_BACK) + "$"),
            CallbackQueryHandler(self.editBoilerPlate, pattern = "^" + str(self.OWNER_BOILERPLATE_LIST_GENERES) + "$"),
        ]

    def isOwner(self, userId: int) -> bool:
        """checking whether the effective user is owner or not."""

        return userId in self.OWNER_IDS

    def getUsersInfo(self,) -> dict[str, str]:
        """Getting users information."""

        return {
            "counts": self.db.executeQuery(
                query = ["owner", "userInfo"],
            ),
        }

    def getAdminsInfo(self,) -> dict[str, str]:
        """Getting admins information."""

        return {
            "counts": self.db.executeQuery(
                query = ["owner", "adminInfo"],
            ),
        }

    def getSponsorsInfo(self,) -> dict[str, str]:
        """Getting sponsors information."""
        
        return {
            "counts": self.db.executeQuery(
                query = ["owner", "sponsorInfo"],
            ),
        }
        
    def getContentsInfo(self,) -> dict[str, str]:
        """Getting contents information."""

        return {
            "counts": self.db.executeQuery(
                query = ["owner", "contentInfo"],
            ),
        }

    def getContainerInfo(self,) -> dict[str, str]:
        """Getting container information."""

        return {
            "counts": self.db.executeQuery(
                query = ["owner", "containerInfo"],
            ),
        }
    
    def ownerGenerateMenue(self, menue: list, info: dict = None) -> InlineKeyboardMarkup:
        """generating menues for owner."""

        buttons: list[list] = list()

        match menue:
            case ["owner", "start"]:
                buttons = [
                    [
                        InlineKeyboardButton(text="status", callback_data=str(self.OWNER_START_STATUS)),
                        InlineKeyboardButton(text="boilerplate", callback_data=str(self.OWNER_START_BOILERPLATE)),
                    ],
                    [
                        InlineKeyboardButton(text="close", callback_data=str(self.OWNER_START_CLOSE)),
                    ],
                ]

            case ["owner", "status"]:
                buttons = [
                    [
                        InlineKeyboardButton(text="user", callback_data=str(self.OWNER_STATUS_USERS)),
                        InlineKeyboardButton(text="admin", callback_data=str(self.OWNER_STATUS_ADMINS)),
                        InlineKeyboardButton(text="sponsor", callback_data=str(self.OWNER_STATUS_SPONSORS)),
                    ],
                    [
                        InlineKeyboardButton(text="content", callback_data=str(self.OWNER_STATUS_CONTENTS)),
                        InlineKeyboardButton(text="container", callback_data=str(self.OWNER_STATUS_CONTAINERS)),
                    ],
                    [InlineKeyboardButton(text="back", callback_data=str(self.OWNER_STATUS_BACK))],
                ]
                
            case ["owner", "boilerplate"]:
                buttons = [
                    [],
                ]

        return InlineKeyboardMarkup(buttons)
    
    async def ownerStartStatus(self, update: Update, context: ContextTypes.DEFAULT_TYPE) -> str:
        """Owner start status actions."""

        await update.callback_query.answer()
        await update.callback_query.edit_message_text(
            "choose option to show result.",
            reply_markup = self.ownerGenerateMenue(
                menue = ["owner", "status"],
            ),
        )

        return self.OWNER_STATUS_ACTIONS

    async def ownerStartBoilerplate(self, update: Update, context: ContextTypes.DEFAULT_TYPE) -> str:
        """Owner start boilerplate actions."""

        await update.callback_query.answer()
        await update.callback_query.edit_message_text(
            "choose option to handle boilerplates.",
            reply_markup = self.ownerGenerateMenue(
                menue = ["owner", "boilerplate"],
            ),
        )

        return self.OWNER_BOILERPLATE_ACTIONS
        
    async def ownerCloseStart(self, update: Update, context: ContextTypes.DEFAULT_TYPE) -> None:
        """Owner close start menue."""

        await update.callback_query.answer()
        await update.callback_query.edit_message_text("Bye Bye! try /start to restart.")
        
    async def userStatus(self, update: Update, context: ContextTypes.DEFAULT_TYPE) -> None:
        """Showing user status."""

        status: list[str | int] = self.getUsersInfo()

        await update.callback_query.answer()

        if status["counts"]:
            await update.callback_query.edit_message_text(
                f"our bot has consisting of {status['counts'][0]} users.",
                reply_markup = self.ownerGenerateMenue(
                    menue = ["owner", "status"],
                ),
            )

        else:
            await update.callback_query.edit_message_text(
                "our bot has no users yet.",
                reply_markup = self.ownerGenerateMenue(
                    menue = ["owner", "status"],
                ),
            )

        return self.OWNER_STATUS_ACTIONS

    async def adminStatus(self, update: Update, context: ContextTypes.DEFAULT_TYPE) -> None:
        """Showing admin status."""

        status: list[str | int] = self.getUsersInfo()

        await update.callback_query.answer()

        if status["counts"]:
            await update.callback_query.edit_message_text(
                f"our bot has consisting of {status['counts'][0]} admins.",
                reply_markup = self.ownerGenerateMenue(
                    menue = ["owner", "status"],
                ),
            )

        else:
            await update.callback_query.edit_message_text(
                f"our bot has no admins.",
                reply_markup = self.ownerGenerateMenue(
                    menue = ["owner", "status"],
                ),
            )
        
        return self.OWNER_STATUS_ACTIONS
        
    async def sponsorStatus(self, update: Update, context: ContextTypes.DEFAULT_TYPE) -> None:
        """Showing sponsor status."""

        status: list[str | int] = self.getUsersInfo()

        await update.callback_query.answer()

        if status["counts"]:
            await update.callback_query.edit_message_text(
                f"our bot has consisting of {status['counts'][0]} sponsors.",
                reply_markup = self.ownerGenerateMenue(
                    menue = ["owner", "status"],
                ),
            )

        else:
            await update.callback_query.edit_message_text(
                f"our bot has no sponsors yet.",
                reply_markup = self.ownerGenerateMenue(
                    menue = ["owner", "status"],
                ),
            )

        return self.OWNER_STATUS_ACTIONS

    async def contentStatus(self, update: Update, context: ContextTypes.DEFAULT_TYPE) -> None:
        """Showing content status."""

        status: list[str | int] = self.getUsersInfo()

        await update.callback_query.answer()

        if status["counts"]:
            await update.callback_query.edit_message_text(
                f"our bot has consisting of {status['counts'][0]} contents.",
                reply_markup = self.ownerGenerateMenue(
                    menue = ["owner", "status"],
                ),
            )

        else:
            await update.callback_query.edit_message_text(
                f"our bot has no contents yet.",
                reply_markup = self.ownerGenerateMenue(
                menue = ["owner", "status"],
                ),
            )

        return self.OWNER_STATUS_ACTIONS

    async def containerStatus(self, update: Update, context: ContextTypes.DEFAULT_TYPE) -> str:
        """Showing container status."""

        status: list[str | int] = self.getUsersInfo()

        await update.callback_query.answer()

        if status["counts"]:
            await update.callback_query.edit_message_text(
                f"our bot has consisting of {status['counts'][0]} containers.",
                reply_markup = self.ownerGenerateMenue(
                    menue = ["owner", "status"],
                ),
            )
        
        else:
            await update.callback_query.edit_message_text(
                "our bot has no containers yet.",
                reply_markup = self.ownerGenerateMenue(
                    menue = ["owner", "status"],
                ),
            )

        return self.OWNER_STATUS_ACTIONS

    async def backStatus(self, update: Update, context: ContextTypes.DEFAULT_TYPE) -> str:
        """Going back to main status menue."""

        await update.callback_query.answer()
        await update.callback_query.edit_message_text(
            "choose option to show result.",
            reply_markup = self.ownerGenerateMenue(
                menue = ["owner", "start"],
            ),
        )

        return self.OWNER_START_ACTIONS
