import sys
import socket as sock
import selectors
import types
import ast

import sqlite3 as sql
from . import FilePointer as fp
from os import path

sett = sql.connect(fp.SAVES, )

player = {}

queue = []

def move_right():
    pass

def accept_wrapper(socke:sock.socket, sel:selectors.DefaultSelector):
    conn, addr = socke.accept()
    print(f"[INFO] Connection from {addr}")
    conn.setblocking(False)
    data = types.SimpleNamespace(addr=addr, inb=b"", outb=b"")
    sel.register(conn, selectors.EVENT_READ, data=data)

def service_read(key:selectors.SelectorKey, mask:int, sel:selectors.DefaultSelector):
    socke:sock.socket = key.fileobj
    data = key.data
    if mask & selectors.EVENT_READ:
        try:
            recv_data = socke.recv(1024)
        except BlockingIOError:
            return

        if recv_data:
            length_data = int(recv_data[:4])
            data.inb += recv_data[4:]
            if len(data.inb) == length_data:
                _object = False
                _tuple = False
                _tupbuffer = ""
                act = ''
                tupinf = ()
                for c in data.inb:
                    if c == '|':
                        if _object:
                            r = ast.literal_eval(_tupbuffer)
                            queue.append((act, *r,))
                            _object = False
                            _tuple = False
                        else:
                            _object = True
                    elif _object and c == '(':
                        _tuple = True
                    else:
                        if _tuple:
                            _tupbuffer += c
                        elif _object:
                            act += c
        else:
            print(f"Connection closing with {data.addr}")
            sel.unregister(socke)
            socke.close()
            return

def service_write(key:selectors.SelectorKey, mask:int, sel:selectors.DefaultSelector, outb:str):
    socke:sock.socket = key.fileobj
    data:types.SimpleNamespace = key.data
    sel.modify(socke, selectors.EVENT_READ|selectors.EVENT_WRITE, data=data)

    data.outb += outb

    if mask & selectors.EVENT_WRITE:
        while data.outb:
            try:
                sent = socke.send(data.outb)
                data.outb = data.outb[sent:]
            except BlockingIOError:
                return
    sel.modify(socke, selectors.EVENT_READ, data=data)

class server:
    def __init__(self, host:tuple[str, int, bool]): # host = (ip, port, useipv6)
        self.sel = selectors.DefaultSelector()

        self.host = host[0]
        self.port = host[1]
        self.ipv6 = host[2]

        if host[2]:
            self.PROT = sock.AF_INET6
        else:
            self.PROT = sock.AF_INET

        lsock = sock.socket(self.PROT, sock.SOCK_STREAM)
        lsock.bind((self.host, self.port))
        lsock.listen()
        lsock.setblocking(False)

        self.sel.register(lsock, selectors.EVENT_READ, data=None)

    def Start(self):
        try:
            while True:
                events = self.sel.select(timeout=7)
                for key, mask in events:
                    if key.data == None:
                        accept_wrapper(key.fileobj, self.sel)
                    else:
                        service_read(key, mask, self.sel)
        except KeyboardInterrupt:
            pass
        finally:
            for key in list(self.sel.get_map().values()):
                self.sel.unregister(key.fileobj)
                key.fileobj.close()

            self.sel.close()

def action_register(obj, *data):
    if obj == "0x00":
        """data only contains player"""
        move_right(data[1])