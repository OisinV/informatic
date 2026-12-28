import importlib

def load(ver:int):
    return importlib.import_module(f".worldgen{ver}", __name__)