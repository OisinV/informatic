"""The first world gen implemented, allows very little as it is the experimental script"""
version = "0.0.0a"
worldgen = "0"
Tile = 30

import random as rnd
from .ChunkGen import cg0 as cg

from .. import CommonTranslator as ct
from ..WorldManagement.World import World
from ..WorldManagement import Selection

# Tile meanings:
# 0 = not yet genned
# 1 = wall
# 2 = path
# This is all for now, this is a test version of worldgen

class WorldGen:
    def __init__(self, seed:str, WorldHook):
        self.trueseed = ct.Base62.decode(seed)
        self.intseed = ct.Base62.decode(seed)
        self.wrld = WorldHook

    def LoadZone(self, Size:int|tuple[int,int], Cor:tuple[tuple[int, int], tuple[int, int], tuple[int, int]]):
        lworld:dict = self.wrld.world
        Zone: list[list[str]] = [['0' for _ in range(-Size, Size)] for _ in range(-Size, Size)]
        for YSel in range(-Size, Size):
            Ycor = Selection.ChunkSelector.SingleOffset((Cor[0][1], Cor[1][1]), YSel)
            YList = ct.BitByteTl.BitToList(Ycor[1], 4)
            
            for XSel in range(-Size, Size):
                Xcor = Selection.ChunkSelector.SingleOffset((Cor[0][0], Cor[1][0]), XSel)
                XList = ct.BitByteTl.BitToList(Xcor[1], 4)

                try:
                    Zone[YSel][XSel] = lworld[Xcor[0]][Ycor[0]][XList[0]][YList[0]][XList[1]][YList[1]][XList[2]][YList[2]][XList[3]][YList[3]]
                except KeyError:
                    Zone[YSel][XSel] = self.Start(Cor, YList, XList)

        return Zone

    def Start(self, Coord:tuple[tuple[int,int],tuple[int,int],tuple[int,int]]|tuple[tuple[int,int],tuple[int,int]], YList, XList):
        MazeAP = cg.MazeT0(f"{ct.Base62.encode(self.intseed+Coord[0][0]+Coord[0][1]+Coord[1][0]+Coord[1][1])}")
        tunnels = 10 + MazeAP.rnd.randint(0, 15)

        lworld:dict = self.wrld.world

        for i in range(tunnels):
            MazeAP.Tunnel()

        Chunk = MazeAP.Maze

        _Keys = [
            Coord[0][0], Coord[0][1], XList[0],
            YList[0], XList[1], YList[1],
            XList[2], YList[2], XList[3]
        ]

        for k in _Keys:
            l0World = lworld.setdefault(k, {})

        l0World[YList[3]] = Chunk

        del MazeAP
        return Chunk