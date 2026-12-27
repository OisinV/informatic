"""The first world gen implemented, allows very little as it is the experimental script  
ABONDONENT AS IT WAS A TEST"""
version = "0.0.0a"
worldgen = "0"
Tile = 30

import random as rnd
from .ChunkGen import cg0 as cg

from .. import CommonTranslator as ct
from ..WorldManagement import World
from .. import WorldManagement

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

    def Start(self, Coord:tuple[tuple[int,int],tuple[int,int],tuple[int,int]]|tuple[tuple[int,int],tuple[int,int]]):
        MazeAP = cg.MazeT0(f"{ct.Base62.encode(self.intseed+Coord[0][0]+Coord[0][1]+Coord[1][0]+Coord[1][1])}")
        tunnels = 10 + MazeAP.rnd.randint(0, 15)

        for i in range(tunnels):
            MazeAP.Tunnel()

        Chunk = MazeAP.Maze

        self.wrld.WriteWorldByCoord(Coord, Chunk)

        del MazeAP
        return Chunk