"""This is where to point to store the world, or access it, this will also include the translation layer for the save to sql  
SERVER NOTE: THIS IS ONLY FOR SERVER, CLIENT SHOULD NOT BE ABLE TO ACCESS THIS, ONLY SERVER CAN TELL THE WORLD TO THE CLIENT!"""

import os
import sqlite3 as sql
from libz import FilePointer

type WorldSave = dict[int, dict[int,
                                dict[int, dict[int,
                                               dict[int, dict[int,
                                                              dict[int, dict[int,
                                                                             dict[int, dict[int,
                                                                                            list[list[str]]]]]]]]]]
]]

class World():
    """Stores chunks in sql at chosen storage location (maybe custom storage location?), and also stores the ram location for the world"""
    def __init__(self, SelectedSave:str):

        os.makedirs(os.path.join(FilePointer.SAVES), exist_ok=True)

        self.con = sql.connect(os.path.join(FilePointer.SAVES, f"{SelectedSave}.sqlite3"))
        self.cur = sql.Cursor(self.con)

    def ReadWorldByCoord(self, cor:tuple[tuple[int, int], tuple[int, int]]|tuple[tuple[int, int], tuple[int, int], tuple[int, int]]):
        
        chunk: list[list[str]] = [["0" for _ in range(16)] for _ in range(16)]

        self.con.execute(f"""
SELECT Yc, Xc, data FROM "w{cor[0][0]}-{cor[0][1]}"
WHERE Xl = {cor[1][0]} AND Yl = {cor[1][1]}
""")
        resu = self.cur.fetchall()

        for Yc, Xc, data in resu:
            chunk[Yc][Xc] = data
        return chunk

    def WriteWorldByCoord(self,
                          cor:tuple[tuple[int, int], tuple[int, int]]|tuple[tuple[int, int], tuple[int, int], tuple[int, int]],
                          data:list[list[str]]):

        self.cur.execute(f"""
CREATE TABLE IF NOT EXISTS "w{cor[0][0]}-{cor[0][1]}" (
    Xl INT, Yl INT, Yc INT, Xc INT, data TEXT,
    PRIMARY KEY (Xl, Yl, Yc, Xc)
) WITHOUT ROWID
""")
        
        self.cur.executemany(f"""
INSERT OR REPLACE INTO "w{cor[0][0]}-{cor[0][1]}" (Xl, Yl, Yc, Xc, data)
VALUES (?, ?, ?, ?, ?)
""", (
            (cor[1][0], cor[1][1], Yc, Xc, data[Yc][Xc])
            for Yc in range(16)
            for Xc in range(16)
        ))
        self.con.commit()
        return