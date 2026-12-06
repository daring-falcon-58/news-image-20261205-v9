// news-image-20261205 v9 — entrypoint (Node stdlib only).
//
// The entry image is drawn by draw_image.py (PIL, DejaVu fonts) in this
// same session and stored beside this file as entry.png. This program
// copies it, unchanged, to $MAKEFUN_OUTPUT_DIR/entry.png (default
// /output), after a JPEG magic-byte sanity check. The copy is byte for
// byte identical every run, so the two harness runs agree.
const fs = require("node:fs");
const path = require("node:path");

const src = path.join(__dirname, "entry.png");
const outDir = process.env.MAKEFUN_OUTPUT_DIR || "/output";
const dst = path.join(outDir, "entry.png");

const data = fs.readFileSync(src);
if (data.length < 3 || data[0] !== 0xff || data[1] !== 0xd8 || data[2] !== 0xff) {
  throw new Error("entry.png is not a JPEG (bad magic bytes)");
}
if (data.length > 1048576) {
  throw new Error("entry.png exceeds 1 MiB");
}
fs.mkdirSync(outDir, { recursive: true });
fs.writeFileSync(dst, data);
console.log("wrote " + data.length + " bytes to " + dst);
