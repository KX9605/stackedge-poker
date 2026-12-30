import http.server
import os

PORT = 8080
DIRECTORY = os.path.dirname(os.path.abspath(__file__))

class SmartCacheHandler(http.server.SimpleHTTPRequestHandler):
    protocol_version = "HTTP/1.1"

    def __init__(self, *args, **kwargs):
        super().__init__(*args, directory=DIRECTORY, **kwargs)

    def end_headers(self):
        path = (self.path or "").split("?", 1)[0].lower()
        is_media = path.endswith((".jpg", ".jpeg", ".png", ".webp", ".mp3", ".wav", ".svg"))
        if is_media:
            self.send_header("Cache-Control", "public, max-age=86400")
        else:
            self.send_header("Cache-Control", "no-store, no-cache, must-revalidate, max-age=0")
            self.send_header("Pragma", "no-cache")
            self.send_header("Expires", "0")
        self.send_header("Connection", "close")
        super().end_headers()

    def log_message(self, format, *args):
        pass

if __name__ == "__main__":
    with http.server.ThreadingHTTPServer(("0.0.0.0", PORT), SmartCacheHandler) as httpd:
        httpd.daemon_threads = True
        print(f"StackEdge smart-cache server running on http://localhost:{PORT}/", flush=True)
        httpd.serve_forever()
