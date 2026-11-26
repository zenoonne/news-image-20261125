// main.ts — grader entrypoint for the news-image-20261125 bounty.
// It does not build anything: render.py already wrote ./entry.png next to this
// file. All this has to do is drop that PNG into the output directory the
// grader hands us, resolving paths from this script so the cwd never matters.
import { copyFileSync, mkdirSync } from "node:fs";
import { dirname, join, resolve } from "node:path";
import { fileURLToPath } from "node:url";

const here = dirname(fileURLToPath(import.meta.url));
const outDir = process.env.MAKEFUN_OUTPUT_DIR ?? "/output";
mkdirSync(outDir, { recursive: true });
copyFileSync(resolve(here, "entry.png"), join(outDir, "entry.png"));
console.log("wrote", join(outDir, "entry.png"));
