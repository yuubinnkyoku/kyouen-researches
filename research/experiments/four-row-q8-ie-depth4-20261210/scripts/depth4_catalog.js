#!/usr/bin/env node
// depth4_catalog.js <repIndex> — collect DISTINCT 4-sets (depth-4 IE term
// structures: connected, u_r <= 7, w4 >= 4) found by the same DFS as
// depth5_search2.js, canonicalized by translation (min position) and
// optionally reflection. Output: counts + weight/family histograms to
// depth4_catalog_rep<N>.json
'use strict';
const repList = (process.argv[2] || '0,1,2,3,4,5').split(',').map(Number);
const outSuffix = process.argv[3] || 'all';
const FAMILIES = [
  [1, 3, 3, 1],
  [35, 51, 63, 73],
  [1331, 1935, 2391, 2773],
  [50543, 73479, 90795, 105301],
  [445465, 715719, 908883, 1067653],
  [98119, 1096275, 1547259, 1893727],
];
const TPL = [{ name: 'local', W: FAMILIES[0] }];
for (let i = 1; i < FAMILIES.length; i++) {
  const W = FAMILIES[i];
  TPL.push({ name: 'f' + i + 'T', W });
  TPL.push({ name: 'f' + i + 'M', W: [W[3], W[2], W[1], W[0]] });
}
const NT = TPL.length;
const MIRROR = []; MIRROR[0] = 0;
for (let i = 1; i <= 5; i++) { MIRROR[2 * i - 1] = 2 * i; MIRROR[2 * i] = 2 * i - 1; }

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
const REPS = [0, 1, 3, 5, 7, 9];

const rowMap = [new Map(), new Map(), new Map(), new Map()];
const rowSize = [0, 0, 0, 0];
const circles = [];
let w = 0;
const seen = new Set();          // translation-canonical keys
const seenRefl = new Set();      // translation+reflection canonical keys
const weightHist = new Map();
const famHist = new Map();
const t0 = Date.now();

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
function tryAdd(t, p, j) {
  for (let q = 0; q < j; q++) if (circles[q].t === t && circles[q].p === p) return -2;
  let dw = 0;
  for (let q = 0; q < j; q++) {
    const rows = TAB[circles[q].t * NT + t].get(p - circles[q].p);
    if (rows) dw += rows;
  }
  if (dw === 0) return -1;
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
function canonKey(list) {
  // list: array of [t, p]; sort by (p, t); translate by min p
  const s = list.slice().sort((x, y) => x[1] - y[1] || x[0] - y[0]);
  const base = s[0][1];
  return s.map(c => c[0] + ':' + (c[1] - base)).join(',');
}
function reflKey(list) {
  return canonKey(list.map(c => [MIRROR[c[0]], -c[1]]));
}
function famOf(t) { return t === 0 ? 'L' : 'f' + Math.ceil(t / 2); }

function dfs(j) {
  if (j === 4) {
    // record distinct structure
    const list = circles.map(c => [c.t, c.p]);
    const k = canonKey(list);
    seen.add(k);
    const kr = reflKey(list);
    seenRefl.add(k < kr ? k : kr);
    weightHist.set(w, (weightHist.get(w) || 0) + 1);
    const fams = list.map(c => famOf(c[0])).sort().join('+');
    famHist.set(fams, (famHist.get(fams) || 0) + 1);
    return;
  }
  const dedupe = new Set();
  for (let i = 0; i < j; i++) {
    const ci = circles[i];
    for (let u = 0; u < NT; u++) {
      const tab = TAB[ci.t * NT + u];
      for (const d2 of tab.keys()) {
        const p = ci.p + d2;
        const key = u * 33554432 + (p + 16777216);
        if (dedupe.has(key)) continue;
        dedupe.add(key);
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
}
for (const t1 of repList) {
  circles.length = 0; circles.push({ t: t1, p: 0 });
  for (const m of rowMap) m.clear();
  rowSize[0] = rowSize[1] = rowSize[2] = rowSize[3] = 0;
  w = 0;
  addCircle(t1, 0);
  dfs(1);
  console.error('rep done', TPL[t1].name, 'elapsed', ((Date.now() - t0) / 1000).toFixed(1) + 's', 'distinctRefl', seenRefl.size);
}
const out = {
  roots: repList.map(i => TPL[i].name),
  distinct_translation: seen.size,
  distinct_translation_reflection: seenRefl.size,
  weight_hist: Object.fromEntries([...weightHist.entries()].sort((a, b) => a[0] - b[0])),
  family_hist: Object.fromEntries([...famHist.entries()].sort((a, b) => b[1] - a[1]).slice(0, 40)),
  elapsed_s: (Date.now() - t0) / 1000
};
require('fs').writeFileSync('/home/user/work/depth4_catalog_' + outSuffix + '.json', JSON.stringify(out, null, 1));
require('fs').writeFileSync('/home/user/work/depth4_keys_' + outSuffix + '.txt', [...seenRefl].join('\n'));
console.log(JSON.stringify(out));
