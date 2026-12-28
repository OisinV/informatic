"""This is where to point to store the world, or access it, this will also include the translation layer for the save to sql  
SERVER NOTE: THIS IS ONLY FOR SERVER, CLIENT SHOULD NOT BE ABLE TO ACCESS THIS, ONLY SERVER CAN TELL THE WORLD TO THE CLIENT!"""

import os
import sqlite3 as sql
from libz import FilePointer

from typing import Any
from .. import CommonTranslator as ct

from .. import WorldGen
wg = WorldGen.load(1)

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

type chunk = list[list[str, Any]]
type Coord = tuple[
        tuple[int,int], # l4
        tuple[int,int], # l3, l2, l1, l0
        tuple[int,int] # chunk
        ]
type Coordl0 = tuple[
        tuple[int,int], # l4
        tuple[int,int] # 4 length bytes
        # left to right = l3, l2, l1, l0
        ]
type l0 = list[list[list[list[str, Any]]]]

playercortest = ((2,3), (0b0101, 0b1101), (5, 13))

class LoadedZone():
    LoadZoneSize = 32

    def __init__(self, WorldGenBind:wg.World, WorldHook:World): # pyright: ignore[reportInvalidTypeForm]
        self.vwg = WorldGenBind
        self.wrld = WorldHook
        self.Zone: list[list[list[list]]] = [['0' for x in range(-self.LoadZoneSize, self.LoadZoneSize)] for _ in range(-self.LoadZoneSize, self.LoadZoneSize)]
        # example: self.Zone[X][Y][x][y]
        # Where X and Y are coords of the chunk, x and y are coords inside chunk

    def UpdateZone(self, Cor:tuple[tuple[int, int], tuple[int, int], tuple[int, int]]):
        for YSel in range(-self.LoadZoneSize, self.LoadZoneSize):
            Ycor = ChunkSelector.SingleOffset((Cor[0][1], Cor[1][1]), YSel)
            
            for XSel in range(-self.LoadZoneSize, self.LoadZoneSize):
                Xcor = ChunkSelector.SingleOffset((Cor[0][0], Cor[1][0]), XSel)

                try:
                    self.Zone[YSel][XSel] = self.wrld.ReadWorldByCoord(((Ycor[0], Xcor[0]), (Ycor[1], Xcor[1])))
                except sql.OperationalError:
                    self.Zone[YSel][XSel] = self.vwg.Start(((Ycor[0], Xcor[0]), (Ycor[1], Xcor[1])))

class ChunkSelector:
    def Offset(
            Coordinates:Coordl0|Coord,
            *, Offset:tuple[int, int]|None=None,
            XOffset:int|None=None,
            YOffset:int|None=None) -> Coordl0|Coord:
        
        if Offset != None:
            XOffset, YOffset = Offset


        if XOffset < 0:
            x = -((Coordinates[1][0] - XOffset) & 0b1111)
            xl4 = (((XOffset + Coordinates[1][0]) - x) // 32) + Coordinates[0][0]

        else:
            x = (Coordinates[1][0] + XOffset) & 0b1111
            xl4 = (((XOffset + Coordinates[1][0]) - x) // 32) + Coordinates[0][0]


        if YOffset < 0:
            y = -((Coordinates[1][1] - YOffset) & 0b1111)
            yl4 = (((YOffset + Coordinates[1][1]) - y) // 32) + Coordinates[0][1]

        else:
            y = (Coordinates[1][1] + YOffset) & 0b1111
            yl4 = (((YOffset + Coordinates[1][1]) - y) // 32) + Coordinates[0][1]

        try:
            Coordinates[2]
            return (xl4, yl4), (x, y), Coordinates[2]
        except:
            return (xl4, yl4), (x, y)

    def SingleOffset(Coordinates:tuple[int, int, int], Offset:int):
        if Offset < 0:
            o = -((Coordinates[1] - Offset) & 0b1111)
            ol4 = (((Offset + Coordinates[1]) - o) // 32) + Coordinates[0]

        else:
            o = (Coordinates[1] + Offset) & 0b1111
            ol4 = (((Offset + Coordinates[1]) - o) // 32) + Coordinates[0]

        try:
            Coordinates[2]
            return ol4, o, Coordinates[2]
        except:
            return ol4, o

def _test():
    wrld = World("save0")
    vwg = wg.WorldGen("PANZER", wrld)

    global saad
    saad = LoadedZone(vwg, wrld)

    saad.UpdateZone(alttest)
    #with open("var.txt", "w") as File:
    #    File.write(str(saad.Zone))

#testcoord: Coord = ((2,1), (0b0101, 0b1010), (14, 12))
alttest = ((2,1), (0b0000,0b0000), (13, 1))
#
#_an.cs.Offset(alttest, Offset=(0,0))
#_an.cs.Offset(alttest, Offset=(2,1))
#_an.cs.Offset(alttest, Offset=(-2,1))

if __name__ == '__main__':
    _test()
