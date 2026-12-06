#!/usr/bin/env python3
"""Tiny 3D model viewer server (stdlib only).
Serves the static app, lists uploaded models, accepts raw-body uploads."""
import json
import os
import re
from http.server import SimpleHTTPRequestHandler, ThreadingHTTPServer
from urllib.parse import unquote, urlparse

ROOT = os.path.dirname(os.path.abspath(__file__))
MODELS = os.path.join(ROOT, "models")
ALLOWED = (".glb", ".gltf", ".stl", ".obj")
MAX_BYTES = 200 * 1024 * 1024
os.makedirs(MODELS, exist_ok=True)


def safe_name(name):
    name = os.path.basename(name or "")
    name = re.sub(r"[^A-Za-z0-9._ -]+", "_", name).strip()
    return name


class Handler(SimpleHTTPRequestHandler):
    def __init__(self, *a, **kw):
        super().__init__(*a, directory=ROOT, **kw)

    def log_message(self, fmt, *args):
        print("%s - %s" % (self.address_string(), fmt % args), flush=True)

    def _json(self, obj, code=200):
        body = json.dumps(obj).encode()
        self.send_response(code)
        self.send_header("Content-Type", "application/json")
        self.send_header("Content-Length", str(len(body)))
        self.end_headers()
        self.wfile.write(body)

    def do_GET(self):
        path = urlparse(self.path).path
        if path == "/api/models":
            items = []
            for f in sorted(os.listdir(MODELS)):
                if f.lower().endswith(ALLOWED):
                    items.append({"name": f,
                                  "size": os.path.getsize(
                                      os.path.join(MODELS, f))})
            return self._json(items)
        if path == "/":
            self.path = "/index.html"
        return super().do_GET()

    def do_POST(self):
        path = urlparse(self.path).path
        if path != "/api/upload":
            return self._json({"error": "not found"}, 404)
        name = safe_name(unquote(self.headers.get("X-Filename", "")))
        if not name or not name.lower().endswith(ALLOWED):
            return self._json({"error": "need a .glb/.gltf/.stl/.obj file"},
                              400)
        length = int(self.headers.get("Content-Length", 0))
        if length <= 0 or length > MAX_BYTES:
            return self._json({"error": "bad size"}, 400)
        dest = os.path.join(MODELS, name)
        with open(dest, "wb") as fh:
            left = length
            while left:
                chunk = self.rfile.read(min(1 << 20, left))
                if not chunk:
                    break
                fh.write(chunk)
                left -= len(chunk)
        print("uploaded", name, length, flush=True)
        return self._json({"name": name, "size": length})


if __name__ == "__main__":
    ThreadingHTTPServer(("0.0.0.0", 8093), Handler).serve_forever()
