# Generate UUIDs in Node.js

Makes UUIDs with the built-in `crypto` module and shows four uses: order IDs, file names, charging only once, and database rows in time order.

## Install
Node.js 24.16 or newer. No packages needed. (`randomUUID` works on older versions, `randomUUIDv7` does not.)

## Run
Mac, Linux and Windows:
```
node uuid.mjs
```

## Before using this in production
- A UUID is hard to guess, but it is not a login check. Always check who is asking.
- The `paid` set lives in memory. Real payments need the key saved in a shared database with a unique rule.
- Check the type and size of uploaded files, not only the name.
- Version 7 IDs show roughly when they were made. IDs made in the same millisecond may not be in order.
