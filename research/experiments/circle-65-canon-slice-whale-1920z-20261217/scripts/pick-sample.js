#!/usr/bin/env node
// pick-sample.js <seed.jsonl> <complete.jsonl> <out-only.txt> <out-list.json>
// Deterministic sample: 4 dones from the 1430z seed + 12 dones not in the seed, evenly spaced.
const fs = require("fs");
const [seedP, completeP, onlyP, listP] = process.argv.slice(2);
const seedDones = new Set();
for (const t of fs.readFileSync(seedP, "utf8").split("\n")) {
  const s = t.trim(); if (!s) continue;
  let r; try { r = JSON.parse(s); } catch (e) { continue; }
  if (r.type === "done" && r.complete) seedDones.add(r.slice);
}
const all = [], fresh = [];
for (const t of fs.readFileSync(completeP, "utf8").split("\n")) {
  const s = t.trim(); if (!s) continue;
  let r; try { r = JSON.parse(s); } catch (e) { continue; }
  if (r.type === "done" && r.complete) { all.push(r.slice); if (!seedDones.has(r.slice)) fresh.push(r.slice); }
}
const pick = (arr, n) => Array.from({ length: n }, (_, i) => arr[Math.floor(i * (arr.length - 1) / Math.max(n - 1, 1))]);
const sample = pick(seedDones.size ? [...seedDones] : all, 4).concat(pick(fresh, 12));
fs.writeFileSync(onlyP, sample.join("\n") + "\n");
fs.writeFileSync(listP, JSON.stringify({ sampleSize: sample.length, seedDerived: 4, fresh: 12, slices: sample }, null, 1) + "\n");
console.log(JSON.stringify({ sampleSize: sample.length }));
