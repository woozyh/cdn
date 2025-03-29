#!/usr/bin/python3.12.3

from telegram import (
     InlineKeyboardButton,
     InlineKeyboardMarkup,
)

class Menue(object):
    """Generating menues for Bot."""
    
    def __init__(self) -> None:
        """initializing menue generator."""
        # for now there is no initializer program

    def generateMeneu(self, info: list, user_id: int=None) -> InlineKeyboardMarkup:
        """generating the menue by given information."""

        buttons: list = list()
        match info:
            case _:
                buttons = [
                    [],
                ]
                
        return InlineKeyboardMarkup(buttons)
    
