 #!/usr/bin/python3.12.3

"""Goals:
   1. make it persistant.
"""

from menue    import Menue
from dataBase import DB
from telegram import (
    error,
    Update,
    InlineKeyboardButton,
    InlineKeyboardMarkup,
)
from telegram.ext import (
    ContextTypes,
    CommandHandler,
    MessageHandler,
    PicklePersistence,
    ConversationHandler,
    CallbackQueryHandler,
)

class Admin(object):
    """The administration of content delivery bot."""
    
    # admin start callbacks
    (
        ADMIN_START_HELP,
        ADMIN_START_ACTIONS,
        ADMIN_START_LINKING,
        ADMIN_BACK_TO_START,
        ADMIN_START_MY_STATUS,
        ADMIN_START_CONTAINER,
    ) = map(chr, range(0, 6))

    # admin container callbacks
    (
        ADMIN_GET_CONTAINER,
        ADMIN_SET_CONTAINER,
        ADMIN_DENY_CONTAINER,
        ADMIN_LIST_CONTAINER,
        ADMIN_CONTAINER_STATUS,
        ADMIN_CONTAINER_REMOVE,
        ADMIN_CONTAINER_ACTIONS,
        ADMIN_BACK_TO_CONTAINER,
        ADMIN_CHECK_CONTAINER_OWNER,
        ADMIN_BACK_TO_CONTAINERS_LIST,
    ) = map(chr, range(6, 16))
    
    def __init__(self) -> None:
        """initializing the admin actions."""

        # database interface
        self.db = DB()

        self.conv_handler = ConversationHandler(
            entry_points=[
                CommandHandler("addContainer", self.getContainer),
            ],
            states={
                self.ADMIN_CHECK_CONTAINER_OWNER: [
                    MessageHandler(filters.Regex("^-[0-9]*$"), self.checkContainerOwner),
                ],
                self.ADMIN_START_ACTIONS: [
                    CallbackQueryHandler(self.adminHelp, pattern='^'+str(self.ADMIN_START_HELP)+'$'),
                    CallbackQueryHandler(self.adminStop, pattern='^'+str(self.ADMIN_START_CLOSE)+'$'),
                    CallbackQueryHandler(self.adminLinking, pattern='^'+str(self.ADMIN_START_LINKING)+'$'),
                    CallbackQueryHandler(self.adminStatus, pattern='^'+str(self.ADMIN_START_MY_STATUS)+'$'),
                    CallbackQueryHandler(self.adminBackToStart, pattern='^'+str(self.ADMIN_BACK_TO_START)+'$'),
                    CallbackQueryHandler(self.adminContainer, pattern='^'+str(self.ADMIN_START_CONTAINER)+'$'),
                ],
                self.ADMIN_CONTAINER_ACTIONS: [
                    CallbackQueryHandler(self.getContainer, pattern='^'+str(self.ADMIN_GET_CONTAINER)+'$'),
                    CallbackQueryHandler(self.denyContainer, pattern='^'+str(self.ADMIN_DENY_CONTAINER)+'$'),
                    CallbackQueryHandler(self.listContainer, pattern='^'+str(self.ADMIN_LIST_CONTAINER)+'$'),
                    CallbackQueryHandler(self.adminContainer, pattern='^'+str(self.ADMIN_BACK_TO_CONTAINER)+'$'),
                    CallbackQueryHandler(self.listContainer, pattern='^'+str(self.ADMIN_BACK_TO_CONTAINERS_LIST)+'$'),
                    CallbackQueryHandler(self.setContainer, pattern='^'+str(self.ADMIN_ACCEPT_CONTAINER)+'_-[0-9]*$'),
                    CallbackQueryHandler(self.removeContainer, pattern='^'+str(self.ADMIN_CONTAINER_REMOVE)+'_-[0-9]*$'),
                    CallbackQueryHandler(self.statusOfMyContainer, pattern='^'+str(self.ADMIN_CONTAINER_STATUS)+'_[0-9]*$'),
                ],
            },
            fallbacks=[
                CommandHandler("stop", self.adminStop),
            ],
        )

    def generateMenue(menue: list, info: dict = None) -> InlineKeyboardMarkup:
        """admin menue generator for CDN app."""
        
        match menue:
            case ["admin", "start"]:
                self.buttons = [
                    [
                        InlineKetboardButton(text="links", callback_data=str(self.ADMIN_START_LINKING)),
                        InlinekeyBoardButton(text="container", callback_data=str(self.ADMIN_START_CONTAINER)),
                    ],
                    [
                        InlineKeyboardButton(text="help", callback_data=str(self.ADMIN_START_HELP)),
                        InlineKeyboardButton(text="myStatus", callback_data=str(self.ADMIN_START_MY_STATUS)),
                    ],
                    [
                        InlinekeyBoardButton(text="close", callback_data=str(self.ADMIN_START_CLOSE)),
                    ],
                ]
                
            case ["admin", "container"]:
                self.buttons = [
                    [
                        InlinekeyBoardButton(text="addContainer", callback_data=str(self.ADMIN_GET_CONTAINER)),
                        InlinekeyBoardButton(text="listContainers", callback_data=str(self.ADMIN_LIST_CONTAINER)),
                    ],
                    [
                        InlinekeyBoardButton(text="back", callback_data=str(self.ADMIN_BACK_TO_START)),
                    ],
                ]
                
            case ["admin", "checkContainer"]:
                self.buttons = [
                    [
                        InlineKeyboardButton(text="deny", callback_data=str(self.ADMIN_DENY_CONTAINER)),
                        InlineKeyboardButton(text="accept", callback_data=str(self.ADMIN_SET_CONTAINER)+f"_{chat_id}"),
                    ],
                ]

            case ["admin", "listContainer"]:
                self.buttons = [
                    [
                        InlineKetboardButton(text="status", callback_data=str(self.ADMIN_CONTAINER_DELETE)+f"_{container[0]}"),
                        InlineKeyboardButton(text=f"{container[1]}", callback_data=None),
                        InlineKeyboardButton(text="remove", callback_data=str(self.ADMIN_REMOVE_CONTAINER)+f"_{container[0]}"),
                    ] for container in self.db.execute(query=["container", "select"], info={"adminId": info["userId"]})
                ] + [
                    [
                        InlineKeyboardButton(text="back", callback_data=str(self.ADMIN_BACK_TO_CONTAINER)),
                    ],
                ]

            case ["admin", "backToContainerListMenue"]:
                self.buttons = [
                    [
                        InlineKeyboardButton(text="back", callback_data=str(self.ADMIN_BACK_TO_CONTAINER_LIST)),
                    ],
                ]
            
            case ["admin", "backToStartMenue"]:
                buttons = [
                    [
                        InlineKeyboardButton(text="back", callback_data=str(self.ADMIN_BACK_TO_START)),
                    ],
                ]
                
        return InlineKeyboardMarkup(self.buttons)

    async def adminContainer(self, update: Update, context: ContextTypes.DEFAULT_TYPE) -> str:
        """begin to admin container actions."""

        await update.callback_query.answer()
        await update.callback_query.edit_message_text(
            text="choose the action",
            reply_markup=self.generateMenue(menue=["admin", "container"],
        )

        return self.ADMIN_CONTAINER_ACTIONS
    
    async def getContainer(self, update: Update, context: ContextTypes.DEFAULT_TYPE) -> str:
        """getting the numeric id of container from admin."""

        await update.effective_user.send_message(
            text="enter the container numeric id.",
            reply_markup=None,
        )
        
        return self.ADMIN_CHECK_CONTAINER_OWNER
    
    async def checkContainerOwner(self, update: Update, context: ContextTypes.DEFAULT_TYPE) -> str:
        """confirmation of admin with container that wants to add."""

        containerId: str = update.effectiver_message.text
        userId: str = update.effective_user.id

        try:
            chat      = await context.bot.get_chat(chat_id=containerId)
            chatOwner = await context.bot.get_chat_member(chat_id=containerId, user_id=userId)

            if chatOwner.status == "creator" and chat.type == 'channel':
                await update.effective_user.send_message(
                    text=f"name: {chat.title}\nid: {chat.id}\ninvite link: {chat.invite_link}\n\ndo you want to add it to your containers?",
                    reply_markup=self.adminGenerateMenue(info=["admin", "checkContainer"], chat_id=chat.id),
                )
                return self.ADMIN_CONTAINER_ACTIONS

        except error.Forbidden:
            await update.effective_user.send_message(
                text="Failure:\nFirst add bot to container then try again.",
                reply_markup=None,
            )
            return ConversationHandler.END
            
        except error.BadRequest:
            await update.effective_user.send_message(
                text="Check the container id please, because you are not the owner of this container.",
                reply_markup=None,
            )
            return ConversationHandler.END
        
    async def setContainer(self, update: Update, context: ContextTypes.DEFAULT_TYPE) -> str:
        """setting the numeric id of container to start adding the contents in it."""

        containerId: str = (update.callback_query.data).split('_') 
        container = await context.bot.get_chat(chat_id=containerId[1])
        containerInfo: dict = {
            "id": containerId[1],
            "name": container.title,
            "ownerId": update.effective_user.id,
            "dateAdded": update.effectiver_message.date,
            "numberOfContents": 0,
        }

        # adding the container to the db
        self.db.executeQuery(query=["container", "insert"], info=containerInfo)

        await update.callback_qury.answer()
        await update.callback_query.edit_message_text(
            text="your container added successfully.",
            reply_markup=None,
        )
        
        return ConversationHandler.END
        
    async def listContainer(self, update: Update, context: ContextTypes.DEFAULT_TYPE) -> str:
        """listing the container for admin."""

        userId: int = update.effective_user.id
        
        await update.callback_data.answer()
        await update.callback_data.edit_message_text(
            text="here are your containers",
            reply_markup=self.generateMenue(menue=["admin", "listContainer"], info={"userId": userId}),
        )

        return self.ADMIN_CONTAINER_ACTIONS
    
    async def statusOfMyContainer(self, update: Update, context: ContextTypes.DEFAULT_TYPE) -> str:
        """demonstrate the status of each container."""

        containerId: str = (update.callback_query.data).split('_')
        containerInfo: tuple = self.db.execute(query=["container", "selectByContainerId"], info={"containerId": containerId[1]})

        await update.callback_query.answer()
        await update.callback_query.edit_message_text(
            text=f"id: {containerInfo[0]}\nname: {containerInfo[1]}\naddedAt: {containerInfo[3]}",
            reply_markup=self.generateMenue(menue=["admin", "backToContainerList"]),
        )

        return self.ADMIN_CONTAINER_ACTIONS

    async def removeContainer(self, update: Update, context: ContextTypes.DEFAUTL_TYPE) -> str:
        """deleting the container via the callback data come from buttons which contains the numeric id of container."""

        userId: int = update.effective_user.id
        containerId: str = (update.callback_query.data).split('_')[1]

        self.db.executeQuery(query=["container", "delete"], info={"containerId": containerId})
        
        await update.callback_data.answer()
        await update.callback_data.edit_message_text(
            text="the container removed successfully",
            reply_markup=self.generateMenue(menue=["admin", "listContainer"], info={"userId": userId}),
        )

        return self.ADMIN_CONTAINER_ACTIONS
    
    async def adminStatus(self, update: Update, context: ContextTypes.DEFAULT_TYPE):
        """demonstrate the status of admin."""

        userId: int = update.effective_user.id
        status: tuple = self.db.executeQuery(query=["user", "status"], info={"adminId": str(userId)})
            
        await update.callback_query.answer()
        await update.callback_query.edit_message_text(
            text=f"name: {status[0]}\nusername: {status[1]}\ndatejoined: {status[2]}\nyour contents recieved {status[3]} times.",
            reply_markup=self.generateMenue(menue=["admin", "backToStartMenue"]),
        )

        return self.ADMIN_START_ACTIONS
            
    async def adminBackToStart(self, update: Update, context: ContextTypes.DEFAULT_TYPE) -> str:
        """taking admin back to start menue."""

        await update.callback_query.answer()
        await update.callback_query.edit_message_text(
            text="choose your option",
            reply_markup=self.generateMenue(menue=["admin", "start"]),
        )

        return self.ADMIN_START_ACTIONS

    async def adminHelp(self, update: Update, context: ContextTypes.DEFAULT_TYPE):
        """demonstrate the help guide to admin."""

        helpMessage: str = self.db.executeQuery()

        await update.callback_query.answer()
        await update.callback_query.edit_message_text(
            text=helpMessage,
            reply_markup=self.generateMenue(menue=["admin", "adminBackToStart"]),
        )

        return self.ADMIN_START_ACTIONS
            
    async def adminStop(self, update: Update, context: ContextTypes.DEFAULT_TYPE) -> int:
        """closing menue for admin."""

        await update.callback_query.answer()
        await update.callback_query.edit_message_text(
            text="see you around, do /start to restart.",
        )
        
        return ConversationHandler.END
    
