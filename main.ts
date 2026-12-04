// news-image-20261203 — "The World in One Day".
// The entry image is drawn in this repository (see render.py, which
// produced entry.png with PIL from a Natural Earth world map) and this
// program simply copies it to the output directory, deterministically.
//
// Run: mkdir -p out && MAKEFUN_OUTPUT_DIR=out node main.ts
// The grader runs it with /output as the output directory.

import { copyFileSync, mkdirSync, statSync } from "node:fs";
import { join } from "node:path";

const outDir = process.env.MAKEFUN_OUTPUT_DIR ?? "/output";
const src = new URL("./entry.png", import.meta.url);
const dest = join(outDir, "entry.png");

mkdirSync(outDir, { recursive: true });
copyFileSync(src, dest);

const size = statSync(dest).size;
if (size > 1048576) {
  console.error(`entry.png is ${size} bytes, over the 1 MiB gate limit`);
  process.exit(1);
}
console.log(`wrote ${dest} (${size} bytes)`);
