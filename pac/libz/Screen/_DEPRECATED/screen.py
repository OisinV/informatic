"""
Handles input, output, commiting and logic for the screen, it also creates the window and IO for user to program
"""

import tkinter as tk
from PIL import Image, ImageTk

StatSprites:dict = {"ply": (
    (0, 0, 0, 0, 1, 1, 1, 1, 0, 0, 0, 0),
    (0, 0, 1, 1, 1, 1, 1, 1, 1, 1, 0, 0),
    (0, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 0),
    (0, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 0),
    (1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1),
    (1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1),
    (1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1),
    (1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1),
    (0, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 0),
    (0, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 0),
    (0, 0, 1, 1, 1, 1, 1, 1, 1, 1, 0, 0),
    (0, 0, 0, 0, 1, 1, 1, 1, 0, 0, 0, 0)
)}
Asprites:dict = {"aply": (
    (
        (0, 0, 0, 0, 1, 1, 1, 1, 0, 0, 0, 0),
        (0, 0, 1, 1, 1, 1, 1, 1, 1, 1, 0, 0),
        (0, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 0),
        (0, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 0),
        (1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1),
        (1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1),
        (1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1),
        (1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1),
        (0, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 0),
        (0, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 0),
        (0, 0, 1, 1, 1, 1, 1, 1, 1, 1, 0, 0),
        (0, 0, 0, 0, 1, 1, 1, 1, 0, 0, 0, 0)
    ),
    (
        (0, 0, 0, 0, 1, 1, 1, 1, 0, 0, 0, 0),
        (0, 0, 1, 1, 1, 1, 1, 1, 1, 1, 0, 0),
        (0, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 0),
        (0, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 0),
        (1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1),
        (1, 1, 1, 1, 1, 1, 1, 1, 0, 1, 1, 1),
        (1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1),
        (1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1),
        (0, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 0),
        (0, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 0),
        (0, 0, 1, 1, 1, 1, 1, 1, 1, 1, 0, 0),
        (0, 0, 0, 0, 1, 1, 1, 1, 0, 0, 0, 0)
    ),
    (
        (0, 0, 0, 0, 1, 1, 1, 1, 0, 0, 0, 0),
        (0, 0, 1, 1, 1, 1, 1, 1, 1, 1, 0, 0),
        (0, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 0),
        (0, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 0),
        (1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1),
        (1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1),
        (1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1),
        (1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1),
        (0, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 0),
        (0, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 0),
        (0, 0, 1, 1, 1, 1, 1, 1, 0, 1, 0, 0),
        (0, 0, 0, 0, 1, 1, 1, 1, 0, 0, 0, 0)
    ),
)}

stdColourMapping = {
    1: (255, 255, 0, 1)
}

StatSpriteCol:dict = {
    "ply": ("Yellow", "Black")
}
AspriteCol:dict = {
    "aply": ("Yellow", "Black")
}

sprites: dict[str, tk.PhotoImage] = {}
images: dict[str, Image.Image] = {}

class Textures:
    def CreatePIpi(Map:list, Colors:tuple[str, ...]):
        return Textures.CreatePI(Map, Image.new(mode="RGBA", size=(len(Map[0]), len(Map))), Colors)

    def CreatePI(Map:list, sprite:Image.Image, Colors:tuple[str, ...]):
        height = len(Map)
        pixelmap = [(0, 0, 0, 0) for _ in range(len(Map[0])*height)]
        y = 0
        for row in Map:
            x = 0
            for cell in row:
                for num in stdColourMapping.keys():
                    if cell == num:
                        pixelmap[y+x] = (stdColourMapping[num])
                x += 1
            y += height

        sprite.putdata(pixelmap)
        return sprite

    def Load(Key:str, Colors:tuple[str, ...]):
        sprite = Textures.CreatePIpi(StatSprites[Key], Colors)
        sprites[Key] = ImageTk.PhotoImage(sprite)
        images[Key] = sprite
        return

    class Animations:
        def __init__(self, CanvasHook:tk.Canvas, Key:str, Colors:tuple[str, ...]):
            self.Canvas = CanvasHook
            self.Key = Key
            self.frame = 0
            self.ASprite = Asprites[Key]
            self.colors = Colors
            self.Photos = [
                Textures.CreatePI(self.ASprite[f],
                                  Image.new(mode="RGBA",
                                            size=(len(self.ASprite[0][0]),
                                                  len(self.ASprite[0]))),
                                            Colors)
                                    for f in range(len(self.ASprite))]

            self.Photo = ImageTk.PhotoImage(self.Photos[0])
            sprites[Key] = self.Photo

        def Next(self):
            # Needs to get the photo to change it and not replace it
            self.frame = (self.frame + 1) % len(self.ASprite)
            self.Photo = ImageTk.PhotoImage(self.Photos[self.frame])
            self.Canvas.itemconfig(self.Key, image=self.Photo)

def _test():
    root = tk.Tk()
    root.title("Panzer")
    root.geometry("480x480")

    canvas = tk.Canvas(root, bg="white",
                       width=480, height=480)
    canvas.pack()
    
    def _update():
        for a in anis:
            a.Next()
        root.after(1000, _update)
    anis = []
    for k in StatSprites.keys():
        Textures.Load(k, StatSpriteCol[k])
    for k in Asprites.keys():
        anis.append(Textures.Animations(canvas, k, AspriteCol[k]))

    x = 0
    for k in sprites.keys():
        canvas.create_image(x, 0, image=sprites[k], tags=(k))
        x += 20
    root.after(1000, _update())

    root.mainloop()

_test()