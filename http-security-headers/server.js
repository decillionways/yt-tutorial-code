import http from 'node:http';
import fs from 'node:fs';

const page =
  fs.readFileSync('page.html');

// The rule list for the browser
const rules = {
  'Content-Type':
    'text/html; charset=utf-8',
  'Content-Security-Policy':
    "default-src 'self'",
  'X-Content-Type-Options':
    'nosniff',
  'X-Frame-Options':
    'DENY',
  'Strict-Transport-Security':
    'max-age=31536000',
  'Referrer-Policy':
    'no-referrer',
  'Permissions-Policy':
    'camera=(), microphone=()',
};

http.createServer((req, res) => {
  res.writeHead(200, rules);
  res.end(page);
}).listen(3000);
