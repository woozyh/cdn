#!/usr/bin/python3.12.3

from database import DB
from telegram import InlineKeyboardButton, InlineKeyboardMarkup

class Menue(object):
    """base class for generating menues in CDN app."""

    def __init__(self, ) -> None:
        """initializing the Menue base class application."""

        self.buttons: list = list()

    def generateMenue(menue: list, info: dict = None) -> InlineKeyboardMarkup:
        """menue generator for CDN app."""
        
        match menue:
            # owner menues
            case []:
                pass

            # admin menues
            case ["admin", "start"]:
                pass
            case ["admin", "checkContainer"]:
                self.buttons = [
                    [
                        InlineKeyboardButton(text="deny", callback_data=str(self.ADMIN_DENY_CONTAINER)),
                        InlineKeyboardButton(text="accept", callback_data=str(self.ADMIN_SET_CONTAINER)+f"_{chat_id}"),
                    ],
                ]

            case ["admin", "listContainers"]:
                self.buttons = [
                    [
                        InlineKetboardButton(text="status", callback_data=str(self.ADMIN_CONTAINER_DELETE)+f"_{container[0]}"),
                        InlineKeyboardButton(text=f"{container[1]}", callback_data=None),
                        InlineKeyboardButton(text="remove", callback_data=str(self.ADMIN_REMOVE_CONTAINER)+f"_{container[0]}"),
                    ] for container in self.db.execute(query=["container", "select"], info={"adminId": info["userId"]})
                ] + [
                    [
                        InlineKeyboardButton(text="back", callback_data=str(self.ADMIN_BACK_TO_START)),
                    ]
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

            
