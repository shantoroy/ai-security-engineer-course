"""Video 8.6: a local server that asks who's knocking.

python guard.py           starts it, sends seven requests, and prints the answers
python guard.py serve     keeps it running on 127.0.0.1:8001, and prints the curl commands from the video
"""
import hmac
import http.client
import json
import secrets
import sys
import threading
from http.server import BaseHTTPRequestHandler, ThreadingHTTPServer

PORT = 8001
PAGES = {"http://localhost:3000"}
HOSTS = {f"localhost:{PORT}", f"127.0.0.1:{PORT}"}
TOKEN = secrets.token_urlsafe(32)          # a new secret for each start


def good_token(headers):
    return hmac.compare_digest((headers.get("Authorization") or "").encode(), f"Bearer {TOKEN}".encode())


def guard(headers):
    if headers.get("Host") not in HOSTS:
        return 421                         # DNS rebinding shows its real name here
    origin = headers.get("Origin")
    if origin is not None and origin not in PAGES:
        return 403
    if not good_token(headers):
        return 401
    return 200


class Server(BaseHTTPRequestHandler):
    def do_POST(self):
        status = guard(self.headers)       # before the message is read
        self.send_response(status)
        self.send_header("Content-Length", "0")
        self.send_header("Connection", "close")
        self.end_headers()

    def log_message(self, *args):
        pass


def ask(port=PORT, **headers):
    c = http.client.HTTPConnection("127.0.0.1", port, timeout=5)
    c.request("POST", "/mcp", b"{}", {k: v for k, v in headers.items() if v})
    return c.getresponse().status


if __name__ == "__main__":
    server = ThreadingHTTPServer(("127.0.0.1", PORT), Server)      # only this computer, never 0.0.0.0
    if sys.argv[1:] == ["serve"]:
        show, url = "curl -s -o /dev/null -w '%{http_code}\\n' -d @list.json", f"localhost:{PORT}/mcp"
        print(f"Try these in a second terminal:\n\nTOKEN='Authorization: Bearer {TOKEN}'\n{show} {url}")
        print(f'{show} -H "Origin: https://cake-recipes.test" -H "$TOKEN" {url}\n{show} -H "Origin: http://localhost:3000" -H "$TOKEN" {url}\n')
        try:
            server.serve_forever()
        except KeyboardInterrupt:
            sys.exit()
    threading.Thread(target=server.serve_forever, daemon=True).start()
    me = {"Authorization": f"Bearer {TOKEN}"}
    print("no token                       ", ask())
    print("a program with the token       ", ask(**me))
    print("our own page, with the token   ", ask(Origin="http://localhost:3000", **me))
    print("our own page, no token         ", ask(Origin="http://localhost:3000"))
    print("the recipe page                ", ask(Origin="https://cake-recipes.test", **me))
    print("localhost.evil.test            ", ask(Origin="http://localhost.evil.test", **me))
    print("rebinding: Host is evil.test   ", ask(Host=f"evil.test:{PORT}", **me))
