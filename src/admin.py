 #!/usr/bin/python3.12.3

"""Goals:
   1. make it persistant.
"""

from menue    import Menue
from dataBase import DB
from telegram import (
    error,
    Update,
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
        ADMIN_START_ACTIONS,
        ADMIN_START_GET_MY_STATUS,
        ADMIN_START_ADD_CONTAINER,
        ADMIN_START_LIST_CONTAINER,
    ) = map(chr, range(0, 4))

    # admin container callbacks
    (
        ADMIN_GET_CONTAINER,
        ADMIN_SET_CONTAINER,
        ADMIN_DENY_CONTAINER,
        ADMIN_CONTAINER_STATUS,
        ADMIN_CONTAINER_REMOVE,
        ADMIN_CONTAINER_ACTIONS,
        ADMIN_CHECK_CONTAINER_OWNER,
    ) = map(chr, range(4, 11))

    #admin back callbacks
    (
        ADMIN_BACK_ACTIONS,
        ADMIN_BACK_TO_START,
        ADMIN_BACK_TO_CONTAINER_LIST,
    ) = map(chr, range(12, 14))

    #admin linking callbacks
    # () = map(chr, range(i, j))
    
    def __init__(self) -> None:
        """initializing the admin actions."""

        # database interface
        self.db = DB()

        # menue generator interface
        self.menue = Menue()
        
        self.conv_handler = ConversationHandler(
            entry_points=[
                CommandHandler("addContainer", self.getContainer),
            ],
            states={
                self.ADMIN_CHECK_CONTAINER_OWNER: [
                    MessageHandler(filters.Regex("^-[0-9]*$"), self.checkContainerOwner),
                ],
                self.ADMIN_BACK_ACTIONS: [
                    CallbackQueryHandler(self.adminBackToStart, pattern='^'+str(self.ADMIN_BACK_TO_START)+'$'),
                    CallbackQueryHandler(self.listContainer, pattern='^'+str(self.ADMIN_BACK_TO_CONTAINER_LIST)+'$'),
                ],
                self.ADMIN_START_ACTIONS: [
                    CallbackQueryHandler(self.adminStatus, pattern='^'+str(self.ADMIN_START_GET_MY_STATUS)+'$'),
                    CallbackQueryHandler(self.containersActions, pattern='^'+str(self.ADMIN_START_CONTAINER)+'$'),
                ],
                self.ADMIN_CONTAINER_ACTIONS: [
                    CallbackQueryHandler(self.getContainer, pattern='^'+str(self.ADMIN_GET_CONTAINER)+'$'),
                    CallbackQueryHandler(self.denyContainer, pattern='^'+str(self.ADMIN_DENY_CONTAINER)+'$'),
                    CallbackQueryHandler(self.setContainer, pattern='^'+str(self.ADMIN_ACCEPT_CONTAINER)+'_-[0-9]*$'),
                    CallbackQueryHandler(self.removeContainer, pattern='^'+str(self.ADMIN_CONTAINER_REMOVE)+'_[0-9]*$'),
                    CallbackQueryHandler(self., pattern),
                    CallbackQueryHandler(self.statusOfMyContainer, pattern='^'+str(self.ADMIN_CONTAINER_STATUS)+'_[0-9]*$'),
                ],
            },
            fallbacks=[
                CommandHandler("stop", self.adminStop),
            ],
        )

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
            reply_markup=self.menue.generateMenue(menue=["admin", "listContainers"], info={"userId": userId}),
        )

        return self.ADMIN_CONTAINER_ACTIONS
    
    async def statusOfMyContainer(self, update: Update, context: ContextTypes.DEFAULT_TYPE) -> str:
        """demonstrate the status of each container."""

        containerId: str = (update.callback_query.data).split('_')
        containerInfo: tuple = self.db.execute(query=["container", "selectByContainerId"], info={"containerId": containerId[1]})

        await update.callback_query.answer()
        await update.callback_query.edit_message_text(
            text=f"id: {containerInfo[0]}\nname: {containerInfo[1]}\naddedAt: {containerInfo[3]}",
            reply_markup=self.menue.generateMenue(menue=["admin", "backToContainerList"]),
        )

        return self.ADMIN_BACK_ACTIONS

    async def removeContainer(self, update: Update, context: ContextTypes.DEFAUTL_TYPE) -> str:
        """deleting the container via the callback data come from buttons which contains the numeric id of container."""
        pass
    
    async def statusOfMe(self, update: Update, context: ContextTypes.DEFAULT_TYPE):
        """demonstrate the status of admin."""
        pass

    async def adminBackToStart(self, update: Update, context: ContextTypes.DEFAULT_TYPE) -> str:
        """taking admin back to start menue."""

        return self.ADMIN_START_ACTIONS
        
    async def adminHelp(self, update: Update, context: ContextTypes.DEFAULT_TYPE):
        """demonstrate the help guide to admin."""
        pass
    
    async def adminStop(self, update: Update, context: ContextTypes.DEFAULT_TYPE) -> int:
        """ending the conversation with admin."""

        await update.effectiver_user.send_message(
            text=f"see you around. /start",
            reply_markup=None,
        )

        return ConversationHandler.END

