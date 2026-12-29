"""Central log server: saves log lines from every app and lets you search them.

Run:     python log_server.py
Search:  http://127.0.0.1:9000/logs?request=A17
"""
import json
import sqlite3
from http.server import BaseHTTPRequestHandler, ThreadingHTTPServer
from threading import Lock
from time import localtime, strftime
from urllib.parse import parse_qsl, urlsplit

MAX_SIZE = 64_000  # largest log line we accept, in bytes

TABLE = """CREATE TABLE IF NOT EXISTS logs (
    time REAL, service TEXT, level TEXT,
    request TEXT, message TEXT)"""

SAVE = """INSERT INTO logs VALUES (
    :time, :service, :level,
    :request, :message)"""

FIND = """SELECT * FROM logs
    WHERE request = :request
    ORDER BY time"""

db = sqlite3.connect("logs.db", isolation_level=None, check_same_thread=False)
lock = Lock()


def run_sql(command, values=()):
    """Run one database command. The lock lets in one thread at a time."""
    with lock:
        return db.execute(command, values).fetchall()


run_sql(TABLE)
run_sql("CREATE INDEX IF NOT EXISTS by_request ON logs (request, time)")


class Logs(BaseHTTPRequestHandler):
    timeout = 5  # drop idle clients

    def do_POST(self):
        log = self.read_log()
        if log:
            run_sql(SAVE, log)
        self.send(201 if log else 400)

    def do_GET(self):
        asked = self.read_query()
        rows = run_sql(FIND, asked)
        self.send(200, table(rows))

    def read_log(self):
        """Return the log line sent as JSON, or None if it is not a valid one."""
        try:
            size = int(self.headers["Content-Length"])
            if not 0 < size <= MAX_SIZE:
                return None
            log = json.loads(self.rfile.read(size))
            if not 0 <= log["time"] < 1e10:
                return None
            names = ("service", "level", "request", "message")
            return {"time": log["time"]} | {name: str(log[name]) for name in names}
        except (KeyError, TypeError, ValueError):
            return None

    def read_query(self):
        """Turn /logs?request=A17 into {"request": "A17"}."""
        return {"request": ""} | dict(parse_qsl(urlsplit(self.path).query))

    def send(self, code, text=""):
        body = text.encode("utf-8", "replace")
        self.send_response(code)
        self.send_header("Content-Type", "text/plain; charset=utf-8")
        self.send_header("X-Content-Type-Options", "nosniff")
        self.send_header("Content-Length", str(len(body)))
        self.end_headers()
        self.wfile.write(body)

    def log_message(self, *args):
        """Stay quiet: do not print a line for every log we receive."""


def table(rows):
    """Turn database rows into readable text, one log per line."""
    lines = []
    for when, service, level, _, message in rows:
        clock = strftime("%H:%M:%S", localtime(when))
        lines.append(clean(f"{clock} {service:7} {level:5} {message}"))
    return "\n".join(lines or ["No logs found"]) + "\n"


def clean(text):
    """Drop control characters and indent extra lines, so no message can fake a log line."""
    lines = ["".join(filter(str.isprintable, line)) for line in text.splitlines()]
    return "\n    ".join(lines)


if __name__ == "__main__":
    print("Log server ready on port 9000", flush=True)
    try:
        ThreadingHTTPServer(("127.0.0.1", 9000), Logs).serve_forever()
    except KeyboardInterrupt:
        print("Log server stopped")
