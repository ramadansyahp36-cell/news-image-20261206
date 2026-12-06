// main.ts -- entrypoint for the news-image-20261206 bounty.
// Copies the pre-rendered front page (entry.png, built by render.py) to the
// output directory. Standard library only, no network, deterministic: the
// same input bytes always produce the same output bytes.
import { copyFileSync, existsSync, mkdirSync, readFileSync, statSync } from "node:fs";
import { join } from "node:path";
import { fileURLToPath } from "node:url";

const MAX_BYTES = 1048576;
const MAX_DIM = 1024;

function fail(message: string): never {
  console.error(`main.ts: ${message}`);
  process.exit(1);
}

function pngDimensions(buf: Buffer): { width: number; height: number } {
  // Minimal PNG header check: signature + IHDR chunk.
  if (buf.length < 33) fail("entry.png is too small to be a PNG");
  if (buf[0] !== 0x89 || buf[1] !== 0x50 || buf[2] !== 0x4e || buf[3] !== 0x47) {
    fail("entry.png is not a PNG file");
  }
  const width = buf.readUInt32BE(16);
  const height = buf.readUInt32BE(20);
  return { width, height };
}

const here = fileURLToPath(new URL(".", import.meta.url));
const src = join(here, "entry.png");
if (!existsSync(src)) fail("entry.png not found next to main.ts");

const data = readFileSync(src);
if (data.length > MAX_BYTES) {
  fail(`entry.png is ${data.length} bytes, over the 1 MiB limit`);
}
const { width, height } = pngDimensions(data);
if (width > MAX_DIM || height > MAX_DIM) {
  fail(`entry.png is ${width}x${height}, over the 1024x1024 limit`);
}

const outDir = process.env.MAKEFUN_OUTPUT_DIR || "/output";
mkdirSync(outDir, { recursive: true });
const dest = join(outDir, "entry.png");
copyFileSync(src, dest);
const written = statSync(dest).size;
console.log(`main.ts: wrote ${dest} (${written} bytes, ${width}x${height})`);
