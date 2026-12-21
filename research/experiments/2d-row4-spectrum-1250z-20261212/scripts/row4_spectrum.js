'use strict';
// row4_spectrum.js — kill-type spectrum analyzer for the 2D strip capacity
// cap(a,b) (q=4 curve game), generalized rows.
//
// For a target (a, b, T): enumerate ALL configurations that pass the two
// paper filters of Lemma R + Lemma S (K2159):
//   (R) each column (fixed x; a columns of height b) holds <= min(3,b) points;
//   (S) all cross-column pair sums are globally distinct (2+2 cocircular
//       <=> equal pair sums; within-column distinctness is automatic;
//       value range [1,2b-3] is automatic, so the budget sum C(k_x,2) <= 2b-3
//       follows from distinctness alone).
// Every survivor is then classified by its forbidden quads (ablib both
// predicates = authority; genQuads2d quad list cross-checked):
//   colType in {2+1+1, 1+1+1+1}  (2+2 excluded by (S), 3+1 never forbidden,
//                                 4+0 excluded by (R))
//   geom   in {circle, line}     (line = collinear4; 2+1+1-line impossible:
//                                 a non-vertical line meets each column once)
// and we record how many survivors are killed ONLY by 1+1+1+1 quads
// (the paper-auditability frontier of the K2188 technique).
//
// The enumeration is complete over the (R)+(S)-valid space, so
// "all survivors invalid" is a third-party reconfirmation of any published
// UNSAT@T for this board (a valid config must satisfy (R)+(S)).
//
// Usage: node row4_spectrum.js <a> <b> <T> [outPrefix]
const fs = require('fs');
const path = require('path');
const { genQuads2d } = require('./twod_capacity3.js');
const { forbidden4, forbidden4_rat } = require('./ablib.js');

const a = +process.argv[2];
const b = +process.argv[3];
const T = +process.argv[4];
const outPrefix = process.argv[5] || (a + 'x' + b + '_at' + T);
const n = a * b;
if (n > 32) { console.error('n > 32 not supported (single-word masks)'); process.exit(2); }
const kmax = Math.min(3, b);

// ---- quads (published engine) + ablib authority cross-check -------------
const { P, quads, nCol, nCirc } = genQuads2d(a, b);
let authorityMismatch = 0;
for (const [i, j, k, l] of quads) {
  const z = (p) => [p[0], p[1], 0];
  if (!forbidden4(z(P[i]), z(P[j]), z(P[k]), z(P[l])) ||
      !forbidden4_rat(z(P[i]), z(P[j]), z(P[k]), z(P[l]))) authorityMismatch++;
}
// triggers: trig[p] = list of triples (other points of a quad whose max point
// is p) — each quad is enumerated exactly once at its max point.
// quadGeom: published engine's own line/circle classification per quad
// (genQuads2d pushes collinear quads under nCol, concyclic under nCirc).
const trig = Array.from({ length: n }, () => []);
const quadGeom = new Map();
{
  const seen = new Set();
  for (const [i, j, k, l] of quads) {
    trig[l].push([i, j, k]);
    const key = i + ',' + j + ',' + k + ',' + l;
    seen.add(key);
  }
  // re-derive geom from the engine's predicates (same file): collinear first
  for (const [i, j, k, l] of quads) {
    const key = i + ',' + j + ',' + k + ',' + l;
    const q = [P[i], P[j], P[k], P[l]];
    const u = [q[1][0] - q[0][0], q[1][1] - q[0][1]];
    const v = [q[2][0] - q[0][0], q[2][1] - q[0][1]];
    const w = [q[3][0] - q[0][0], q[3][1] - q[0][1]];
    const cross = (p, r) => p[0] * r[1] - p[1] * r[0];
    quadGeom.set(key, (cross(u, v) === 0 && cross(u, w) === 0) ? 'line' : 'circle');
  }
}

// ---- column subsets -------------------------------------------------------
const colSubsets = [];
for (let x = 0; x < a; x++) {
  const list = [];
  for (let m = 0; m < (1 << b); m++) {
    const pts = [];
    for (let y = 0; y < b; y++) if (m & (1 << y)) pts.push(y);
    if (pts.length > kmax) continue;
    const sums = [];
    for (let i = 0; i < pts.length; i++) for (let j = i + 1; j < pts.length; j++) sums.push(pts[i] + pts[j]);
    let sumMask = 0;
    for (const s of sums) sumMask |= 1 << (s - 1); // sums are in [1, 2b-3]
    list.push({ size: pts.length, pts, sumMask });
  }
  list.sort((p, q) => p.size - q.size);
  colSubsets.push(list);
}

function C(nn, kk) { let r = 1; for (let i = 0; i < kk; i++) r = r * (nn - i) / (i + 1); return Math.round(r); }

// profile-valid config count (closed form, ordered profiles, no sums):
// sum over (k_1..k_a), k_x <= kmax, sum = T, of prod C(b, k_x)
let profOk = 0;
{
  const rec = (x, rem, w) => {
    if (x === a) { if (rem === 0) profOk += w; return; }
    for (let k = 0; k <= Math.min(kmax, rem); k++) rec(x + 1, rem - k, w * C(b, k));
  };
  rec(0, T, 1);
}

// ---- DFS over columns with Lemma S filter --------------------------------
let survivors = 0, allInvalid = 0, sumPrunedBranches = 0;
const profileCount = {};
const killTypes = {};
const only1111 = [];
const validFound = [];

function classifyKill(idxs, configMask) {
  const kinds = new Set();
  const quadList = [];
  const sorted = idxs.slice().sort((p, q) => p - q);
  for (const p of sorted) {
    for (const [i, j, k] of trig[p]) {
      if ((configMask & (1 << i)) && (configMask & (1 << j)) && (configMask & (1 << k))) {
        const geom = quadGeom.get(i + ',' + j + ',' + k + ',' + p);
        const cnt = {};
        for (let t = 0; t < 4; t++) {
          const pt = t === 0 ? P[i] : t === 1 ? P[j] : t === 2 ? P[k] : P[p];
          cnt[pt[0]] = (cnt[pt[0]] || 0) + 1;
        }
        const ct = Object.values(cnt).sort((x, y) => y - x).join('+');
        const kind = ct + '-' + geom;
        kinds.add(kind);
        quadList.push({ pts: [i, j, k, p], kind });
      }
    }
  }
  return { kinds, quadList };
}

function dfs(x, count, usedSums, cols) {
  if (x === a) {
    if (count !== T) return;
    survivors++;
    const prof = cols.map(c => c.size).sort((p, q) => q - p).join('+');
    profileCount[prof] = (profileCount[prof] || 0) + 1;
    const idxs = [];
    let mask = 0;
    for (let xx = 0; xx < a; xx++) for (const y of cols[xx].pts) { const i = xx * b + y; idxs.push(i); mask |= 1 << i; }
    const { kinds, quadList } = classifyKill(idxs, mask);
    if (kinds.size === 0) { validFound.push(idxs); return; }
    allInvalid++;
    for (const k of kinds) killTypes[k] = (killTypes[k] || 0) + 1;
    if (!kinds.has('2+1+1-circle')) {
      only1111.push({ config: idxs, kills: quadList.filter(q => q.kind.startsWith('1+1+1+1')).slice(0, 8) });
    }
    return;
  }
  for (const sub of colSubsets[x]) {
    if (count + sub.size > T) break; // ascending size: later subsets only bigger
    if (count + sub.size + (a - 1 - x) * kmax < T) continue; // cannot reach T
    if (sub.sumMask & usedSums) { sumPrunedBranches++; continue; }
    cols.push(sub);
    dfs(x + 1, count + sub.size, usedSums | sub.sumMask, cols);
    cols.pop();
  }
}
dfs(0, 0, 0, []);

// ---- report ----------------------------------------------------------------
const out = {
  a, b, T, n, kmax,
  quadsTotal: quads.length, nCol, nCirc, authorityMismatch,
  totalSubsets: C(n, T),
  profOk,
  sumPrunedBranches,
  survivors, allInvalid, validFound,
  profileCount, killTypes,
  only1111count: only1111.length,
  only1111: only1111.slice(0, 20),
};
fs.writeFileSync(path.join(__dirname, '..', 'output', 'sp_' + outPrefix + '.json'), JSON.stringify(out, null, 1));
console.log(JSON.stringify({
  a, b, T, quadsTotal: quads.length, nCol, nCirc, authorityMismatch,
  totalSubsets: out.totalSubsets, profOk, survivors, allInvalid,
  validFound: validFound.length, profileCount, killTypes, only1111count: only1111.length,
}, null, 1));
