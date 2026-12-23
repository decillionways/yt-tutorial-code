import http from "node:http";

const pages = {
  "/": "<h1>Home page</h1>",
  "/about": "<h1>About me</h1>",
};

function handle(req, res) {
  const page = pages[req.url];
  if (!page) {
    res.statusCode = 404;
    return res.end("Not found");
  }
  res.setHeader(
    "Content-Type",
    "text/html",
  );
  res.end(page);
}

const server =
  http.createServer(handle);

server.listen(3000);
