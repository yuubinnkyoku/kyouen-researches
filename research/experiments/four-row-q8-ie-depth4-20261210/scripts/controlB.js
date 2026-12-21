#!/usr/bin/env node
// controlB.js <thresh> — local-only catalog, threshold from argv.
// thresh=8: the 5-set {local@0..4} (u=(6,8,8,6), w=22) MUST be found.
// thresh=7: local-only 5-sets must yield NONE (matches main result rep 0).
'use strict';
const THRESH = parseInt(process.argv[2] || '8', 10);
const W = [1, 3, 3, 1];
// local-local sharing: d2=+-2 (rows 0,3: weight 2), d2=+-6 (rows 1,2: weight 2)
const TAB = new Map([[2, 2], [-2, 2], [6, 2], [-6, 2]]);

const rowMap = [new Map(), new Map(), new Map(), new Map()];
const rowSize = [0, 0, 0, 0];
const circles = [];
let w = 0, found = 0, leaves = 0;

function addCircle(p) {
  for (let r = 0; r < 4; r++) {
    const a = (p - W[r]) / 2, b = (p + W[r]) / 2;
    const m = rowMap[r];
    let ca = m.get(a) || 0; m.set(a, ca + 1); if (ca === 0) rowSize[r]++;
    let cb = m.get(b) || 0; m.set(b, cb + 1); if (cb === 0) rowSize[r]++;
  }
}
function removeCircle(p) {
  for (let r = 0; r < 4; r++) {
    const a = (p - W[r]) / 2, b = (p + W[r]) / 2;
    const m = rowMap[r];
    let ca = m.get(a); if (ca === 1) { m.delete(a); rowSize[r]--; } else m.set(a, ca - 1);
    let cb = m.get(b); if (cb === 1) { m.delete(b); rowSize[r]--; } else m.set(b, cb - 1);
  }
}
function dfs(j) {
  if (j === 5) {
    leaves++;
    if (w >= 12) {
      found++;
      console.log('FOUND', JSON.stringify(circles.map((p) => p / 2)), 'u=', rowSize.slice(), 'w=', w);
    }
    return;
  }
  const seen = new Set();
  for (let i = 0; i < j; i++) {
    for (const d2 of TAB.keys()) {
      const p = circles[i] + d2;
      if (seen.has(p)) continue;
      seen.add(p);
      if (circles.includes(p)) continue;
      const dw = TAB.get(p - circles[i]); // >0 by construction from this source
      let tot = 0;
      for (let q = 0; q < j; q++) { const t = TAB.get(p - circles[q]); if (t) tot += t; }
      if (tot === 0) continue;
      const w2 = w + tot;
      const rem = 4 - j;
      const remPairs = (rem * (rem - 1)) / 2 + (j + 1) * rem;
      if (w2 + 2 * remPairs < 12) continue;
      let ok = true;
      for (let r = 0; r < 4; r++) {
        const a = (p - W[r]) / 2, b = (p + W[r]) / 2;
        let add = 2;
        if (rowMap[r].has(a)) add--;
        if (rowMap[r].has(b)) add--;
        if (rowSize[r] + add > THRESH) { ok = false; break; }
      }
      if (!ok) continue;
      circles.push(p);
      const oldW = w; w = w2;
      addCircle(p);
      dfs(j + 1);
      removeCircle(p);
      w = oldW;
      circles.pop();
    }
  }
}
circles.push(0);
addCircle(0);
dfs(1);
console.log('CONTROL-B thresh', THRESH, 'leaves', leaves, 'found', found);
