"""Local-only HTTP server (127.0.0.1:20820, stdlib only)."""
import json
from http.server import BaseHTTPRequestHandler, ThreadingHTTPServer

from .core import DEMO, analyze, notebook
from .web import PAGINA

PORT = 20820


class Handler(BaseHTTPRequestHandler):
    def log_message(self, *args):  # keep the terminal quiet
        pass

    def _json(self, status, value):
        body = json.dumps(value).encode("utf-8")
        self.send_response(status)
        self.send_header("Content-Type", "application/json")
        self.send_header("Content-Length", str(len(body)))
        self.end_headers()
        self.wfile.write(body)

    def do_GET(self):
        if self.path == "/":
            body = PAGINA.encode("utf-8")
            self.send_response(200)
            self.send_header("Content-Type", "text/html; charset=utf-8")
            self.send_header("Content-Length", str(len(body)))
            self.end_headers()
            self.wfile.write(body)
        elif self.path == "/api/health":
            self._json(200, {"ok": True, "agente": "ara2082", "porta": PORT})
        elif self.path == "/api/demo":
            self._json(200, {"results": analyze(DEMO)})
        else:
            self._json(404, {"error": "not found"})

    def do_POST(self):
        if self.path != "/api/notebook":
            self._json(404, {"error": "not found"})
            return
        try:
            length = int(self.headers.get("Content-Length") or 0)
            body = json.loads(self.rfile.read(length) or b"{}")
            if isinstance(body.get("scenarios"), list):
                self._json(200, {"results": analyze(body["scenarios"])})
            else:
                self._json(200, notebook(body))
        except (ValueError, TypeError, json.JSONDecodeError) as exc:
            self._json(400, {"error": str(exc)})


def make_server(port=PORT):
    return ThreadingHTTPServer(("127.0.0.1", port), Handler)


def serve():
    print(f"ARA 2082 at http://127.0.0.1:{PORT} (local only)")
    make_server().serve_forever()
