#!/usr/bin/env python3

import http.server
import json
import mimetypes
import os
import sys

AUDIO_EXTENSIONS = {".m4a", ".mp3", ".wav", ".ogg", ".aac", ".flac"}
BASE_DIR = os.path.dirname(os.path.abspath(__file__))
AUDIO_DIR = os.path.join(BASE_DIR, "audio")

mimetypes.add_type("audio/mp4", ".m4a")


class Handler(http.server.SimpleHTTPRequestHandler):
    def __init__(self, *args, **kwargs):
        super().__init__(*args, directory=BASE_DIR, **kwargs)

    def do_GET(self):
        if self.path.split("?", 1)[0] == "/api/languages":
            files = []
            if os.path.isdir(AUDIO_DIR):
                files = sorted(
                    f
                    for f in os.listdir(AUDIO_DIR)
                    if not f.startswith(".")
                    and os.path.splitext(f)[1].lower() in AUDIO_EXTENSIONS
                    and os.path.isfile(os.path.join(AUDIO_DIR, f))
                )
            body = json.dumps(files).encode("utf-8")
            self.send_response(200)
            self.send_header("Content-Type", "application/json; charset=utf-8")
            self.send_header("Content-Length", str(len(body)))
            self.end_headers()
            self.wfile.write(body)
            return

        super().do_GET()


def main():
    port = int(sys.argv[1]) if len(sys.argv) > 1 else 8000
    server = http.server.ThreadingHTTPServer(("127.0.0.1", port), Handler)
    print(f"Serving at http://127.0.0.1:{port}")
    try:
        server.serve_forever()
    except KeyboardInterrupt:
        print("\nShutting down.")
        server.server_close()


if __name__ == "__main__":
    main()
