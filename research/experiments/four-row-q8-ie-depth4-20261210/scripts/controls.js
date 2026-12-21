#!/usr/bin/env node
// controls.js <mode> — validation controls for depth5_search2.js machinery.
//  mode=A: positive control: add a synthetic template W=(1,1,1,1); 5 of them
//          at consecutive positions have u=(5,5,5,5) <= 7, so the search
//          MUST find 5-sets (machinery end-to-end test).
//  mode=B: relaxed threshold u <= 8 on the real catalog, rep 0 (local):
//          the 5-set {local@0..4} (u=(6,8,8,6)) MUST be found; with
//          threshold 7 it is correctly absent.
'use strict';

const mode = process.argv[2] || 'A';
const THRESH = mode === 'B' ? 8 : 7;

const FAMILIES = [
  [1, 3, 3, 1],
  [35, 51, 63, 73],
  [1331, 1935, 2391, 2773],
  [50543, 73479, 90795, 105301],
  [445465, 715719, 908883, 1067653],
  [98119, 1096275, 1547259, 1893727],
];

const TPL = [];
TPL.push({ name: 'local', W: FAMILIES[0] });
for (let i = 1; i < FAMILIES.length; i++) {
  const W = FAMILIES[i];
  TPL.push({ name: 'f' + i + 'T', W });
  TPL.push({ name: 'f' + i + 'M', W: [W[3], W[2], W[1], W[0]] });
}
if (mode === 'A') TPL.push({ name: 'fake', W: [1, 1, 1, 1] });
const NT = TPL.length;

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

const rowMap = [new Map(), new Map(), new Map(), new Map()];
const rowSize = [0, 0, 0, 0];
const circles = [];
let w = 0;
let foundCount = 0;
let leafCount = 0;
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
    if (rowSize[r] + add > THRESH) return -1;
  }
  return dw;
}

function dfs(j) {
  if (j === 5) {
    leafCount++;
    if (w >= 12) {
      foundCount++;
      const snap = circles.map((c) => [TPL[c.t].name, c.p / 2]);
      console.log('FOUND', JSON.stringify(snap), 'u=', rowSize.slice(), 'w=', w);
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
        const key = u * 33554432 + (p + 16777216);
        if (seen.has(key)) continue;
        seen.add(key);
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

let t1;
if (mode === 'A') {
  t1 = NT - 1; // fake template
} else {
  t1 = 0; // local
}
circles.push({ t: t1, p: 0 });
addCircle(t1, 0);
dfs(1);
console.log('CONTROL', mode, 'THRESH', THRESH, 'leaves', leafCount, 'found', foundCount, 'elapsed', ((Date.now() - t0) / 1000).toFixed(1) + 's');
