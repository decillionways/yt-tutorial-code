import crypto from "node:crypto";

// Make one ID
const id = crypto.randomUUID();
console.log("id:", id);

// Index 14 holds the version
console.log("version:", id[14]);

// A Set drops duplicates
const seen = new Set();
for (let i = 0; i < 1e6; i++) {
  seen.add(crypto.randomUUID());
}
console.log("unique:", seen.size);

// Use 1: order IDs
function createOrder(item) {
  const id = crypto.randomUUID();
  return { id, item };
}
console.log(createOrder("shoes"));

// Use 2: file names
function photoName() {
  const id = crypto.randomUUID();
  return id + ".jpg";
}
console.log("file:", photoName());

// Use 3: charge only once
const paid = new Set();
function pay(key) {
  if (paid.has(key)) {
    return "already paid";
  }
  paid.add(key);
  return "charged";
}
const key = crypto.randomUUID();
console.log("tap 1:", pay(key));
console.log("tap 2:", pay(key));

// Use 4: IDs in time order
const a = crypto.randomUUIDv7();
await new Promise((done) =>
  setTimeout(done, 5)
);
const b = crypto.randomUUIDv7();
console.log("sorted:", a < b);
