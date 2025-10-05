#!/usr/bin/python3.12.3

from . import (
    sponsor,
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
    CallbackQueryHandler,
)

class Content(object):

    (
        CONTENT_SPONSOR_ADD,
        CONTENT_SPONSOR_LIST,
        CONTENT_SPONSOR_CLOSE,
        CONTENT_SPONSOR_ACTIONS,
    ) = map(chr, range(27, 31))

    def __init__(self,) -> None:
        """initializing Content class."""

        try:
            self.db = dataBase.DataBase()
#            self.sponsor = sponsor.Sponsor()
        except Exception as er:
            print(f"Error: error on Content class -> {er}")

        self.content_handler = [
            CallbackQueryHandler(self.contentClose, pattern = "^" + str(self.CONTENT_SPONSOR_CLOSE) + "$"),
            CallbackQueryHandler(self.contentAddSponsor, pattern = "^" + str(self.CONTENT_SPONSOR_ADD) + "~.*$"),
            CallbackQueryHandler(self.contentListSponsor, pattern = "^" + str(self.CONTENT_SPONSOR_LIST) + ".*$"),
        ]

    def contentGenerateMenue(self, menue: list, info: dict = dict()) -> InlineKeyboardMarkup:
        """generating the InlineKeyboardButton as a menue for content actions."""

        buttons: list[list] = list()

        match menue:

            case ["content", "generateLink"]:
                buttons = [
                    [
                        InlineKeyboardButton(text = "add sponsor", callback_data = str(self.CONTENT_SPONSOR_LIST) + f"_{info['ownerId']}_{info['contentId']}"),
                        InlineKeyboardButton(text = "close", callback_data = str(self.CONTENT_SPONSOR_CLOSE)),
                    ],
                ]

            case ["content", "listSponsor"]:
                buttons = [
                    [
                        InlineKeyboardButton(text = sponsor[0], callback_data = str(self.CONTENT_SPONSOR_ADD) + f"~{info['contentId']}~{sponsor[1][13:]}"),
                    ] for sponsor in info['sponsorList']
                ] + [
                    [
                        InlineKeyboardButton(text = "close", callback_data = str(self.CONTENT_SPONSOR_CLOSE)),
                    ]
                ]

        return InlineKeyboardMarkup(buttons)

    def addContent(self, info: dict) -> None:
        """adding new content to dataBase."""

        self.db.executeQuery(
            query = ["content", "addNew"],
            info = info,
        )

    def updateContent(self, info: dict) -> None:
        """updating specific content info."""

        self.db.executeQuery(
            query = ["content", "update"],
            info = info,
        )

    def getContent(self, contentId: str) -> str:
        """getting content info to send."""

        return self.db.executeQuery(
            query = ["content", "get"],
            info = {
                "contentId": contentId,
            },
        )

    def deleteContent(self, contentId: str) -> None:
        """deleting the content info."""

        self.db.executeQuery(
            query = ["content", "delete"],
            info = {
                "contentId": contentId,
            },
        )

    def getMessageIds(self, mediaGroupId: str) -> tuple:
        """getting the related messageIds to mediaGroupId."""

        return self.db.executeQuery(
            query = ["content", "getMessageIds"],
            info = {
                "mediaGroupId": mediaGroupId,
            },
        )

    def getContentSponsor(self, contentId: str) -> list:
        """getting the related sponsor to contents."""

        return list(
            self.db.executeQuery(
                query = ["content", "currentSponsor"],
                info = {
                    "contentId": contentId,
                },
            )
        )

    def listSponsor(self, ownerId: int) -> list:
        """listing sponsors."""

        return self.db.executeQuery(
            query = ["sponsor", "list"],
            info = {
                "ownerId": ownerId,
            },
        )

    def attachSponsorToContent(self, contentId: str, newSponsor: str) -> None:
        """attaching the added sponsor to content."""

        oldSponsors: list[str] = self.getContentSponsor(contentId = contentId)

        if oldSponsors[0]:
            if newSponsor not in oldSponsors[0].split('~'):
                sponsorIds: str = "~".join([*oldSponsors, newSponsor])
            else:
                sponsorIds: str = oldSponsors[0]
        else:
            sponsorIds: str = newSponsor

        self.db.executeQuery(
            query = ["content", "attachSponsor"],
            info = {
                "contentId": contentId,
                "sponsorIds": sponsorIds,
            },
        )

    async def contentListSponsor(self, update: Update, context: ContextTypes.DEFAULT_TYPE) -> str:
        """listing sponsor to attach on content."""

        ownerId: str = (update.callback_query.data).split('_')[1]
        contentId: str = (update.callback_query.data).split('_')[2]
        sponsorList: list = self.listSponsor(ownerId = ownerId)

        await update.callback_query.answer()
        await update.callback_query.edit_message_reply_markup(
            reply_markup = self.contentGenerateMenue(
                menue = ["content", "listSponsor"],
                info = {
                    "contentId": contentId,
                    "sponsorList": sponsorList,
                },
            ),
        )

        return self.CONTENT_SPONSOR_ACTIONS

    async def contentAddSponsor(self, update: Update, context: ContextTypes.DEFAULT_TYPE) -> str:
        """attaching sponsor to content."""

        contentId: str = (update.callback_query.data).split('~')[1]
        newSponsor: str = (update.callback_query.data).split('~')[2]

        self.attachSponsorToContent(
            contentId = contentId,
            newSponsor = newSponsor,
        )

        await update.callback_query.answer(
            "sponsor set successfully ✅",
            show_alert = True,
        )

        return self.CONTENT_SPONSOR_ACTIONS

    async def contentClose(self, update: Update, context: ContextTypes.DEFAULT_TYPE) -> None:
        """closing the content menues."""

        await update.callback_query.answer()
        await update.callback_query.edit_message_reply_markup(
            reply_markup = None,
        )

