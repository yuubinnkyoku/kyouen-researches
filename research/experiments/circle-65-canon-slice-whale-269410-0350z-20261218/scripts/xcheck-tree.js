// xcheck-tree.js <completeA.jsonl> <completeB.jsonl> : compare full DP split trees (slice -> c0/c1)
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
const A = splits(process.argv[2]), B = splits(process.argv[3]);
let common = 0, onlyA = 0, onlyB = 0, mism = 0;
for (const [k, v] of A) {
  if (!B.has(k)) { onlyA++; continue; }
  common++;
  if (B.get(k) !== v) mism++;
}
for (const k of B.keys()) if (!A.has(k)) onlyB++;
console.log(JSON.stringify({ splitsA: A.size, splitsB: B.size, common, mismatch: mism, onlyA, onlyB }));
