import assert from "node:assert/strict";
import { readFile } from "node:fs/promises";

const html = await readFile("dist/index.html", "utf8");
const entries = html.match(/<details\b.*?<\/details>/gs) ?? [];
const projects = [
  ["Blueprint", "simonteague6/Blueprint"],
  ["psst", "simonteague6/psst"],
  ["Home Lab"],
  ["Skill Shelf", "simonteague6/skill-shelf"],
  ["Next Word NN"],
  ["Trackmaster 125 Archive"],
  ["Jev Scam Detector", "SamuelSaylor/Jev-Scam-Detector"],
  ["Help Wanted", "SamuelSaylor/Help-Wanted"],
];

assert.equal(entries.length, projects.length);
projects.forEach(([name, repo], index) => {
  const entry = entries[index];
  assert.ok(entry.split("</summary>")[0].includes(name), name);
  assert.equal(/^<details\b[^>]*\bopen\b/.test(entry), index === 0, name);
  assert.deepEqual(
    [...entry.matchAll(/href="([^"]+)"/g)].map((match) => match[1]),
    repo ? [`https://github.com/${repo}`] : [],
    name,
  );
});

for (const [, target] of html.matchAll(/href="#([^"]*)"/g)) {
  assert.ok(target && html.includes(`id="${target}"`), `Missing #${target}`);
}
assert.ok(html.includes('href="mailto:simon@dashf.com"'));
const resume = "/simon_teague_resume.pdf";
assert.ok(html.includes(`href="${resume}"`));
assert.deepEqual(
  await readFile(`dist${resume}`),
  await readFile(`public${resume}`),
);
