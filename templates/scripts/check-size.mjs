// Fails if any source file exceeds MAX_LINES. Usage: node scripts/check-size.mjs [dir...]
import { readdirSync, readFileSync, statSync } from "node:fs";
import { join, extname } from "node:path";

const MAX_LINES = 400;
const EXT = new Set([".ts", ".tsx", ".js", ".jsx", ".mjs", ".cjs", ".vue", ".svelte", ".py"]);
const SKIP = new Set(["node_modules", "dist", "build", ".git", "coverage", ".venv", "legacy"]);
const roots = process.argv.slice(2).length ? process.argv.slice(2) : ["."];
const offenders = [];
let scanned = 0;

function walk(dir) {
  let entries;
  entries = readdirSync(dir); // Missing or unreadable requested roots must fail.
  for (const name of entries) {
    if (SKIP.has(name)) continue;
    const path = join(dir, name);
    if (statSync(path).isDirectory()) walk(path);
    else if (EXT.has(extname(name))) {
      scanned += 1;
      const text = readFileSync(path, "utf8");
      const lines = text ? text.replace(/\r?\n$/, "").split(/\r?\n/).length : 0;
      if (lines > MAX_LINES) offenders.push(`${path}: ${lines} lines`);
    }
  }
}
roots.forEach(walk);
if (!scanned) {
  console.error("No supported source files found; specify the actual source directories.");
  process.exit(1);
}
if (offenders.length) {
  console.error(`Files over ${MAX_LINES} lines (split them by feature):\n` + offenders.join("\n"));
  process.exit(1);
}
console.log(`File size check passed (${scanned} files, max ${MAX_LINES} lines). Function limits require lint/review.`);
