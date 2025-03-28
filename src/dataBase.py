#!/usr/bin/python3.12.3

import sqlite3

class DB(object):

    def __init__(self) -> None:

        try: 
            self.db = sqlite3.connect("assets/CDN.db")
        except sqlite3.Error as er:
            print(f"Error on db(CONNECTING_DB): {er}")
            exit()    
            
if __name__ == "__main__":
    ins = DB()

