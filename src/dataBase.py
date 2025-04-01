#!/usr/bin/python3.12.3

import sqlite3

class DB(object):

    def __init__(self) -> None:

        try: 
            self.db = sqlite3.connect("assets/CDN.db")
            self.cursor = self.db.cursor()
            self.cursor.execute(
                """
                CREATE TABLE IF NOT EXISTS tableName
                (
                    features,
                )
                """
            )
            self.cursor.execute()
        except sqlite3.Error as er:
            print(f"Error on db(CONNECTING_DB): {er}")
            exit()    
            
