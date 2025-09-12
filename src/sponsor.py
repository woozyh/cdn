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

        self.db = dataBase.DataBase()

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

