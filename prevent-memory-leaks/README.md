# Prevent memory leaks in Node.js

A small web server that saves pages, shows its own memory live, and counts each visitor's requests, without leaking. `server.js` is the fixed server. `leaky.js` is the same server with three leaks left in. `leak-test.js` sends either one the same 20,000 visits.

| Leak in `leaky.js` | Fix in `server.js` |
|---|---|
| A cache that only grows | `save()` keeps 100 pages and deletes the oldest |
| A timer that keeps running after the visitor leaves | cleared when the connection closes |
| A Map that holds every visitor forever | a WeakMap, which lets them go |

## Benefits
- **No crashes from full memory.** With a 128 MB memory limit, `leaky.js` crashed after about 11,800 visits. `server.js` served all 20,000.
- **Pages stay fast.** Just before that crash, pages took about 11 ms. With `server.js` they took about 3 ms, because Node had less old data to check.

## Where enterprise applications use this
- **Online shops:** Walmart's mobile shop ran through Node.js servers. [One leak](https://tritondatacenter.com/blog/node-summit-2013-bedtime-story) would have meant restarting each of them twice a day on Black Friday. A one-line fix came in time.
- **Chat apps:** LinkedIn's chat servers [made a new timer for every connection](https://engineering.linkedin.com/blog/2016/10/instant-messaging-at-linkedin--scaling-to-hundreds-of-thousands-) until they ran out of threads. It is a Java service, but the mistake is the same as the timer in `leaky.js`.

## Install
Node.js 22.7 or newer. No packages needed.

## Run it
Mac, Linux and Windows:
```
node server.js
```
Open http://localhost:3000/42 in your browser. Any number works. Press Ctrl + C to stop the server.

To watch the memory live, leave the server running and open a second terminal.

Mac or Linux:
```
curl -N http://localhost:3000/live
```
Windows (PowerShell):
```
curl.exe -N http://localhost:3000/live
```
It prints one line every second, like `8 MB`.

## Run the leak test
Stop the server first, because the test uses the same port.
```
node --expose-gc leak-test.js leaky.js
node --expose-gc leak-test.js server.js
```
Our results on Node.js 26:

| File | At the start | After 20,000 visits | Result |
|---|---|---|---|
| `leaky.js` | 8 MB | 258 MB | LEAK |
| `server.js` | 8 MB | 10 MB | OK |

Your numbers may differ a little. The test ends with an error code when it finds a leak, so an automatic build can stop on it.

## Before using this in production
- Put `/live` behind a login. It shows details about your server.
- Limit how many people can keep `/live` open at once.
- Give saved pages a time limit too, or use a tested library such as [lru-cache](https://www.npmjs.com/package/lru-cache). This cache deletes the oldest page even if it is popular.
- Event listeners leak the same way as timers. If you add one for a visitor, remove it when they leave.
- Run the leak test before each release, and set an alert on memory use.
- `listen(3000)` also accepts other devices on your network. For your own computer only, use `listen(3000, 'localhost')`.
- Add HTTPS, logging and rate limits.
