import random as rnd

class MazeHKill:
    """Make the maze which is contained by the chunk, using the Hunt and Kill method"""
    def __init__(self, seed:str):
        self.seed = seed

    # Create the maze 
    TempRow: list[str] = []
    Maze: list[list[str]] = []
    for _ in range(18):
        TempRow.append('0')
    for _ in range(18):
        Maze.append(TempRow)

    def RandomOrigin(self):
        rnd.seed(self.seed)
        cor = (rnd.randint(0, 17), rnd.randint(0, 17))
        # range chunk = 15, added extra 1 on all sides for world gen purposes

        return cor

    def Tunnel(self):
        cor = Self.RandomOrigin()
        
        while True:
            pass