# Build a centralized logging system in Python

Several apps send their logs to one log server. The server saves every line in a database, and one search shows everything that happened to one order, across all servers, in time order.

No packages to install: everything here comes with Python 3.10 or newer (tested on 3.10, 3.13 and 3.14, and on a beta build of 3.15).

## The files

| File | What it does |
|---|---|
| `log_server.py` | The log server. Saves logs in `logs.db` (SQLite) and answers searches |
| `central_log.py` | The logger your apps import. Turns each log into JSON and sends it in the background |
| `payment.py` | Demo payment service. Its pretend bank never answers order A17 |
| `orders.py` | Demo orders service. Takes orders and calls the payment service |

## Benefits

- **One search instead of many servers.** All logs are in one place, so one request ID brings back the whole story. In our test, a search among 1,000,000 log lines took about 1 millisecond.
- **Logs outlive the server that wrote them.** They are stored on the log server, not next to the app. In our test we killed the payment service and deleted its folder, and its logs were still there.
- **Logging does not slow the app down.** A queue takes each line at once and a background thread sends it. With a slow log server, sending 20 lines took the app 4 seconds without the queue and less than 1 millisecond with it.

## Where enterprise applications use this

- **Payment companies:** PayPal described a central application logging system at SREcon 2019. Its logs carry a trace ID, and engineers use them to find out what went wrong ([slides](https://www.usenix.org/sites/default/files/conference/protected-files/srecon19apac_slides_narayanan.pdf)).
- **Any company that handles card payments:** the PCI DSS standard (requirement 10.3.3) asks for audit logs to be copied to a central log server, or to other storage that is hard to change, so they stay safe even if a server is hacked.
- **Online marketplaces:** eBay built Centralized Application Logging to collect the logs of its application servers ([article](https://innovation.ebayinc.com/stories/low-latency-and-high-throughput-cal-ingress/)).

## Run it

Open three terminals in this folder.

**Mac or Linux**

```
python3 log_server.py
python3 payment.py
python3 orders.py A16 A17 A18
```

**Windows**

```
py log_server.py
py payment.py
py orders.py A16 A17 A18
```

Order A17 fails. To see why, open this in your browser:

```
http://localhost:9000/logs?request=A17
```

You get its whole story:

```
23:36:04 orders  INFO  Order received
23:36:04 payment INFO  Asking the bank
23:36:06 payment ERROR Bank did not answer
23:36:06 orders  ERROR Order failed
```

## Use it in your own app

```python
from central_log import get_logger, request_id

log = get_logger("my-app")

request_id.set("A17")          # once, at the start of each request
log.info("Something happened")
```

When one of your services calls another, pass the ID along in a header such as `X-Request-ID`, as `orders.py` does.

## Before using this in production

This is a small teaching version. Real systems add:

- **Logins and encryption.** There is no login here, so the log server only listens on your own computer (`127.0.0.1`). Add access control and HTTPS before other machines can reach it.
- **No secrets in logs.** Never log passwords, card numbers or tokens. Mask them before sending.
- **Retries and a disk buffer.** If the log server is down, a line is shown in the app's own terminal and not sent again. Lines still waiting in the queue are lost if the app is killed suddenly.
- **Limits.** Cap the queue, so a very slow log server cannot fill the app's memory, and cap how many lines one search returns.
- **Copies, clean-up and alerts.** Keep a second copy, delete old logs automatically, and notify someone when errors appear.
- **Synced clocks.** Lines are sorted by the sending machine's clock, so keep all clocks in sync.
- **Checked request IDs.** Create the ID where a request enters your system, and do not trust IDs that come from outside.
- **A production web server.** Python's `http.server` is made for learning and local use. If your app starts several worker processes, call `get_logger` inside each worker.

At large scale, companies use ready-made tools with the same parts, such as Grafana Loki, OpenSearch or ClickHouse, with a collector like Fluent Bit or Vector.
