// indep_verify_a2935.js — independent third-party verification of the
// 2d-diagonal-chain-ext-a29-35-1605z kit (7 witnesses a=29..35).
// Predicate: BigInt 4x4 determinant det[[x^2+y^2, x, y, 1]] == 0
//   <=> 4 points concyclic OR collinear (exact integer arithmetic).
// This is a 4th predicate family: disjoint from the kit's published two
// predicates (Ptolemy + det) and from the kit's own indep_verify_ext.py
// (Fraction circumcenter). Dihedral boxes are computed with 8 explicitly
// written transforms (no bit-flag routine). Chain continuity and embedding
// witnesses are derived from scratch.
// Coordinate convention (kit): index = x*b + y, x in [0,a-1], y in [0,b-1].
'use strict';
const fs = require('fs');
const KIT = process.env.KIT_A2935 || '/home/user/kit_a2935';

function det4row(p, q, r, s) {
  const row = (t) => [BigInt(t[0])*BigInt(t[0]) + BigInt(t[1])*BigInt(t[1]), BigInt(t[0]), BigInt(t[1]), 1n];
  const M = [row(p), row(q), row(r), row(s)];
  // Laplace expansion along the first column (entries x^2+y^2)
  let det = 0n;
  for (const i of [0,1,2,3]) {
    const sub = [];
    for (const j of [0,1,2,3]) if (j !== i) sub.push([M[j][1], M[j][2], M[j][3]]);
    const d3 = (m) => m[0][0]*(m[1][1]*m[2][2]-m[1][2]*m[2][1])
                   - m[0][1]*(m[1][0]*m[2][2]-m[1][2]*m[2][0])
                   + m[0][2]*(m[1][0]*m[2][1]-m[1][1]*m[2][0]);
    det += (i % 2 === 0 ? 1n : -1n) * M[i][0] * d3(sub);
  }
  return det;
}

function forbiddenCount(pts) {
  const n = pts.length;
  let bad = 0, total = 0;
  for (let i = 0; i < n; i++) for (let j = i+1; j < n; j++)
    for (let k = j+1; k < n; k++) for (let l = k+1; l < n; l++) {
      total++;
      if (det4row(pts[i], pts[j], pts[k], pts[l]) === 0n) bad++;
    }
  return { bad, total };
}

// 8 explicit dihedral transforms of an a x a board
function dihedral(a) {
  return [
    (x, y) => [x, y],
    (x, y) => [a-1-x, y],
    (x, y) => [x, a-1-y],
    (x, y) => [a-1-x, a-1-y],
    (x, y) => [y, x],
    (x, y) => [a-1-y, x],
    (x, y) => [y, a-1-x],
    (x, y) => [a-1-y, a-1-x],
  ];
}

// bounding box of a point set
function bbox(pts) {
  const xs = pts.map(p => p[0]), ys = pts.map(p => p[1]);
  return [Math.max(...xs) - Math.min(...xs) + 1, Math.max(...ys) - Math.min(...ys) + 1];
}

// all 8 dihedral bounding boxes of a witness on an a x a board
function allBoxes(pts, a) {
  return dihedral(a).map(f => bbox(pts.map(([x, y]) => f(x, y))));
}

// tight box = minimal area box (canonicalized w<=h)
function tightBox(pts, a) {
  let best = null;
  for (const [w, h] of allBoxes(pts, a)) {
    const area = w * h;
    const cw = Math.min(w, h), ch = Math.max(w, h);
    if (!best || area < best.area || (area === best.area && (cw < best.w || (cw === best.w && ch < best.h))))
      best = { area, w: cw, h: ch };
  }
  return [best.w, best.h];
}

// transform witness into the tight-box frame (translate to origin)
function tightFrame(pts, a) {
  let best = null;
  const T = dihedral(a);
  for (let t = 0; t < 8; t++) {
    const q = pts.map(([x, y]) => T[t](x, y));
    const [w, h] = bbox(q);
    if (!best || w * h < best.area) {
      const xs = q.map(p => p[0]), ys = q.map(p => p[1]);
      const ox = Math.min(...xs), oy = Math.min(...ys);
      best = { area: w * h, t, pts: q.map(([x, y]) => [x - ox, y - oy]), w, h };
    }
  }
  return best;
}

// chain continuity: N \ {p*} is a dihedral+translation image of P?
function chainStep(P, aP, N, aN) {
  const TP = dihedral(aP);
  for (const pstar of N) {
    const rest = N.filter(p => p !== pstar);
    for (let t = 0; t < 8; t++) {
      const img = P.map(([x, y]) => TP[t](x, y));
      const ix = Math.min(...img.map(p => p[0])), iy = Math.min(...img.map(p => p[1]));
      const rx = Math.min(...rest.map(p => p[0])), ry = Math.min(...rest.map(p => p[1]));
      const dx = rx - ix, dy = ry - iy;
      const moved = img.map(([x, y]) => [x + dx, y + dy]);
      const key = (arr) => arr.map(p => p[0] + ',' + p[1]).sort().join(';');
      if (key(moved) === key(rest)) return { added: pstar, transform: t, dx, dy };
    }
  }
  return null;
}

const toXY = (idxs, b) => idxs.map(i => [Math.floor(i / b), i % b]);

// ---- load witnesses ----
const files = [29, 30, 31, 32, 33, 34, 35].map(a => `output__extdiag_${a}x${a}_${a+7}.json`);
const w28 = JSON.parse(fs.readFileSync(KIT + '/extdiag_28x28_35.json', 'utf8'));
const witnesses = [w28, ...files.map(f => JSON.parse(fs.readFileSync(KIT + '/' + f, 'utf8')))];

const results = { witnesses: {}, chain: {}, embeddings: {}, strips: {} };
let allOk = true;

// ---- G1 + G2: forbidden quads and tight boxes ----
const expectBox = { 29: [19, 28], 30: [19, 30], 31: [22, 30], 32: [22, 32], 33: [22, 33], 34: [22, 34], 35: [22, 34] };
for (const w of witnesses) {
  const a = w.a, T = w.T;
  const pts = toXY(w.witness, a);
  const g1 = forbiddenCount(pts);
  const tb = tightBox(pts, a);
  const exp = expectBox[a];
  const boxOk = exp ? (tb[0] === exp[0] && tb[1] === exp[1]) : null;
  const countOk = pts.length === T;
  const ok = g1.bad === 0 && countOk && (a === 28 || boxOk);
  if (a !== 28 && !ok) allOk = false;
  results.witnesses[a] = { T, nPts: pts.length, forbidden: g1.bad, quads: g1.total, tightBox: tb, expectedBox: exp, boxOk, countOk, ok };
}

// ---- G3: chain continuity a=28 -> 35 ----
for (let i = 1; i < witnesses.length; i++) {
  const P = toXY(witnesses[i-1].witness, witnesses[i-1].a);
  const N = toXY(witnesses[i].witness, witnesses[i].a);
  const step = chainStep(P, witnesses[i-1].a, N, witnesses[i].a);
  const ok = step !== null;
  if (!ok) allOk = false;
  results.chain[`${witnesses[i-1].a}->${witnesses[i].a}`] = { ok, added: step ? step.added : null, transform: step ? step.transform : null };
}

// ---- G4: embedding witnesses for the 9 face lower-bound claims ----
const faceClaims = [
  { face: [19, 28], from: 29, T: 36 },
  { face: [19, 29], from: 29, T: 36 },
  { face: [19, 30], from: 30, T: 37 },
  { face: [22, 30], from: 31, T: 38 },
  { face: [22, 31], from: 31, T: 38 },
  { face: [22, 32], from: 32, T: 39 },
  { face: [22, 33], from: 33, T: 40 },
  { face: [22, 34], from: 35, T: 42 },
  { face: [22, 35], from: 35, T: 42 },
];
for (const c of faceClaims) {
  const src = witnesses.find(w => w.a === c.from);
  const pts = toXY(src.witness, src.a);
  const tf = tightFrame(pts, src.a);
  const [fw, fb] = c.face;
  const fits = tf.w <= fw && tf.h <= fb && tf.pts.every(([x, y]) => x >= 0 && x < fw && y >= 0 && y < fb);
  const g1 = forbiddenCount(tf.pts);
  const ok = fits && g1.bad === 0 && tf.pts.length === c.T;
  if (!ok) allOk = false;
  results.embeddings[`${fw}x${fb}`] = { from: c.from, claimedT: c.T, nPts: tf.pts.length, fits, forbidden: g1.bad, ok };
}

// ---- G5: strip arithmetic ----
// cap(19,b) >= b+7 for b=24..30 (b=24..27 from 1555z prior; b=28..30 checked here from boxes/T)
// cap(22,b) >= b+7 for b=30..35
const strip19 = [], strip22 = [];
for (let b = 28; b <= 30; b++) {
  // best T among witnesses whose tight box fits (19,b)
  let best = 0;
  for (const w of witnesses.slice(1)) {
    const pts = toXY(w.witness, w.a);
    const tf = tightFrame(pts, w.a);
    if (tf.w <= 19 && tf.h <= b) best = Math.max(best, tf.pts.length);
  }
  strip19.push({ b, bestT: best, claim: b + 7, ok: best >= b + 7 });
  if (best < b + 7) allOk = false;
}
for (let b = 30; b <= 35; b++) {
  let best = 0;
  for (const w of witnesses.slice(1)) {
    const pts = toXY(w.witness, w.a);
    const tf = tightFrame(pts, w.a);
    if (tf.w <= 22 && tf.h <= b) best = Math.max(best, tf.pts.length);
  }
  strip22.push({ b, bestT: best, claim: b + 7, ok: best >= b + 7 });
  if (best < b + 7) allOk = false;
}
results.strips.cap19 = strip19;
results.strips.cap22 = strip22;

results.verdict = allOk ? 'A2935-INDEP-OK' : 'A2935-INDEP-BAD';
process.stdout.write(JSON.stringify(results, null, 1) + '\n');
