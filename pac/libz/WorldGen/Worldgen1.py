"""The second world gen made, also intended to be the primary world gen, this is intended to be updated.  
If you wish for non bugged/not changing world gen in your world, you would need to implement permanent worldgen manually.  
Which isn't too hard, since the entire code is made quite dynamically, but you would need to manually patch it though!"""

import random as rnd
from .. import CommonTranslator as ct
from ..WorldManagement import World

class WorldGen:
    def __init__(self, seed:str, WorldHook:World):
        self.seed = seed
        self.wrld = WorldHook