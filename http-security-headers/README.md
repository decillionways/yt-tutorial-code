# HTTP security headers in Node.js

A tiny web server that sends six security headers with every page. Think of the browser as a guard at the door: each header is a hidden note that gives the guard one rule.

The page contains a harmless test script hidden in a comment, so you can see the rules working.

## Run it

You need [Node.js](https://nodejs.org) 22 or newer. There is nothing else to install.

1. Download `server.js`, `page.html` and `package.json` into one folder.
2. Open a terminal in that folder and start the server:

   ```
   node server.js
   ```

3. Open http://localhost:3000 in your browser. The page looks normal, because the hidden script was blocked.
4. To see the six headers, open a second terminal:

   - Mac or Linux: `curl -I http://localhost:3000`
   - Windows: `curl.exe -I http://localhost:3000`

**Try this:** delete the two `Content-Security-Policy` lines in `server.js`, restart the server and reload the page. The hidden script now runs and the page says HACKED. Put the lines back and it is blocked again.

## The six rules

| Header | Value | In plain words | What it stops |
|---|---|---|---|
| `Content-Security-Policy` | `default-src 'self'` | A guest list: only our own files may run | Code hidden in a comment or loaded from a strange site |
| `X-Content-Type-Options` | `nosniff` | Don't guess, trust the label | A text file with code inside being run as a script |
| `X-Frame-Options` | `DENY` | Never show our page inside another site | A fake site that hides our page over its own to steal clicks |
| `Strict-Transport-Security` | `max-age=31536000` | Only use HTTPS, for one year | Strangers on the same Wi-Fi reading or changing the page |
| `Referrer-Policy` | `no-referrer` | Tell the next site nothing | Other sites learning where the visitor came from |
| `Permissions-Policy` | `camera=(), microphone=()` | Nobody may use the camera or microphone | Bad code switching them on |

## Words explained

- **Code:** instructions for a computer. A small program.
- **Browser:** the app that opens websites, such as Chrome.
- **Server:** the computer that sends the pages.
- **Header:** a hidden note sent along with a page.
- **Node.js:** the tool that runs our server code.
- **self:** our own website.
- **nosniff:** "sniffing" is when a browser guesses what a file is. This turns the guessing off.
- **Frame:** a page shown inside another page.
- **HTTPS:** scrambles everything that travels between you and a website.
- **Referrer:** the page you came from.
- **Gateway:** one entrance that all of a company's apps sit behind.

## Why it is worth it

- A script hidden in a comment does not run, so it cannot steal logins. The browser refuses it even when the page itself let it through.
- One list protects every visitor. Nobody has to install anything.

## Where companies use it

- **Online shops, on the checkout page:** a content security policy decides which scripts may run next to the card form. Payment company [Adyen](https://docs.adyen.com/development-resources/pci-dss-compliance-guide/script-security) tells shops to add one.
- **Companies with many apps, at the gateway:** the headers are added in one place for every app. [monday.com](https://engineering.monday.com/how-we-mastered-content-security-policy/) does this for its content security policy.

## Good to know

- `Strict-Transport-Security` only counts on a site that already uses HTTPS. Browsers ignore it over plain `http`, so you will not see it act on `localhost`. It starts after the first safe visit.
- `Permissions-Policy` works in Chrome and Edge. Firefox and Safari did not support this header in December 2026.
- `frame-ancestors 'none'` inside `Content-Security-Policy` is the newer, more flexible way to block frames. Many sites send both.

## More headers

| Header | What it does |
|---|---|
| `Cross-Origin-Opener-Policy: same-origin` | Keeps other sites' windows apart from yours |
| `Cross-Origin-Resource-Policy: same-site` | Stops other sites from loading your files |
| `Cross-Origin-Embedder-Policy: require-corp` | Only loads outside files that allow it |
| `Cache-Control: no-store` | Keeps private pages from being saved on the device |
| `Set-Cookie` with `HttpOnly; Secure; SameSite` | Protects login cookies |
| `Server`, `X-Powered-By` | Remove them, since they tell strangers what you run |
| `X-XSS-Protection`, `Expect-CT`, `Public-Key-Pins` | Outdated. Do not use them |

## Before using this in production

This is a teaching version. For a real site:

- **Keep cleaning what people type.** Headers are a second lock, not the first one. Escape or remove code in comments before you show them. `page.html` leaves the test script in on purpose.
- **Test the guest list first.** Send it as `Content-Security-Policy-Report-Only`: the browser reports what it would block and blocks nothing.
- **Do not add `'unsafe-inline'`** to make a page work again. Move scripts into files, or use a nonce or a hash.
- **Make the policy fuller:** add `object-src 'none'; base-uri 'none'; form-action 'self'; frame-ancestors 'none'`.
- **Start `Strict-Transport-Security` small,** for example `max-age=300`, and raise it once HTTPS works everywhere. Visitors cannot open the site over plain `http` until the time runs out.
- **Label every file correctly** with its real `Content-Type`.
- **Set the headers in one place** (a gateway, a proxy, or [Helmet](https://helmetjs.github.io) for Express), and send them with error pages too.
- This server answers every address with the same page. A real one needs routes, error handling and logging.

## Sources

[MDN: Content Security Policy](https://developer.mozilla.org/en-US/docs/Web/HTTP/Guides/CSP), [OWASP: HTTP Headers Cheat Sheet](https://cheatsheetseries.owasp.org/cheatsheets/HTTP_Headers_Cheat_Sheet.html), [HTTP Archive: Web Almanac 2025, Security](https://almanac.httparchive.org/en/2025/security)
