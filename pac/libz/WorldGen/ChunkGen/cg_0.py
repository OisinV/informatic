"""The first worldgen implemented, also my first world/maze gen ever!"""
version = "0.0.0a"
worldgen = "0"
Tile = 30

import random as rnd

# Tile meanings:
# 0 = not yet genned
# 1 = wall
# 2 = path
# This is all for now, this is a test version of worldgen

class MazeT0:
    """Make the maze which is contained by the chunk"""
    def __init__(self, seed:str):
        self.rnd = rnd.Random(seed)

        # Create the maze
        self.Maze: list[list[str]] = [["1" for _ in range(18)] for _ in range(18)]

    def RandomOrigin(self):
        cor = (self.rnd.randint(1, 16), self.rnd.randint(1, 16))
        # range chunk = 15, added extra 1 on all sides for world gen purposes

        return cor

    def Tunnel(self):
        cor = self.RandomOrigin()
        MaxTR = 30 + self.rnd.randint(-23, 15)

        self.Maze[cor[0]][cor[1]] = "2"

        for i in range(MaxTR):

            direction = self.rnd.randint(1,4)

            DeltaCorDirection = {
                # random direction interger: (dx, dy)
                1: (0, 1), # up
                2: (1, 0), # right
                3: (0, -1), # down
                4: (-1, 0) # left
            }

            if cor[1] == 17:
                DeltaCorDirection[1] = (0, -1) # Check if near edge of bottom
            elif cor[1] == 0:
                DeltaCorDirection[3] = (0, 1) # Check if near edge of top

            if cor[0] == 17:
                DeltaCorDirection[4] = (1, 0) # Check if near edge of right
            elif cor[0] == 0:
                DeltaCorDirection[2] = (-1, 0) # Check if near edge of left
            # ^^^ The "no you don't" code

            dcor = DeltaCorDirection[direction]

            cor = cor[0] + dcor[0], cor[1] + dcor[1]

            if cor[1] > 17:
                cor[1] = (17, cor[0])
            elif cor[1] < 0:
                cor[1] = (0, cor[0])

            if cor[0] > 17:
                cor = (17, cor[1])
            elif cor[0] < 0:
                cor[0] = (0, cor[1])

            print(cor)
            if not self.Maze[cor[0]][cor[1]] in ["0", "1"]:
                if self.rnd.randint(1, 4) == 4:
                    break

            self.Maze[cor[0]][cor[1]] = "2"
