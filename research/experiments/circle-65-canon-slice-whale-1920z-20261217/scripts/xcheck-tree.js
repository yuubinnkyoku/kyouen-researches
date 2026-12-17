// xcheck-tree.js <a.jsonl> <b.jsonl> : compare split trees (slice -> c0/c1) pairwise
const fs = require("fs");
function readTree(p) {
  const m = new Map();
  for (const line of fs.readFileSync(p, "utf8").split("\n")) {
    const t = line.trim(); if (!t) continue;
    let r; try { r = JSON.parse(t); } catch (e) { continue; }
    if (r.type === "split") m.set(r.slice, { c0: r.c0, c1: r.c1 });
  }
  return m;
}
const A = readTree(process.argv[2]), B = readTree(process.argv[3]);
const common = [], onlyA = [], onlyB = [];
let mismatch = 0;
for (const [s, v] of A) {
  if (!B.has(s)) { onlyA.push(s); continue; }
  const w = B.get(s);
  if (v.c0 !== w.c0 || v.c1 !== w.c1) mismatch++;
  common.push(s);
}
for (const s of B.keys()) if (!A.has(s)) onlyB.push(s);
const out = {
  a: process.argv[2], b: process.argv[3],
  splitsA: A.size, splitsB: B.size, commonSplits: common.length,
  mismatch, onlyA: onlyA.length, onlyB: onlyB.length,
  identical: mismatch === 0 && onlyA.length === 0 && onlyB.length === 0 && common.length === A.size && common.length === B.size,
};
console.log(JSON.stringify(out));
