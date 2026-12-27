def world_gen_ver(ver:int):
    if ver == 0:
        from . import Worldgen0
        return Worldgen0
    elif ver == 1:
        from . import Worldgen1
        return Worldgen1
    else:
        raise ImportError