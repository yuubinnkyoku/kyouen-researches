#!/usr/bin/env node
// extract-increment.js <seed.jsonl> <out.jsonl> <worker.jsonl>... : done records not present in seed
const fs = require("fs");
const [seedP, outP, ...workerPs] = process.argv.slice(2);
const seedDones = new Set();
for (const t of fs.readFileSync(seedP, "utf8").split("\n")) {
  const s = t.trim(); if (!s) continue;
  let r; try { r = JSON.parse(s); } catch (e) { continue; }
  if (r.type === "done" && r.complete) seedDones.add(r.slice);
}
const out = []; const seen = new Set();
for (const w of workerPs) for (const t of fs.readFileSync(w, "utf8").split("\n")) {
  const s = t.trim(); if (!s) continue;
  let r; try { r = JSON.parse(s); } catch (e) { continue; }
  if (r.type === "done" && r.complete && !seedDones.has(r.slice) && !seen.has(r.slice)) { seen.add(r.slice); out.push(s); }
}
fs.writeFileSync(outP, out.join("\n") + "\n");
console.log(JSON.stringify({ incrementDones: out.length, out: outP }));
