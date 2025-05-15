#!/usr/bin/python3.12.3

import sqlite3
from datetime import datetime
from typing   import Generator
from typing   import Any
from ast      import literal_eval #jsut for evaluating the response of json_extract

class DB(object):

    def __init__(self) -> None:

        try: 
            self.db = sqlite3.connect("assets/CDN.db")
            self.cursor = self.db.cursor()
            self.cursor.execute(
                """
                CREATE TABLE IF NOT EXISTS Bot
                (
                    id VARCHAR(15) NOT NULL,
                    name VARCHAR(10),
                    blocked BOOLEAN,
                    userName VARCHAR(15),
                    dateCreated DATETIME,
                    PRIMARY KEY (id)
                )
                """
            )
            self.cursor.execute(
                """
                CREATE TABLE IF NOT EXISTS boilerPlate
                (
                    title VARCHAR(10),
                    botId VARCHAR(15),
                    caption VARCHAR(200),
                    PRIMARY KEY (title)
                )
                """
            )
            self.cursor.execute(
                """
                CREATE TABLE IF NOT EXISTS User
                (
                    id VARCHAR(15) NOT NULL,
                    name VARCHAR(20),
                    isAdmin BOOLEAN DEFAULT 0,
                    userName VARCHAR(20),
                    dateJoined DATETIME,
                    numberOfRecievedContents INTEGER,
                    PRIMARY KEY (id)
                )
                """
            )
            self.cursor.execute(
                """
                CREATE TABLE IF NOT EXISTS Container
                (
                    id VARCHAR(15) NOT NULL,
                    name VARCHAR(20),
                    ownerId VARCHAR(15) NOT NULL,
                    dateAdded DATETIME,
                    numberOfContents INTEGER DEFAULT 0,
                    PRIMARY KEY (id),
                    FOREIGN KEY (ownerId) REFERENCES Admin(id)
                )
                """
            )
            self.cursor.execute(
                """
                CREATE TABLE IF NOT EXISTS Contents
                (
                    id VARCHAR(32) NOT NULL,
                    containerId VARCHAR(15) NOT NULL,
                    messageId VARCHAR(10),
                    sponsor TEXT,
                    isJustBaseSponsor BOOLEAN,
                    isJustSecondarySponsor BOOLEAN,
                    PRIMARY KEY (id),
                    FOREIGN KEY (containerId) REFERENCES Container(id)
                )
                """
            )
            self.cursor.execute(
                """
                CREATE TABLE IF NOT EXISTS Sponsor
                (
                    id VARCHAR(15) NOT NULL,
                    type VARCHAR(10),
                    name VARCHAR(20),
                    inviteLink VARCHAR(50),
                    containerId VARCHAR(15) NOT NULL,
                    dateAdded DATETIME,
                    PRIMARY KEY (id),
                    FOREIGN KEY (containerId) REFERENCES Container(id)
                )
                """
            )
            """adding the datetime adapter since we are using python3.12 and according to:
            https://docs.python.org/3/library/sqlite3.html#default-adapters-and-converters-deprecated
            we should register a new adapter for usages.
            """
            sqlite3.register_adapter(datetime, self.adaptDateTimeToIso)
        
        except sqlite3.Error as er:
            print(f"Error on db(CONNECTING_DB): {er}")
            exit()

    def adaptDateTimeToIso(self, date_and_time: datetime) -> str:
            """Adapt datetime.datetime to timezone-naive ISO 8601 date."""

            return date_and_time.isoformat()

    def executeQuery(query: list[str, str], info: dict = None) -> Any:
        """A simple thinkySinky way of not repeating myself and avoid garabages like sqlalchemy(hahahaha).
        `query`: just contains the name of table on first argument and the operation for executing at second
        argument so if i pass to query ['container', 'insert'] it means that do insertion on container.
        `info`: just follow and see what happened(are you fucking blind)."""

        result: Any = None
    
        try:
            match query:
                
                # !! INSETION BASED QUERIES !!
                
                #inserting new row to Container
                case ["container", "insert"]:
                    self.cursor.execute(
                        "INSERT INTO Container VALUES (?, ?, ?, ?, ?)",
                        (
                            info["id"],
                            info["name"],
                            info["ownerId"],
                            info["dateAdded"],
                            self.adaptDateTimeToIso(info["datetime"]),
                        )
                    )

                #inserting new row to BoilePlate
                case ["biolerPlate", "insert"]:
                    self.cursor.execute(
                        "INSERT OR IGNORE INTO BoilerPlate VALUES (?, ?, ?)",
                        (
                            info["title"],
                            info["botId"],
                            info["caption"],
                        )
                    )

                # !! SELECTION BASED QUERIES !!
                
                #selection for container
                case ["container", "selectByAdminId"]:
                    result: Generator = (container for container in self.cursor.execute(
                        f"SELETC * FROM Container WHERE adminId='{info['adminId']}'"
                    ).fetchall())
                    
                case ["container", "selectByContainerId"]:
                    result: tuple = self.cursor.execute(
                        f"SELECT * from Container WHERE id='{info['containerId']}'"
                    ).fetchone()

                #selection for Contents
                case ["content", "forward"]:
                    result: tuple = self.cursor.execute(
                        f"SELECT containerId, messageId FROM Contents WHERE id='{info['containerId']}'"
                    ).fetchone()
                    pass
                
                #selection for User
                case ["user", "status"]:
                    result: tuple = self.cursor.execute(
                        f"SELECT name, username, datejoined, numberOfRecievedContents FROM User WHERE id='{info['adminId']}'"
                    ).fetchone()
                    
                #selection for boilerPlate
                case ["boilerPlate", "select"]:
                    result: tuple = (self.cursor.execute(
                        f"SELECT caption FROM BoilerPlate WHERE title='{info['title']}'"
                    ).fetchone())

                # !! DELETE BASED QUERIES !!

                #removing container
                case ["container", "delete"]:
                    self.cursor.execute(
                        f"DELETE FROM Container WHERE id='{info['containerId']}'"
                    )
                
        except sqlite3.Error as er:
            print(f"Error on DB: {er}")
            self.db.commit()
            exit()
            
        self.db.commit()
                
        return result

ins = DB()

