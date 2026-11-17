#!/usr/bin/env node
// Embeds the woff2 files listed in fonts/fonts.json into mockup.html as data URIs,
// between the /* fonts:start */ and /* fonts:end */ markers, so the mock opens
// offline and never asks a font server for anything.
//
//   node docs/plans/newsletter/tools/inline-fonts.mjs
//
// The files are embedded byte for byte; nothing here subsets or changes a font.
import { readFileSync, writeFileSync } from "node:fs";
import { dirname, join } from "node:path";
import { fileURLToPath } from "node:url";

const root = join(dirname(fileURLToPath(import.meta.url)), "..");
const manifest = JSON.parse(readFileSync(join(root, "fonts", "fonts.json"), "utf8"));

const faces = manifest.faces.map((face) => {
  const data = readFileSync(join(root, "fonts", face.file)).toString("base64");
  return `@font-face{font-family:"${face.family}";font-style:${face.style};font-weight:${face.weight};` +
    `font-display:swap;src:url(data:font/woff2;base64,${data}) format("woff2");unicode-range:${face.unicodeRange};}`;
});

const file = join(root, "mockup.html");
const html = readFileSync(file, "utf8");
const start = "/* fonts:start */";
const end = "/* fonts:end */";
const from = html.indexOf(start);
const to = html.indexOf(end);
if (from < 0 || to < from) {
  console.error("mockup.html has no /* fonts:start */ ... /* fonts:end */ block");
  process.exit(1);
}
writeFileSync(file, html.slice(0, from + start.length) + "\n" + faces.join("\n") + "\n" + html.slice(to));
console.log(`embedded ${faces.length} font faces into mockup.html`);
