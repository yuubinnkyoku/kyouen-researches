// xcheck_same_e.js : same-e cluster DP split-tree comparison (extends 1720z observation)
// For each same-e cluster (size>1) among reps present in the given slice record files:
//   (a) compare splitMap entries at common split prefixes: c0/c1 must match if
//       same-e => same t-structure => same DP tree (K2564 e-structural determinism).
//   (b) compare done-slice leaves at common done slices: expected orbit-specific.
//       zero-leaf slices (c=0, no DFS) match trivially and are reported separately.
// usage: node xcheck_same_e.js <sliceFileA> <sliceFileB> ...
const fs = require('fs');
const files = process.argv.slice(2);
const data = new Map();
for (const f of files) {
  if (!fs.existsSync(f)) continue;
  for (const line of fs.readFileSync(f, 'utf8').split('\n')) {
    const t = line.trim(); if (!t) continue;
    let r; try { r = JSON.parse(t); } catch (e) { continue; }
    if (!data.has(r.rep)) data.set(r.rep, { splits: new Map(), done: new Map() });
    const d = data.get(r.rep);
    if (r.type === 'split') d.splits.set(r.slice, r.c0 + ',' + r.c1);
    else if (r.type === 'done' && r.complete) d.done.set(r.slice, r.leaves);
  }
}
const plan = fs.readFileSync('plan65.jsonl', 'utf8').trim().split('\n').map(JSON.parse);
const byE = new Map();
for (const p of plan) { if (!byE.has(p.e)) byE.set(p.e, []); byE.get(p.e).push(p.rep); }
const clusters = [...byE.entries()].filter(([e, reps]) => reps.length > 1);
let clusterChecked = 0, pairsChecked = 0, totalCommon = 0, totalMismatch = 0;
let doneCommon = 0, doneEqNonZero = 0, doneZeroBoth = 0;
const clusterResults = [];
for (const [e, reps] of clusters) {
  const avail = reps.filter(r => data.has(r));
  if (avail.length < 2) continue;
  clusterChecked++;
  let cCommon = 0, cMismatch = 0, cDone = 0, cEqNZ = 0, cZero = 0;
  for (let i = 0; i < avail.length; i++) for (let j = i + 1; j < avail.length; j++) {
    const A = data.get(avail[i]), B = data.get(avail[j]);
    pairsChecked++;
    for (const [s, v] of A.splits) {
      if (!B.splits.has(s)) continue;
      cCommon++; totalCommon++;
      if (B.splits.get(s) !== v) { cMismatch++; totalMismatch++; }
    }
    for (const [s, lv] of A.done) {
      if (!B.done.has(s)) continue;
      cDone++; doneCommon++;
      const lb = B.done.get(s);
      if (lv === lb) { if (lv === 0) { cZero++; doneZeroBoth++; } else { cEqNZ++; doneEqNonZero++; } }
    }
  }
  clusterResults.push({ e, reps: avail, commonSplits: cCommon, splitMismatch: cMismatch,
    commonDone: cDone, doneLeavesEqualNonZero: cEqNZ, doneBothZero: cZero });
}
console.log(JSON.stringify({ mode: 'xcheck_same_e', sliceFiles: files,
  clusterChecked, pairsChecked, commonSplits: totalCommon, splitC0C1Mismatch: totalMismatch,
  commonDoneSlices: doneCommon, doneLeavesEqualNonZero: doneEqNonZero, doneBothZeroLeaf: doneZeroBoth,
  verdict: totalMismatch === 0 ? 'ALL COMMON SPLITS c0/c1 MATCH (same-e => same DP tree)' : 'MISMATCH FOUND',
  clusters: clusterResults }, null, 1));
