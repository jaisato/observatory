"""Sirve reports/cost.prom para que Prometheus lo raspe."""

import os
from http.server import BaseHTTPRequestHandler, ThreadingHTTPServer
from pathlib import Path


class Handler(BaseHTTPRequestHandler):
    def do_GET(self) -> None:
        path = Path(os.environ.get("COST_PROM_PATH", "/data/cost.prom"))
        body = path.read_bytes() if path.is_file() else b"# no data yet\n"
        self.send_response(200)
        self.send_header("Content-Type", "text/plain; version=0.0.4")
        self.end_headers()
        self.wfile.write(body)

    def log_message(self, fmt: str, *args) -> None:
        return


def main() -> None:
    port = int(os.environ.get("COST_EXPORTER_PORT", "9100"))
    ThreadingHTTPServer(("0.0.0.0", port), Handler).serve_forever()


if __name__ == "__main__":
    main()
