# Build a web server with Node.js

No packages to install. It uses only Node's built-in HTTP module.

The server sends a home page and an about page, and answers "Not found" for any other address.

## Run it

1. Install Node.js 22 or newer from https://nodejs.org
2. Download `server.mjs`, then open a terminal in the folder where you saved it.
3. Start the server. The command is the same on Mac, Linux and Windows:

```
node server.mjs
```

The terminal looks frozen, but it's just waiting for requests. Open these in your browser:

| Address | You see | Status |
|---|---|---|
| http://localhost:3000 | Home page | 200 |
| http://localhost:3000/about | About me | 200 |
| http://localhost:3000/nope | Not found | 404 |

Press Ctrl + C in the terminal to stop it.

## See the status codes

Leave the server running and open a second terminal.

Mac or Linux:

```
curl -i http://localhost:3000
curl -i http://localhost:3000/nope
```

Windows (PowerShell):

```
curl.exe -i http://localhost:3000
curl.exe -i http://localhost:3000/nope
```

## If it does not start

`EADDRINUSE` means another program is already using port 3000. Stop that program, or change `3000` in the last line of `server.mjs` to another number, such as `3001`, and use that number in the address too.

## Before using this in production

This is a teaching version. A real website also needs:

- HTTPS, usually added by your host or by a proxy in front of the server.
- A limit on who can connect. `server.listen(3000)` also accepts other devices on your network. For your own computer only, use `server.listen(3000, "127.0.0.1")`.
- Looser address matching. `/about/` and `/about?page=1` are not the same as `/about` here, so they return 404.
- Security headers, such as `Content-Security-Policy` and `X-Content-Type-Options`.
- Error handling, logging and rate limits.
