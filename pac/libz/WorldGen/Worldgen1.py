"""The second world gen made, also intended to be the primary world gen, this is intended to be updated.  
If you wish for non bugged/not changing world gen in your world, you would need to implement permanent worldgen manually.  
Which isn't too hard, since the entire code is made quite dynamically, but you would need to manually patch it though!"""

import random as rnd
from .. import CommonTranslator as ct
from ..WorldManagement import World

class WorldGen:
    def start(seed:int, cor:tuple[tuple[int, int], tuple[int, int]]):
        useed = seed + cor[0][0] + cor[0][1] + cor[1][0] + cor[1][1]
        rand = rnd.Random(useed)
        Maze = [[["0", ""] for _ in range(18)] for _ in range(18)]
        # 0 = Not genned
        # 1 = Wall
        # 2 = Path

        outorigin:list[tuple[int,int]] = []
        for _ in range(rand.randint(18, 36)): # 24 is chosen rough
            d = rand.randint(0, 3)
            if d == 0:
                outorigin.append((0, rand.randint(0, 17)))
            elif d == 1:
                outorigin.append((17, rand.randint(0, 17)))
            elif d == 2:
                outorigin.append((rand.randint(0, 17), 0))
            elif d == 3:
                outorigin.append((rand.randint(0, 17), 17))

        inorigin = []
        for _ in range(rand.randint(60, 140)): # 80 is chosen rough
            inorigin.append((rand.randint(1, 16), rand.randint(1, 16)))
        originlist = inorigin + outorigin

        for o in originlist:
            Maze = ChunkGen.tunnel(rand, o, Maze)

        rMaze = [[Maze[x][y] for x in range(1, 17)] for y in range(1, 17)]
        return rMaze

class ChunkGen:
    def tunnel(rand:rnd.Random, origin:tuple, chunk:list[list]):
        norigin = origin
        for _ in range(rand.randint(7, 30)):
            direc = [
                (0, 1),
                (0, -1),
                (1, 0),
                (-1, 0)
            ]

            if norigin[0] == 0: #left
                direc.pop(3)
            elif norigin[1] == 17: #right
                direc.pop(2)

            if norigin[1] == 0: #up
                direc.pop(1)
            elif norigin[1] == 17: #down
                direc.pop(0)

            randir = rand.randint(0, len(direc)-1)
            deltadirec = direc[randir]

            norigin = (norigin[0] + deltadirec[0], norigin[1] + deltadirec[1])
            CNOrigin = chunk[norigin[0]][norigin[1]][0]
            if CNOrigin == "2" and rand.randint(0, 2) == 0:
                break
            elif CNOrigin in ["0", "1"]:
                chunk[norigin[0]][norigin[1]][0] = "2"
        return chunk