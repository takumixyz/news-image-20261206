// Entry for make.fun news-image-20261206: "Sum up 6 December's
// world news in one image". The image is drawn by render.py and
// stored as entry.png beside this file. This program copies it to
// the grader's output directory, checks it against the gate's
// limits, and writes nothing else. No network, no randomness:
// two runs write the same bytes.
//
// Run locally: mkdir -p out && MAKEFUN_OUTPUT_DIR=out node main.ts

import { copyFileSync, mkdirSync, readFileSync, statSync } from "node:fs";
import { join } from "node:path";

const MAX_BYTES = 1048576;
const MAX_WIDTH = 1024;
const MAX_HEIGHT = 1024;

const outDir = process.env.MAKEFUN_OUTPUT_DIR ?? "/output";
const src = new URL("./entry.png", import.meta.url);

mkdirSync(outDir, { recursive: true });
copyFileSync(src, join(outDir, "entry.png"));

// Report any gate limit the picture is past, on stderr, so a
// local run shows it before submission. The gate itself decides.
for (const problem of pictureProblems(src)) {
  console.error(problem);
}

function pictureProblems(file: URL): string[] {
  const found: string[] = [];
  const bytes = statSync(file).size;
  const head = readFileSync(file).subarray(0, 32);
  if (bytes > MAX_BYTES) {
    found.push(`picture cap: entry.png is ${bytes} bytes (max ${MAX_BYTES})`);
  }
  const size = pngSize(head);
  if (size === null) {
    found.push("picture: entry.png is not a PNG whose size can be read");
  } else if (size.width < 1 || size.height < 1) {
    found.push(`picture: entry.png is ${size.width}x${size.height} pixels`);
  } else if (size.width > MAX_WIDTH || size.height > MAX_HEIGHT) {
    found.push(
      `picture cap: entry.png is ${size.width}x${size.height} pixels ` +
        `(max ${MAX_WIDTH}x${MAX_HEIGHT})`,
    );
  }
  return found;
}

// Width and height from a PNG's IHDR chunk, or null when the
// file does not start with a PNG signature and IHDR.
function pngSize(b: Uint8Array): { width: number; height: number } | null {
  const sig = [0x89, 0x50, 0x4e, 0x47, 0x0d, 0x0a, 0x1a, 0x0a];
  if (b.length < 24 || !sig.every((v, i) => b[i] === v)) return null;
  if (String.fromCharCode(...b.subarray(12, 16)) !== "IHDR") return null;
  const u32 = (at: number): number =>
    ((b[at]! << 24) | (b[at + 1]! << 16) | (b[at + 2]! << 8) | b[at + 3]!) >>> 0;
  return { width: u32(16), height: u32(20) };
}
