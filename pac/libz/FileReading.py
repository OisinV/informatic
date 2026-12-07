import json

class FileInterpetter:
    """Read/Write to file types such as Json or even to sql DBs (if added)."""
    def LoadJsonFile(self, path:str):
        with open(path, "r") as file:
            data = json.load(file)

        return data

    def WriteJsonFile(self, path:str, data:object):
        with open(path, "w") as file:
            json.dump(data, file)
