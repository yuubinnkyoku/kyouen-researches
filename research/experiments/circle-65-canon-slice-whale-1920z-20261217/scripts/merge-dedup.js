#!/usr/bin/env node
// merge-dedup.js <seed.jsonl> <out.jsonl> <worker.jsonl>... — union merge for seeded (resume) parallel grinding.
// Splits: seed is base; worker splits must be byte-identical to seed if present, added only if absent.
// Dones: dedup by slice; duplicates must be byte-identical lines or it throws (real double-grind / accounting risk).
const fs = require("fs");
const [seedP, outP, ...workerPs] = process.argv.slice(2);
const seedLines = [];
for (const t of fs.readFileSync(seedP, "utf8").split("\n")) { const s = t.trim(); if (s) seedLines.push(s); }
const splitMap = new Map(), doneMap = new Map();
for (const s of seedLines) {
  let r; try { r = JSON.parse(s); } catch (e) { continue; }
  if (r.type === "split") splitMap.set(r.slice, s);
  else if (r.type === "done" && r.complete) doneMap.set(r.slice, s);
}
let newDones = 0, dedupIdentical = 0, newSplits = 0, splitMismatch = 0;
for (const w of workerPs) {
  for (const t of fs.readFileSync(w, "utf8").split("\n")) {
    const s = t.trim(); if (!s) continue;
    let r; try { r = JSON.parse(s); } catch (e) { continue; }
    if (r.type === "split") {
      const prev = splitMap.get(r.slice);
      if (prev === undefined) { splitMap.set(r.slice, s); newSplits++; seedLines.push(s); }
      else if (prev !== s) { splitMismatch++; console.error("SPLIT MISMATCH " + r.slice); }
    } else if (r.type === "done" && r.complete) {
      const prev = doneMap.get(r.slice);
      if (prev === undefined) { doneMap.set(r.slice, s); newDones++; seedLines.push(s); }
      else if (prev === s) dedupIdentical++;
      else throw new Error("CONFLICTING duplicate done slice: " + r.slice);
    }
  }
}
if (splitMismatch > 0) throw new Error(splitMismatch + " split mismatches");
fs.writeFileSync(outP, seedLines.join("\n") + "\n");
console.log(JSON.stringify({ mergedRecords: seedLines.length, seedDones: doneMap.size - newDones, newDones, dedupIdentical, newSplits, out: outP }));
