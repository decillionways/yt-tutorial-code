"""Demo orders service: takes orders and asks the payment service to charge the card.

Run:  python orders.py A16 A17 A18
"""
import sys
from concurrent.futures import ThreadPoolExecutor
from urllib.request import Request, urlopen

from central_log import get_logger, request_id

PAYMENT = "http://127.0.0.1:8002/pay"

log = get_logger("orders")


def take_order(order):
    request_id.set(order)
    log.info("Order received")
    ask = Request(PAYMENT, data=b"", headers={"X-Request-ID": order})
    try:
        urlopen(ask, timeout=5)
    except OSError:
        log.error("Order failed")
        return f"{order}: Sorry, something went wrong"
    log.info("Order placed")
    return f"{order}: Thank you for your order"


if __name__ == "__main__":
    with ThreadPoolExecutor() as pool:
        for answer in pool.map(take_order, sys.argv[1:]):
            print(answer, flush=True)
