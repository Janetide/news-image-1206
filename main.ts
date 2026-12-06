// news-image-20261206 entry (Node 22, standard library only).
// The entry image is the entry.png beside this file; the program copies it to
// /output/entry.png (or MAKEFUN_OUTPUT_DIR when the harness sets it).
// It runs offline, writes the same bytes on every run, and checks the gate
// limits (whole PNG, at most 1 MiB and 1024x1024) before finishing.

import { copyFileSync, existsSync, mkdirSync, readFileSync, statSync } from "node:fs";
import { join } from "node:path";

const OUT_DIR = process.env.MAKEFUN_OUTPUT_DIR ?? "/output";
const SRC = new URL("./entry.png", import.meta.url);
const DEST = join(OUT_DIR, "entry.png");

const buf = readFileSync(SRC);
if (buf.length > 1048576) {
  console.error(`gate: entry.png is ${buf.length} bytes (max 1048576)`);
  process.exit(1);
}
const pngSig = [0x89, 0x50, 0x4e, 0x47, 0x0d, 0x0a, 0x1a, 0x0a];
const isPng = pngSig.every((v, i) => buf[i] === v);
if (!isPng || buf.toString("ascii", 12, 16) !== "IHDR") {
  console.error("gate: entry.png is not a PNG");
  process.exit(1);
}
const width = buf.readUInt32BE(16);
const height = buf.readUInt32BE(20);
if (width > 1024 || height > 1024 || width < 1 || height < 1) {
  console.error(`gate: entry.png is ${width}x${height} pixels (max 1024x1024)`);
  process.exit(1);
}
if (!existsSync(OUT_DIR)) mkdirSync(OUT_DIR, { recursive: true });
copyFileSync(SRC, DEST);
const written = statSync(DEST).size;
console.log(`wrote ${DEST} (${written} bytes, ${width}x${height})`);
