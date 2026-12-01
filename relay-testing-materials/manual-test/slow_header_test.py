"""Send only part of the request headers, then wait."""
import socket
import sys
import time

port = int(sys.argv[1])
wait = float(sys.argv[2])

sock = socket.create_connection(("127.0.0.1", port))
sock.sendall(b"GET /api/relay/healthcheck/live/ HTTP/1.1\r\n")
print(f"Sent part of the headers. Waiting {wait} seconds...")
time.sleep(wait)

try:
    sock.sendall(b"Host: localhost\r\n\r\n")
    data = sock.recv(1024)
except OSError as e:
    data = b""
    print(f"Error: {type(e).__name__}")

if data:
    first_line = data.split(b"\r\n")[0].decode()
    print(f"Got a response: {first_line}")
    print("RESULT: connection was still open")
else:
    print("RESULT: Relay closed the connection")
