'use strict';
// Independent two-half verifier for the d=6 Sidon (circle-4) capacity.
//
// Decomposition (different from bb3's min-weight/orbit-rep scheme):
//   Any Sidon S subset of {0,1}^6 can be xor-translated to contain 0
//   (difference classes are preserved, see bb3).  Split by the top bit:
//   B = S cap {bit5=0} (contains 0), T = S cap {bit5=1}; write body(x) = x & 31.
//   Conditions (bit5 of a difference separates the three groups):
//     (i)  B is Sidon in Z^5 (5-dim difference classes distinct),
//     (ii) T is Sidon in Z^5,
//     (iii) all cross differences body(t)-body(b) are distinct as vectors,
//          which is equivalent to: every difference vector of T avoids
//          DeltaB = {b - b' : b != b' in B} (both signs).
//   S_5 acts on the 5 body coordinates preserving the split, so it suffices
//   to enumerate B up to S_5 (canonical masks).
//
// For the question "does a 16-point Sidon set exist": for every canonical B
// with |B| = b in [4,12], search for T with |T| >= 16-b satisfying
// (ii)+(iii).  If no B admits such a T, no 16-set exists.
//
// Usage: node twohalf.js <targetTotal=16> <timelimit_s> [outfile]
const { buildCls, isSidonDirect } = require('./sidon_common.js');
const fs = require('fs');

const TARGET_TOTAL = parseInt(process.argv[2] || '16');
const TL = parseFloat(process.argv[3] || '250');
const OUT = (() => { for (const a of process.argv.slice(2)) if (a.endsWith('.json')) return a; return null; })();

const { cls: cls5, nCls: nCls5 } = buildCls(5);
const t0 = Date.now();
function elapsed() { return (Date.now() - t0) / 1000; }

// ternary code table for 5-dim difference vectors
const code5 = [];
for (let p = 0; p < 32; p++) { code5.push(new Int32Array(32)); }
for (let p = 0; p < 32; p++) for (let q = 0; q < 32; q++) {
  if (p === q) { code5[p][q] = -1; continue; }
  let c = 0;
  for (let i = 0; i < 5; i++) {
    const v = ((p >> i) & 1) - ((q >> i) & 1);
    c += (v + 1) * Math.pow(3, i);
  }
  code5[p][q] = c;
}

// S_5 permutation LUT on 5-bit bodies
const perms5 = [];
{
  const idx = [0, 1, 2, 3, 4];
  const rec = (start) => {
    if (start === 4) {
      const lut = new Int32Array(32);
      for (let p = 0; p < 32; p++) {
        let q = 0;
        for (let i = 0; i < 5; i++) if ((p >> i) & 1) q |= 1 << idx[i];
        lut[p] = q;
      }
      perms5.push(lut);
      return;
    }
    for (let i = start; i < 5; i++) {
      const t = idx[start]; idx[start] = idx[i]; idx[i] = t;
      rec(start + 1);
      const t2 = idx[start]; idx[start] = idx[i]; idx[i] = t2;
    }
  };
  rec(0);
}

function canonicalMask(mask) {
  let m = Infinity;
  for (const lut of perms5) {
    let r = 0;
    let mm = mask;
    while (mm) {
      const low = mm & -mm;
      const bit = 31 - Math.clz32(low);
      r |= 1 << lut[bit];
      mm ^= low;
    }
    if (r < m) m = r;
  }
  return m;
}

// enumerate all Sidon B in {0,1}^5 containing 0, sizes 4..12, canonical only
const bCanonical = []; // {mask, points}
{
  const used = new Uint8Array(nCls5);
  const S = [0];
  let enumerated = 0;
  const dfs = (minIdx) => {
    enumerated++;
    if (TL && elapsed() > TL) throw { timeout: true };
    const k = S.length;
    if (k >= 4 && k <= 12) {
      let mask = 1; // contains 0
      for (const p of S) if (p) mask |= 1 << p;
      if (canonicalMask(mask) === mask) bCanonical.push({ mask, points: S.slice(), size: k });
    }
    if (k === 12) return;
    for (let p = minIdx + 1; p < 32; p++) {
      let ok = true;
      const nc = [];
      for (const s of S) { const c = cls5[p][s]; if (used[c]) { ok = false; break; } nc.push(c); }
      if (!ok) continue;
      for (const c of nc) used[c] = 1;
      S.push(p);
      dfs(p);
      S.pop();
      for (const c of nc) used[c] = 0;
    }
  };
  dfs(0);
  globalThis.B_ENUMERATED = enumerated;
}

// T-search for a given B: find T (bodies) with |T| >= target, Sidon-5,
// all pair difference vectors avoiding DeltaB (both signs).
function tSearch(Bpoints, target) {
  const deltaB = new Uint8Array(243);
  for (const b1 of Bpoints) for (const b2 of Bpoints) {
    if (b1 === b2) continue;
    deltaB[code5[b1][b2]] = 1;
  }
  const used = new Uint8Array(nCls5);
  const T = [];
  let nodes = 0;
  let witness = null;
  const dfsT = (minIdx) => {
    nodes++;
    if (T.length >= target) { witness = T.slice(); return true; }
    const remaining = 32 - minIdx - 1;
    if (T.length + remaining < target) return false;
    if (TL && elapsed() > TL) throw { timeout: true };
    for (let x = minIdx + 1; x < 32; x++) {
      let ok = true;
      const nc = [];
      for (const s of T) {
        const c = cls5[x][s];
        if (used[c]) { ok = false; break; }
        const cd = code5[x][s];
        if (deltaB[cd] || deltaB[code5[s][x]]) { ok = false; break; }
        nc.push(c);
      }
      if (!ok) continue;
      for (const c of nc) used[c] = 1;
      T.push(x);
      const found = dfsT(x);
      T.pop();
      for (const c of nc) used[c] = 0;
      if (found) return true;
    }
    return false;
  };
  const found = dfsT(-1);
  return { found, witness, nodes };
}

// main loop over canonical B
const summary = {};
let totalNodes = 0;
let contradiction = null;
let processed = 0;
try {
  for (const B of bCanonical) {
    const target = TARGET_TOTAL - B.size;
    if (target < 1 || target > 12) { processed++; continue; }
    const r = tSearch(B.points, target);
    totalNodes += r.nodes;
    processed++;
    const key = 'b' + B.size;
    if (!summary[key]) summary[key] = { canonicalB: 0, admitted: 0, nodes: 0 };
    summary[key].canonicalB++;
    summary[key].nodes += r.nodes;
    if (r.found) {
      summary[key].admitted++;
      if (!contradiction) {
        contradiction = { B: B.points, T: r.witness, total: B.size + r.witness.length };
      }
    }
  }
} catch (e) {
  if (!(e && e.timeout)) throw e;
}

const out = {
  method: 'two-half decomposition, canonical B under S_5, per-B T-search',
  targetTotal: TARGET_TOTAL,
  bEnumerated: globalThis.B_ENUMERATED,
  bCanonicalTotal: bCanonical.length,
  processed,
  summary,
  totalNodes,
  elapsed_s: +elapsed().toFixed(1),
  timeout: TL && elapsed() > TL,
  contradiction: contradiction ? {
    B: contradiction.B, T: contradiction.T, total: contradiction.total,
    fullSet: [...contradiction.B, ...contradiction.T.map(x => x + 32)].sort((a, b) => a - b),
  } : null,
};
if (out.contradiction) {
  out.contradiction.directCheck = isSidonDirect(6, out.contradiction.fullSet);
}
console.log(JSON.stringify(out, null, 1));
if (OUT) fs.writeFileSync(OUT, JSON.stringify(out, null, 1) + '\n');
