#!/usr/bin/python3.12.3

from hashlib import md5
from . import (
    content,
    sponsor,
    dataBase,
)
from telegram import (
    error,
    Update,
    Message,
    constants,
    InlineKeyboardButton,
    InlineKeyboardMarkup,
)
from telegram.ext import (
    filters,
    ContextTypes,
    MessageHandler,
    CallbackQueryHandler,
)


class Container(object):

    def __init__(self,) -> None:
        """initializing Container class."""

        try:
            self.db = dataBase.DataBase()
            self.content = content.Content()
        except Exception as er:
            print(f"Error: error on Container class -> {er}")

        self.container_handler = [
            MessageHandler(filters.ChatType.CHANNEL & filters.ALL & ~filters.COMMAND, self.contentInput),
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

    def findContainerOwnerId(self, containerId: int) -> str:
        """find and return the ownerId of effective container."""

        return self.db.executeQuery(
            query = ["container", "findOwnerId"],
            info = {
                "containerId": containerId,
            },
        )

    async def contentInput(self, update: Update, context: ContextTypes.DEFAULT_TYPE) -> None:
        """handling incoming contents.
        Note: we must aware of grouped messages, ```but the problem is how to store the message ids```.
        """

        message: Message = update.effective_message
        botInfo: context = await context.bot.get_me()
        containerId: int = update.effective_chat.id
        containerName: str = (await context.bot.get_chat(chat_id = containerId)).title
        containerOwnerId: str = self.findContainerOwnerId(containerId = containerId)

        if message.media_group_id:

            mediaGroupId: str = str(message.media_group_id)
            messageIds: tuple = self.content.getMessageIds(mediaGroupId = mediaGroupId)

            if not messageIds:

                contentId: str = md5(f"{containerId}_{message.id}".encode('utf-8')).hexdigest()

                self.content.addContent(
                    info = {
                        "contentId": contentId,
                        "ownerId": containerOwnerId,
                        "sponsorIds": None,
                        "containerId": containerId,
                        "messageIds": message.id,
                        "noDownloads": 0,
                        "mediaGroupId": mediaGroupId,
                    },
                )

                await message.reply_text(
                    f"content link: https://t.me/{botInfo.username}?start={contentId}",
                )

                await context.bot.send_message(
                    text = f"new <a href='{message.link}'>content</a> comming "
                    f"from ```{containerName}``` container.\n"
                    f"https://t.me/{botInfo.username}?start={contentId}",
                    chat_id = containerOwnerId,
                    parse_mode = constants.ParseMode.HTML,
                    reply_markup = self.content.contentGenerateMenue(
                        menue = ["content", "generateLink"],
                        info = {
                            "ownerId": containerOwnerId,
                            "contentId": contentId,
                        },
                    ),
                )

            else:

                self.content.updateContent(
                    info = {
                        "mediaGroupId": mediaGroupId,
                        "messageIds": "_".join([*messageIds, str(message.id)]),
                    },
                )

        else:

            contentId: str = md5(f"{containerId}_{message.id}".encode('utf-8')).hexdigest()

            self.content.addContent(
                info = {
                    "contentId": contentId,
                    "ownerId": containerOwnerId,
                    "sponsorIds": None,
                    "containerId": containerId,
                    "messageIds": message.id,
                    "noDownloads": 0,
                    "mediaGroupId": None,
                },
            )

            await message.reply_text(
                f"content link: https://t.me/{botInfo.username}?start={contentId}",
            )

            await context.bot.send_message(
                text = f"new <a href='{message.link}'>content</a>"
                f" comming from ```{containerName}``` container.\n"
                f"https://t.me/{botInfo.username}?start={contentId}",
                chat_id = containerOwnerId,
                parse_mode = constants.ParseMode.HTML,
                reply_markup = self.content.contentGenerateMenue(
                    menue = ["content", "generateLink"],
                    info = {
                        "ownerId": containerOwnerId,
                        "contentId": contentId,
                    },
                ),
            )

        return self.content.CONTENT_SPONSOR_ACTIONS
