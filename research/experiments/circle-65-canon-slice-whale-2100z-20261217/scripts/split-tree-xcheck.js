// split-tree-xcheck.js <a.jsonl> <b.jsonl> : pairwise c0/c1 comparison of split records
const fs = require("fs");
function splits(p) {
  const m = new Map();
  for (const t of fs.readFileSync(p, "utf8").split("\n")) {
    const s = t.trim(); if (!s) continue;
    let r; try { r = JSON.parse(s); } catch (e) { continue; }
    if (r.type === "split") m.set(r.slice, r.c0 + "," + r.c1);
  }
  return m;
}
const [aP, bP] = process.argv.slice(2);
const a = splits(aP), b = splits(bP);
let common = 0, mism = 0, onlyA = 0, onlyB = 0;
for (const [k, v] of a) { if (b.has(k)) { common++; if (b.get(k) !== v) mism++; } else onlyA++; }
for (const k of b.keys()) if (!a.has(k)) onlyB++;
console.log(JSON.stringify({ mode: "xcheck-split-tree", a: aP, b: bP, splitsA: a.size, splitsB: b.size, common, mismatch: mism, onlyInA: onlyA, onlyInB: onlyB }));
