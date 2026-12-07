// Minimal local preview server for the static atlas. Not meant for production.
import { readFile } from "node:fs/promises";
import { createServer } from "node:http";
import { extname, join } from "node:path";
import { fileURLToPath } from "node:url";

const root = fileURLToPath(new URL(".", import.meta.url));
const port = Number(process.env.ATLAS_PORT) || 4173;
const files = new Map([
  ["/", "index.html"],
  ["/index.html", "index.html"],
  ["/kerma.html", "kerma.html"],
  ["/styles.css", "styles.css"],
  ["/composer.js", "composer.js"],
  ["/app.js", "app.js"]
]);
const types = {
  ".html": "text/html; charset=utf-8",
  ".css": "text/css; charset=utf-8",
  ".js": "text/javascript; charset=utf-8",
  ".jpg": "image/jpeg"
};

createServer(async (request, response) => {
  const { pathname } = new URL(request.url, "http://localhost");
  const image = /^\/images\/[a-z0-9-]+\.jpg$/.test(pathname) ? pathname.slice(1) : undefined;
  const file = files.get(pathname) ?? image;

  if (!file) {
    response.writeHead(404).end("Not found");
    return;
  }

  try {
    const body = await readFile(join(root, file));
    response.writeHead(200, { "content-type": types[extname(file)] }).end(body);
  } catch {
    response.writeHead(404).end("Not found");
  }
}).listen(port, "127.0.0.1", () => {
  console.log(`KUSH ATLAS preview: http://127.0.0.1:${port}`);
});
