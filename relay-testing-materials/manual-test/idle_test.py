"""Send two requests on one connection, with a pause in between."""
import http.client
import sys
import time

port = int(sys.argv[1])
wait = float(sys.argv[2])
path = "/api/relay/healthcheck/live/"

conn = http.client.HTTPConnection("127.0.0.1", port)
conn.request("GET", path)
resp = conn.getresponse()
print(f"1st request: {resp.status} {resp.read().decode()}")

print(f"Staying idle for {wait} seconds...")
time.sleep(wait)

try:
    conn.request("GET", path)
    resp = conn.getresponse()
    print(f"2nd request: {resp.status} {resp.read().decode()}")
    print("RESULT: connection was still open")
except Exception as e:
    print(f"2nd request failed: {type(e).__name__}")
    print("RESULT: Relay closed the idle connection")
