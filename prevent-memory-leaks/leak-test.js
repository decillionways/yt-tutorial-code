// Sends 20,000 visits to a server file, then checks
// how much memory that server still holds.
// Run: node --expose-gc leak-test.js server.js
import http from 'node:http';
import { setTimeout as wait } from 'node:timers/promises';

await import(`./${process.argv[2]}`);

function heldMB() {
  gc(); // clean first, so only kept data counts
  const { heapUsed } = process.memoryUsage();
  return Math.round(heapUsed / 1e6);
}

// One visitor: connect, read something, leave
function visit(path) {
  return new Promise((done) => {
    const options = { port: 3000, path, agent: false };
    const req = http.get(options, (res) => {
      res.on('data', () => {
        if (path === '/live') req.destroy();
      });
      res.on('close', done);
    });
    req.on('error', done);
  });
}

await wait(300);
const before = heldMB();
console.log(`start          ${before} MB`);

// 19,000 pages, 100 visitors at a time
for (let id = 0; id < 19000; id += 100) {
  const group = Array.from({ length: 100 }, (_, i) => `/${id + i}`);
  await Promise.all(group.map(visit));
}
// 1,000 visitors open the live page, then leave
await Promise.all(Array(1000).fill('/live').map(visit));

await wait(300);
const after = heldMB();
const leaking = after > before + 5;
console.log(`20,000 visits  ${after} MB`);
console.log(leaking ? 'LEAK' : 'OK');
process.exit(leaking ? 1 : 0);
