#!/usr/bin/env node
// Static checks for the newsletter mock. No network and no dependencies:
//
//   node docs/plans/newsletter/tools/check.mjs
//
// Exits 1 and names every problem it finds. It checks the file, not how it looks:
// open mockup.html in a browser for that (README.md lists the screens).
import { existsSync, readFileSync } from "node:fs";
import { dirname, join } from "node:path";
import { fileURLToPath } from "node:url";

const root = join(dirname(fileURLToPath(import.meta.url)), "..");
const html = readFileSync(join(root, "mockup.html"), "utf8");
const readme = readFileSync(join(root, "README.md"), "utf8");
const problems = [];

// The embedded fonts are base64; keep them out of the text checks.
const fontsFrom = html.indexOf("/* fonts:start */");
const fontsTo = html.indexOf("/* fonts:end */");
if (fontsFrom < 0 || fontsTo < fontsFrom) problems.push("the /* fonts:start */ ... /* fonts:end */ block is missing");
const fontBlock = html.slice(fontsFrom, fontsTo);
const text = html.slice(0, fontsFrom) + html.slice(fontsTo);

// 1. Nothing is loaded from, or linked to, another host.
for (const m of text.matchAll(/(?:https?:)?\/\/[a-z0-9-]+(?:\.[a-z0-9-]+)+/gi)) problems.push(`external URL: ${m[0]}`);

// 2. No hostname is written into the copy, a form action or an email. Links in emails
//    are built from the {base_url} placeholder, which the app reads from configuration.
for (const m of text.matchAll(/\b[a-z0-9-]+(?:\.[a-z0-9-]+)*\.(?:com|org|net|dev|app|io|co|us|uk|tr|cloud|link)\b/gi)) {
  problems.push(`hostname in the page: ${m[0]}`);
}
for (const m of text.matchAll(/\baction="([^"]*)"/g)) {
  if (/[:]|^\/\//.test(m[1])) problems.push(`form action is not relative: ${m[1]}`);
}
if (/rel="canonical"/.test(text)) problems.push("a canonical link names a host; the page must not carry one");
if (!text.includes('"{base_url}"')) problems.push("the {base_url} placeholder is not defined in the script");

// 3. Every font is embedded, so the page never asks a font server for anything.
const faces = fontBlock.match(/@font-face\{[^}]*\}/g) || [];
if (faces.length === 0) problems.push("no fonts are embedded; run node tools/inline-fonts.mjs");
for (const face of faces) {
  if (!face.includes("src:url(data:font/woff2;base64,")) problems.push(`a font is not a data URI: ${face.slice(0, 80)}`);
}

// 4. Every image the page names is in images/.
const images = new Set([...text.matchAll(/images\/[a-z0-9-]+\.webp/g)].map((m) => m[0]));
for (const img of images) if (!existsSync(join(root, img))) problems.push(`missing image: ${img}`);

// 5. House style: no em dash or en dash in the mock or its README.
for (const [name, body] of [["mockup.html", text], ["README.md", readme]]) {
  const lines = body.split("\n");
  lines.forEach((line, i) => { if (/[\u2013\u2014]/.test(line)) problems.push(`${name}:${i + 1} has an em dash or en dash`); });
}

if (problems.length) {
  console.error(`${problems.length} problem(s):`);
  for (const p of problems) console.error(`  - ${p}`);
  process.exit(1);
}
console.log(`ok: ${faces.length} embedded font faces, ${images.size} images present, no external URL, no hostname, no em or en dash`);
