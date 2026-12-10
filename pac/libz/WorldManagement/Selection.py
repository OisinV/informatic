from typing import Literal, Any

type chunk = list[list[str, Any]]
type Coord = tuple[
        tuple[int,int], # l4
        tuple[Literal[0,1],Literal[0,1]], # l3
        tuple[Literal[0,1],Literal[0,1]], # l2
        tuple[Literal[0,1],Literal[0,1]], # l1
        tuple[Literal[0,1],Literal[0,1]], # l0
        tuple[int,int] # chunk
        ]
type Coordl0 = tuple[
        tuple[int,int], # l4
        tuple[Literal[0,1],Literal[0,1]], # l3
        tuple[Literal[0,1],Literal[0,1]], # l2
        tuple[Literal[0,1],Literal[0,1]], # l1
        tuple[Literal[0,1],Literal[0,1]], # l0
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

    slist = []

    for i in range(1, 6, 1):
        tx = xplus + cor[-i][0]
        sx = tx % 2
        xplus = tx//2

        ty = yplus + cor[-i][1]
        sy = ty%2
        yplus = ty//2

        scor = (i, sx, sy)
        slist.append(scor)

        print(f"i: {i}, x: {tx}, {sx}, {xplus}, y: {ty}, {sy}, {yplus}")

    print(slist)
    print("\nEnd\n")

    return
    #print(f"\n000\n")
    #tlist: list[tuple[int,int]] = []
    #for i in range(0, 5, 1):
    #    c = 2**(4 - i)
#
    #    bx = xplus + (cor[i][0]*c)
    #    tx = bx//c
    #    xplus = bx - (tx * c)
#
    #    by = yplus + (cor[i][1]*c)
    #    ty = by//c
    #    yplus = by - (ty * c)
#
    #    tcor = (tx, ty)
    #    tlist.append(tcor)
#
    #    print(f"y: {ty}, {by}, {yplus}, x: {tx}, {bx}, {xplus}")
#
    #print(tlist)
    #coord = (tlist[0], tlist[1], tlist[2], tlist[3], tlist[4])
    #print(f"\n111\n")
    #return coord

testcoord: Coord = ((2,1), (0,1), (1,0), (0,1), (1,0), (14, 12))

temp(0, 0, testcoord)
temp(0, 1, testcoord)