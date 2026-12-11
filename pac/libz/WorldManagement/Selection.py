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

def _test():
    testPlayer: tuple[
        tuple[int,int], # l4
        tuple[Literal[0,1],Literal[0,1]], # l3
        tuple[Literal[0,1],Literal[0,1]], # l2
        tuple[Literal[0,1],Literal[0,1]], # l1
        tuple[Literal[0,1],Literal[0,1]], # l0
        tuple[int,int] # chunk
        ] = ((2,1), (0,1), (1,0), (0, 1), (1, 0), (14, 12))
    # l4: (x,y) l3: (x,y) l2: (x,y) l1: (x,y) l0: (x,y) chunk: (x,y)
    # l4: max infinite, l3: literal 0 or 1 xy, l2: literal 0 or 1 xy, l1: literal 0 or 1 xy, l0: literal 0 or 1 xy, chunk: 0,16 xy

def temp(xplus: int, yplus:int, cor:Coordl0|Coord):
    print("\nStart\n")

    x = (cor[1][0] + xplus) & 0b1111
    xl4 = (((xplus + cor[1][0]) - x) // 32) + cor[0][0]

    y = (cor[1][1] + yplus) & 0b1111
    yl4 = (((yplus + cor[1][1]) - y) // 32) + cor[0][1]

    print(f"x: {bin(x)}, {x}, {bin(xl4)}, {xl4}, y: {bin(y)}, {y}, {bin(yl4)}, {yl4}")

    print("\nEnd\n")

    return

testcoord: Coord = ((2,1), (0b0101, 0b1010), (14, 12))

temp(0, 0, testcoord)
temp(0, 1, testcoord)
temp(0, 32, testcoord)

((2,1), (0b0000,0b0000), (13, 1))