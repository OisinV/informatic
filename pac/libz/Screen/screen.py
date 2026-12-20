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

SpriteKeys: list[str] = ["ply", "aply"]
CanvasImages = []

class Textures:
    """Handles texture loading and updating,  
    And also handle scaling"""

    def __init__(self, Key:str):
        self.Key = Key
        self.frames:list[Image.Image] = []

        files = sorted(glob.glob(path.join(fp.SPRITES, f"{Key}-*.png")))
        for f in files:
            self.frames.append(Image.open(f))

        self.frameslen = len(self.frames)
        self.rframe = self.frames[0].resize((round(root.winfo_width()/ORGWIDTH*80), round(root.winfo_height()/ORGHEIGHT*80)))
        self.frame = ImageTk.PhotoImage(self.rframe)

        self.framenum = 0

    def Next(self):
        if self.frameslen > 0:
            self.framenum = (self.framenum + 1) % self.frameslen
            self.rframe = self.frames[self.framenum].resize((round(root.winfo_width()/ORGWIDTH*80), round(root.winfo_height()/ORGHEIGHT*80)))
            self.frame = ImageTk.PhotoImage(self.rframe)
            canvas.itemconfig(f"spr-{self.Key}", image=self.frame)
        return

class HandleTexture:
    SpriteLoaded: dict[str, Textures] = {}

    def load():
        for key in SpriteKeys:
            HandleTexture.SpriteLoaded[key] = Textures(key)

    def update():
        canvas.config(width=root.winfo_width, height=root.winfo_height)
        for v in HandleTexture.SpriteLoaded.values():
            v.Next()

def _test():
    def _loop():
        HandleTexture.update()
        root.after(1000, _loop)

    HandleTexture.load()

    for i, v in enumerate(HandleTexture.SpriteLoaded.items()):
        CanvasImages.append(canvas.create_image(80*i, 0, image=v[1].frame, tags=(f"spr-{v[0]}")))

    _loop()

if __name__ == '__main__':
    _test()

root.mainloop()