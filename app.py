import os
from http.server import HTTPServer, BaseHTTPRequestHandler

class Handler(BaseHTTPRequestHandler):
    def do_GET(self):
        if self.path == "/healthz":
            self.send_response(200)
            self.end_headers()
            self.wfile.write(b"ok")
        else:
            self.send_response(200)
            self.end_headers()
            self.wfile.write(b"fern-circuit-621: pipeline smoke test OK")

    def log_message(self, *args):
        pass  # suppress access logs

if __name__ == "__main__":
    port = int(os.environ.get("PORT", 8080))
    HTTPServer(("", port), Handler).serve_forever()
