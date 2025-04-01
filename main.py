#!/usr/bin/python3.12.3

from src import (
     user,
     admin,
     menue,
     content,
     sponsor,
     linking,
     dataBase,
)

from telegram.ext import (
    ApplicationBuilder,
    
)

class Bot(object):
    """The content deliverer bot."""
    
    def __init__(self) -> None:
        """initializing domains and bot."""
        
        self.db      = dataBase.DB()
        self.user    = user.User()
        self.admin   = admin.Admin()
        self.content = content.Content()
        self.sponsor = sponsor.Sponsor()
        self.linking = linking.Linking()

    def stop(self) -> int:
        """stop command routine."""
        return 0
