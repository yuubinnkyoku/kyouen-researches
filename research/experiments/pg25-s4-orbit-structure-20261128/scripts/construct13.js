/* Explicit construction of the size-13 maximal safe sets from frames.
 * Rule: for a frame (4-arc) F = {A,B,C,D} in PG(2,5):
 *   S(F) = F  U  {diagonal points e_AB|CD, e_AC|BD, e_AD|BC}
 *          U  {y_side : harmonic conjugate of the diagonal point on the
 *               side w.r.t. the two frame points of that side}
 * Verified: bijection frames <-> size-13 maximal safe sets, all safe+maximal.
 */
'use strict';
const fs = require('fs');
const Q = 5;
const pts = [];
for (let a = 0; a < Q; a++) for (let b = 0; b < Q; b++) for (let c = 0; c < Q; c++) {
  if (!a && !b && !c) continue;
  if (!(a === 1 || (!a && b === 1) || (!a && !b && c === 1))) continue;
  pts.push([a, b, c]);
}
const N = pts.length;
const idx = new Map(); pts.forEach((p, i) => idx.set(p.join(','), i));
const lineMasks = [];
for (let a = 0; a < Q; a++) for (let b = 0; b < Q; b++) for (let c = 0; c < Q; c++) {
  if (!a && !b && !c) continue;
  if (!(a === 1 || (!a && b === 1) || (!a && !b && c === 1))) continue;
  let m = 0;
  for (let p = 0; p < N; p++) {
    const [x, y, z] = pts[p];
    if ((a * x + b * y + c * z) % Q === 0) m |= (1 << p);
  }
  lineMasks.push(m);
}
const linesThrough = Array.from({length: N}, () => []);
for (let L = 0; L < 31; L++) for (let p = 0; p < N; p++) if (lineMasks[L] & (1 << p)) linesThrough[p].push(L);
function lineThrough(p, q) { for (const L of linesThrough[p]) if (lineMasks[L] & (1 << q)) return L; throw new Error('no line'); }
function popcount(m) { let c = 0; while (m) { m &= m - 1; c++; } return c; }
function maskPts(m) { const r = []; for (let p = 0; p < N; p++) if (m & (1 << p)) r.push(p); return r; }
function safe(m, s) { for (const L of lineMasks) if (popcount(L & m) > s) return false; return true; }
function maximal(m, s) { if (!safe(m, s)) return false; for (let p = 0; p < N; p++) { if (m & (1 << p)) continue; if (safe(m | (1 << p), s)) return false; } return true; }
function isArc(m) {
  const P = maskPts(m);
  for (let i = 0; i < P.length; i++) for (let j = i+1; j < P.length; j++) for (let k = j+1; k < P.length; k++)
    if (lineMasks[lineThrough(P[i], P[j])] & (1 << P[k])) return false;
  return true;
}
function canon(v) {
  let lead = v[0] ? v[0] : (v[1] ? v[1] : v[2]);
  const inv = [0, 1, 3, 2, 4][lead];
  return v.map(t => (t * inv) % Q);
}
function ptIndex(v) { const j = idx.get(canon(v).join(',')); if (j === undefined) throw new Error('bad point ' + v); return j; }
// express e ~ u*A + w*B ; returns [u,w] (not both 0)
function solve2(A, B, e) {
  for (let u = 0; u < Q; u++) for (let w = 0; w < Q; w++) {
    if (!u && !w) continue;
    const v = [0, 1, 2].map(r => (u * A[r] + w * B[r]) % Q);
    if (v.every(t => t === 0)) continue;
    const cv = canon(v);
    if (cv.join(',') === pts[e].join(',')) return [u, w];
  }
  throw new Error('not on line');
}
// harmonic conjugate of e w.r.t. {A,B}: if e ~ u*A + w*B then y ~ u*A - w*B
function harm(Ap, Bp, e) {
  const [u, w] = solve2(pts[Ap], pts[Bp], e);
  const v = [0, 1, 2].map(r => ((u * pts[Ap][r] - w * pts[Bp][r]) % Q + Q) % Q);
  return ptIndex(v);
}
function constructS(F) { // F: array of 4 point indices (a frame)
  const S = new Set(F);
  const diag = [];
  const sides = [];
  const combos = [[0,1,2,3],[0,2,1,3],[0,3,1,2]];
  for (const [i, j, k, l] of combos) {
    const L1 = lineMasks[lineThrough(F[i], F[j])];
    const L2 = lineMasks[lineThrough(F[k], F[l])];
    const e = maskPts(L1 & L2)[0];
    diag.push(e); S.add(e);
    sides.push([F[i], F[j], e]);
  }
  // y on each of the 6 sides
  for (let i = 0; i < 4; i++) for (let j = i + 1; j < 4; j++) {
    const L = lineMasks[lineThrough(F[i], F[j])];
    const e = diag.find(d => (L >> d) & 1);
    const y = harm(F[i], F[j], e);
    S.add(y);
  }
  let m = 0; for (const p of S) m |= 1 << p;
  return m;
}

// enumerate all frames
const frames = [];
for (let a = 0; a < N; a++) for (let b = a+1; b < N; b++) for (let c = b+1; c < N; c++) for (let d = c+1; d < N; d++) {
  const m = (1<<a)|(1<<b)|(1<<c)|(1<<d);
  if (isArc(m)) frames.push([a, b, c, d]);
}
console.log('frames (4-arcs):', frames.length);
if (frames.length !== 15500) { console.error('FRAME COUNT MISMATCH'); process.exit(1); }

// construct S(F) for all frames, check safety+maximality, count distinct
const results = new Map(); // mask -> first frame
let bad = 0;
for (const F of frames) {
  const m = constructS(F);
  if (popcount(m) !== 13) { bad++; console.log('SIZE FAIL', F, popcount(m)); continue; }
  if (!safe(m, 4) || !maximal(m, 4)) { bad++; console.log('SAFE/MAX FAIL', F); continue; }
  if (!results.has(m)) results.set(m, F);
}
console.log('construction failures:', bad);
console.log('distinct S(F):', results.size);
console.log('rep in results?', results.has(0x000739e7) ? 'YES frame=' + results.get(0x000739e7) : 'NO');

// compare with the full dump of size-13 maximal safe sets
const buf = fs.readFileSync(process.argv[2] || 'masks25s4.bin');
const dumped13 = new Set();
for (let i = 0; i < buf.length; i += 4) {
  const m = buf.readUInt32LE(i);
  if (popcount(m) === 13) dumped13.add(m);
}
console.log('dumped size-13 masks:', dumped13.size);
let inDumpNotConstr = 0, inConstrNotDump = 0;
for (const m of dumped13) if (!results.has(m)) inDumpNotConstr++;
for (const m of results.keys()) if (!dumped13.has(m)) inConstrNotDump++;
console.log('in dump but not constructed:', inDumpNotConstr, ' / constructed but not in dump:', inConstrNotDump);
console.log('BIJECTION frames <-> size-13 orbit:', (results.size === 15500 && dumped13.size === 15500 && inDumpNotConstr === 0 && inConstrNotDump === 0) ? 'PASS' : 'FAIL');

// uniqueness: within each S(F), how many frames F' inside satisfy S(F') = S(F)?
let uniq1 = 0, uniqOther = 0;
const sample = [...results.entries()].slice(0, 2000);
for (const [m, F] of sample) {
  let cnt = 0;
  const inside = maskPts(m);
  for (let a = 0; a < 13; a++) for (let b = a+1; b < 13; b++) for (let c = b+1; c < 13; c++) for (let d = c+1; d < 13; d++) {
    const F2 = [inside[a], inside[b], inside[c], inside[d]];
    let fm = 0; for (const p of F2) fm |= 1 << p;
    if (!isArc(fm)) continue;
    if (constructS(F2) === m) cnt++;
  }
  if (cnt === 1) uniq1++; else uniqOther++;
}
console.log('sampled', sample.length, ': exactly-one-frame reproduces S:', uniq1, ' other:', uniqOther);

// FULL uniqueness sweep over all 15,500 sets + cross-ratio -1 check on all sides
let u1 = 0, uOther = 0, crFail = 0;
for (const [m, F] of results.entries()) {
  let cnt = 0;
  const inside = maskPts(m);
  for (let a = 0; a < 13; a++) for (let b = a+1; b < 13; b++) for (let c = b+1; c < 13; c++) for (let d = c+1; d < 13; d++) {
    const F2 = [inside[a], inside[b], inside[c], inside[d]];
    let fm = 0; for (const p of F2) fm |= 1 << p;
    if (!isArc(fm)) continue;
    if (constructS(F2) === m) cnt++;
  }
  if (cnt === 1) u1++; else { uOther++; console.log('MULTI', m.toString(16), cnt); }
}
console.log('FULL uniqueness: exactly-one =', u1, 'other =', uOther);
// cross-ratio check: on each side of each frame, cr(frame pair; diag, y) == -1
for (const F of frames) {
  const m = constructS(F);
  // recompute diag + y per side and check harmonic property directly:
  // y is harmonic conjugate by construction; instead verify |S∩side| pattern and
  // that y is the unique 4th point: cr check via parametrization
  for (let i = 0; i < 4; i++) for (let j = i + 1; j < 4; j++) {
    const L = lineMasks[lineThrough(F[i], F[j])];
    const onS = popcount(L & m);
    if (onS !== 4) { crFail++; console.log('side count fail', F, onS); }
  }
}
console.log('side-count failures (expect 0):', crFail);
