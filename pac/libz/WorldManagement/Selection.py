from typing import Literal

class LoadedZone():
    def __init__(self):
        self.Zone: list[list[list[list]]] = []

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