#!/usr/bin/python3.12.3

from . import (
    content,
    dataBase,    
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
)


class Container(object):

    def __init__(self,) -> None:
        """initializing Container class."""

        self.db = dataBase.DataBase()

        self.container_handler = [
            MessageHandler(filters.ALL & (filters.ChatType.CHANNEL | filters.ChatType.GROUP), self.containerContentHandler),
        ]

    def addCotainer(self, ownerId: id, containerInfo: ContextTypes.DEFAULT_TYPE.bot) -> None:
        """adding new container to dataBase."""

        self.db.executeQuery(
            query = ["container", "addNew"],
            info = {
                "id": containerInfo.id,
                "name": containerInfo.title,
                "ownerId": ownerId,
            },
        )

    def listContainer(self, ownerId: int) -> list:
        """listing containers."""

        return self.db.executeQuery(
            query = ["container", "list"],
            info = {
                "ownerId": ownerId,
            },
        )

    def containerStatus(self, containerId: str) -> tuple:
        """finding exact container status"""

        return self.db.executeQuery(
            query = ["container", "status"],
            info = {
                "containerId": containerId,
            },
        )

    def deleteContainer(self, containerId: int) -> None:
        """deleting the container."""

        self.db.executeQuery(
            query = ["container", "delete"],
            info = {
                "containerId": containerId,
            },
        )

    async def containerContentHandler(self, update: Update, context: ContextTypes.DEFAULT_TYPE) -> None:
        """handling the container incoming contents."""

        await update.effective_message.reply_text(
            "",
            reply_markup = self.content.contentGenerateMenue(),
        )
