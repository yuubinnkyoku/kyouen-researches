#!/usr/bin/env node
// increment-extract2.js <seed.jsonl> <prevMerged.jsonl|-> <currentMerged.jsonl> <out.jsonl>
// : all records (split + done) in currentMerged that are in neither seed nor prevMerged.
// prevMerged "-" means no previous snapshot (increment relative to seed only).
const fs = require("fs");
const [seedP, prevP, curP, outP] = process.argv.slice(2);
function readRecs(p) {
  const splits = new Map(), dones = new Map();
  for (const t of fs.readFileSync(p, "utf8").split("\n")) {
    const s = t.trim(); if (!s) continue;
    let r; try { r = JSON.parse(s); } catch (e) { continue; }
    if (r.type === "split") splits.set(r.slice, s);
    else if (r.type === "done" && r.complete) dones.set(r.slice, s);
  }
  return { splits, dones };
}
const seed = readRecs(seedP);
const prev = prevP === "-" ? { splits: new Map(), dones: new Map() } : readRecs(prevP);
const cur = readRecs(curP);
const out = [];
let nSplit = 0, nDone = 0;
for (const [k, s] of cur.splits) {
  if (!seed.splits.has(k) && !prev.splits.has(k)) { out.push(s); nSplit++; }
}
for (const [k, s] of cur.dones) {
  if (!seed.dones.has(k) && !prev.dones.has(k)) { out.push(s); nDone++; }
}
fs.writeFileSync(outP, out.join("\n") + "\n");
console.log(JSON.stringify({ mode: "increment-extract2", newSplits: nSplit, newDones: nDone, out: outP }));
