#!/usr/bin/python3.12.3

from dataBase import DB
from telegram import (
    error,
    Update,
)
from telegram.ext import (
    ContextTypes,
    CommandHandler,
    MessageHandler,
    ConversationHandler,
    CallbackQueryHandler,
)

class Admin(object):
    """The administration of content delivery bot."""
    
    # admin start callbacks
    (
        ADMIN_START_ACTIONS,
        ADMIN_START_GET_STATUS,
        ADMIN_START_ADD_CONTAINER,
        ADMIN_START_DELETE_CONTAINER,
    ) = map(chr, range(0, 4))

    # admin container callbacks
    (
        ADMIN_GET_CONTAINER,
        ADMIN_SET_CONTAINER,
        ADMIN_CONTAINER_ACTIONS,
    ) = map(chr, range(4, 7))

    #admin linking callbacks
    # () = map(chr, range(i, j))
    
    def __init__(self) -> None:
        """initializing the admin actions."""

        self.conv_handler = ConversationHandler(
            entry_points=[
                CommandHandler("help", self.adminHelp),
            ],
            states={
                self.ADMIN_START_ACTIONS: [],
                self.ADMIN_CONTAINER_ACTIONS:[],
            },
            fallbacks=[
                CommandHandler("stop", self.adminStop),
            ],
        )
 
    async def getContainer(self, update: Update, context: ContextTypes.DEFAULT_TYPE) -> str:
        """getting the numeric id of container from admin."""

        await update.effective_user.send_message(
            text="enter the container numeric id",
            reply_markup=None,
        )
        
        return self.ADMIN_CONTAINER_ACTIONS
    
    async def setContainer(self, update: Update, context: ContextTypes.DEFAULT_TYPE) -> str:
        """setting the numeric id of container to start adding the contents in it."""

        containerId: str = update.effective_message.text
        
        await update.effective_user.send_message(
            text=f"sth",
        )

        return ""
        
    async def deleteContainer(self, update: Update, context: ContextTypes.DEFAULT_TYPE) -> str:
        """getting the new container from admin."""
        pass
    
    async def statusOfContainer(self, update: Update, context: ContextTypes.DEFAULT_TYPE) -> str:
        """demonstrate the status of each container."""
        pass
    
    async def statusOfMe(self, update: Update, context: ContextTypes.DEFAULT_TYPE):
        """demonstrate the status of admin."""
        pass

    async def adminHelp(self, update: Update, context: ContextTypes.DEFAULT_TYPE):
        """demonstrate the help guide to admin."""
        pass
    
    async def adminStop(self, update: Update, context: ContextTypes.DEFAULT_TYPE) -> int:
        """ending the conversation with admin."""
        pass
   
