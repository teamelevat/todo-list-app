"""Minimal dependency-free WSGI server for the Todo List App on Render."""
import json
import os
from pathlib import Path
from wsgiref.simple_server import make_server

ROOT = Path(__file__).resolve().parent
INDEX = ROOT / "index.html"


def application(environ, start_response):
    path = environ.get("PATH_INFO", "/")
    if path == "/healthz":
        body = json.dumps({"status": "ok", "service": "todo-list-app"}).encode("utf-8")
        start_response("200 OK", [
            ("Content-Type", "application/json; charset=utf-8"),
            ("Content-Length", str(len(body))),
            ("Cache-Control", "no-store"),
        ])
        return [body]
    if path not in ("/", "/index.html"):
        body = b"Not found"
        start_response("404 Not Found", [
            ("Content-Type", "text/plain; charset=utf-8"),
            ("Content-Length", str(len(body))),
        ])
        return [body]
    try:
        body = INDEX.read_bytes()
    except OSError:
        body = b"Application file unavailable"
        start_response("500 Internal Server Error", [
            ("Content-Type", "text/plain; charset=utf-8"),
            ("Content-Length", str(len(body))),
        ])
        return [body]
    start_response("200 OK", [
        ("Content-Type", "text/html; charset=utf-8"),
        ("Content-Length", str(len(body))),
        ("Cache-Control", "no-cache"),
        ("X-Content-Type-Options", "nosniff"),
        ("Referrer-Policy", "no-referrer"),
    ])
    return [body]


if __name__ == "__main__":
    port = int(os.environ.get("PORT", "10000"))
    server = make_server("0.0.0.0", port, application)
    print(f"Todo List App listening on 0.0.0.0:{port}", flush=True)
    server.serve_forever()
