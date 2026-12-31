import crypto from "node:crypto";

// The time right now, in seconds
const now = () =>
  Math.floor(Date.now() / 1000);

// 1. Your details: the payload
const payload = {
  name: "Sam",
  role: "member",
  exp: now() + 15 * 60,
};

// 2. The label: the header
const header = {
  alg: "HS256",
  typ: "JWT",
};

// 3. Rewrite data in safe letters
const encode = (data) =>
  Buffer.from(JSON.stringify(data))
    .toString("base64url");

// ...and turn it back
const decode = (text) => JSON.parse(
  Buffer.from(text, "base64url"));

// 4. The secret key makes the seal
const secret = crypto.randomBytes(32);

const sign = (text) =>
  crypto.createHmac("sha256", secret)
    .update(text)
    .digest("base64url");

// 5. Join the three parts with dots
function createToken(data) {
  const text = encode(header) +
    "." + encode(data);
  return text + "." + sign(text);
}

// Compares without giving any hints
function same(a, b) {
  const x = Buffer.from(a);
  const y = Buffer.from(b);
  return x.length === y.length &&
    crypto.timingSafeEqual(x, y);
}

function checkToken(token) {
  // 6. Make the seal again, compare
  const [head, body] =
    token.split(".");
  const text = head + "." + body;
  const ours =
    text + "." + sign(text);
  if (!same(token, ours))
    throw new Error("bad signature");

  // 7. Is there any time left?
  const user = decode(body);
  const timeLeft = user.exp - now();
  if (!(timeLeft > 0))
    throw new Error("token expired");
  return user;
}

// Try a real, a changed, an old token
const token = createToken(payload);

const parts = token.split(".");
parts[1] = encode({
  ...payload,
  role: "admin",
});
const changed = parts.join(".");

const old = createToken({
  ...payload,
  exp: now() - 60,
});

function visit(label, token) {
  try {
    const user = checkToken(token);
    console.log(label, "Welcome,",
      user.name, `(${user.role})`);
  } catch (error) {
    console.log(label, "BLOCKED,",
      error.message);
  }
}

console.log(token);
visit("Real:   ", token);
visit("Changed:", changed);
visit("Old:    ", old);
