// news-20261207-monday — entrypoint for make.fun bounty
// u-nenkmaulana98-ops-today-s-news-in-one-image-sum-up-55c7c202.
// Copies the poster PNG that ships beside this module into the output dir.
import { copyFileSync, existsSync, mkdirSync } from "node:fs";
import { dirname, join } from "node:path";
import { fileURLToPath } from "node:url";

const posterFileName = "entry.png";
const moduleDir = dirname(fileURLToPath(import.meta.url));
const posterSourcePath = join(moduleDir, posterFileName);
const outputDir = process.env.MAKEFUN_OUTPUT_DIR ?? "/output";
const posterTargetPath = join(outputDir, posterFileName);

if (!existsSync(posterSourcePath)) {
  throw new Error(`poster missing beside entrypoint: ${posterSourcePath}`);
}

mkdirSync(outputDir, { recursive: true });
copyFileSync(posterSourcePath, posterTargetPath);
console.log(`Monday 7 December 2026 poster copied to ${posterTargetPath}`);
