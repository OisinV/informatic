"""The first world gen implemented, allows very little as it is the experimental script"""
version = "0.0.0a"
worldgen = "0"
Tile = 30

import random as rnd
from ChunkGen import cg0 as cg

from .. import CommonTranslator as ct
from ..WorldManagement import World, Selection

# Tile meanings:
# 0 = not yet genned
# 1 = wall
# 2 = path
# This is all for now, this is a test version of worldgen

class WorldGen:
    def init(self, seed:int):
        self.intseed = 0

    def LoadZone(Size:int|tuple[int,int], Cor:tuple[tuple[int, int], tuple[int, int], tuple[int, int]]):
        for YSel in range(-Size, Size):
            Ycor = Selection.ChunkSelector.SingleOffset((Cor[0][1], Cor[1][1]), YSel)
            YList = ct.BitByteTl.BitToList(Ycor[1], 4)
            
            for XSel in range(-Size, Size):
                Xcor = Selection.ChunkSelector.SingleOffset((Cor[0][0], Cor[1][0]), XSel)
                XList = ct.BitByteTl.BitToList(Xcor[1], 4)

                try:
                    Zone[YSel][XSel] = World.world[Xcor[0]][Ycor[0]][XList[0]][YList[0]][XList[1]][YList[1]][XList[2]][YList[2]][XList[3]][YList[3]]
                except KeyError:
                    WorldGen.Start()

    def Start():
        Maze = cg.MazeT0(f"{WorldGen.intseed:x}")
        tunnels = 10 + Maze.rnd.randint(0, 15)

        for i in range(tunnels):
            Maze.Tunnel()

        WorldGen.intseed += 5