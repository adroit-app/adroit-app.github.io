// Cuts the pictures the site shows out of whole-screen pictures of the VM.
// node scripts/screenshots/crop.mjs <folder with hero-light.png, hero-dark.png, …>
import { mkdir } from "node:fs/promises";
import { join } from "node:path";
import { fileURLToPath } from "node:url";
import sharp from "sharp";

const from = process.argv[2];
if (!from) throw new Error("name the folder the pictures are in");
const to = fileURLToPath(new URL("../../src/assets/screenshots/", import.meta.url));
await mkdir(to, { recursive: true });

// Pixels of a 2880x1800 screen whose window is zoomed: the window starts under the menu bar.
const WINDOW = { left: 0, top: 60, width: 2880, height: 1740 };
const CROPS = [
  { name: "workspace", of: "hero", at: WINDOW, corner: 34 },
  { name: "changes", of: "changes", at: WINDOW, corner: 34 },
  { name: "tree", of: "hero", at: { left: 14, top: 188, width: 682, height: 1544 }, corner: 16 },
  { name: "timeline", of: "hero", at: { left: 2312, top: 188, width: 554, height: 1096 }, corner: 16 },
  { name: "new-session", of: "new", at: { left: 712, top: 252, width: 784, height: 1476 }, corner: 16 },
  { name: "permission", of: "changes", at: { left: 712, top: 860, width: 980, height: 868 }, corner: 16 },
  { name: "appearance", of: "settings", at: { left: 362, top: 174, width: 2156, height: 1290 }, corner: 0 },
  { name: "phone", of: "phone", at: undefined, corner: 0 },
];

for (const { name, of, at, corner } of CROPS)
  for (const scheme of ["light", "dark"]) {
    const whole = sharp(join(from, `${of}-${scheme}.png`));
    const cut = at === undefined ? whole : whole.extract(at);
    const { data, info } = await cut.png().toBuffer({ resolveWithObject: true });
    const mask = Buffer.from(
      `<svg width="${info.width}" height="${info.height}"><rect width="100%" height="100%" rx="${corner}"/></svg>`,
    );
    await sharp(data)
      .composite([{ input: mask, blend: "dest-in" }])
      .png({ compressionLevel: 9, palette: true, quality: 95 })
      .toFile(join(to, `${name}-${scheme}.png`));
  }
