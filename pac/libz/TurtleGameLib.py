import turtle
import json
from pynput import keyboard

class ScreenRegulator:

    def ResetScreen(self):
        turtle.screensize()

    def SetMiddtoPlayer(self):
        pass

class FileInterpetter:
    """Read/Write to file types such as Json or even to sql DBs (if added)."""
    def LoadJsonFile(self, path:str):
        with open(path, "r") as file:
            data = json.load(file)

        return data

    def WriteJsonFile(self, path:str, data:object):
        with open(path, "w") as file:
            json.dump(data, file)

class KeyInterrpetter:
    def __init__(self):
        self.Keys: dict[str, None|object] = {}
        self.ActionList = []

    def AddKey(self, Key:str, Fun:object|None):
        if Fun != None:
            self.Keys[Key] = Fun
        else:
            del self.Keys[Key]

    def ResetKeys(self):
        self.Keys.clear()

    def PressRegister(self, key):
        self.ActionList.append(str(key.char))

    def ActOnList(self):
        for Key in self.ActionList:
            for RegKey, RegFun in self.Keys.items():
                if Key == RegKey:
                    RegFun()

class Game:
    def __init__(self):
        listener = keyboard.Listener(on_press=self.KeyInterrpetter.PressRegister)#, on_release=self.KeyInterrpetter.ReleaseInterpetter) # ib_press and on_release are defs, so enter a var
        listener.start()
        self.flag = False

        # Setting Storage (read from file)
        self.SettingsFile = FileInterpetter.LoadJsonFile("./storage/settings.json")

        self.ScreenWidth = self.SettingsFile["ScreenWidth"] # Use these 2 + turtle.shapemode for equal sight for all players
        self.ScreenLength = self.SettingsFile["ScreenLength"]

    def GameLoopTick(self):
        
        def _TickAction():
            pass

        try:
        
            try:
                _TickAction()
        
            except Exception as e:
                print(f"""Reattempt in order to get slightly new values
                Exception raised: {e}""")
        
                _TickAction()
        
        except Exception as e:
            print(f"""Reattempt in order to get slightly new values
            Exception raised: {e}""")
        
            self.flag = True
        
            turtle.ontimer(self.GameLoopTick, 50)

        else:

            self.flag = False
    
    class CoordinateTranslator:
        """Translates inputted x coordinate to selected node (chunk0 = 0, chunk1 = 1, chunk2 = 2, region0 = 3, region1 = 4), which outputs a usable coordinate tupple."""

        # chunk0 = 0, chunk1 = 1, chunk2 = 2, region0/chunk3 = 3, region1/chunk4 = 4
        def InterpetCoordinatesToHigherNode(self, x:int, y:int):
            hnode = (x // 4, y // 4)
            return hnode # the value of current node level + 1's coords

        def InterpetCoordinatesToLowerNode(self, x:int, y:int):
            lnode = (int(x * 4), int(y * 4))
            return lnode

        def GoHigherNode(self, x:int, y:int, CurrentNode:int, ResultNode:int):
            DeltaNode = ResultNode - CurrentNode

            if DeltaNode < 0:
                raise ValueError("GoHigherNode is intended to have ResultNode larger than CurrentNode.")

            rx = x
            ry = y

            for _ in range(DeltaNode):
                rx, ry = self.InterpetCoordinatesToHigherNode(rx, ry)

            return (rx, ry)

        def GoLowerNode(self, x:int, y:int, CurrentNode:int, ResultNode:int):
            DeltaNode = CurrentNode - ResultNode

            if DeltaNode < 0:
                raise ValueError("GoLowerNode is intended to have CurrentNode larger than LargerNode.")

            rx = x
            ry = y

            for _ in range(DeltaNode):
                rx, ry = self.InterpetCoordinatesToLowerNode(rx, ry)

            return (rx, ry)

        def DetectLorHNode(self, x:int, y:int, CurrentNode:int, ResultNode:int):
            """Instead of knowing up or down, it detects if lower node, or higher node, a safety on it"""
            DeltaNode = ResultNode - CurrentNode

            rx = x
            ry = y

            if DeltaNode < 0:
                for _ in range(abs(DeltaNode)):
                    rx, ry = self.InterpetCoordinatesToLowerNode(rx, ry)
            elif DeltaNode > 0:
                for _ in range(DeltaNode):
                    rx, ry = self.InterpetCoordinatesToHigherNode(rx, ry)
            else:
                print(f"Detect low or high either reached equal or reached unknown (possible issue): Delta = {DeltaNode}, Current = {CurrentNode}, ResultNode = {ResultNode}")

            return (rx, ry)

    class StartMenu:
        pass

# calculation = chunk coord - player coord (sets the chunk in the middle of the word)
# then +x = right of chunk, -x left of chunk, +y = above chunk, -y = under chunk
#
#
#