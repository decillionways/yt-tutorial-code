import http from 'node:http';

const MAX = 100;
const cache = new Map();
const visits = new WeakMap();

function makePage(url) {
  const id = Number(url.slice(1));
  const rows = Array(2000).fill(id);
  return rows.join(' ');
}

function live(res) {
  const timer = setInterval(() => {
    const m = process.memoryUsage();
    const mb = Math.round(
      m.heapUsed / 1e6
    );
    res.write(`${mb} MB\n`);
  }, 1000);
  res.on('close', () => {
    clearInterval(timer);
  });
}

function save(url, page) {
  if (cache.size >= MAX) {
    const [oldest] = cache.keys();
    cache.delete(oldest);
  }
  cache.set(url, page);
}

http.createServer((req, res) => {
  const who = req.socket;
  const n = visits.get(who) ?? 1;
  visits.set(who, n + 1);

  if (req.url === '/live') {
    return live(res);
  }
  let page = cache.get(req.url);
  if (!page) {
    page = makePage(req.url);
    save(req.url, page);
  }
  res.end(`Visit ${n}: ${page}`);
}).listen(3000);
