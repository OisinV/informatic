import sys
import socket as sock
import selectors

def accept_wrapper():
    pass

class server:
    def __init__(self, host:tuple[str, int, bool]): # host = (ip, port, useipv6)
        self.sel = selectors.DefaultSelector()
        self.host = host[0]
        self.port = host[1]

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
                        client()
                    else:
                        service_connection
        except KeyboardInterrupt:
            pass
        finally:
            pass

class client:
    def __init__(self):
        pass