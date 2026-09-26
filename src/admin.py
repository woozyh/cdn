 #!/usr/bin/python3.12.3

from typing import Generator
from .      import (
    sponsor,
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
    CommandHandler,
    MessageHandler,
    ConversationHandler,
    CallbackQueryHandler,
)


class Admin(object):

    # admin start callbacks
    (
        ADMIN_START_BACK,
        ADMIN_START_CLOSE,
        ADMIN_START_STATUS,
        ADMIN_START_ACTIONS,
        ADMIN_START_SPONSOR,
        ADMIN_START_CONTAINER,
    ) = map(chr, range(0, 6))

    # admin status callbacks
    (
        ADMIN_STATUS_BACK,
        ADMIN_STATUS_ACTIONS,
    ) = map(chr, range(6, 8))

    # admin sponsor callbacks
    (
        ADMIN_SPONSOR_GET,
        ADMIN_SPONSOR_SET,
        ADMIN_SPONSOR_LIST,
        ADMIN_SPONSOR_BACK,
        ADMIN_SPONSOR_STATUS,
        ADMIN_SPONSOR_DELETE,
        ADMIN_SPONSOR_ACTIONS,
    ) = map(chr, range(8, 15))

    # admin container callbacks
    (
        ADMIN_CONTAINER_GET,
        ADMIN_CONTAINER_SET,
        ADMIN_CONTAINER_LIST,
        ADMIN_CONTAINER_BACK,
        ADMIN_CONTAINER_STATUS,
        ADMIN_CONTAINER_DELETE,
        ADMIN_CONTAINER_ACTIONS,
    ) = map(chr, range(15, 22))

    def __init__(self,) -> None:
        """initializing the Admin class."""

        try:
            self.db = dataBase.DataBase()
            self.sponsor = sponsor.Sponsor()
            self.container = container.Container()
        except Exception as er:
            print(f"Error: error on Admin class -> {er}")

        self.admin_start_handler = [
            CallbackQueryHandler(self.adminStatus, pattern = "^" + str(self.ADMIN_START_STATUS) + "$"),
            CallbackQueryHandler(self.adminSponsor, pattern = "^" + str(self.ADMIN_START_SPONSOR) + "$"),
            CallbackQueryHandler(self.adminCloseStart, pattern = "^" + str(self.ADMIN_START_CLOSE) + "$"),
            CallbackQueryHandler(self.adminContainer, pattern = "^" + str(self.ADMIN_START_CONTAINER) + "$"),
        ]

        self.admin_status_handler = [
            CallbackQueryHandler(self.adminStatusBack, pattern = "^" + str(self.ADMIN_STATUS_BACK)  + "$"),
        ]

        self.admin_sponsor_handler = [            
            MessageHandler(filters.Regex("^-[0-9]*$") & ~filters.COMMAND, self.adminVerifySponsor),
            CallbackQueryHandler(self.adminGetSponsor, pattern = "^" + str(self.ADMIN_SPONSOR_GET) + "$"),
            CallbackQueryHandler(self.adminListSponsor, pattern = "^" + str(self.ADMIN_SPONSOR_LIST) + "$"),
            CallbackQueryHandler(self.adminSponsorBack, pattern = "^" + str(self.ADMIN_SPONSOR_BACK) + "$"),
            CallbackQueryHandler(self.adminSetSponsor, pattern = "^" + str(self.ADMIN_SPONSOR_SET) + "_-[0-9]*$"),
            CallbackQueryHandler(self.adminStatusSponsor, pattern = "^" + str(self.ADMIN_SPONSOR_STATUS) + "~.*$"),
            CallbackQueryHandler(self.adminDeleteSponsor, pattern = "^" + str(self.ADMIN_SPONSOR_DELETE) + "~.*$"),
        ]

        self.admin_container_handler = [
            MessageHandler(filters.Regex("^-[0-9]*$") & ~filters.COMMAND, self.adminVerifyContainer),
            CallbackQueryHandler(self.adminGetContainer, pattern = "^" + str(self.ADMIN_CONTAINER_GET) + "$"),
            CallbackQueryHandler(self.adminListContainer, pattern = "^" + str(self.ADMIN_CONTAINER_LIST) + "$"),
            CallbackQueryHandler(self.adminContainerBack, pattern = "^" + str(self.ADMIN_CONTAINER_BACK) + "$"),
            CallbackQueryHandler(self.adminSetContainer, pattern = "^" + str(self.ADMIN_CONTAINER_SET) + "_-[0-9]*$"),
            CallbackQueryHandler(self.adminStatusContainer, pattern = "^" + str(self.ADMIN_CONTAINER_STATUS) + "_-[0-9]*$"),
            CallbackQueryHandler(self.adminDeleteContainer, pattern = "^" + str(self.ADMIN_CONTAINER_DELETE) + "_-[0-9]*$"),
        ]

    def addAdmin(self, adminId: int) -> None:
        """making a user admin."""

        self.db.executeQuery(
            query = ["user", "makeAdmin"],
            info = {
                "adminId": adminId,
            },
        )

    def adminInfo(self, adminId: int) -> object:
        """getting admin info from dataBase."""

        return self.db.executeQuery(
            query = ["admin", "info"],
            info = {
                "adminId": adminId,
            },
        )


    def changeRole(self, adminId: int) -> None:
        """Changing admin role to normal user."""

        self.db.executeQuery(
            query = ["admin", "changeRole"],
            info = {
                "adminId": adminId,
            },
        )
    
    def adminGenerateMenue(self, menue: list, info: dict = dict()) -> InlineKeyboardMarkup:
        """generating the InlineKeyboardButton as a menue for admin actions."""

        buttons: list[list] = list()
        
        match menue:

            case ["admin", "start"]:
                buttons = [
                    [InlineKeyboardButton(text = "my status", callback_data = str(self.ADMIN_START_STATUS))],
                    [
                        InlineKeyboardButton(text = "sponsor", callback_data = str(self.ADMIN_START_SPONSOR)),
                        InlineKeyboardButton(text = "container", callback_data = str(self.ADMIN_START_CONTAINER)),
                    ],
                    [InlineKeyboardButton(text = "close", callback_data = str(self.ADMIN_START_CLOSE))],
                ]
            case ["admin", "status"]:
                buttons = [
                    [InlineKeyboardButton(text = "back", callback_data = str(self.ADMIN_STATUS_BACK))],
                ]
            case ["admin", "sponsor"]:
                buttons = [
                    [
                        InlineKeyboardButton(text = "add sponsor", callback_data = str(self.ADMIN_SPONSOR_GET)),
                        InlineKeyboardButton(text = "list sponsors", callback_data = str(self.ADMIN_SPONSOR_LIST)),
                    ],
                    [InlineKeyboardButton(text = "back", callback_data = str(self.ADMIN_SPONSOR_BACK))],
                ]
            case ["admin", "verifySponsor"]:
                buttons = [
                    [
                        InlineKeyboardButton(text = info['sponsorName'], callback_data = "None"),
                        InlineKeyboardButton(text = "confirm", callback_data = str(self.ADMIN_SPONSOR_SET) + f"_{info['sponsorId']}"),
                    ],
                    [InlineKeyboardButton(text = "back", callback_data = str(self.ADMIN_SPONSOR_BACK))],
                ]
            case ["admin", "listSponsor"]:
                buttons = [
                    [
                        InlineKeyboardButton(text = sponsor[0], callback_data = str(self.ADMIN_SPONSOR_STATUS) + f"~{sponsor[1]}"),
                        InlineKeyboardButton(text = "delete", callback_data = str(self.ADMIN_SPONSOR_DELETE) + f"~{sponsor[1]}"),
                    ] for sponsor in info['sponsorList']
                ] + [
                    [InlineKeyboardButton(text = "back", callback_data = str(self.ADMIN_SPONSOR_BACK))],
                ]
            case ["admin", "container"]:
                buttons = [
                    [
                        InlineKeyboardButton(text = "add container", callback_data = str(self.ADMIN_CONTAINER_GET)),
                        InlineKeyboardButton(text = "list container", callback_data = str(self.ADMIN_CONTAINER_LIST)),
                    ],
                    [InlineKeyboardButton(text = "back", callback_data = str(self.ADMIN_CONTAINER_BACK))],
                ]
            case ["admin", "verifyContainer"]:
                buttons = [
                    [
                        InlineKeyboardButton(text = info['containerName'], callback_data = "None"),
                        InlineKeyboardButton(text = "confirm", callback_data = str(self.ADMIN_CONTAINER_SET) + f"_{info['containerId']}"),
                    ],
                    [InlineKeyboardButton(text = "back", callback_data = str(self.ADMIN_CONTAINER_BACK))],
                ]
            case ["admin", "listContainer"]:
                buttons = [
                    [
                        InlineKeyboardButton(text = container[0], callback_data =  str(self.ADMIN_CONTAINER_STATUS)+ f"_{container[1]}"),
                        InlineKeyboardButton(text = "delete", callback_data = str(self.ADMIN_CONTAINER_DELETE) + f"_{container[1]}"),
                    ] for container in info['containerList']
                ] + [
                    [InlineKeyboardButton(text = "back", callback_data = str(self.ADMIN_CONTAINER_BACK))],
                ]
            case _:
                buttons = [
                    [InlineKeyboardButton(text = "adminGenerateMenue: something went wrong.", callback_data = "None")],
                ]

        return InlineKeyboardMarkup(buttons)

    async def adminCloseStart(self, update: Update, context: ContextTypes.DEFAULT_TYPE) -> None:
        """closing the start menue from admin chat."""

        await update.callback_query.answer()
        await update.callback_query.edit_message_text(
            "try /start to restart.",
        )

    async def adminStatus(self, update: Update, context: ContextTypes.DEFAULT_TYPE) -> str:
        """showing admin status."""

        status: list = self.adminInfo(adminId = update.effective_user.id)

        await update.callback_query.answer()
        await update.callback_query.edit_message_text(
            f"id: {status[0]}\nname: {status[1]}",
            reply_markup = self.adminGenerateMenue(
                menue = ["admin", "status"],
            ),
        )

        return self.ADMIN_STATUS_ACTIONS

    async def adminStatusBack(self, update: Update, context: ContextTypes.DEFAULT_TYPE) -> str:
        """taking back admin to main menue from status."""

        await update.callback_query.answer()
        await update.callback_query.edit_message_text(
            "hi dear admin choose one to continue",
            reply_markup = self.adminGenerateMenue(
                menue = ["admin", "start"],
            ),
        )

        return self.ADMIN_START_ACTIONS

    async def adminSponsor(self, update: Update, context: ContextTypes.DEFAULT_TYPE) -> str:
        """admin start sponsor responser."""

        await update.callback_query.answer()
        await update.callback_query.edit_message_text(
            "choose the right functionality",
            reply_markup = self.adminGenerateMenue(
                menue = ["admin", "sponsor"],
            ),
        )

        return self.ADMIN_SPONSOR_ACTIONS

    async def adminGetSponsor(self, update: Update, context: ContextTypes.DEFAULT_TYPE) -> str:
        """gettting the sponsor id from admin."""

        await update.callback_query.answer()
        await update.callback_query.edit_message_text(
            "ok, send the sponsor id",
        )

        return self.ADMIN_SPONSOR_ACTIONS

    async def adminVerifySponsor(self, update: Update, context: ContextTypes.DEFAULT_TYPE) -> str:
        """verifying whether the admin confirm that sponsor or not."""

        sponsorId: str = (update.effective_message.text).strip()

        try:
            sponsorInfo: context = await context.bot.get_chat(chat_id = sponsorId)

            await update.effective_message.reply_text(
                "confirm to verify the sponsor",
                reply_markup = self.adminGenerateMenue(
                    menue = ["admin", "verifySponsor"],
                    info = {
                        "sponsorId": sponsorId,
                        "sponsorName": sponsorInfo.title,
                    },
                ),
            )

            return self.ADMIN_SPONSOR_ACTIONS

        except error.TelegramError as er:
            await update.effective_message.reply_text(
                "error on accessing sponsor whther the id is "
                "not valid or the bot is not admin on this chat",
                reply_markup = self.adminGenerateMenue(
                    menue = ["admin", "sponsor"],
                ),
            )

            return self.ADMIN_SPONSOR_ACTIONS

    async def adminSetSponsor(self, update: Update, context: ContextTypes.DEFAULT_TYPE) -> str:
        """adding the getted sponsor id."""

        sponsorId = (update.callback_query.data).split("_")[1]
        sponsorInfo: context = await context.bot.get_chat(chat_id = sponsorId)

        try:
            inviteLink = await context.bot.create_chat_invite_link(chat_id = sponsorId, name = "woozy")

            self.sponsor.addSponsor(
                ownerId = update.effective_user.id,
                sponsorInfo = {
                    "sponsorInfo": sponsorInfo,
                    "inviteLink": inviteLink.invite_link,
                },
            )

            await update.callback_query.answer()
            await update.callback_query.edit_message_text(
                "the sponsor set successfully\nchoose the right functionality.",
                reply_markup = self.adminGenerateMenue(
                    menue = ["admin", "sponsor"],
                ),
            )

        except error.TelegramError as er:
            await update.effective_message.reply_text(
                "Error on creating new invite link pls try again",
                reply_markup = self.adminGenerateMenue(
                    menue = ["admin", "sponsor"],
                ),
            )

        return self.ADMIN_SPONSOR_ACTIONS

    async def adminListSponsor(self, update: Update, context: ContextTypes.DEFAULT_TYPE) -> str:
        """listing sponsors for admin."""

        sponsorList: list = self.sponsor.listSponsor(ownerId = update.effective_user.id)

        await update.callback_query.answer()
        await update.callback_query.edit_message_text(
            "here are the sponsors you added",
            reply_markup = self.adminGenerateMenue(
                menue = ["admin", "listSponsor"],
                info = {
                    "sponsorList": sponsorList,
                },
            ),
        )

        return self.ADMIN_SPONSOR_ACTIONS

    async def adminSponsorBack(self, update: Update, context: ContextTypes.DEFAULT_TYPE) -> str:
        """taking back admin to one level before in sponsor."""

        await update.callback_query.answer()
        await update.callback_query.edit_message_text(
            "dear admin choone one to continue",
            reply_markup = self.adminGenerateMenue(
                menue = ["admin", "start"],
            ),
        )

        return self.ADMIN_START_ACTIONS

    async def adminStatusSponsor(self, update: Update, context: ContextTypes.DEFAULT_TYPE) -> str:
        """showing the sponsor status to admin."""

        inviteLink: str = (update.callback_query.data).split('~')[1]
        sponsorInfo: tuple = self.sponsor.sponsorStatus(inviteLink = inviteLink)
        sponsorList: list = self.sponsor.listSponsor(ownerId = update.effective_user.id)

        await update.callback_query.answer()
        await update.callback_query.edit_message_text(
            f"id: {sponsorInfo[0]}\n"
            f"name: {sponsorInfo[1]}\n"
            f"ownerId: {sponsorInfo[2]}\n"
            f"invitelink: {sponsorInfo[3]}",
            reply_markup = self.adminGenerateMenue(
                menue = ["admin", "listSponsor"],
                info = {
                    "sponsorList": sponsorList,
                },
            ),
        )

        return self.ADMIN_SPONSOR_ACTIONS

    async def adminDeleteSponsor(self, update: Update, context: ContextTypes.DEFAULT_TYPE) -> str:
        """deleting the sponsor by admin."""

        inviteLink: str = (update.callback_query.data).split('~')[1]

        self.sponsor.deleteSponsor(inviteLink = inviteLink)

        sponsorList: list = self.sponsor.listSponsor(ownerId = update.effective_user.id)

        await update.callback_query.answer()
        await update.callback_query.edit_message_text(
            "the sponsor deleted successfully",
            reply_markup = self.adminGenerateMenue(
                menue = ["admin", "listSponsor"],
                info = {
                    "sponsorList": sponsorList,
                },
            ),
        )

        return self.ADMIN_SPONSOR_ACTIONS

    async def adminContainer(self, update: Update, context: ContextTypes.DEFAULT_TYPE) -> str:
        """admin start container responsor."""
        
        await update.callback_query.answer()
        await update.callback_query.edit_message_text(
            "choose the right functionality",
            reply_markup = self.adminGenerateMenue(
                menue = ["admin", "container"],
            ),
        )

        return self.ADMIN_CONTAINER_ACTIONS

    async def adminGetContainer(self, update: Update, context: ContextTypes.DEFAULT_TYPE) -> str:
        """getting the container id from admin."""

        await update.callback_query.answer()
        await update.callback_query.edit_message_text(
            "ok, send the container id",
        )
        print("getting container")
        return self.ADMIN_CONTAINER_ACTIONS

    async def adminVerifyContainer(self, update: Update, context: ContextTypes.DEFAULT_TYPE) -> str:
        """verifying whether the admin confirms that container or not."""

        containerId: str = (update.effective_message.text).strip()
        print(containerId)
        try:
            containerInfo: context = await context.bot.get_chat(chat_id = containerId)

            await update.effective_message.reply_text(
                "confirm to verify the container",
                reply_markup = self.adminGenerateMenue(
                    menue = ["admin", "verifyContainer"],
                    info = {
                        "containerId": containerId,
                        "containerName": containerInfo.title,
                    },
                ),
            )

            return self.ADMIN_CONTAINER_ACTIONS

        except error.TelegramError as er:
            await update.effective_message.reply_text(
                "error on accessing container whther the id is "
                "not valid or the bot is not admin on this chat",
                reply_markup = self.adminGenerateMenue(
                    menue = ["admin", "container"],
                ),
            )

            return self.ADMIN_CONTAINER_ACTIONS

    async def adminSetContainer(self, update: Update, context: ContextTypes.DEFAULT_TYPE) -> str:
        """adding getted container id."""

        containerId = (update.callback_query.data).split("_")[1]
        containerInfo: context = await context.bot.get_chat(chat_id = containerId)

        print(containerId)
        
        self.container.addCotainer(
            ownerId = update.effective_user.id,
            containerInfo = containerInfo,
        )

        await update.callback_query.answer()
        await update.callback_query.edit_message_text(
            "the container set successfully\nchoose the right functionality.",
            reply_markup = self.adminGenerateMenue(
                menue = ["admin", "container"],
            ),
        )

        return self.ADMIN_CONTAINER_ACTIONS

    async def adminListContainer(self, update: Update, context: ContextTypes.DEFAULT_TYPE) -> str:
        """listing containers for admin."""

        containerList: list = self.container.listContainer(ownerId = update.effective_user.id)

        await update.callback_query.answer()
        await update.callback_query.edit_message_text(
            "here are the containers you added",
            reply_markup = self.adminGenerateMenue(
                menue = ["admin", "listContainer"],
                info = {
                    "containerList": containerList,
                },
            ),
        )

        return self.ADMIN_CONTAINER_ACTIONS

    async def adminContainerBack(self, update: Update, context: ContextTypes.DEFAULT_TYPE) -> str:
        """taking back admin to one level before in container."""

        await update.callback_query.answer()
        await update.callback_query.edit_message_text(
            "dear admin choose one to continue",
            reply_markup = self.adminGenerateMenue(
                menue = ["admin", "start"],
            ),
        )

        return self.ADMIN_START_ACTIONS

    async def adminStatusContainer(self, update: Update, context: ContextTypes.DEFAULT_TYPE) -> str:
        """showing the container status to admin."""

        containerId: str = (update.callback_query.data).split('_')[1]
        containerInfo: tuple = self.container.containerStatus(containerId = containerId)
        containerList: list = self.container.listContainer(ownerId = update.effective_user.id)

        await update.callback_query.answer()
        await update.callback_query.edit_message_text(
            f"id: {containerInfo[0]}\n"
            f"name: {containerInfo[1]}",
            reply_markup = self.adminGenerateMenue(
                menue = ["admin", "listContainer"],
                info = {
                    "containerList": containerList,
                },
            ),
        )

        return self.ADMIN_CONTAINER_ACTIONS

    async def adminDeleteContainer(self, update: Update, context: ContextTypes.DEFAULT_TYPE) -> str:
        """deleting the container by admin."""

        ownerId: int = update.effective_user.id

        containerId: str = (update.callback_query.data).split('_')[1]

        self.container.deleteContainer(containerId = containerId)

        containerList: Generator = self.container.listContainer(ownerId = ownerId)

        await update.callback_query.answer()

        if not list(containerList):
            self.changeRole(ownerId)

            await update.callback_query.edit_message_text(
                "since now you don't have any container, this"
                "means you are not either an admin.\n\ntry /start.",
            )

        else:
            await update.callback_query.edit_message_text(
                "the sponsor deleted successfully",
                reply_markup = self.adminGenerateMenue(
                    menue = ["admin", "listContainer"],
                    info = {
                        "containerList": containerList,
                    },
                ),
            )

        return self.ADMIN_CONTAINER_ACTIONS

