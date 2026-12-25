#!/usr/bin/env node
// verify_neg2_structure.js — 2026-12-25 1705z session, result 2 (fastlane).
// Machine verification of Lemma SQ on ALL slack = -2 classes of the even-M
// extension census: every span-argmin 5-subset must be square (W = H = span*)
// and contain a diagonal corner pair (SW&NE: v-saturation) or an anti-diagonal
// corner pair (NW&SE: u-saturation). Full C(size,5) enumeration, no pruning,
// independent of the census spanArgmin early-exit search.
// Also re-derives ncut5 / ndiagMin / slack from scratch (full enumeration) and
// checks them against the census l4viol records.
// Input : outputs/census-even-summary.json (key "l4viol", 40 records)
// Output: outputs/neg2-structure.jsonl + stdout PASS/FAIL
// Epistemic disclosure: 11x11 empty board remains UNKNOWN, verdicts not
// consumed, check.py/build.py not run (no repo checkout, standing disclosure).
'use strict';
const fs = require('fs');
const path = require('path');

const OUT = process.env.OUT || path.join(__dirname, '..', 'outputs');

function gcd3(a, b, c) {
  function g(a, b) { a = Math.abs(a); b = Math.abs(b); while (b) { [a, b] = [b, a % b]; } return a; }
  return g(g(a, b), c);
}
function buildBuckets(mmax) {
  const xs = [], ys = [], ss = [];
  const ymax = Math.floor(Math.sqrt(mmax));
  for (let x = 0; x <= ymax; x++) {
    const x2 = x * x;
    for (let y = x; y <= ymax; y++) {
      const s = x2 + y * y;
      if (s > mmax) break;
      xs.push(x); ys.push(y); ss.push(s);
    }
  }
  const N = ss.length;
  const cnt = new Int32Array(mmax + 1);
  for (let i = 0; i < N; i++) cnt[ss[i]]++;
  const start = new Int32Array(mmax + 2);
  for (let s = 0; s <= mmax; s++) start[s + 1] = start[s] + cnt[s];
  const pos = start.slice(0, mmax + 1);
  const bx = new Int32Array(N), by = new Int32Array(N);
  for (let i = 0; i < N; i++) { const s = ss[i]; const p = pos[s]++; bx[p] = xs[i]; by[p] = ys[i]; }
  return { start, bx, by, mmax };
}
function repsOf(B, M) {
  const out = [];
  for (let i = B.start[M]; i < B.start[M + 1]; i++) {
    const x = B.bx[i], y = B.by[i];
    if (x === 0) { out.push([0, y], [0, -y], [y, 0], [-y, 0]); }
    else if (y === 0) { out.push([x, 0], [-x, 0], [0, x], [0, -x]); }
    else if (x === y) { out.push([x, x], [x, -x], [-x, x], [-x, -x]); }
    else { out.push([x, y], [x, -y], [-x, y], [-x, -y], [y, x], [y, -x], [-y, x], [-y, -x]); }
  }
  return out;
}
function classesOf(reps, q0) {
  const map = new Map();
  for (const [x, y] of reps) {
    const kx = ((x % q0) + q0) % q0, ky = ((y % q0) + q0) % q0;
    const key = kx + ',' + ky;
    if (!map.has(key)) map.set(key, { rho: [kx, ky], reps: [] });
    map.get(key).reps.push([x, y]);
  }
  const res = [];
  for (const { rho, reps: rs } of map.values()) {
    if (gcd3(rho[0], rho[1], q0) !== 1) continue;
    const wx = (q0 - rho[0]) % q0, wy = (q0 - rho[1]) % q0;
    const pts = rs.map(([x, y]) => [(x + wx) / q0, (y + wy) / q0]);
    res.push({ rho, w0: [wx, wy], pts });
  }
  return res;
}
// full enumeration metrics (no warm start, no pruning)
function all5subsets(pts, cb) {
  const n = pts.length, idx = [];
  (function rec(start) {
    if (idx.length === 5) { cb(idx.map(i => pts[i])); return; }
    for (let i = start; i < n; i++) { idx.push(i); rec(i + 1); idx.pop(); }
  })(0);
}
function spanOf(sub) {
  let x0 = Infinity, x1 = -Infinity, y0 = Infinity, y1 = -Infinity;
  for (const p of sub) { if (p[0] < x0) x0 = p[0]; if (p[0] > x1) x1 = p[0]; if (p[1] < y0) y0 = p[1]; if (p[1] > y1) y1 = p[1]; }
  return { W: x1 - x0, H: y1 - y0, x0, x1, y0, y1 };
}
function ndiagOf(sub) {
  let u0 = Infinity, u1 = -Infinity, v0 = Infinity, v1 = -Infinity;
  for (const p of sub) { const u = p[0] - p[1], v = p[0] + p[1]; if (u < u0) u0 = u; if (u > u1) u1 = u; if (v < v0) v0 = v; if (v > v1) v1 = v; }
  return { ur: u1 - u0, vr: v1 - v0, nd: Math.max(u1 - u0, v1 - v0) };
}
function hasPt(sub, x, y) { return sub.some(p => p[0] === x && p[1] === y); }

function main() {
  const summ = JSON.parse(fs.readFileSync(path.join(OUT, 'census-even-summary.json'), 'utf8'));
  const l4 = summ.l4viol || [];
  const MMAX = 4000000;
  const B = buildBuckets(MMAX);
  const outLines = [];
  let fails = 0;
  for (const rec of l4) {
    const { q0, M, w0 } = rec;
    const cls = classesOf(repsOf(B, M), q0).find(c => c.w0[0] === w0[0] && c.w0[1] === w0[1]);
    if (!cls) { console.log('FAIL class-not-found', q0, M, w0); fails++; continue; }
    const pts = cls.pts;
    // full enumeration
    let spanStar = Infinity, ndStar = Infinity;
    const spanArgminSubs = [];
    all5subsets(pts, sub => {
      const sp = spanOf(sub); const span = Math.max(sp.W, sp.H);
      if (span < spanStar) { spanStar = span; spanArgminSubs.length = 0; }
      if (span === spanStar) spanArgminSubs.push({ sub, sp });
      const nd = ndiagOf(sub).nd;
      if (nd < ndStar) ndStar = nd;
    });
    const n = spanStar + 1;
    const slack = 2 * n - 4 - ndStar;
    const row = { q0, M, w0, size: pts.length, nFull: n, ndFull: ndStar, slackFull: slack,
      nSpanArgminSubs: spanArgminSubs.length,
      censusN: rec.n, censusNd: rec.nd, censusS: rec.s,
      squareAll: spanArgminSubs.every(e => e.sp.W === e.sp.H && e.sp.W === spanStar),
      satAll: null, satTypes: [] };
    const sats = spanArgminSubs.map(e => {
      const vsat = hasPt(e.sub, e.sp.x0, e.sp.y0) && hasPt(e.sub, e.sp.x1, e.sp.y1);
      const usat = hasPt(e.sub, e.sp.x0, e.sp.y1) && hasPt(e.sub, e.sp.x1, e.sp.y0);
      return vsat ? 'v' : (usat ? 'u' : 'none');
    });
    row.satTypes = sats;
    row.satAll = sats.every(t => t !== 'none');
    const ok = (n === rec.n) && (ndStar === rec.nd) && (slack === rec.s) && (slack === -2) && row.squareAll && row.satAll;
    if (!ok) fails++;
    row.PASS = ok;
    outLines.push(JSON.stringify(row));
  }
  fs.writeFileSync(path.join(OUT, 'neg2-structure.jsonl'), outLines.join('\n') + '\n');
  console.log(`neg2 classes: ${l4.length}, fails: ${fails}`);
  for (const line of outLines) { const r = JSON.parse(line); console.log(r.PASS ? 'PASS' : 'FAIL', 'q0=' + r.q0, 'M=' + r.M, 'w0=[' + r.w0 + ']', 'spanArgminSubs=' + r.nSpanArgminSubs, 'squareAll=' + r.squareAll, 'sat=' + r.satTypes.join(',')); }
  console.log(fails === 0 ? 'ALL PASS' : 'FAIL');
  process.exit(fails === 0 ? 0 : 1);
}
main();
