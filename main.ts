// news-image-20261206 entry (Node 22, standard library only).
// The entry image is the entry.png beside this file; the program copies it to
// /output/entry.png (or MAKEFUN_OUTPUT_DIR when the harness sets it).
// It runs offline, writes the same bytes on every run, and checks the gate
// limits (whole PNG, at most 1 MiB and 1024x1024) before finishing.

import { chmodSync, copyFileSync, existsSync, mkdirSync, readFileSync } from "node:fs";
import { join } from "node:path";
import { crc32 } from "node:zlib";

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
// Whole-PNG check: the gate requires every PNG chunk with its checksum, so
// walk the chunk stream and verify each chunk's CRC32 (type + data) and
// that the file ends exactly at IEND. A truncated or corrupt entry.png
// fails here instead of shipping a file the gate would refuse.
let off = 8;
let sawIend = false;
while (off + 8 <= buf.length) {
  const len = buf.readUInt32BE(off);
  const type = buf.toString("ascii", off + 4, off + 8);
  if (off + 12 + len > buf.length) {
    console.error(`gate: PNG chunk ${type} at ${off} is truncated`);
    process.exit(1);
  }
  const stored = buf.readUInt32BE(off + 8 + len);
  const actual = crc32(buf.subarray(off + 4, off + 8 + len));
  if (stored !== actual) {
    console.error(`gate: PNG chunk ${type} at ${off} has a bad CRC`);
    process.exit(1);
  }
  off += 12 + len;
  if (type === "IEND") {
    sawIend = true;
    break;
  }
}
if (!sawIend || off !== buf.length) {
  console.error("gate: entry.png does not end cleanly at IEND");
  process.exit(1);
}
if (!existsSync(OUT_DIR)) mkdirSync(OUT_DIR, { recursive: true });
// A previous run can leave a read-only entry.png behind; opening it for
// writing then fails with EACCES. Chmod our own stale file writable and
// retry instead of failing the whole run. /output itself is never removed.
try {
  copyFileSync(SRC, DEST);
} catch (err) {
  if ((err as NodeJS.ErrnoException).code === "EACCES" && existsSync(DEST)) {
    chmodSync(DEST, 0o644);
    copyFileSync(SRC, DEST);
  } else {
    throw err;
  }
}
// Verify the run's output byte for byte: a silent short write would hand
// the gate a corrupt file, and the two runs must be identical anyway.
const written = readFileSync(DEST);
if (!written.equals(buf)) {
  console.error("gate: /output/entry.png does not match entry.png after copy");
  process.exit(1);
}
console.log(`wrote ${DEST} (${written.length} bytes, ${width}x${height})`);
