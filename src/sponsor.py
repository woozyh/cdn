#!/usr/bin/python3.12.3

from . import (
    content,
    dataBase,
)
from telegram import (
    error,
    Update,
    constants,
    InlineKeyboardButton,
    InlineKeyboardMarkup,
)
from telegram.ext import (
    ContextTypes,
    CallbackQueryHandler,
)


class Sponsor(object):

    def __init__(self,) -> None:
        """initializing Sponsor class."""

        try:
            self.db = dataBase.DataBase()
            self.content = content.Content()
        except Exception as er:
            print(f"Error: error on Sponsor class -> {er}")

    def sponsorGenerateMenue(self, menue: list, info: dict = dict()) -> InlineKeyboardMarkup:
        """generating the InlineKeyboardButton as a menue."""

        buttons: list[list] = list()

        match menue:

            case ["sponsor", "list"]:
                buttons = [
                    [
                        InlineKeyboardButton(text = sponsor[0], callback_data = sponsor[1]),
                    ] for sponsor in self.listSponsor(
                        ownerId = self.findContainerOwnerId(
                            containerId = info["containerId"],
                        )
                    )
                ] + [
                    [
                        InlineKeyboardButton(text = "generate link", callback_data = "generate link"),
                    ]
                ]

            case ["sponsor", "userInvite"]:
                buttons = [
                    [
                        InlineKeyboardButton(text = sponsor[1], url = sponsor[3]),
                    ] for sponsor in info['notJoined']
                ] + [
                    [
                        InlineKeyboardButton(text = "ok im joined", url = info['contentLink']),
                    ],
                ]

        return InlineKeyboardMarkup(buttons)

    def addSponsor(self, ownerId: int, sponsorInfo: ContextTypes.DEFAULT_TYPE.bot) -> None:
        """adding new container to dataBase."""

        self.db.executeQuery(
            query = ["sponsor", "addNew"],
            info = {
                "id": sponsorInfo['sponsorInfo'].id,
                "name": sponsorInfo['sponsorInfo'].title,
                "ownerId": ownerId,
                "inviteLink": sponsorInfo['inviteLink'],
            },
        )

    def listSponsor(self, ownerId: int) -> list:
        """listing sponsors."""

        return self.db.executeQuery(
            query = ["sponsor", "list"],
            info = {
                "ownerId": ownerId,
            },
        )

    def sponsorStatus(self, inviteLink: str) -> tuple:
        """finding the exact sponsor status."""

        return self.db.executeQuery(
            query = ["sponsor", "status"],
            info = {
                "inviteLink": inviteLink,
            },
        )

    def deleteSponsor(self, inviteLink: str) -> None:
        """deleting the sponsor."""

        self.db.executeQuery(
            query = ["sponsor", "delete"],
            info = {
                "inviteLink": inviteLink,
            },
        )

    def getSponsorId(self, inviteLink: str) -> str:
        """converting the inviteLinks to chat id."""

        self.db.executeQuery(
            query = ["sponsor", "findId"],
            info = {
                "inviteLink": inviteLink,
            },
        )

        return sponsorIds

    async def sponsorIsUserJoined(self, context: ContextTypes.DEFAULT_TYPE, info: dict) -> None:
        """checking whether the user joined on sponsors or not."""

        notJoined: list = list()

        if info['inviteLink'][0]:
            for inviteLink in info['inviteLink']:
                try:
                    sponsorStatus: tuple = self.sponsorStatus(inviteLink = f"https://t.me/{inviteLink}")
                    
                    await context.bot.get_chat_member(
                        user_id = info['userId'],
                        chat_id = sponsorStatus[0],
                    )

                except error.TelegramError:
                    notJoined.append(sponsorStatus)

                if notJoined:
                    botInfo: context = await context.bot.get_me()
                    
                    await context.bot.send_message(
                        text = f"join on sponsors then try "
                        f"<a href='https://t.me/{botInfo.username}?start={info['contentId']}'>joined all</a>.",
                        chat_id = info['userId'],
                        parse_mode = constants.ParseMode.HTML,
                        reply_markup = self.sponsorGenerateMenue(
                            menue = ["sponsor", "userInvite"],
                            info = {
                                "notJoined": notJoined,
                                "contentLink": f"https://t.me/{botInfo.username}?start={info['contentId']}",
                            },
                        ),
                    )

                else:
                    containerId, messageIds = self.content.getContent(contentId = info['contentId'])
                    
                    await context.bot.copy_messages(
                        chat_id = info['userId'],
                        message_ids = messageIds.split('_'),
                        from_chat_id = containerId,
                    )

        else:
            containerId, messageIds = self.content.getContent(contentId = info['contentId'])

            await context.bot.copy_messages(
                chat_id = info['userId'],
                message_ids = messageIds.split('_'),
                from_chat_id = containerId,
            )
