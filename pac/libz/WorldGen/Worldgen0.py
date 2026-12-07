import random as rnd

class MazeHKill:
    """Make the maze which is contained by the chunk"""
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
        self.cor = (rnd.randint(0, 16), rnd.randint(0, 16))
