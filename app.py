"""A tiny web app that always works. Used to test a successful deployment."""

import signal
import sys
from http.server import BaseHTTPRequestHandler, ThreadingHTTPServer

VERSION = "Version 2"
COLOUR = "#15803d"  # green
PORT = 8000

PAGE = f"""<!doctype html>
<html lang="en">
  <head><meta charset="utf-8"><title>{VERSION}</title></head>
  <body style="background:{COLOUR}; color:white; font-family:sans-serif; text-align:center; padding-top:20vh">
    <h1>{VERSION}</h1>
    <p>Deployed by LightDeploy</p>
  </body>
</html>
"""


class Handler(BaseHTTPRequestHandler):
    def do_GET(self):
        body = PAGE.encode("utf-8")
        self.send_response(200)
        self.send_header("Content-Type", "text/html; charset=utf-8")
        self.send_header("Content-Length", str(len(body)))
        self.end_headers()
        self.wfile.write(body)

    def log_message(self, format, *args):
        # Python calls this once per request. These lines are the app's logs.
        print(f"[{VERSION}] {format % args}")


def stop(signum, frame):
    # Docker sends SIGTERM to ask an app to stop. Exiting here makes it quick.
    print("Stopping")
    sys.exit(0)


def main():
    signal.signal(signal.SIGTERM, stop)
    # 0.0.0.0 means "accept connections from outside this container".
    server = ThreadingHTTPServer(("0.0.0.0", PORT), Handler)
    print(f"{VERSION} listening on port {PORT}")
    server.serve_forever()


if __name__ == "__main__":
    main()
