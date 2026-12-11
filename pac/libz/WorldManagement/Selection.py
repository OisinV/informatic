from typing import Literal, Any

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

class LoadedZone():
    def __init__(self):
        self.Zone: list[list[list[list]]] = []
        # example: self.Zone[X][Y][x][y]
        # Where X and Y are coords of the chunk, x and y are coords inside chunk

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

def temp(xplus: int, yplus:int, cor:Coordl0|Coord):
    print("\nStart\n")

    x = (cor[1][0] + xplus) & 0b1111
    xl4 = (((xplus + cor[1][0]) - x) // 32) + cor[0][0]

    y = (cor[1][1] + yplus) & 0b1111
    yl4 = (((yplus + cor[1][1]) - y) // 32) + cor[0][1]

    print(f"x: {bin(x)}, {x}, {bin(xl4)}, {xl4}, y: {bin(y)}, {y}, {bin(yl4)}, {yl4}")

    print("\nEnd\n")

    return

cs = ChunkSelector

testcoord: Coord = ((2,1), (0b0101, 0b1010), (14, 12))
alttest = ((2,1), (0b0000,0b0000), (13, 1))

cs.Offset(alttest, Offset=(0,0))
cs.Offset(alttest, Offset=(2,1))
cs.Offset(alttest, Offset=(-2,1))