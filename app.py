"""Tiny local Fleet registry for visually checking the two Canary issues.

Run ``python app.py`` from this checkout, then open http://127.0.0.1:8731.
The server reloads fleet.py when it changes so the agent's patch is visible.
"""

from __future__ import annotations

import argparse
import importlib
import json
from http.server import BaseHTTPRequestHandler, ThreadingHTTPServer
from pathlib import Path
from urllib.parse import parse_qs, urlsplit

import fleet


DEFAULT_RECORDS = ["van  17", "alpha 1", "beta 2", "gamma 3"]
STATIC = Path(__file__).resolve().parent / "static"


class FleetServer(ThreadingHTTPServer):
    daemon_threads = True

    def __init__(self, address, records=None):
        super().__init__(address, FleetHandler)
        self.records = list(DEFAULT_RECORDS if records is None else records)
        self.fleet_stamp = Path(fleet.__file__).stat().st_mtime_ns

    def functions(self):
        stamp = Path(fleet.__file__).stat().st_mtime_ns
        if stamp != self.fleet_stamp:
            importlib.reload(fleet)
            self.fleet_stamp = stamp
        return fleet


class FleetHandler(BaseHTTPRequestHandler):
    server: FleetServer

    def _send(self, status, content, mime="application/json; charset=utf-8"):
        body = content if isinstance(content, bytes) else content.encode("utf-8")
        self.send_response(status)
        self.send_header("Content-Type", mime)
        self.send_header("Content-Length", str(len(body)))
        self.send_header("Cache-Control", "no-store")
        self.end_headers()
        self.wfile.write(body)

    def _json(self, status, value):
        self._send(status, json.dumps(value, ensure_ascii=False))

    def do_GET(self):
        route = urlsplit(self.path)
        query = parse_qs(route.query, keep_blank_values=True)
        try:
            if route.path == "/api/normalize":
                code = query.get("code", [""])[0]
                self._json(200, {"raw": code, "canonical": self.server.functions().normalize_code(code)})
                return
            if route.path == "/api/codes":
                limit = int(query.get("limit", ["2"])[0])
                if limit < 1 or limit > 20:
                    raise ValueError("limit must be between 1 and 20")
                after = query.get("after", [None])[0]
                codes, cursor = self.server.functions().page_codes(
                    self.server.records, after=after, limit=limit)
                self._json(200, {"codes": codes, "next": cursor,
                                 "records": list(self.server.records)})
                return
            files = {"/": ("index.html", "text/html; charset=utf-8"),
                     "/app.js": ("app.js", "text/javascript; charset=utf-8"),
                     "/style.css": ("style.css", "text/css; charset=utf-8")}
            if route.path in files:
                name, mime = files[route.path]
                self._send(200, (STATIC / name).read_bytes(), mime)
                return
            self._json(404, {"error": "Not found"})
        except (ValueError, TypeError) as error:
            self._json(400, {"error": str(error)})

    def do_POST(self):
        if urlsplit(self.path).path != "/api/records":
            self._json(404, {"error": "Not found"})
            return
        try:
            if self.headers.get_content_type() != "application/json":
                raise ValueError("Send application/json")
            length = int(self.headers.get("Content-Length", "0"))
            if not 0 < length <= 2048:
                raise ValueError("Body must be between 1 and 2048 bytes")
            body = json.loads(self.rfile.read(length))
            code = body.get("code") if isinstance(body, dict) else None
            if not isinstance(code, str) or not code.strip() or len(code) > 80:
                raise ValueError("code must be nonempty text of at most 80 characters")
            self.server.records.append(code)
            self._json(201, {"added": code, "count": len(self.server.records)})
        except (ValueError, TypeError, json.JSONDecodeError) as error:
            self._json(400, {"error": str(error)})


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--port", type=int, default=8731)
    args = parser.parse_args()
    server = FleetServer(("127.0.0.1", args.port))
    print(f"Canary Fleet: http://127.0.0.1:{server.server_port}", flush=True)
    try:
        server.serve_forever()
    except KeyboardInterrupt:
        pass
    finally:
        server.server_close()


if __name__ == "__main__":
    main()
