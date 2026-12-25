import sys
import socket as sock
import selectors
import types

sel = selectors.DefaultSelector()
messages = [b"Message 1 from client.", b"Message 2 from client."]

def start_connections(host, port, num_conns):
    server_addr = (host, port)
    for i in range(0, num_conns):
        connid = i + 1
        print(f"Starting connection {connid} to {server_addr}")
        socke = sock.socket(sock.AF_INET, sock.SOCK_STREAM)
        socke.setblocking(False)
        socke.connect_ex(server_addr)
        events = selectors.EVENT_READ | selectors.EVENT_WRITE
        data = types.SimpleNamespace(
            connid=connid,
            msg_total=sum(len(m) for m in messages),
            recv_total=0,
            messages=messages.copy(),
            outb=b"",
            connecting=True
        )
        sel.register(socke, events, data=data)

def service_connection(key, mask):
    socke: sock.socket = key.fileobj
    data = key.data

    if data.connecting and mask & selectors.EVENT_WRITE:
        err = socke.getsockopt(sock.SOL_SOCKET, sock.SO_ERROR)

        if err:
            print(f"Connection {data.connid} failed: {err}")
            sel.unregister(socke)
            socke.close()
            return
        
        data.connecting = False

    if mask & selectors.EVENT_READ:
        try:
            recv_data = socke.recv(1024)
        except BlockingIOError:
            recv_data = None

        if recv_data:
            print(f"From {data.connid} received {recv_data!r}")

            data.recv_total += len(recv_data)

            if data.recv_total >= data.msg_total:
                print(f"Closing connection {data.connid}")
                sel.unregister(socke)
                socke.close()
                return
        elif recv_data == b"":
            print(f"Server closed connection {data.connid}")
            sel.unregister(socke)
            socke.close()
            return

    if mask & selectors.EVENT_WRITE and not data.connecting:
        if not data.outb and data.messages:
            data.outb = data.messages.pop(0)

        if data.outb:
            print(f"To {data.connid} sending {data.outb!r}")
            try:
                sent = socke.send(data.outb)
                data.outb = data.outb[sent:]
            except BlockingIOError:
                pass

        events = selectors.EVENT_READ

        if data.outb or data.messages:
            events |= selectors.EVENT_WRITE

        sel.modify(socke, events, data=data)

if len(sys.argv) != 4:
    print(f"Usage: {sys.argv[0]} <host> <port> <num_connections>")
    sys.exit(1)

host = sys.argv[1]
port = int(sys.argv[2])
num_conns = int(sys.argv[3])

start_connections(host, port, num_conns)

try:
    while sel.get_map():

        events = sel.select(timeout=None)

        for key, mask in events:
            service_connection(key, mask)
except KeyboardInterrupt:
    print("Client shutting down")

finally:
    for key in list(sel.get_map().values()):
        sel.unregister(key.fileobj)
        key.fileobj.close()

    sel.close()