/* orbit15-4 candidate characterization:
 * S(l, v, X) = X  U  ( U_{y in l\X} (line(v,y) \ {v, y}) )
 * for lines l, points v not on l, 3-subsets X of l.
 * Enumerate all, check safe+maximal+size15, assign orbit ids vs the dump.
 * Also: invariant battery for 15-2 vs 15-3 reps.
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
function matApplyPerm(M) {
  const perm = new Int8Array(N);
  for (let p = 0; p < N; p++) {
    const [x, y, z] = pts[p];
    const v = [0, 1, 2].map(r => (M[r][0] * x + M[r][1] * y + M[r][2] * z) % Q);
    let lead = v[0] ? v[0] : (v[1] ? v[1] : v[2]);
    let inv = 1; for (let f = 1; f < Q; f++) if ((lead * f) % Q === 1) { inv = f; break; }
    const w = v.map(t => (t * inv) % Q);
    perm[p] = idx.get(w.join(','));
  }
  return perm;
}
const GENS1 = [
  [[1, 1, 0], [0, 1, 0], [0, 0, 1]],
  [[1, 0, 0], [0, 1, 1], [0, 0, 1]],
  [[0, 1, 0], [0, 0, 1], [1, 0, 0]],
  [[2, 0, 0], [0, 1, 0], [0, 0, 1]],
];
function permApplyMask(perm, mask) { let r = 0; for (let p = 0; p < N; p++) if (mask & (1 << p)) r |= (1 << perm[p]); return r; }
const gens = GENS1.map(matApplyPerm);

// load dump, take size-15 masks, assign orbit ids by BFS classification
const buf = fs.readFileSync('masks25s4.bin');
const masks15 = [];
for (let i = 0; i < buf.length; i += 4) {
  const m = buf.readUInt32LE(i);
  if (popcount(m) === 15) masks15.push(m);
}
console.error('size-15 masks:', masks15.length);
const assign = new Map();
const orbitReps = [];
for (const m0 of masks15) {
  if (assign.has(m0)) continue;
  const oid = orbitReps.length;
  orbitReps.push(m0);
  const stack = [m0]; assign.set(m0, oid);
  while (stack.length) {
    const s = stack.pop();
    for (const g of gens) { const t = permApplyMask(g, s); if (!assign.has(t)) { assign.set(t, oid); stack.push(t); } }
  }
}
console.error('orbits among size-15:', orbitReps.length);
// order orbit ids as published (by rep mask ascending? published ids by first-found in dump order)
// We just report rep mask + size per orbit id:
const orbitInfo = orbitReps.map((r, i) => {
  let cnt = 0; for (const [k, v] of assign) if (v === i) cnt++;
  return { oid: i, rep: '0x' + r.toString(16).padStart(8, '0'), size: cnt };
});
console.error('orbitInfo', JSON.stringify(orbitInfo));

// enumerate (l, v, X)
function subsets3(arr) { const r = []; for (let i = 0; i < arr.length; i++) for (let j = i+1; j < arr.length; j++) for (let k = j+1; k < arr.length; k++) r.push([arr[i], arr[j], arr[k]]); return r; }
let total = 0, safeCnt = 0, maxCnt = 0;
const constructed = new Map(); // mask -> count of representations
const maxOrbitCount = new Map();
for (let L = 0; L < 31; L++) {
  const lpts = maskPts(lineMasks[L]);
  for (let v = 0; v < N; v++) {
    if (lineMasks[L] & (1 << v)) continue;
    const Y = lpts; // choose X subset of lpts, Y = rest
    for (const X of subsets3(lpts)) {
      const Yc = lpts.filter(p => !X.includes(p));
      let m = 0;
      for (const p of X) m |= 1 << p;
      let ok = true;
      for (const y of Yc) {
        const Lv = lineMasks[lineThrough(v, y)];
        const add = Lv & ~(1 << v) & ~(1 << y);
        m |= add;
      }
      total++;
      if (popcount(m) !== 15) { ok = false; }
      else if (safe(m, 4)) { safeCnt++; if (maximal(m, 4)) { maxCnt++; const k = m; constructed.set(k, (constructed.get(k) || 0) + 1); } }
    }
  }
}
console.log('(l,v,X) triples:', total, 'safe:', safeCnt, 'maximal:', maxCnt, 'distinct maximal sets:', constructed.size);
// which orbits do the maximal ones belong to?
const orbitHist = new Map();
for (const m of constructed.keys()) {
  const oid = assign.get(m);
  orbitHist.set(oid, (orbitHist.get(oid) || 0) + 1);
}
console.log('orbit membership of distinct constructed sets:', JSON.stringify([...orbitHist.entries()].map(([o, c]) => ({ rep: orbitInfo[o].rep, size: orbitInfo[o].size, distinct_sets: c }))));
// representation multiplicity distribution
const mult = new Map();
for (const c of constructed.values()) mult.set(c, (mult.get(c) || 0) + 1);
console.log('representation multiplicity hist:', JSON.stringify([...mult.entries()].sort((a, b) => a[0] - b[0])));
// does the orbit15-4 rep appear?
console.log('orbit15-4 rep 0x006b5f27 constructed?', constructed.has(0x006b5f27));
// coverage of orbit15-4: the orbit of the published rep 0x006b5f27
let oid154 = null;
for (const m of masks15) if (m === 0x006b5f27) { oid154 = assign.get(m); break; }
let inOrbit154 = 0;
for (const oid of assign.values()) if (oid === oid154) inOrbit154++;
console.log('orbit15-4 (rep 0x006b5f27) total members:', inOrbit154, ' constructed distinct in that orbit:', orbitHist.get(oid154));

// ---------- invariant battery 15-2 (0x00673e5d) vs 15-3 (0x00675cdd) ----------
function inv(S) {
  const P = maskPts(S);
  // per-point line profile
  const profs = [];
  for (const p of P) {
    const c = [0, 0, 0, 0, 0, 0];
    for (const L of linesThrough[p]) c[popcount(lineMasks[L] & S)]++;
    profs.push(c.join(','));
  }
  const profCount = {};
  for (const pr of profs) profCount[pr] = (profCount[pr] || 0) + 1;
  // collinear triples, arcs of size 4,5,6
  let triples = 0, arcs4 = 0, arcs5 = 0, arcs6 = 0;
  const n = P.length;
  const sub = (arr, k) => { const r = []; const rec = (st, i2) => { if (st.length === k) { r.push(st.slice()); return; } for (let j = i2; j < arr.length; j++) { st.push(arr[j]); rec(st, j + 1); st.pop(); } }; rec([], 0); return r; };
  function isArcPts(Pt) { for (let i = 0; i < Pt.length; i++) for (let j = i+1; j < Pt.length; j++) for (let k = j+1; k < Pt.length; k++) if (lineMasks[lineThrough(Pt[i], Pt[j])] & (1 << Pt[k])) return false; return true; }
  for (const t of sub(P, 3)) if (lineMasks[lineThrough(t[0], t[1])] & (1 << t[2])) triples++;
  for (const t of sub(P, 4)) if (isArcPts(t)) arcs4++;
  for (const t of sub(P, 5)) if (isArcPts(t)) arcs5++;
  for (const t of sub(P, 6)) if (isArcPts(t)) arcs6++;
  // pairs on 4-secants
  let p4 = 0;
  for (let i = 0; i < n; i++) for (let j = i+1; j < n; j++) if (popcount(lineMasks[lineThrough(P[i], P[j])] & S) === 4) p4++;
  return { profCount, triples, arcs4, arcs5, arcs6, p4 };
}
const A = inv(0x00673e5d), B = inv(0x00675cdd);
console.log('15-2 rep invariants:', JSON.stringify(A));
console.log('15-3 rep invariants:', JSON.stringify(B));
console.log('separating? triples', A.triples !== B.triples, 'arcs4', A.arcs4 !== B.arcs4, 'arcs5', A.arcs5 !== B.arcs5, 'arcs6', A.arcs6 !== B.arcs6, 'p4', A.p4 !== B.p4);
