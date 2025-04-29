#!/usr/bin/python3.12.3

from dataBase import DB
from telegram import (
    error,
    Update,
    InlineKeyboardButton,
    InlineKeyboardMarkup,
)
from telegram.ext import (
    ContextTypes,
    CommandHandler,
    MessageHandler,
    PicklePersistence,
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

        pass

    
    pass


