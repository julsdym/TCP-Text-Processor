# Step 1: Minimal Server (starter)
import socket

PORT = 50007

s = socket.socket(socket.AF_INET, socket.SOCK_STREAM)
# TODO: allow quick restarts with SO_REUSEADDR
s.setsockopt(socket.SOL_SOCKET, socket.SO_REUSEADDR, 1)
# TODO: bind to all interfaces on PORT
s.bind(("",PORT))
# TODO: listen with backlog 1
s.listen(1)
print("[S] listening on", s.getsockname())

conn, addr = s.accept()
print("[S] accepted connection from", addr)
# TODO: send greeting to client
conn.sendall(b"Hello, client! Welcome to the server.")

conn.close()
s.close()
