import os
from http.server import BaseHTTPRequestHandler, ThreadingHTTPServer
from pathlib import Path
from urllib.parse import urlsplit


ROOT = Path(__file__).resolve().parent
PORT = int(os.environ.get("PORT", "8000"))


class PortfolioHandler(BaseHTTPRequestHandler):
    def do_GET(self):
        if urlsplit(self.path).path not in ("/", "/index.html", "/threefold-redesigned.html"):
            self.send_error(404)
            return

        content = (ROOT / "threefold-redesigned.html").read_bytes()
        self.send_response(200)
        self.send_header("Content-Type", "text/html; charset=utf-8")
        self.send_header("Content-Length", str(len(content)))
        self.end_headers()
        if self.command != "HEAD":
            self.wfile.write(content)

    def do_HEAD(self):
        self.do_GET()


if __name__ == "__main__":
    with ThreadingHTTPServer(("0.0.0.0", PORT), PortfolioHandler) as server:
        server.serve_forever()
