// wsearch34x.js â two-word (64-bit) mask port of the pinned wsearch34.js (md5 526cf1c3)
// for w=3, q=4 family (3,a,3) structural witness search at widths 33 <= m <= 63.
//
// Faithful port: every mask over row cells is represented as a pair of int32
// words (lo = cells 0..31, hi = cells 32..63). All logic, table semantics,
// pruning bounds (d > 32), reporting and the JSON output shape are identical
// to the pinned engine. FX stays scalar (it stores a single cell index).
// Calibration: must reproduce the pinned engine's configs/safe/deep/a0/a1/a2
// at m=23 (positive control a2=2) and m=28 (published ext28plus row), and the
// patched pinned engine (wsearch34p.js) at m=32.
//
// Usage: node wsearch34x.js <m> <Y> [--ia=lo] [--ib=hi] [--examples=N] [--quiet]
'use strict';
const S = require('./sat.js');

const argv = process.argv.slice(2);
const args = argv.filter(a => !a.startsWith('--'));
const m = Number(args[0]);
const Y = Number(args[1]);
const [o1, o2] = [0, 1, 2].filter(r => r !== Y);
const quiet = argv.includes('--quiet');
const maxEx = (() => { const f = argv.find(a => a.startsWith('--examples=')); return f ? Number(f.slice(11)) : 3; })();
if (!(4 <= m && m <= 63)) throw new Error('require 4 <= m <= 63');
const FULL_LO = m >= 32 ? -1 : (1 << m) - 1;          // all bits of the lo word when m >= 32
const FULL_HI = m > 32 ? (1 << (m - 32)) - 1 : 0;      // m <= 63 so m-32 <= 31
function bitLo(x) { return x < 32 ? (1 << x) : 0; }
function bitHi(x) { return x >= 32 ? (1 << (x - 32)) : 0; }
function setBit(loArr, hiArr, idx, x) { if (x < 32) loArr[idx] |= (1 << x); else hiArr[idx] |= (1 << (x - 32)); }
function pop(x) { x >>>= 0; x -= (x >> 1) & 0x55555555; x = (x & 0x33333333) + ((x >> 2) & 0x33333333); x = (x + (x >> 4)) & 0x0f0f0f0f; return (x * 0x01010101) >>> 24; }
function testBit(wlo, whi, t) { return t < 32 ? ((wlo >>> t) & 1) : ((whi >>> (t - 32)) & 1); }

function quadRoots(a, b, c) {
  if (a === 0) {
    if (b === 0) return [];
    const r = -c / b;
    return Number.isInteger(r) && r >= 0 && r < m ? [r] : [];
  }
  const disc = b * b - 4 * a * c;
  if (disc < 0) return [];
  const s = Math.sqrt(disc);
  if (s * s !== disc) return [];
  const out = [];
  for (const sg of [s, -s]) {
    const num = -b + sg, den = 2 * a;
    if (num % den === 0) { const r = num / den; if (r >= 0 && r < m) out.push(r); }
  }
  return out;
}
function rowCells(co, y) {
  const [a, b, c, d] = co;
  return quadRoots(a, b, a * y * y + c * y + d);
}

// --- tables (two-word masks) -------------------------------------------
const M_AB_LO = new Int32Array(m * m * m), M_AB_HI = new Int32Array(m * m * m);
const M_BA_LO = new Int32Array(m * m * m), M_BA_HI = new Int32Array(m * m * m);
const P22_LO = new Int32Array(m * m * m), P22_HI = new Int32Array(m * m * m);
const P11_LO = new Int32Array(m * m * m), P11_HI = new Int32Array(m * m * m);
for (let a1 = 0; a1 < m; a1++) for (let a2 = a1 + 1; a2 < m; a2++) {
  for (let b = 0; b < m; b++) {
    const co = S.circleABC([a1, o1], [a2, o1], [b, o2]);
    if (!co) continue;
    const idx = (a1 * m + a2) * m + b;
    for (const x of rowCells(co, Y)) setBit(M_AB_LO, M_AB_HI, idx, x);
    for (const x of rowCells(co, o2)) if (x !== b) setBit(P22_LO, P22_HI, idx, x);
  }
}
for (let b1 = 0; b1 < m; b1++) for (let b2 = b1 + 1; b2 < m; b2++) {
  for (let a = 0; a < m; a++) {
    const co = S.circleABC([b1, o2], [b2, o2], [a, o1]);
    if (!co) continue;
    const idx = (b1 * m + b2) * m + a;
    for (const x of rowCells(co, Y)) setBit(M_BA_LO, M_BA_HI, idx, x);
    for (const x of rowCells(co, o1)) if (x !== a) setBit(P11_LO, P11_HI, idx, x);
  }
}

const NP = 2 * m;
const FX = new Int32Array(m * NP * NP);
const ON1_LO = new Int32Array(m * NP * NP), ON1_HI = new Int32Array(m * NP * NP);
const ON2_LO = new Int32Array(m * NP * NP), ON2_HI = new Int32Array(m * NP * NP);
const CX1_LO = new Int32Array(m * m * NP), CX1_HI = new Int32Array(m * m * NP);
const CX2_LO = new Int32Array(m * m * NP), CX2_HI = new Int32Array(m * m * NP);
for (let s = 0; s < m; s++) {
  for (let p = 0; p < NP; p++) for (let q2 = p + 1; q2 < NP; q2++) {
    const P1 = p < m ? [p, o1] : [p - m, o2];
    const Q1 = q2 < m ? [q2, o1] : [q2 - m, o2];
    const co = S.circleABC([s, Y], P1, Q1);
    const idx = (s * NP + p) * NP + q2;
    FX[idx] = -1;
    if (!co) continue;
    for (const x of rowCells(co, Y)) if (x !== s) FX[idx] = x;
    let m1lo = 0, m1hi = 0, m2lo = 0, m2hi = 0;
    for (const x of rowCells(co, o1)) { if (x < 32) m1lo |= (1 << x); else m1hi |= (1 << (x - 32)); }
    for (const x of rowCells(co, o2)) { if (x < 32) m2lo |= (1 << x); else m2hi |= (1 << (x - 32)); }
    if (p < m) { if (p < 32) m1lo &= ~(1 << p); else m1hi &= ~(1 << (p - 32)); } else { if (p - m < 32) m2lo &= ~(1 << (p - m)); else m2hi &= ~(1 << (p - m - 32)); }
    if (q2 < m) { if (q2 < 32) m1lo &= ~(1 << q2); else m1hi &= ~(1 << (q2 - 32)); } else { if (q2 - m < 32) m2lo &= ~(1 << (q2 - m)); else m2hi &= ~(1 << (q2 - m - 32)); }
    ON1_LO[idx] = m1lo; ON1_HI[idx] = m1hi; ON2_LO[idx] = m2lo; ON2_HI[idx] = m2hi;
  }
}
for (let s = 0; s < m; s++) for (let t = 0; t < m; t++) {
  if (s === t) continue;
  for (let p = 0; p < NP; p++) {
    const P1 = p < m ? [p, o1] : [p - m, o2];
    const co = S.circleABC([s, Y], [t, Y], P1);
    const idx = (s * m + t) * NP + p;
    CX1_LO[idx] = 0; CX1_HI[idx] = 0; CX2_LO[idx] = 0; CX2_HI[idx] = 0;
    if (!co) continue;
    let m1lo = 0, m1hi = 0, m2lo = 0, m2hi = 0;
    for (const x of rowCells(co, o1)) { if (x < 32) m1lo |= (1 << x); else m1hi |= (1 << (x - 32)); }
    for (const x of rowCells(co, o2)) { if (x < 32) m2lo |= (1 << x); else m2hi |= (1 << (x - 32)); }
    if (p < m) { if (p < 32) m1lo &= ~(1 << p); else m1hi &= ~(1 << (p - 32)); } else { if (p - m < 32) m2lo &= ~(1 << (p - m)); else m2hi &= ~(1 << (p - m - 32)); }
    CX1_LO[idx] = m1lo; CX1_HI[idx] = m1hi; CX2_LO[idx] = m2lo; CX2_HI[idx] = m2hi;
  }
}

// --- subsets -----------------------------------------------------------
const subs3 = [];
for (let i = 0; i < m; i++) for (let j = i + 1; j < m; j++) for (let k = j + 1; k < m; k++) subs3.push([i, j, k]);
const nSub = subs3.length;
const subMaskLO = new Int32Array(nSub), subMaskHI = new Int32Array(nSub), subPairKey = [];
for (let i = 0; i < nSub; i++) {
  const s = subs3[i];
  subMaskLO[i] = bitLo(s[0]) | bitLo(s[1]) | bitLo(s[2]);
  subMaskHI[i] = bitHi(s[0]) | bitHi(s[1]) | bitHi(s[2]);
  const pk = [];
  for (let u = 0; u < 3; u++) for (let v = u + 1; v < 3; v++) {
    pk.push(s[u] < s[v] ? s[u] * m + s[v] : s[v] * m + s[u]);
  }
  subPairKey[i] = pk;
}

// --- search ------------------------------------------------------------
const t0 = Date.now();
const witnesses = [];
let cntA0 = 0, cntA1 = 0, cntA2 = 0, configCount = 0, safeCount = 0, deepCount = 0;
const exCount = {};
function report(a, stones) {
  if (a === 0) cntA0++; else if (a === 1) cntA1++; else cntA2++;
  exCount[a] = (exCount[a] || 0) + 1;
  if (exCount[a] <= maxEx) witnesses.push({ a, stones });
}

const aLo = (() => { const f = argv.find(a => a.startsWith('--ia=')); return f ? Number(f.slice(5)) : 0; })();
const aHi = (() => { const f = argv.find(a => a.startsWith('--ib=')); return f ? Number(f.slice(5)) : nSub; })();
for (let ia = aLo; ia < Math.min(aHi, nSub); ia++) {
  const AmaskLO = subMaskLO[ia], AmaskHI = subMaskHI[ia];
  const A = subs3[ia], Apk = subPairKey[ia];
  for (let ib = 0; ib < nSub; ib++) {
    const B = subs3[ib], BmaskLO = subMaskLO[ib], BmaskHI = subMaskHI[ib], Bpk = subPairKey[ib];
    configCount++;
    let unsafe = false;
    for (let u = 0; u < 3; u++) {
      const base = Apk[u] * m;
      for (let bi = 0; bi < 3; bi++) {
        const j = base + B[bi];
        if ((P22_LO[j] & BmaskLO) | (P22_HI[j] & BmaskHI)) { unsafe = true; break; }
      }
      if (unsafe) break;
    }
    if (!unsafe) for (let u = 0; u < 3; u++) {
      const base = Bpk[u] * m;
      for (let ai = 0; ai < 3; ai++) {
        const j = base + A[ai];
        if ((P11_LO[j] & AmaskLO) | (P11_HI[j] & AmaskHI)) { unsafe = true; break; }
      }
      if (unsafe) break;
    }
    if (unsafe) continue;
    safeCount++;
    let U0LO = 0, U0HI = 0;
    for (let u = 0; u < 3; u++) {
      const base = Apk[u] * m;
      const j0 = base + B[0], j1 = base + B[1], j2 = base + B[2];
      U0LO |= M_AB_LO[j0] | M_AB_LO[j1] | M_AB_LO[j2];
      U0HI |= M_AB_HI[j0] | M_AB_HI[j1] | M_AB_HI[j2];
    }
    for (let u = 0; u < 3; u++) {
      const base = Bpk[u] * m;
      const j0 = base + A[0], j1 = base + A[1], j2 = base + A[2];
      U0LO |= M_BA_LO[j0] | M_BA_LO[j1] | M_BA_LO[j2];
      U0HI |= M_BA_HI[j0] | M_BA_HI[j1] | M_BA_HI[j2];
    }
    const defnLO = FULL_LO & ~U0LO, defnHI = FULL_HI & ~U0HI;
    const d = pop(defnLO) + pop(defnHI);
    if (d === 0) {
      report(0, [].concat(A.map(x => [x, o1]), B.map(x => [x, o2])));
      continue;
    }
    if (d > 32) continue;
    deepCount++;
    const cand = [];
    for (let x = 0; x < m; x++) if (testBit(defnLO, defnHI, x)) cand.push(x);
    const cells = A.map(x => x).concat(B.map(x => x + m));
    const W = new Map();
    for (const s of cand) {
      let wlo = 0, whi = 0, ok = true;
      for (let u = 0; u < 6 && ok; u++) for (let v = u + 1; v < 6 && ok; v++) {
        const p = cells[u] < cells[v] ? cells[u] : cells[v];
        const r = cells[u] < cells[v] ? cells[v] : cells[u];
        const idx = (s * NP + p) * NP + r;
        if ((ON1_LO[idx] & AmaskLO) | (ON1_HI[idx] & AmaskHI)) ok = false;
        else if ((ON2_LO[idx] & BmaskLO) | (ON2_HI[idx] & BmaskHI)) ok = false;
        else { const f = FX[idx]; if (f >= 0) { if (f < 32) wlo |= (1 << f); else whi |= (1 << (f - 32)); } }
      }
      if (ok) W.set(s, [wlo, whi]);
    }
    for (const s of cand) {
      const w = W.get(s);
      if (w !== undefined) {
        const clo = (w[0] | bitLo(s)) & defnLO, chi = (w[1] | bitHi(s)) & defnHI;
        if (clo === defnLO && chi === defnHI) report(1, [].concat(A.map(x => [x, o1]), B.map(x => [x, o2]), [[s, Y]]));
      }
    }
    for (let i = 0; i < cand.length; i++) {
      const s = cand[i], ws = W.get(s);
      if (ws === undefined) continue;
      for (let j = i + 1; j < cand.length; j++) {
        const t = cand[j], wt = W.get(t);
        if (wt === undefined) continue;
        if (testBit(ws[0], ws[1], t)) continue;
        if (testBit(wt[0], wt[1], s)) continue;
        let bad = false;
        for (const pid of cells) {
          const idx = (s * m + t) * NP + pid;
          if ((CX1_LO[idx] & AmaskLO) | (CX1_HI[idx] & AmaskHI)) { bad = true; break; }
          if ((CX2_LO[idx] & BmaskLO) | (CX2_HI[idx] & BmaskHI)) { bad = true; break; }
        }
        if (bad) continue;
        const clo = (ws[0] | wt[0] | bitLo(s) | bitLo(t)) & defnLO;
        const chi = (ws[1] | wt[1] | bitHi(s) | bitHi(t)) & defnHI;
        if (clo === defnLO && chi === defnHI) {
          report(2, [].concat(A.map(x => [x, o1]), B.map(x => [x, o2]), [[s, Y], [t, Y]]));
        }
      }
    }
  }
}

console.log(JSON.stringify({ m, Y, ia: [aLo, Math.min(aHi, nSub)], o1, o2, configs: configCount, safe: safeCount, deep: deepCount, a0: cntA0, a1: cntA1, a2: cntA2, ms: Date.now() - t0 }));
if (!quiet) for (const w of witnesses) console.log(JSON.stringify(w));
