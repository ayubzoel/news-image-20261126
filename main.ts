// The World in One Day — Thursday 26 November 2026.
// Entrypoint for the make.fun bounty "Sum up 26 November's world news in
// one image". The poster itself is pre-rendered by poster.py (PIL) and
// committed in this repository as entry.png; this program simply copies it
// into the grader's output directory.
//
// Node 22, standard library only, no network, fully deterministic: the same
// bytes go in and the same bytes come out on every run.
import { copyFileSync, existsSync, mkdirSync, statSync } from "node:fs";
import { dirname, join } from "node:path";
import { fileURLToPath } from "node:url";

const IMAGE_NAME = "entry.png";

/** Directory that holds this script (and entry.png next to it). */
function scriptDir(): string {
  return dirname(fileURLToPath(import.meta.url));
}

/** Grader output directory, from the environment. */
function outputDir(): string {
  const dir = process.env.MAKEFUN_OUTPUT_DIR;
  if (!dir) {
    throw new Error("MAKEFUN_OUTPUT_DIR is not set");
  }
  return dir;
}

function main(): void {
  const here = scriptDir();
  const source = join(here, IMAGE_NAME);
  if (!existsSync(source)) {
    throw new Error(`poster image not found: ${source}`);
  }
  const targetDir = outputDir();
  mkdirSync(targetDir, { recursive: true });
  const target = join(targetDir, IMAGE_NAME);
  copyFileSync(source, target);
  // Guard against a partial copy: the output must be byte-for-byte the
  // same file we shipped, so compare sizes before declaring success.
  const sourceBytes = statSync(source).size;
  const bytes = statSync(target).size;
  if (bytes !== sourceBytes) {
    throw new Error(
      `copy mismatch: wrote ${bytes} bytes, expected ${sourceBytes}`,
    );
  }
  console.log(`wrote ${target} (${bytes} bytes)`);
}

main();
