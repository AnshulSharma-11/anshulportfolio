from http.server import BaseHTTPRequestHandler
from pathlib import Path
from urllib.parse import urlsplit


PAGE = Path(__file__).resolve().with_name("Anshul_Sharma_Portfolio.html")


class handler(BaseHTTPRequestHandler):
    def do_GET(self):
        if urlsplit(self.path).path not in ("/", "/index.html", "/Anshul_Sharma_Portfolio.html"):
            self.send_error(404)
            return

        content = PAGE.read_bytes()
        self.send_response(200)
        self.send_header("Content-Type", "text/html; charset=utf-8")
        self.send_header("Content-Length", str(len(content)))
        self.end_headers()
        self.wfile.write(content)

    def do_HEAD(self):
        if urlsplit(self.path).path not in ("/", "/index.html", "/Anshul_Sharma_Portfolio.html"):
            self.send_error(404)
            return

        content = PAGE.read_bytes()
        self.send_response(200)
        self.send_header("Content-Type", "text/html; charset=utf-8")
        self.send_header("Content-Length", str(len(content)))
        self.end_headers()
