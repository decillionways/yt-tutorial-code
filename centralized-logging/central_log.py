"""Gives any Python app a logger whose lines go to the central log server.

    from central_log import get_logger, request_id

    log = get_logger("payment")
    request_id.set("A17")
    log.info("Card charged")
"""
import atexit
import json
import logging
import sys
from contextvars import ContextVar
from functools import cache
from logging.handlers import QueueHandler, QueueListener
from queue import SimpleQueue
from urllib.request import urlopen

URL = "http://127.0.0.1:9000/logs"
WAIT = 5  # seconds before we give up

request_id = ContextVar(
    "request_id", default="-")


def stamp(rec):
    rec.request = request_id.get()
    return True


def to_json(rec):
    return json.dumps({
        "time": rec.created,
        "service": rec.name,
        "level": rec.levelname,
        "request": rec.request,
        "message": rec.getMessage(),
    })


class SendLogs(logging.Handler):
    def emit(self, rec):
        line = to_json(rec).encode()
        try:
            urlopen(URL, line, WAIT)
        except Exception:
            self.handleError(rec)

    def handleError(self, rec):
        """If the log server is down, show the line here instead of losing it."""
        reason = sys.exc_info()[1]
        print(f"Log not sent ({reason}): {rec.getMessage()}", file=sys.stderr)


@cache  # set up each logger only once
def get_logger(service):
    log = logging.getLogger(service)
    log.setLevel(logging.INFO)
    log.addFilter(stamp)
    box = SimpleQueue()
    log.addHandler(QueueHandler(box))
    sender = QueueListener(
        box, SendLogs())
    sender.start()
    atexit.register(sender.stop)
    return log
