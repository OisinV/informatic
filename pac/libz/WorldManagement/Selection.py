from typing import Any
from .. import CommonTranslator as ct
from .World import World
from ..WorldGen import Worldgen0 as wg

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

    def __init__(self, WorldGenBind):
        self.vwg = WorldGenBind
        self.Zone: list[list[list[list]]] = [['0' for x in range(-self.LoadZoneSize, self.LoadZoneSize)] for _ in range(-self.LoadZoneSize, self.LoadZoneSize)]
        # example: self.Zone[X][Y][x][y]
        # Where X and Y are coords of the chunk, x and y are coords inside chunk

    def UpdateZone(self, Cor):
        self.Zone = self.vwg.LoadZone(self.LoadZoneSize, Cor)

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
            print(f"x: {xl4}, {x}, {bin(x)}, {Coordinates[2][0]}, y: {yl4}, {y}, {bin(y)}, {Coordinates[2][1]}")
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
    wrld = World()
    vwg = wg.WorldGen("PANZER", wrld)

    global saad
    saad = LoadedZone(vwg)

    saad.UpdateZone(alttest)
    print(saad.Zone)
    with open("var.txt", "w") as File:
        File.write(str(saad.Zone))

#testcoord: Coord = ((2,1), (0b0101, 0b1010), (14, 12))
alttest = ((2,1), (0b0000,0b0000), (13, 1))
#
#_an.cs.Offset(alttest, Offset=(0,0))
#_an.cs.Offset(alttest, Offset=(2,1))
#_an.cs.Offset(alttest, Offset=(-2,1))

if __name__ == '__main__':
    _test()
