#!/usr/bin/python3.12.3

from dataBase import DB
from telegram import (
    error,
    Update,
    InlineKeyboardButton,
    InlineKeyboardMarkup,
)
from telegram.ext import (
    filters,
    ContextTypes,
    CommandHandler,
    MessageHandler,
    ConversationHandler,
    CallbackQueryHandler,
)

class Owner(object):
    """bot owner interface, By owner we mean who owns the token."""

    OWNER_ID: int = None
    
    # owner start callbacks
    (
        OWNER_START_STATUS,
        OWNER_START_ACTIONS,
        OWNER_START_BOILERPLATES,
    ) = map(chr, range(0, 3))
    
    def __init__(self,) -> None:
        """initializing the owner actions."""

        self.db = DB()
        self.owner_conv = ConversationHandler(
            entry_points=[
                CommandHandler("addBoilerPlate", self.getBoilerPlate),
            ],
            states={
                self.OWNER_START_ACTIONS: [
                    CallbackQueryHandler(),
                ],
            },
            fallbacks=[
                CommandHandler("stop", self.ownerStop),
            ],
        )
        
        
    def isOwner(self, userId: int) -> bool:
        """checking whether the effective user is owner or not."""
        return self.OWNER_ID == userId

    def generateMenue(self, menue: list, info: dict = None) -> InlineKeyboardMarkup:
        """generating menues for owner."""

        buttons: list[list] = list()
        
        match menue:
            case ["owner", "start"]:
                buttons = [
                    [
                        InlineKetboardButton(text="", callback_data=str())
                    ],
                ]

        return InlinekeyBoardMarkup(buttons) 

        
