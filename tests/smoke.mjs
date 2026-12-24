import assert from "node:assert/strict";
import { readFile } from "node:fs/promises";

const html = await readFile("dist/index.html", "utf8");
const base = (process.env.PAGES_BASE_PATH || "/").replace(/\/?$/, "/");
const entries = html.match(/<details\b.*?<\/details>/gs) ?? [];
const projects = [
  ["Blueprint", "https://github.com/simonteague6/Blueprint"],
  ["psst", "https://github.com/simonteague6/psst"],
  ["Home Lab"],
  ["Skill Shelf", "https://github.com/simonteague6/skill-shelf"],
  ["Next Word NN", "https://github.com/simonteague6/next-word-nn"],
  [
    "Trackmaster 125 Archive",
    "https://simonteague6.github.io/trackmaster-125-archive/",
  ],
  ["Jev Scam Detector", "https://github.com/SamuelSaylor/Jev-Scam-Detector"],
  ["Help Wanted", "https://github.com/SamuelSaylor/Help-Wanted"],
];

assert.equal(entries.length, projects.length);
projects.forEach(([name, url], index) => {
  const entry = entries[index];
  assert.ok(entry.split("</summary>")[0].includes(name), name);
  assert.equal(/^<details\b[^>]*\bopen\b/.test(entry), index === 0, name);
  assert.deepEqual(
    [...entry.matchAll(/href="([^"]+)"/g)].map((match) => match[1]),
    url ? [url] : [],
    name,
  );
  if (name === "Trackmaster 125 Archive") {
    assert.match(entry, />\s*Visit archive\s*</);
    assert.doesNotMatch(entry, /GitHub/);
  }
});

for (const pattern of [
  /<header\b.*?<\/header>/s,
  /<section id="contact".*?<\/section>/s,
]) {
  const region = html.match(pattern)[0];
  assert.deepEqual(
    [...region.matchAll(/href="(https:[^"]+)"/g)].map((match) => match[1]),
    [
      "https://github.com/simonteague6",
      "https://www.linkedin.com/in/simon-teague-596184381/",
      "https://x.com/SimonTeague6",
    ],
    pattern.source,
  );
}

for (const [, target] of html.matchAll(/href="#([^"]*)"/g)) {
  assert.ok(target && html.includes(`id="${target}"`), `Missing #${target}`);
}
assert.ok(html.includes('href="mailto:simon@dashf.com"'));

const resumeLinks = [
  ...html.matchAll(/<a ([^>]*href="[^"]+\.pdf"[^>]*)>\s*([^<]+)/g),
];
assert.deepEqual(
  resumeLinks.map(([, , label]) => label.trim()),
  ["View résumé", "View PDF", "Download"],
);
for (const [, attrs, label] of resumeLinks) {
  assert.ok(attrs.includes(`href="${base}resume.pdf"`));
  if (label.trim() === "Download") {
    assert.match(attrs, /\bdownload="simon_teague_resume\.pdf"/);
  } else {
    assert.match(attrs, /\btarget="_blank"/);
    assert.match(attrs, /\brel="noopener"/);
    assert.doesNotMatch(attrs, /\bdownload\b/);
  }
}
const resume = await readFile("public/resume.pdf");
for (const file of ["resume.pdf", "simon_teague_resume.pdf"]) {
  assert.deepEqual(await readFile(`dist/${file}`), resume, file);
}

const assets = [...html.matchAll(/(?:href|src)="(\/[^"]+)"/g)].map(
  ([, url]) => url.split("?")[0],
);
const stylesheet = assets.find((url) => url.endsWith(".css"));
assert.ok(stylesheet, "Missing stylesheet");
const css = await readFile(`dist/${stylesheet.slice(base.length)}`, "utf8");
assert.match(css, /carbon\.png/);
assert.doesNotMatch(html, /study\.webp|\/marks\/|id="chooser"/);
for (const [, url] of css.matchAll(/url\(["']?(\/[^"')]+)["']?\)/g)) {
  assets.push(url);
}
for (const url of assets) {
  assert.ok(url.startsWith(base), `Asset ${url} is outside ${base}`);
  await readFile(`dist/${url.slice(base.length)}`);
}
