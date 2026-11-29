import { mkdirSync, readFileSync, writeFileSync } from "node:fs";
import path from "node:path";
import { fileURLToPath } from "node:url";

const MAX_BYTES = 1024 * 1024;
const MAX_DIMENSION = 1024;
const PNG_SIGNATURE = [137, 80, 78, 71, 13, 10, 26, 10];

function validatePng(data: Buffer): { width: number; height: number } {
  if (data.length > MAX_BYTES) {
    throw new Error(`entry.png is ${data.length} bytes, above the 1 MiB limit`);
  }

  if (data.length < 24) {
    throw new Error("entry.png is too short to contain a PNG header");
  }

  for (let index = 0; index < PNG_SIGNATURE.length; index += 1) {
    if (data[index] !== PNG_SIGNATURE[index]) {
      throw new Error("entry.png does not start with the PNG signature");
    }
  }

  const chunkLength = data.readUInt32BE(8);
  const chunkType = data.toString("ascii", 12, 16);
  if (chunkLength !== 13 || chunkType !== "IHDR") {
    throw new Error("entry.png does not start with a valid IHDR chunk");
  }

  const width = data.readUInt32BE(16);
  const height = data.readUInt32BE(20);
  if (width === 0 || height === 0 || width > MAX_DIMENSION || height > MAX_DIMENSION) {
    throw new Error(`entry.png has invalid dimensions ${width}x${height}`);
  }

  return { width, height };
}

const scriptDir = path.dirname(fileURLToPath(import.meta.url));
const sourcePath = path.join(scriptDir, "entry.png");
const outputDir = path.resolve(process.env.MAKEFUN_OUTPUT_DIR ?? "./out");
const destinationPath = path.join(outputDir, "entry.png");

const imageBytes = readFileSync(sourcePath);
const { width, height } = validatePng(imageBytes);

mkdirSync(outputDir, { recursive: true });
writeFileSync(destinationPath, imageBytes);

console.log(`Wrote ${destinationPath} (${width}x${height}, ${imageBytes.length} bytes)`);
