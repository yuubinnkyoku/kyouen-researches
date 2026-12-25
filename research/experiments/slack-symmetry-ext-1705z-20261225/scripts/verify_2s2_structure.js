#!/usr/bin/env node
// verify_2s2_structure.js — 2026-12-25 1705z session, result 3 (fastlane).
// Machine verification of Theorem 2s^2 (K3272): slack = -2 => M = 2*s^2,
// via the FULL structural chain proved there:
//   (1) Lemma SQ: span-argmin is unique-up-to-isometry square t x t with a
//       corner pair (v-sat {SW,NE} or u-sat {NW,SE});
//   (2) boundary kill: C ^ boundary(bbox) = exactly the corner pair
//       (any other boundary point forces 2cx in Z or 2cy in Z, hence with the
//       axis condition both reduced coordinate denominators <= 2, hence
//       point-denominator <= 2 < q0, contradicting primitivity);
//   (3) window counting: |C ^ interior(bbox)| = 3 exactly
//       (>= 3: the 3 non-corner points of the span-argmin are interior;
//        <= 3: 4 interior + SW would have span <= t-1 < span*);
//   (4) rho-action: the axis reflection preserves C; the 3 interior points
//       split as exactly 1 fixed point p* (on the axis) + 1 rho-pair
//       (>= 2 fixed points force 2cx, 2cy in Z => imprimitive);
//   (5) circle equation at p*: 2(x*-cx)^2 = R^2 => (q0*x*-w0x)^2 = M/2
//       => M = 2*s^2 with s = |q0*x*-w0x| in Z.
// Verified on: all 40 slack=-2 classes of the 1705z even census (odd q0)
// plus all slack=-2 classes rebuilt from the 4 published even-q0 case-3
// M values (84050, 638450, 791282, 949442; K2606) at even q0 in {4..12}.
// Full C(size,5) enumeration; deterministic.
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
function all5subsets(pts, cb) {
  const n = pts.length, idx = [];
  (function rec(start) {
    if (idx.length === 5) { cb(idx.map(i => pts[i])); return; }
    for (let i = start; i < n; i++) { idx.push(i); rec(i + 1); idx.pop(); }
  })(0);
}
function ndiagOf(sub) {
  let u0 = Infinity, u1 = -Infinity, v0 = Infinity, v1 = -Infinity;
  for (const p of sub) { const u = p[0] - p[1], v = p[0] + p[1]; if (u < u0) u0 = u; if (u > u1) u1 = u; if (v < v0) v0 = v; if (v > v1) v1 = v; }
  return Math.max(u1 - u0, v1 - v0);
}
// full-enumeration class metrics + ALL span-argmin subsets + structure
function analyzeClass(cls, q0, M) {
  const pts = cls.pts, w0 = cls.w0;
  let spanStar = Infinity, ndStar = Infinity;
  const argminSubs = [];
  all5subsets(pts, sub => {
    let x0 = Infinity, x1 = -Infinity, y0 = Infinity, y1 = -Infinity;
    for (const p of sub) { if (p[0] < x0) x0 = p[0]; if (p[0] > x1) x1 = p[0]; if (p[1] < y0) y0 = p[1]; if (p[1] > y1) y1 = p[1]; }
    const W = x1 - x0, H = y1 - y0, span = Math.max(W, H);
    if (span < spanStar) { spanStar = span; argminSubs.length = 0; }
    if (span === spanStar) argminSubs.push({ sub, x0, x1, y0, y1, W, H });
    const nd = ndiagOf(sub);
    if (nd < ndStar) ndStar = nd;
  });
  const n = spanStar + 1, slack = 2 * n - 4 - ndStar;
  return { pts, w0, spanStar, ndStar, n, slack, argminSubs };
}
const keyOf = p => p[0] + ',' + p[1];
function verifyStructure(cls, q0, M) {
  const a = analyzeClass(cls, q0, M);
  const out = { q0, M, w0: cls.w0, size: cls.pts.length, n: a.n, nd: a.ndStar, slack: a.slack,
    nSpanArgmin: a.argminSubs.length, checks: {}, PASS: false };
  if (a.slack !== -2) { out.PASS = null; return out; } // not a -2 class; caller filters
  const S = a.argminSubs[0];
  const { x0, x1, y0, y1 } = S;
  const t = a.spanStar;
  const inC = new Set(a.pts.map(keyOf));
  const has = p => inC.has(p[0] + ',' + p[1]);
  // saturation type of the span-argmin
  const vsat = has([x0, y0]) && has([x1, y1]);
  const usat = has([x0, y1]) && has([x1, y0]);
  out.checks.square = S.W === S.H && S.W === t;
  out.checks.satType = vsat ? 'v' : (usat ? 'u' : 'none');
  // (2) boundary kill: C ^ boundary = corner pair exactly
  const onBoundary = a.pts.filter(p => (p[0] === x0 || p[0] === x1 || p[1] === y0 || p[1] === y1) &&
    p[0] >= x0 && p[0] <= x1 && p[1] >= y0 && p[1] <= y1);
  const cornerPair = vsat ? [[x0, y0], [x1, y1]] : [[x0, y1], [x1, y0]];
  out.checks.boundaryIsCornerPair = onBoundary.length === 2 &&
    onBoundary.every(p => cornerPair.some(cp => cp[0] === p[0] && cp[1] === p[1]));
  // (3) window counting: interior = 3
  const interior = a.pts.filter(p => p[0] > x0 && p[0] < x1 && p[1] > y0 && p[1] < y1);
  out.checks.interior3 = interior.length === 3;
  // (4) rho preserves C; interior = 1 fixed + 1 pair
  let c; // axis constant
  if (vsat) c = x0 + y0 + t; else c = x0 - y0; // v: x+y=c ; u: x-y=c (perp bisector of NW-SE)
  const rho = p => vsat ? [c - p[1], c - p[0]] : [p[1] + c, p[0] - c];
  const rhoImg = a.pts.map(rho).map(keyOf).sort().join(';');
  out.checks.rhoPreservesC = rhoImg === a.pts.map(keyOf).sort().join(';');
  const fixedInt = interior.filter(p => { const r = rho(p); return r[0] === p[0] && r[1] === p[1]; });
  out.checks.oneFixedInterior = fixedInt.length === 1;
  const nonFixedInt = interior.filter(p => { const r = rho(p); return !(r[0] === p[0] && r[1] === p[1]); });
  out.checks.pairInterior = nonFixedInt.length === 2 &&
    keyOf(rho(nonFixedInt[0])) === keyOf(nonFixedInt[1]);
  // at most one fixed point in ALL of C
  const fixedAll = a.pts.filter(p => { const r = rho(p); return r[0] === p[0] && r[1] === p[1]; });
  out.checks.atMostOneFixedAll = fixedAll.length === 1;
  // (5) circle equation at p*: (q0 x* - w0x)^2 = M/2
  const pstar = fixedAll[0];
  const lhs = (q0 * pstar[0] - cls.w0[0]) ** 2;
  out.checks.axisPointIdentity = lhs === M / 2;
  out.s = Math.abs(q0 * pstar[0] - cls.w0[0]);
  out.pstar = pstar;
  out.M_is_2s2 = 2 * out.s * out.s === M;
  out.PASS = out.checks.square && out.checks.satType !== 'none' && out.checks.boundaryIsCornerPair &&
    out.checks.interior3 && out.checks.rhoPreservesC && out.checks.oneFixedInterior &&
    out.checks.pairInterior && out.checks.atMostOneFixedAll && out.checks.axisPointIdentity && out.M_is_2s2;
  return out;
}
function main() {
  const B = buildBuckets(4000000);
  const rows = [];
  let fails = 0, total = 0;
  // (a) the 40 odd-q0 census slack=-2 classes
  const summ = JSON.parse(fs.readFileSync(path.join(OUT, 'census-even-summary.json'), 'utf8'));
  for (const rec of summ.l4viol) {
    const cls = classesOf(repsOf(B, rec.M), rec.q0).find(c => c.w0[0] === rec.w0[0] && c.w0[1] === rec.w0[1]);
    const r = verifyStructure(cls, rec.q0, rec.M);
    total++; if (!r.PASS) fails++;
    rows.push(JSON.stringify({ ...r, src: 'census1705z' }));
  }
  // (b) published even-q0 case-3 M values (K2606), scan even q0 4..12
  const pubM = [84050, 638450, 791282, 949442];
  let foundEven = 0;
  for (const M of pubM) for (let q0 = 4; q0 <= 12; q0 += 2) {
    for (const cls of classesOf(repsOf(B, M), q0)) {
      if (cls.pts.length < 5) continue;
      const r = verifyStructure(cls, q0, M);
      if (r.PASS === null) continue; // not slack=-2
      total++; foundEven++; if (!r.PASS) fails++;
      rows.push(JSON.stringify({ ...r, src: 'K2606pub' }));
    }
  }
  fs.writeFileSync(path.join(OUT, '2s2-structure.jsonl'), rows.join('\n') + '\n');
  console.log(`verified: ${total} slack=-2 classes (${summ.l4viol.length} odd-q0 + ${foundEven} even-q0), fails: ${fails}`);
  for (const line of rows) { const r = JSON.parse(line); console.log(r.PASS ? 'PASS' : 'FAIL', 'q0=' + r.q0, 'M=' + r.M, 'w0=[' + r.w0 + ']', 'sat=' + r.checks.satType, 's=' + r.s, 'p*=[' + r.pstar + ']', 'int3=' + r.checks.interior3, 'axisId=' + r.checks.axisPointIdentity, '2s2=' + r.M_is_2s2); }
  console.log(fails === 0 ? 'ALL PASS' : 'FAIL');
  process.exit(fails === 0 ? 0 : 1);
}
main();
