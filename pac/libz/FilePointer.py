from os import path

#.
GROOT = path.dirname(path.dirname(path.abspath(__file__)))

##
STORAGE = path.join(GROOT, "storage")

###
SAVES = path.join(STORAGE, "Saves")
GAMESET = path.join(STORAGE, "Game")

##
LIBZ = path.join(GROOT, "libz")



##
ASSETS = path.join(GROOT, "Assets")

###
SPRITES = path.join(ASSETS, "Sprites")
