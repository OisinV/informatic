"""This is where to point to store the world, or access it, this will also include the translation layer for the save to sql  
SERVER NOTE: THIS IS ONLY FOR SERVER, CLIENT SHOULD NOT BE ABLE TO ACCESS THIS, ONLY SERVER CAN TELL THE WORLD TO THE CLIENT!"""

type WorldSave = dict[int, dict[int,
                                dict[int, dict[int,
                                               dict[int, dict[int,
                                                              dict[int, dict[int,
                                                                             dict[int, dict[int,
                                                                                            list[list[str]]]]]]]]]]
]]

class World():
    def __init__(self):
        self.world = {}