#!/usr/bin/env node
// Grundy spectra for small-q geometry boards (PG(2,3) s=2, AG(2,3) s=2,
// AG(2,4) s=2, PG(2,4) s=2/s=3, AG(2,5) s=2) - full-subset DP.
// Game: players alternately add a stone; a move is legal iff every line
// contains <= s stones after the move; a player with no legal move loses
// (normal play). Terminal = maximal safe set. G(position)=mex of children.
'use strict';

// ---------- field arithmetic ----------
// GF(p) for p=3,5; GF(4)=GF(2)[t]/(t^2+t+1) with elements 0,1,2(t),3(t+1).
function makeField(q) {
  if (q === 4) {
    const add = (a, b) => (a ^ b);
    // t^2 = t+1: t*t=3, t*(t+1)=1, (t+1)^2=t
    const TAB = { '2,2': 3, '2,3': 1, '3,2': 1, '3,3': 2 };
    const mul = (a, b) => (a === 0 || b === 0 ? 0 : a === 1 ? b : b === 1 ? a : TAB[`${a},${b}`]);
    const inv = (a) => { for (let x = 1; x < 4; x++) if (mul(a, x) === 1) return x; throw new Error('inv0'); };
    return { q, add, sub: add, neg: (a) => a, mul, inv, els: [0, 1, 2, 3] };
  }
  const add = (a, b) => (a + b) % q;
  const sub = (a, b) => ((a - b) % q + q) % q;
  const neg = (a) => ((-a) % q + q) % q;
  const mul = (a, b) => (a * b) % q;
  const inv = (a) => { for (let x = 1; x < q; x++) if (mul(a, x) === 1) return x; throw new Error('inv0'); };
  const els = []; for (let i = 0; i < q; i++) els.push(i);
  return { q, add, sub, neg, mul, inv, els };
}

// ---------- board construction ----------
// AG(2,q): point (x,y) has index x*q+y. Lines: y = a x + b (a,b in GF(q))
// and x = c. Deterministic labeling.
function buildAG(q) {
  const F = makeField(q);
  const n = q * q;
  const idx = (x, y) => x * q + y;
  const lines = [];
  for (const a of F.els) for (const b of F.els) {
    let m = 0;
    for (const x of F.els) m |= 1 << idx(x, F.add(F.mul(a, x), b));
    lines.push(m);
  }
  for (const c of F.els) {
    let m = 0;
    for (const y of F.els) m |= 1 << idx(c, y);
    lines.push(m);
  }
  return { name: `AG(2,${q})`, n, lines };
}

// PG(2,q): point = 1-d subspaces, canonical reps: (1,a,b) [idx a*q+b],
// (0,1,a) [idx q*q+a], (0,0,1) [idx q*q+q]. Lines from covectors with the
// same canonical enumeration: point p on line (u,v,w) iff dot=0.
function buildPG(q) {
  const F = makeField(q);
  const pts = [];
  const ptIdx = new Map();
  const addPt = (x, y, z) => {
    const key = `${x},${y},${z}`;
    if (!ptIdx.has(key)) { ptIdx.set(key, pts.length); pts.push([x, y, z]); }
    return ptIdx.get(key);
  };
  for (const a of F.els) for (const b of F.els) addPt(1, a, b);
  for (const a of F.els) addPt(0, 1, a);
  addPt(0, 0, 1);
  const n = pts.length; // q^2+q+1
  const covs = [];
  for (const a of F.els) for (const b of F.els) covs.push([1, a, b]);
  for (const a of F.els) covs.push([0, 1, a]);
  covs.push([0, 0, 1]);
  const lines = [];
  for (const [u, v, w] of covs) {
    let m = 0;
    for (let i = 0; i < n; i++) {
      const [x, y, z] = pts[i];
      if (F.add(F.add(F.mul(u, x), F.mul(v, y)), F.mul(w, z)) === 0) m |= 1 << i;
    }
    lines.push(m);
  }
  return { name: `PG(2,${q})`, n, lines };
}

function designCheck(board, q, kind) {
  const { n, lines } = board;
  const lineSize = lines.map((m) => popcount(m));
  const expectLS = kind === 'PG' ? q + 1 : q;
  for (const m of lines) {
    if (popcount(m) !== expectLS) throw new Error(`line size != ${expectLS}`);
  }
  // every pair of points on exactly one line
  for (let i = 0; i < n; i++) for (let j = i + 1; j < n; j++) {
    let c = 0;
    for (const m of lines) if ((m >> i) & 1 && (m >> j) & 1) c++;
    if (c !== 1) throw new Error(`pair (${i},${j}) on ${c} lines`);
  }
  // distinct lines
  if (new Set(lines).size !== lines.length) throw new Error('duplicate lines');
  return { n, numLines: lines.length, lineSize: expectLS };
}

function popcount(x) { let c = 0; while (x) { x &= x - 1; c++; } return c; }

// ---------- DP ----------
function grundyDP(board, s) {
  const { n, lines } = board;
  const L = lines.length;
  const linesThru = Array.from({ length: n }, () => []);
  for (let li = 0; li < L; li++) for (let p = 0; p < n; p++) if ((lines[li] >> p) & 1) linesThru[p].push(li);
  const size = 1 << n;
  const safe = new Uint8Array(size);
  safe[0] = 1;
  for (let m = 1; m < size; m++) {
    const p = 31 - Math.clz32(m & -m); // lowest set bit index
    const m2 = m & (m - 1);
    if (!safe[m2]) { safe[m] = 0; continue; }
    let ok = 1;
    const lt = linesThru[p];
    for (let k = 0; k < lt.length; k++) {
      if (popcount(m & lines[lt[k]]) > s) { ok = 0; break; }
    }
    safe[m] = ok;
  }
  const g = new Uint8Array(size); // grundy for safe states
  let maxG = 0;
  // per (size, grundy) histogram of safe states; terminals per size
  const bySizeG = [];
  const termBySize = [];
  for (let m = size - 1; m >= 0; m--) {
    if (!safe[m]) continue;
    let seen0 = false, seen1 = false, seen2 = false, seen3 = false;
    let anyChild = false;
    for (let p = 0; p < n; p++) {
      if ((m >> p) & 1) continue;
      const c = m | (1 << p);
      if (!safe[c]) continue;
      anyChild = true;
      const gv = g[c];
      if (gv === 0) seen0 = true; else if (gv === 1) seen1 = true; else if (gv === 2) seen2 = true; else if (gv === 3) seen3 = true;
    }
    let gm;
    if (!anyChild) gm = 0;
    else if (!seen0) gm = 0;
    else if (!seen1) gm = 1;
    else if (!seen2) gm = 2;
    else if (!seen3) gm = 3;
    else { // general mex
      const seen = new Set();
      for (let p = 0; p < n; p++) {
        if ((m >> p) & 1) continue;
        const c = m | (1 << p);
        if (safe[c]) seen.add(g[c]);
      }
      gm = 0; while (seen.has(gm)) gm++;
    }
    g[m] = gm;
    if (gm > maxG) maxG = gm;
    const sz = popcount(m);
    if (!bySizeG[sz]) bySizeG[sz] = {};
    bySizeG[sz][gm] = (bySizeG[sz][gm] || 0) + 1;
    if (!anyChild) termBySize[sz] = (termBySize[sz] || 0) + 1;
  }
  // total safe positions
  let totalSafe = 0;
  for (let m = 0; m < size; m++) totalSafe += safe[m];
  const gHist = {};
  for (let m = 0; m < size; m++) if (safe[m]) gHist[g[m]] = (gHist[g[m]] || 0) + 1;
  return {
    board: board.name, s, n, numLines: L,
    totalSafe, gEmpty: g[0], maxG,
    gHistogram: Object.fromEntries(Object.entries(gHist).sort((a, b) => a[0] - b[0]).map(([k, v]) => [Number(k), v])),
    terminalsBySize: termBySize.map((v, i) => [i, v]).filter(([, v]) => v !== undefined),
    sizeGTable: bySizeG.map((h, i) => ({ size: i, g: Object.fromEntries(Object.entries(h || {}).map(([k, v]) => [Number(k), v]).sort((a, b) => a[0] - b[0])) })).filter((e) => e && Object.keys(e.g).length > 0),
  };
}

// ---------- main ----------
const EMIT = process.argv.includes('--emit-boards');
const OUT = process.env.OUTDIR || '.';

function main() {
  const boards = [
    { b: buildPG(3), s: 2, kind: 'PG', q: 3, tag: 'pg23' },
    { b: buildAG(3), s: 2, kind: 'AG', q: 3, tag: 'ag23' },
    { b: buildAG(4), s: 2, kind: 'AG', q: 4, tag: 'ag24' },
    { b: buildPG(4), s: 2, kind: 'PG', q: 4, tag: 'pg24' },
    { b: buildPG(4), s: 3, kind: 'PG', q: 4, tag: 'pg24' },
    { b: buildAG(5), s: 2, kind: 'AG', q: 5, tag: 'ag25' },
  ];
  if (EMIT) {
    const fs = require('fs');
    const seen = {};
    for (const { b, s, kind, q, tag } of boards) {
      const chk = designCheck(b, q, kind);
      const key = `${tag}_s${s}`;
      if (!seen[tag]) {
        seen[tag] = true;
        const linesTxt = [`${b.n} ${b.lines.length}`, ...b.lines.map(String)].join('\n') + '\n';
        fs.writeFileSync(`${OUT}/board_${tag}.txt`, linesTxt);
      }
      process.stderr.write(`emitted board_${tag}.txt (n=${chk.n} lines=${chk.numLines}) for s=${s}\n`);
    }
    return;
  }
  const results = [];
  for (const { b, s, kind, q } of boards) {
    const chk = designCheck(b, q, kind);
    const res = grundyDP(b, s);
    res.designCheck = { ...chk, kind };
    results.push(res);
    process.stderr.write(`${res.board} s=${s}: safe=${res.totalSafe} gEmpty=${res.gEmpty} maxG=${res.maxG} terms=${JSON.stringify(res.terminalsBySize)}\n`);
  }
  process.stdout.write(JSON.stringify({ generator: 'grundy.js v1', results }, null, 1) + '\n');
}

main();
