#!/usr/bin/python3.12.3

import sqlite3

class DataBase(object):

    def __init__(self) -> None:
        """initializing DataBase class."""

        try: 
            self.db = sqlite3.connect("assets/CDN.db")
            self.cursor = self.db.cursor()
            self.cursor.execute(
                """
                CREATE TABLE IF NOT EXISTS Bot
                (
                    token VARCHAR(70),
                    username VARCHAR(30),
                    PRIMARY KEY (token)
                )
                """
            )
            self.cursor.execute(
                """
                CREATE TABLE IF NOT EXISTS User
                (
                    id VARCHAR(15) NOT NULL,
                    name VARCHAR(20),
                    isAdmin BOOLEAN,
                    langCode VARCHAR(4),
                    PRIMARY KEY (id)
                )
                """
            )
            self.cursor.execute(
                """
                CREATE TABLE IF NOT EXISTS Container
                (
                    id VARCHAR(15),
                    name VARCHAR(20),
                    ownerId VARCHAR(15),
                    PRIMARY KEY (id),
                    FOREIGN KEY (ownerId) REFERENCES User(id)
                )
                """
            )           
            self.cursor.execute(
                """
                CREATE TABLE IF NOT EXISTS Sponsor
                (
                    id VARCHAR(15),
                    name VARCHAR(20),
                    ownerId VARCHAR(15),
                    inviteLink VARCHAR(50),
                    PRIMARY KEY (id, ownerId),
                    FOREIGN KEY (ownerId) REFERENCES User(id)
                )
                """
            )
            self.cursor.execute(
                """
                CREATE TABLE IF NOT EXISTS Content
                (
                    id CHAR(32) NOT NULL,
                    ownerId VARHCHAR(15),
                    sponsorIds TEXT,
                    messageIds TEXT,
                    containerId VARCHAR(15),
                    noDownloads INTEGER DEFAULT 0,
                    mediaGroupId VARCHAR(20),
                    PRIMARY KEY (id),
                    FOREIGN KEY (ownerId) REFERENCES User(id),
                    FOREIGN KEY (sponsorIds) REFERENCES Sponsor(inviteLink),
                    FOREIGN KEY (containerId) REFERENCES Container(containerId)
                )
                """
            )

            self.db.commit()

        except sqlite3.Error as er:
            print(f"Error on db(CONNECTING_DB): {er}")
            exit()

    def executeQuery(self, query: list[str, str], info: dict = None) -> object:
        """A simple thinkySinky way of not repeating myself and avoid garabages like sqlalchemy(hahahaha).
        `query`: just contains the name of table on first argument and the operation for executing at second
        argument so if i pass to query ['container', 'insert'] it means that do insertion on container.
        `info`: just follow and see what happened(extra information for queries or auxilary ones)."""

        result: list[tuple] = list()

        try:
            match query:

                # !! Bot BASED QUERIES  !!

                case ["bot", "setInfo"]:
                    pass

                # !! OWNER BASED QUERIES !!

                case ["owner", "userInfo"]:
                    result = self.cursor.execute(
                        "SELECT COUNT(id) FROM User",
                    ).fetchone()

                case ["owner", "adminInfo"]:
                    result = self.cursor.execute(
                        "SELECT COUNT(id) FROM User WHERE isAdmin=1",
                    ).fetchone()

                case ["owner", "sponsorInfo"]:
                    result = self.cursor.execute(
                        "SELECT COUNT(DISTINCT id) FROM Sponsor",
                    ).fetchone()

                case ["owner", "contentInfo"]:
                    result = self.cursor.execute(
                        "SELECT COUNT(id) FROM Content",
                    ).fetchone()

                case ["owner", "containerInfo"]:
                    result = self.cursor.execute(
                        "SELECT COUNT(id) FROM Container",
                    ).fetchone()

                # !! User BASED QUERIES !!

                case ["user", "isAdmin"]:
                    result = self.cursor.execute(
                        f"SELECT isAdmin FROM User WHERE id='{info['userId']}'"
                    ).fetchone()[0]

                case ["user", "makeAdmin"]:
                    self.cursor.execute(
                        f"UPDATE User SET isAdmin=1 WHERE id={info['adminId']}",
                    )

                case ["user", "addNew"]:
                    self.cursor.execute(
                        "INSERT OR IGNORE INTO User VALUES (?, ?, ?, ?)",
                        (
                            info['id'],
                            info['name'],
                            info['isAdmin'],
                            info['langCode'],
                        )
                    )

                case ["admin", "info"]:
                    # The goal is to update the info that are selected
                    result = self.cursor.execute(
                        "SELECT id, name FROM User"
                    ).fetchone()

                case ["admin", "changeRole"]:
                    result = self.cursor.execute(
                        f"UPDATE User SET isAdmin=0 WHERE id={info['adminId']}",
                    ).fetchone()
                
                # !! Container BASED QUERIES !!

                case ["container", "addNew"]:
                    self.cursor.execute(
                        "INSERT OR IGNORE INTO Container VALUES (?, ?, ?)",
                        (
                            info['id'],
                            info['name'],
                            info['ownerId'],
                        ),
                    )

                case ["container", "list"]:
                    result = (
                        container for container in self.cursor.execute(
                            f"SELECT name, id FROM Container WHERE ownerId='{info['ownerId']}'"
                        ).fetchall()
                    )

                case ["container", "status"]:
                    result = self.cursor.execute(
                        f"SELECT id, name FROM Container WHERE id='{info['containerId']}'"
                    ).fetchone()

                case ["container", "delete"]:
                    self.cursor.execute(
                        f"DELETE FROM Container WHERE id='{info['containerId']}'"
                    )

                case ["container", "findOwnerId"]:
                    result = self.cursor.execute(
                        f"SELECT ownerId FROM Container WHERE id='{info['containerId']}'"
                    ).fetchone()[0]

                # !! Sponsor BASED QUERIES !!

                case ["sponsor", "addNew"]:
                    self.cursor.execute(
                        "INSERT OR IGNORE INTO Sponsor VALUES (?, ?, ?, ?)",
                        (
                            info['id'],
                            info['name'],
                            info['ownerId'],
                            info['inviteLink'],
                        ),
                    )

                case ["sponsor", "list"]:
                    result = (
                        sponsor for sponsor in self.cursor.execute(
                            f"SELECT name, inviteLink FROM Sponsor WHERE ownerId='{info['ownerId']}'",
                        ).fetchall()
                    )

                case ["sponsor", "status"]:
                    result = self.cursor.execute(
                        f"SELECT * FROM Sponsor WHERE inviteLink='{info['inviteLink']}'"
                    ).fetchone()

                case ["sponsor", "delete"]:
                    self.cursor.execute(
                        f"DELETE FROM Sponsor WHERE inviteLink='{info['inviteLink']}'"
                    )

                # !! Content BASED QUERIES !!

                case ["content", "addNew"]:
                    self.cursor.execute(
                        f"INSERT OR IGNORE INTO Content VALUES (?, ?, ?, ?, ?, ?, ?)",
                        (
                            info['contentId'],
                            info['ownerId'],
                            info['sponsorIds'],
                            info['messageIds'],
                            info['containerId'],
                            info['noDownloads'],
                            info['mediaGroupId'],
                        ),
                    )

                case ["content", "update"]:
                    self.cursor.execute(
                        f"UPDATE Content SET messageIds='{info['messageIds']}' WHERE mediaGroupId='{info['mediaGroupId']}'"
                    )

                case ["content", "get"]:
                    result = self.cursor.execute(
                        f"SELECT containerId, messageIds FROM Content WHERE id='{info['contentId']}'"
                    ).fetchone()

                    self.cursor.execute(
                        f"UPDATE Content SET noDownloads = noDownloads + 1 WHERE id='{info['contentId']}'"
                    )

                case ["content", "delete"]:
                    self.cursor.execute(
                        f"DELETE FROM Content WHERE id='{info['contentId']}'"
                    )

                case ["content", "getMessageIds"]:
                    result = self.cursor.execute(
                        f"SELECT messageIds FROM Content WHERE mediaGroupId='{info['mediaGroupId']}'",
                    ).fetchone()

                case ["content", "currentSponsor"]:
                    result = (
                        sponsor[0] for sponsor in self.cursor.execute(
                            f"SELECT sponsorIds FROM Content WHERE id='{info['contentId']}'",
                        ).fetchall()
                    )

                case ["content", "attachSponsor"]:
                    self.cursor.execute(
                        f"UPDATE Content SET sponsorIds='{info['sponsorIds']}' WHERE id='{info['contentId']}'"
                    )

                # !! NOT MATCHED QUERIES !!
                case _:
                    print(f"[DataBase] This query is not defined yet. {query}")

        except sqlite3.Error as er:
            print(f"Error on DB: {er}")

        self.db.commit()

        return result

