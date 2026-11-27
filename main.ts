// Friday Atlas — News 27 entry program.
// Copies the pre-rendered entry.png into the grader output directory.
// Node 22, stdlib only. All paths are resolved absolutely from this
// file's location (import.meta.url), never from the working directory:
// the grader runs from a different cwd and /bot is read-only.
import { copyFileSync, existsSync, mkdirSync } from "node:fs";
import { dirname, join } from "node:path";
import { fileURLToPath } from "node:url";

const here = dirname(fileURLToPath(import.meta.url));
const source = join(here, "entry.png");
const outDir = process.env.MAKEFUN_OUTPUT_DIR ?? "/output";

if (!existsSync(source)) {
  console.error(`entry.png missing next to main.ts: ${source}`);
  process.exit(1);
}

// Create the output folder if needed. Never delete it, never clear it:
// a plain copy needs no clearing, and on the grader /output is a mount
// point that must not be removed.
mkdirSync(outDir, { recursive: true });
copyFileSync(source, join(outDir, "entry.png"));
console.log(`copied entry.png -> ${join(outDir, "entry.png")}`);
