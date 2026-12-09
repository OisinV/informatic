class DontException(Exception):
    pass

def Dont():
    raise DontException("Don't all import this, just don't")

__all__ = []

from . import cg_0 as cg0
