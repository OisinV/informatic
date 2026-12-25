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

canvas = tk.Canvas(root, width=ORGWIDTH, height=ORGHEIGHT)
canvas.pack()
canvas.config(bg="black")

SpriteKeys: list[str] = ["ply", "aply"]
CanvasImages = []

class Textures:
    """Handles texture loading and updating,  
    And also handle scaling"""

    def __init__(self, Key:str):
        self.Key = Key
        self.frames:list[Image.Image] = []
        self.tkframes:list[tk.PhotoImage] = []

        files = sorted(glob.glob(path.join(fp.SPRITES, f"{Key}-*.png")))
        for f in files:
            self.frames.append(Image.open(f))

        self.frameslen = len(self.frames)
        for fram in self.frames:
            self.tkframes.append(ImageTk.PhotoImage(fram.resize((80, 80), 0)))

        self.framenum = 0
        self.frame = self.tkframes[0]

    def Next(self):
        if self.frameslen > 0:
            self.framenum = (self.framenum + 1) % self.frameslen
            self.frame = self.tkframes[self.framenum]
            canvas.itemconfig(f"spr-{self.Key}", image=self.frame)
        return

    def Resize(self):
        # if we take optional argument of root.winfo_width()/ORGWIDTH and root.winfo_height()/ORGHEIGHT we can optimise code by only having to *80 those 2
        # saving a few calculations, but gonna add this later prob
        for i, fram in enumerate(self.frames):
            width = root.winfo_width()/ORGWIDTH
            height = root.winfo_height()/ORGHEIGHT
            standardized = ((width + height)/2)*80
            self.tkframes[i] = ImageTk.PhotoImage(fram.resize((round(standardized), round(standardized)), 0))
        self.frame = self.tkframes[self.framenum]
        canvas.itemconfig(f"spr-{self.Key}", image=self.frame, anchor="nw")

class HandleTexture:
    SpriteLoaded: dict[str, Textures] = {}

    def load():
        for key in SpriteKeys:
            HandleTexture.SpriteLoaded[key] = Textures(key)

    def update():
        for v in HandleTexture.SpriteLoaded.values():
            v.Next()

    def resize(event):
        canvas.config(width=root.winfo_width(), height=root.winfo_height())
        for v in HandleTexture.SpriteLoaded.values():
            v.Resize()

root.bind("<Configure>", HandleTexture.resize)



def _test():
    def _loop():
        HandleTexture.update()
        root.after(1000, _loop)

    HandleTexture.load()

    for i, v in enumerate(HandleTexture.SpriteLoaded.items()):
        CanvasImages.append(canvas.create_image(80*i, 0, image=v[1].frame, tags=(f"spr-{v[0]}"), anchor="nw"))

    root.after(1000, _loop)

root.mainloop()