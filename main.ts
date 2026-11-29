// news-image-20261129: copy the front-page infographic to /output/entry.png.
// Node 22, standard library only. No network.
import { copyFileSync, existsSync, mkdirSync, readFileSync, readdirSync, rmSync, statSync } from "node:fs";
import { join } from "node:path";

const outDir = process.env.MAKEFUN_OUTPUT_DIR ?? "/output";
const outPath = join(outDir, "entry.png");

mkdirSync(outDir, { recursive: true });
// Empty the output directory's contents (never the directory itself).
for (const entry of readdirSync(outDir)) {
  rmSync(join(outDir, entry), { recursive: true, force: true });
}

const src = new URL("./entry.png", import.meta.url);
if (!existsSync(src)) throw new Error("entry.png missing from repository");

// Fail fast if the image ever stops satisfying the gate: a whole PNG,
// at most 1 MiB and at most 1024 by 1024 pixels.
const source = readFileSync(src);
const PNG_MAGIC = Buffer.from([0x89, 0x50, 0x4e, 0x47, 0x0d, 0x0a, 0x1a, 0x0a]);
if (source.length > 1048576) throw new Error(`entry.png too large: ${source.length} bytes`);
if (!source.subarray(0, 8).equals(PNG_MAGIC)) throw new Error("entry.png is not a PNG");
const width = source.readUInt32BE(16);
const height = source.readUInt32BE(20);
if (width > 1024 || height > 1024) throw new Error(`entry.png too big: ${width}x${height}`);

copyFileSync(src, outPath);

// Read back and verify the written bytes match the source exactly.
const written = readFileSync(outPath);
if (!written.equals(source)) throw new Error("entry.png read-back mismatch");
console.log(`wrote ${outPath} (${written.length} bytes)`);
