"""Demo payment service: charges the card through a pretend bank.

Run:  python payment.py
"""
import time
from http.server import BaseHTTPRequestHandler, ThreadingHTTPServer

from central_log import get_logger, request_id

log = get_logger("payment")


def ask_bank(order):
    """A pretend bank. It never answers order A17, so there is an error to find."""
    if order == "A17":
        time.sleep(2)
        raise TimeoutError


class Payment(BaseHTTPRequestHandler):
    timeout = 5  # drop idle clients

    def do_POST(self):
        order = self.headers.get("X-Request-ID", "-")
        request_id.set(order)
        log.info("Asking the bank")
        try:
            ask_bank(order)
            log.info("Card charged")
            code = 200
        except TimeoutError:
            log.error("Bank did not answer")
            code = 502
        self.send_response(code)
        self.end_headers()

    def log_message(self, *args):
        """Stay quiet: our own logger already tells the story."""


if __name__ == "__main__":
    print("Payment service ready on port 8002", flush=True)
    try:
        ThreadingHTTPServer(("127.0.0.1", 8002), Payment).serve_forever()
    except KeyboardInterrupt:
        print("Payment service stopped")
