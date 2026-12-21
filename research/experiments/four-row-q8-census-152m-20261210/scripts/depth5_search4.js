#!/usr/bin/env node
// depth5_search4.js <repIndex> — exhaustive search for 5-sets of DISTINCT
// catalog circles with u_r <= 7 for all rows (nonzero depth-5 IE terms).
// Extension of depth5_search2.js (K2055 kit) to the 15-template catalog of
// the B=1e8 census (K2057): adds families f7 = 9/1-gen4, f8 = (5371183,...,75476575) (new slope 181273/40152),
// f9 = 9/1-gen5 (72882971,105956667,130926327,151843969): 17-template catalog, 9 reps.
// Dedupe key widened: offsets now reach ~1.5e8, so key = u*2^32 + (p + 2^31).
// See depth5_search.js header for the completeness argument (connected
// sharing graph + spanning order). This version:
//  - excludes candidates identical to an existing circle,
//  - incremental row-union tracking (Map point->count, mutate/undo),
//  - numeric dedupe keys, per-rep invocation, progress logging.
// Output: stdout log; found sets appended to depth5_found_rep<repIndex>.jsonl

'use strict';

const repIndex = parseInt(process.argv[2] || '0', 10);

const FAMILIES = [
  [1, 3, 3, 1],
  [35, 51, 63, 73],
  [1331, 1935, 2391, 2773],
  [50543, 73479, 90795, 105301],
  [445465, 715719, 908883, 1067653],
  [98119, 1096275, 1547259, 1893727],
  [1919303, 2790267, 3447819, 3998665],
  [5371183, 43796547, 61704339, 75476575],
  [72882971, 105956667, 130926327, 151843969],
];

const TPL = [];
TPL.push({ name: 'local', W: FAMILIES[0] });
for (let i = 1; i < FAMILIES.length; i++) {
  const W = FAMILIES[i];
  TPL.push({ name: 'f' + i + 'T', W });
  TPL.push({ name: 'f' + i + 'M', W: [W[3], W[2], W[1], W[0]] });
}
const NT = TPL.length;

// offset tables: TAB[a*NT+b] = Map d2 -> rowCount (weight of that pair at that offset)
const TAB = [];
for (let a = 0; a < NT; a++) {
  for (let b = 0; b < NT; b++) {
    const m = new Map();
    const Wa = TPL[a].W, Wb = TPL[b].W;
    for (let r = 0; r < 4; r++) {
      for (const d2 of [Wa[r] + Wb[r], Wa[r] - Wb[r], -(Wa[r] + Wb[r]), -(Wa[r] - Wb[r])]) {
        if (a === b && d2 === 0) continue;
        m.set(d2, (m.get(d2) || 0) + 1);
      }
    }
    TAB[a * NT + b] = m;
  }
}
// sanity: no offset with weight > 2 (same-row double share) for a!=b
for (let a = 0; a < NT; a++)
  for (let b = 0; b < NT; b++) {
    if (a === b) continue;
    for (const w of TAB[a * NT + b].values()) if (w > 2) throw new Error('pair weight>2 ' + a + ',' + b);
  }

const REPS = [0, 1, 3, 5, 7, 9, 11, 13, 15]; // local, f1T..f8T
const t1 = REPS[repIndex];

// state
const rowMap = [new Map(), new Map(), new Map(), new Map()]; // point -> count
const rowSize = [0, 0, 0, 0];
const circles = []; // {t, p}
let w = 0; // total pair weight so far
let nodeCount = [0, 0, 0, 0, 0, 0];
let candCount = 0;
let foundCount = 0;
const t0 = Date.now();
let lastLog = t0;

const fs = require('fs');
const outPath = '/home/user/knowledge/kyouen-research/q8-census-staging/depth5_found_rep' + repIndex + '.jsonl';

function addCircle(t, p) {
  const W = TPL[t].W;
  for (let r = 0; r < 4; r++) {
    const a = (p - W[r]) / 2, b = (p + W[r]) / 2;
    const m = rowMap[r];
    let ca = m.get(a) || 0; m.set(a, ca + 1); if (ca === 0) rowSize[r]++;
    let cb = m.get(b) || 0; m.set(b, cb + 1); if (cb === 0) rowSize[r]++;
  }
}
function removeCircle(t, p) {
  const W = TPL[t].W;
  for (let r = 0; r < 4; r++) {
    const a = (p - W[r]) / 2, b = (p + W[r]) / 2;
    const m = rowMap[r];
    let ca = m.get(a); if (ca === 1) { m.delete(a); rowSize[r]--; } else m.set(a, ca - 1);
    let cb = m.get(b); if (cb === 1) { m.delete(b); rowSize[r]--; } else m.set(b, cb - 1);
  }
}
// check whether adding (t,p) keeps all rowSize <= 7; return added weight (dw) or -1
// also returns -2 if candidate equals an existing circle
function tryAdd(t, p, j) {
  for (let q = 0; q < j; q++) if (circles[q].t === t && circles[q].p === p) return -2;
  let dw = 0;
  for (let q = 0; q < j; q++) {
    const rows = TAB[circles[q].t * NT + t].get(p - circles[q].p);
    if (rows) dw += rows;
  }
  if (dw === 0) return -1; // spanning order: must share with >=1 earlier
  const W = TPL[t].W;
  for (let r = 0; r < 4; r++) {
    const a = (p - W[r]) / 2, b = (p + W[r]) / 2;
    const m = rowMap[r];
    let add = 2;
    if (m.has(a)) add--;
    if (m.has(b)) add--;
    if (rowSize[r] + add > 7) return -1;
  }
  return dw;
}

function dfs(j) {
  nodeCount[j]++;
  if (j === 5) {
    // full check: rowSize all <= 7 guaranteed incrementally; verify weight >= 12
    if (w >= 12) {
      foundCount++;
      const snap = circles.map((c) => [TPL[c.t].name, c.p / 2]);
      // minimal board width m for this configuration (points are (p+-W)/2)
      let mn = Infinity, mx = -Infinity;
      for (const c of circles) {
        const W = TPL[c.t].W;
        for (let r = 0; r < 4; r++) {
          mn = Math.min(mn, (c.p - W[r]) / 2);
          mx = Math.max(mx, (c.p + W[r]) / 2);
        }
      }
      const u = rowSize.slice();
      fs.appendFileSync(outPath, JSON.stringify({ circles: snap, u, weight: w, minM: mx - mn + 1 }) + '\n');
      if (foundCount <= 5) console.log('FOUND', JSON.stringify(snap), 'u=', u, 'minM=', mx - mn + 1);
    }
    return;
  }
  const seen = new Set();
  for (let i = 0; i < j; i++) {
    const ci = circles[i];
    for (let u = 0; u < NT; u++) {
      const tab = TAB[ci.t * NT + u];
      for (const d2 of tab.keys()) {
        const p = ci.p + d2;
        const key = u * 4294967296 + (p + 2147483648);
        if (seen.has(key)) continue;
        seen.add(key);
        candCount++;
        const dw = tryAdd(u, p, j);
        if (dw < 0) continue;
        const w2 = w + dw;
        const rem = 4 - j;
        const remPairs = (rem * (rem - 1)) / 2 + (j + 1) * rem;
        if (w2 + 2 * remPairs < 12) continue;
        circles.push({ t: u, p });
        const oldW = w; w = w2;
        addCircle(u, p);
        dfs(j + 1);
        removeCircle(u, p);
        w = oldW;
        circles.pop();
      }
    }
  }
  const now = Date.now();
  if (j === 3 && now - lastLog > 10000) {
    lastLog = now;
    console.log('rep', repIndex, TPL[t1].name, 'depth', j, 'nodes', nodeCount.join(','), 'cands', candCount, 'found', foundCount, 'elapsed', ((now - t0) / 1000).toFixed(1) + 's');
  }
}

circles.push({ t: t1, p: 0 });
addCircle(t1, 0);
dfs(1);
console.log('REP DONE', repIndex, TPL[t1].name, 'nodes', nodeCount.join(','), 'cands', candCount, 'found', foundCount, 'elapsed', ((Date.now() - t0) / 1000).toFixed(1) + 's');