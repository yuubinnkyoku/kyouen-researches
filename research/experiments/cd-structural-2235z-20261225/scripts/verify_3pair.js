#!/usr/bin/env node
// verify_3pair.js — independent brute-force verification of the structural
// identities (fastlane circle lane, 2215z session):
//
//  (1) LEM-UV: for type c/d classes, multiset(v-values) = +/- multiset(u-values)
//      (type c: negated; type d: equal), hence Ufull === Vfull.
//      For type a: u-values are sigma-invariant (each mirror pair has a
//      constant u); for type b: v-values are sigma-invariant.
//  (2) LEM-NDINV: for every 5-subset T of a mirror class,
//      V_T = U_{sigma(T)} (as ranges) and nd(T) = max(U_T, U_{sigma(T)}),
//      nd(sigma(T)) = nd(T).
//  (3) LEM-3PAIR: for T = two full mirror pairs + one singleton of a third
//      pair (or a fixed point), nd(T) = max(range(A ∪ {a_m}), range(A ∪ {b_m}))
//      where A = the 4 u-endpoints of the two full pairs and {a_m,b_m} = the
//      u-endpoints of the third pair / the fixed point's u-value (twice).
//
// Verification is by DIRECT enumeration of all 5-subsets of every c/d class
// (and a/b contrast sample) with size <= SIZEMAX in the band M <= MMAXV,
// comparing against the interval-formula values. Independent of the census
// ncut5/ndiagMin code paths (uses plain subset enumeration).
'use strict';
const fs = require('fs');

const MMAXV = parseInt(process.env.MMAXV || '300000', 10);
const Q0MAXV = parseInt(process.env.Q0MAXV || '49', 10);
const SIZEMAX = parseInt(process.env.SIZEMAX || '18', 10);
const MODE = process.argv[2] || 'odd';
const OUT = __dirname + '/../outputs';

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
      const s2 = x2 + y * y;
      if (s2 > mmax) break;
      xs.push(x); ys.push(y); ss.push(s2);
    }
  }
  const N = ss.length;
  const cnt = new Int32Array(mmax + 1);
  for (let i = 0; i < N; i++) cnt[ss[i]]++;
  const start = new Int32Array(mmax + 2);
  for (let s2 = 0; s2 <= mmax; s2++) start[s2 + 1] = start[s2] + cnt[s2];
  const pos = start.slice(0, mmax + 1);
  const bx = new Int32Array(N), by = new Int32Array(N);
  for (let i = 0; i < N; i++) { const s2 = ss[i]; const p = pos[s2]++; bx[p] = xs[i]; by[p] = ys[i]; }
  return { start, bx, by, mmax };
}
let BKTS = null;
function repsBrute(M) {
  const out = [];
  for (let i = BKTS.start[M]; i < BKTS.start[M + 1]; i++) {
    const x = BKTS.bx[i], y = BKTS.by[i];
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
function symTypes(w0, q0) {
  const t = [];
  if (((w0[0] + w0[1]) % q0 + q0) % q0 === 0) t.push('a');
  if (((w0[0] - w0[1]) % q0 + q0) % q0 === 0) t.push('b');
  if (w0[0] % q0 === 0) t.push('c');
  if (w0[1] % q0 === 0) t.push('d');
  return t;
}
function mirrorOf(type, q0) {
  // sigma in class coordinates
  if (type === 'a') return ([x, y]) => [1 - y, 1 - x];
  if (type === 'b') return ([x, y]) => [y, x];
  if (type === 'c') return ([x, y]) => [-x, y];
  return ([x, y]) => [x, -y];
}
function rangesOf(T) {
  let minu = Infinity, maxu = -Infinity, minv = Infinity, maxv = -Infinity;
  for (const [x, y] of T) {
    const u = x - y, v = x + y;
    if (u < minu) minu = u; if (u > maxu) maxu = u;
    if (v < minv) minv = v; if (v > maxv) maxv = v;
  }
  return { U: maxu - minu, V: maxv - minv };
}

function main() {
  BKTS = buildBuckets(MMAXV);
  let classesChecked = 0, subsetsChecked = 0;
  let uvFail = 0, ndinvFail = 0, pairFail = 0, f2checked = 0;
  const failRec = [];

  for (let q0 = 3; q0 <= Q0MAXV; q0 += 2) {
    for (let M = MODE === 'odd' ? 5 : 2; M <= MMAXV; M += (MODE === 'odd' ? 4 : 2)) {
      const reps = repsBrute(M);
      if (reps.length < 5) continue;
      for (const cl of classesOf(reps, q0)) {
        const types = symTypes(cl.w0, q0);
        if (types.length !== 1) continue;          // exactly one mirror type
        const type = types[0];
        if (cl.pts.length < 5 || cl.pts.length > SIZEMAX) continue;
        classesChecked++;
        const sigma = mirrorOf(type, q0);
        const pts = cl.pts;
        const idx = new Map(pts.map((p, i) => [p.join(','), i]));

        // (1) LEM-UV on full class
        const full = rangesOf(pts);
        const uvals = pts.map(p => p[0] - p[1]).sort((a, b) => a - b);
        let vvals = pts.map(p => p[0] + p[1]).sort((a, b) => a - b);
        let uvOk;
        if (type === 'c') uvOk = uvals.every((u, i) => u === -vvals[vvals.length - 1 - i]);
        else if (type === 'd') uvOk = uvals.every((u, i) => u === vvals[i]);
        else if (type === 'a') uvOk = pts.every(p => (p[0] - p[1]) === (1 - p[1]) - (1 - p[0]));
        else uvOk = pts.every(p => (p[0] + p[1]) === p[1] + p[0]);
        if (!uvOk) { uvFail++; failRec.push({ M, q0, w0: cl.w0, type, what: 'LEM-UV' }); continue; }

        // mirror index map
        const midx = pts.map(p => idx.get(sigma(p).join(',')));
        if (midx.some(i => i === undefined)) { failRec.push({ M, q0, w0: cl.w0, type, what: 'sigma-not-closed' }); continue; }

        // (2) LEM-NDINV over all 5-subsets
        const n = pts.length;
        const combo = [];
        (function rec(start) {
          if (combo.length === 5) {
            subsetsChecked++;
            const T = combo.map(i => pts[i]);
            const rT = rangesOf(T);
            const sT = combo.map(i => midx[i]);   // sigma(T) indices
            const rS = rangesOf(sT.map(i => pts[i]));
            // V_T = U_{sigma T} and U_T = V_{sigma T}
            const cdOk = (type === 'c' || type === 'd') ? (rT.V === rS.U && rT.U === rS.V) : (rT.U === rS.U && rT.V === rS.V);
            if (!cdOk) { ndinvFail++; if (ndinvFail < 5) failRec.push({ M, q0, w0: cl.w0, type, what: 'LEM-NDINV', rT, rS }); }
            // nd invariance
            const ndT = Math.max(rT.U, rT.V), ndS = Math.max(rS.U, rS.V);
            if (ndT !== ndS) { ndinvFail++; if (ndinvFail < 5) failRec.push({ M, q0, w0: cl.w0, type, what: 'nd-invariance', ndT, ndS }); }
            // (3) LEM-3PAIR: if T = 2 full pairs + 1 singleton, check formula
            const cnt = new Map();
            for (const i of combo) { const j = midx[i]; cnt.set(i, (cnt.get(i) || 0) + 1); cnt.set(j, (cnt.get(j) || 0) + 1); }
            // full pairs: indices i with midx[i] also in combo and i != midx[i]
            const inCombo = new Set(combo);
            const fulls = [...inCombo].filter(i => midx[i] !== i && inCombo.has(midx[i]));
            const fixeds = [...inCombo].filter(i => midx[i] === i);
            const singletons = [...inCombo].filter(i => midx[i] !== i && !inCombo.has(midx[i]));
            if ((type === 'c' || type === 'd') && fulls.length === 4 && singletons.length + fixeds.length === 1) {
              f2checked++;
              // A = u-endpoints of the 2 full pairs; {a,b} = endpoints of singleton's pair
              const pairKey = i => { const p = pts[i]; return type === 'c' ? 'y' + p[1] : 'x' + p[0]; };
              const sIdx = singletons.length ? singletons[0] : fixeds[0];
              const sPairMate = midx[sIdx];
              const A = [];
              for (const i of fulls) {
                const p = pts[i];
                // the pair's two u-values: p and its mate
                const q = pts[midx[i]];
                A.push(p[0] - p[1], q[0] - q[1]);
              }
              const p = pts[sIdx], q = pts[sPairMate];
              const ab = [p[0] - p[1], q[0] - q[1]];
              const lo = Math.min(...A), hi = Math.max(...A);
              const f1 = Math.max(hi, ab[0]) - Math.min(lo, ab[0]);
              const f2 = Math.max(hi, ab[1]) - Math.min(lo, ab[1]);
              const formula = Math.max(f1, f2);
              if (formula !== ndT) { pairFail++; if (pairFail < 5) failRec.push({ M, q0, w0: cl.w0, type, what: 'LEM-3PAIR', ndT, formula }); }
            }
            return;
          }
          if (n - start < 5 - combo.length) return;
          for (let i = start; i < n; i++) { combo.push(i); rec(i + 1); combo.pop(); }
        })(0);
      }
    }
  }
  const res = { mode: MODE, MMAXV, Q0MAXV, SIZEMAX, classesChecked, subsetsChecked, f2checked, uvFail, ndinvFail, pairFail };
  fs.writeFileSync(OUT + `/verify-3pair-${MODE}.json`, JSON.stringify(res, null, 1));
  if (failRec.length) fs.writeFileSync(OUT + `/verify-3pair-fail-${MODE}.jsonl`, failRec.map(r => JSON.stringify(r)).join('\n') + '\n');
  console.log(JSON.stringify(res, null, 1));
}
main();