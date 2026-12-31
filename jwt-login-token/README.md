# Build a JWT login token in Node.js

When you log in, an app can give you a JWT: a small sealed pass, written as text, that proves who you are. `jwt.js` makes one from scratch, checks it, and blocks changed and expired ones. JWT is short for JSON Web Token.

## The words in the video
| Word | Meaning |
|---|---|
| Server | the computer behind the app |
| Token | a small pass that proves who you are |
| Payload | the facts the token carries, such as your name |
| Header | a small label at the front that names the sealing method |
| Encode | rewrite in letters that travel safely (it hides nothing) |
| Secret key | a long random password only the server has |
| Signature | the seal that proves nothing changed |
| Exp | the time when the token stops working |
| Admin | the boss, who may change everything |
| Sign-in service | logs people in for many apps |
| Gateway | the front door to all the servers |

## Benefits
- **You log in once.** A server [keeps no link](https://developer.mozilla.org/en-US/docs/Web/HTTP/Guides/Overview) between two requests. The token goes along with every request, so your password does not have to.
- **A server can check it without looking you up.** The proof is inside the token. In our test, 100,000 checks took less than half a second.

## Where enterprise applications use this
- **Company work accounts:** after one login, Microsoft's sign-in service gives each work app a [signed JWT](https://learn.microsoft.com/en-us/entra/identity-platform/v2-protocols-oidc).
- **Online shops:** a gateway checks the token before a request reaches the order service. Amazon API Gateway [has this check built in](https://docs.aws.amazon.com/apigateway/latest/developerguide/rest-api-jwt-authorizer.html).
- **Shop add-ons:** Shopify gives apps that run in its admin a JWT with the same HS256 seal as `jwt.js`. It [lives for about a minute](https://shopify.dev/docs/apps/build/authentication-authorization/implement-token-exchange).

## Install
Node.js 22.7 or newer. No packages needed.

## Run it
Mac, Linux and Windows:
```
node jwt.js
```
You see something like this. The first line is the token, and it is different every time.
```
eyJhbGci...
Real:    Welcome, Sam (member)
Changed: BLOCKED, bad signature
Old:     BLOCKED, token expired
```

## See what anyone can read
Copy the middle part of your token, between the two dots, and put it in place of `MIDDLE_PART`:
```
node -p "Buffer.from('MIDDLE_PART', 'base64url').toString()"
```
It shows the name and the role without any key. That is why a password never belongs in a token.

## Before using this in production
This is a teaching version. Real apps also need:

- **A tested library,** such as [jose](https://www.npmjs.com/package/jose) or [jsonwebtoken](https://www.npmjs.com/package/jsonwebtoken), instead of your own code.
- **A password check first.** This code starts after the login has succeeded.
- **One key, kept outside the code.** `jwt.js` makes a new key on every start, so old tokens stop working after a restart. Keep at least 32 random bytes in an environment variable or a secrets manager, and change the key regularly.
- **Safe storage.** On a website, use an `HttpOnly`, `Secure`, `SameSite` cookie over HTTPS. Whoever copies a token can use it until its end time.
- **A way to renew.** After 15 minutes the app needs a fresh token, usually with a refresh token that the server can cancel.
- **A cancel list.** A JWT keeps working until its end time, even after a logout.
- **More checks:** who made the token (`iss`), who it is for (`aud`), and that it uses the sealing method you expect.
- **Two keys when other systems check your tokens.** With HS256, anyone who can check a token can also make one. With RS256 or ES256, a private key makes the seal and a public key checks it.

For a single website, a normal session cookie is often simpler, because the server can cancel it at any time. The [OWASP JWT cheat sheet](https://cheatsheetseries.owasp.org/cheatsheets/JSON_Web_Token_Cheat_Sheet.html) explains when to use which.
