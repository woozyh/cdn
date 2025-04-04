#!/usr/bin/python3.12.3

import sqlite3
from ast import literal_eval #jsut for evaluating the response of json_extract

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
                    PRIMARY KEY (id),
                )
                """
            )
            self.cursor.execute(
                """
                CARETE TABLE IF NOT EXISTS boilerPlate
                (
                    title VARCHAR(10),
                    botId VARCHAR(15),
                    caption VARCHAR(200),
                    PRIMARY KEY (title),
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
                    PRIMARY KEY (id),
                )
                """
            )
            self.cursor.execute(
                """
                CREATE TABLE IF NOT EXISTS Container
                (
                    id VARCHAR(15) NOT NULL,
                    adminId VARCHAR(15) NOT NULL,
                    dateAdded DATETIME,
                    numberOfContents INTEGER,
                    PRIMARY KEY (id),
                    FOREIGN KEY (adminId) REFERENCES Admin(id),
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
                    FOREIGN KEY (containerId) REFERENCES Container(id),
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
                    FOREIGN KEY (containerId) REFERENCES Container(id),
                )
                """
            )
        except sqlite3.Error as er:
            print(f"Error on db(CONNECTING_DB): {er}")
            exit()    
            
