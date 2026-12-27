import sys
import socket as sock
import selectors
import types

sel = selectors.DefaultSelector()

def accept_wrapper(socke:sock.socket):
    conn, addr = socke.accept()
    print(f"Accepted connection from {addr}")
    conn.setblocking(False)
    data = types.SimpleNamespace(addr=addr, inb=b"", outb=b"")
    sel.register(conn, selectors.EVENT_READ, data=data)

def service_connection(key, mask):
    socke = key.fileobj
    data = key.data
    if mask & selectors.EVENT_READ:
        try:
            recv_data = socke.recv(1024)
        except BlockingIOError:
            return
        
        if recv_data:
            data.outb += recv_data
            sel.modify(socke, selectors.EVENT_READ | selectors.EVENT_WRITE, data=data)
        else:
            print(f"Closing connection to {data.addr}")
            sel.unregister(socke)
            socke.close()
            return

    if mask & selectors.EVENT_WRITE:
        if data.outb:
            print(f"Echoing {data.outb!r} to {data.addr}")
            try:
                sent = socke.send(data.outb)
                data.outb = data.outb[sent:]
            except BlockingIOError:
                return

        if not data.outb:
            sel.modify(socke, selectors.EVENT_READ, data=data)

host, port = sys.argv[1], int(sys.argv[2])
lsock = sock.socket(sock.AF_INET, sock.SOCK_STREAM)
lsock.bind((host, port))
lsock.listen()
print(f"Listener: {(host, port)}")
lsock.setblocking(False)
sel.register(lsock, selectors.EVENT_READ, data=None)

try:
    while True:
        events = sel.select(timeout=None)
        for key, mask in events:
            if key.data == None:
                accept_wrapper(key.fileobj)
            else:
                service_connection(key, mask)
except KeyboardInterrupt:
    print("Server shutting down")
finally:
    sel.close()