import socket as sock

HOST = "127.0.0.1"
PORT = 9043

with sock.socket(sock.AF_INET, sock.SOCK_STREAM) as s:
    s.connect((HOST, PORT))
    s.sendall(b"Hello, world")
    data = s.recv(1024)

print(f"Reveived {data!r}")