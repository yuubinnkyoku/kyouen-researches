#!/usr/bin/env node
// extract-inc2.js <seed.jsonl> <inc1.jsonl> <complete.jsonl> <out.jsonl>
// : done records in complete that are neither in seed nor in inc1 (the 2nd grind's increment).
const fs = require("fs");
const [seedP, inc1P, completeP, outP] = process.argv.slice(2);
const excl = new Set();
for (const p of [seedP, inc1P]) {
  for (const t of fs.readFileSync(p, "utf8").split("\n")) {
    const s = t.trim(); if (!s) continue;
    let r; try { r = JSON.parse(s); } catch (e) { continue; }
    if (r.type === "done" && r.complete) excl.add(r.slice);
  }
}
const out = []; const seen = new Set();
for (const t of fs.readFileSync(completeP, "utf8").split("\n")) {
  const s = t.trim(); if (!s) continue;
  let r; try { r = JSON.parse(s); } catch (e) { continue; }
  if (r.type === "done" && r.complete && !excl.has(r.slice) && !seen.has(r.slice)) { seen.add(r.slice); out.push(s); }
}
fs.writeFileSync(outP, out.join("\n") + "\n");
console.log(JSON.stringify({ seedDones: excl.size, increment2Dones: out.length, out: outP }));
