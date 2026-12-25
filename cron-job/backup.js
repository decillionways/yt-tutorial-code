import { cpSync } from 'node:fs';

// work in this script's folder
process.chdir(import.meta.dirname);

// like 2026-12-25 02:00:01
const now = new Date()
  .toLocaleString('sv');
const day = now.slice(0, 10);

cpSync('orders.json',
  `backups/${day}.json`);

console.log(now, 'backup saved');
