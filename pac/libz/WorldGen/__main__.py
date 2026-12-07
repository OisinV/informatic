"""FOR TEST PURPOSES ONLY!!! USING CAN BREAK YOUR SYSTEM"""

import sys
import tkinter as tk
from . import Worldgen0 as wg

if sys.argv[0].endswith("__main__.py"):
    sys.argv[0] = "python -m WorldGen"
    testMaze = wg.MazeHKill('iuOUHF89t9hfewfuoi349rHhuriuiohrihihi8989543982')
    print(testMaze.RandomOrigin())
