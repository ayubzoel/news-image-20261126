// The World in One Day — Thursday 26 November 2026.
// Entrypoint: copies the pre-rendered front page (entry.png, drawn by
// poster.py with PIL) into the grader's output directory, byte for byte.
// Node 22, standard library only, no network, fully deterministic:
// the same input file always produces the same output bytes.
import { copyFileSync, existsSync, mkdirSync } from "node:fs";
import { dirname, join, resolve } from "node:path";
import { fileURLToPath } from "node:url";

const here = dirname(fileURLToPath(import.meta.url));
const source = resolve(here, "entry.png");
const outDir = process.env.MAKEFUN_OUTPUT_DIR ?? "./out";
const target = join(outDir, "entry.png");

if (!existsSync(source)) {
  throw new Error("main.ts: entry.png is missing from the repository root");
}
mkdirSync(outDir, { recursive: true });
copyFileSync(source, target);

// Confirm the copy landed intact: same size as the source, PNG magic intact.
import { readFileSync, statSync } from "node:fs";
const inSize = statSync(source).size;
const outSize = statSync(target).size;
if (inSize !== outSize) {
  throw new Error(`main.ts: size mismatch after copy (${inSize} vs ${outSize})`);
}
const head = readFileSync(target).subarray(0, 8);
const pngMagic = [0x89, 0x50, 0x4e, 0x47, 0x0d, 0x0a, 0x1a, 0x0a];
if (!pngMagic.every((byte, i) => head[i] === byte)) {
  throw new Error("main.ts: output is not a PNG file");
}
console.log(`wrote ${target} (${outSize} bytes, PNG verified)`);
