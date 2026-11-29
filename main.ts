// Entry program for news-image-20261128 (Node standard library only).
// The poster is the entry.png shipped beside this file; the program checks
// it against the gate limits (PNG, at most 1 MiB, at most 1024x1024) and
// copies it to the output directory: MAKEFUN_OUTPUT_DIR when set, else
// /output. Local run: mkdir -p out && MAKEFUN_OUTPUT_DIR=out node main.ts

import { copyFileSync, mkdirSync, readFileSync } from 'node:fs';
import { join } from 'node:path';
import { fileURLToPath } from 'node:url';

const MAX_BYTES = 1048576;
const MAX_SIDE = 1024;

const sourcePath = fileURLToPath(new URL('./entry.png', import.meta.url));
const data = readFileSync(sourcePath);

if (data.length < 33 || data.length > MAX_BYTES) {
  throw new Error(`entry.png is ${data.length} bytes; the gate allows at most ${MAX_BYTES}`);
}

const signature = [0x89, 0x50, 0x4e, 0x47, 0x0d, 0x0a, 0x1a, 0x0a];
for (let i = 0; i < signature.length; i++) {
  if (data[i] !== signature[i]) {
    throw new Error('entry.png does not begin with the PNG signature');
  }
}

// The first chunk after the signature is IHDR: 4 length bytes, the type
// "IHDR", then width and height as big-endian 32-bit integers.
if (data.toString('ascii', 12, 16) !== 'IHDR') {
  throw new Error('entry.png has no IHDR chunk where a PNG must have one');
}
const width = data.readUInt32BE(16);
const height = data.readUInt32BE(20);
if (width < 1 || height < 1 || width > MAX_SIDE || height > MAX_SIDE) {
  throw new Error(`entry.png is ${width}x${height}; the gate allows at most ${MAX_SIDE}x${MAX_SIDE}`);
}

const outDir = process.env.MAKEFUN_OUTPUT_DIR ?? '/output';
mkdirSync(outDir, { recursive: true });
copyFileSync(sourcePath, join(outDir, 'entry.png'));
console.log(`entry.png (${width}x${height}, ${data.length} bytes) written to ${outDir}`);
