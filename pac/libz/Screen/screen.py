"""
Screen handling etc
"""

import tkinter as tk
from PIL import Image, ImageTk
from os import path
import glob

from .. import FilePointer as fp

ORGWIDTH = 1920
ORGHEIGHT = 1080

root = tk.Tk()
root.title("Panzer")
root.geometry(f"{ORGWIDTH}x{ORGHEIGHT}")

SpriteKeys: list[str] = ["ply", "aply"]

class Textures:
    """Handles texture loading and updating,  
    And also handle scaling"""

    def __init__(self, CanvasHook:tk.Canvas, Key:str):
        self.Canvas = CanvasHook
        self.Key = Key
        self.frames = []

        files = glob.glob(path.join(fp.SPRITES, f"{Key}-*.png"))
        for f in files:
            self.frames.append(Image.open(f))

        self.frameslen = len(self.frames)

        self.frame = self.frames[0]
        self.Xscaling:float = len(self.frames[0][0])/12
        self.Yscaling:float = len(self.frames[0])/12

        self.framenum = 0

    def Next(self):
        if self.frameslen > 0:
            self.framenum = (self.framenum + 1) % self.frameslen
            self.frame = self.frames[self.framenum]
            self.Canvas.itemconfig(f"spr-{self.Key}", image=self.frame)
        return

def _test():
    pass

root.mainloop()