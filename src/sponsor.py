#!/usr/bin/python3.12.3

from . import dataBase
from telegram import (
    error,
    Update,
    InlineKeyboardButton,
    InlineKeyboardMarkup,
)
from telegram.ext import (
    ContextTypes,
)


class Sponsor(object):

    def __init__(self,) -> None:
        """initializing Sponsor class."""

        try:
            self.db = dataBase.DataBase()
        except Exception as er:
            print(f"Error: error on Sponsor class -> {er}")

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

        return InlineKeyboardMarkup(buttons)

