// mask_alias_demo.js
// Demonstrates that the published verify_q4_delta3_fast.js is INVALID for
// m >= 33: it builds per-row point masks with `mk |= 1 << (p % 4096)`,
// and JS bitwise shift wraps at 32 bits, so column 32 (the last column at
// m=33) aliases to bit 0 (`1 << 32 === 1`). Consequences:
//   (a) an atom with a point in column 32 AND a point in column 0 of the
//       same row has its two points merged into one mask bit -> popcount
//       (profile) drops by 1 -> d1 (and everything downstream) is wrong;
//   (b) even without merging, the pair-scan OR/overlap popcounts and the
//       point-index gather read bit 0 / column 0 instead of column 32.
// This demo computes d1 = sum_i prob[prof_i] (exact BigInt) BOTH ways at
// m=32 (control: identical) and m=33 (proof: different), plus corruption
// statistics. 11x11 empty-board outcome: UNKNOWN; verdicts not consumed.
'use strict';
const fs = require('fs');
function binom(n, k) {
  if (k < 0 || k > n) return 0n;
  let r = 1n;
  for (let i = 0n; i < BigInt(k); i++) r = r * (BigInt(n) - i) / (i + 1n);
  return r;
}
function frNorm(a) {
  if (a[0] === 0n) return [0n, 1n];
  let x = a[0] < 0n ? -a[0] : a[0], y = a[1];
  while (y) { const t = y; y = x % y; x = t; }
  return [a[0] / x, a[1] / x];
}
function frStr(a) { const n = frNorm(a); return n[1] === 1n ? `${n[0]}` : `${n[0]}/${n[1]}`; }
function det4zero(pts) {
  const [[x1, y1], [x2, y2], [x3, y3], [x4, y4]] = pts;
  const a = [x1 * x1 + y1 * y1, x1, y1, 1], b = [x2 * x2 + y2 * y2, x2, y2, 1],
    c = [x3 * x3 + y3 * y3, x3, y3, 1], d = [x4 * x4 + y4 * y4, x4, y4, 1];
  const det = (r, s, t, u) =>
    r[0] * (s[1] * (t[2] * u[3] - t[3] * u[2]) - s[2] * (t[1] * u[3] - t[3] * u[1]) + s[3] * (t[1] * u[2] - t[2] * u[1]))
    - r[1] * (s[0] * (t[2] * u[3] - t[3] * u[2]) - s[2] * (t[0] * u[3] - t[3] * u[0]) + s[3] * (t[0] * u[2] - t[2] * u[0]))
    + r[2] * (s[0] * (t[1] * u[3] - t[3] * u[1]) - s[1] * (t[0] * u[3] - t[3] * u[0]) + s[3] * (t[0] * u[1] - t[1] * u[0]))
    - r[3] * (s[0] * (t[1] * u[2] - t[2] * u[1]) - s[1] * (t[0] * u[2] - t[2] * u[0]) + s[2] * (t[0] * u[1] - t[1] * u[0]));
  return det(a, b, c, d) === 0;
}
function enumerateAtoms(m) {
  const atoms = [];
  for (let r = 0; r < 3; r++) for (let s = r + 1; s < 3; s++) {
    const bySum = new Map();
    for (let a = 0; a < m; a++) for (let b = a + 1; b < m; b++) {
      const k = a + b;
      if (!bySum.has(k)) bySum.set(k, []);
      bySum.get(k).push([a, b]);
    }
    for (const ps of bySum.values()) {
      for (const [a, b] of ps) for (const [c, d] of ps) {
        atoms.push({ shape: 220, pts: [r * 4096 + a, r * 4096 + b, s * 4096 + c, s * 4096 + d] });
      }
    }
  }
  for (let R = 0; R < 3; R++) {
    const others = [0, 1, 2].filter(x => x !== R);
    const [S, T] = others;
    for (let p = 0; p < m; p++) for (let q = p + 1; q < m; q++) {
      for (let x = 0; x < m; x++) for (let y = 0; y < m; y++) {
        if (det4zero([[p, R], [q, R], [x, S], [y, T]])) {
          atoms.push({ shape: 211, pts: [R * 4096 + p, R * 4096 + q, S * 4096 + x, T * 4096 + y] });
        }
      }
    }
  }
  for (const at of atoms) at.pts.sort((a, b) => a - b);
  return atoms;
}
const PC8 = new Uint8Array(256);
for (let i = 1; i < 256; i++) PC8[i] = PC8[i >> 1] + (i & 1);
function pc32(x) { return PC8[x & 255] + PC8[(x >>> 8) & 255] + PC8[(x >>> 16) & 255] + PC8[(x >>> 24) & 255]; }

function analyze(m) {
  const atoms = enumerateAtoms(m);
  const N = atoms.length;
  const C3 = binom(m, 3);
  const D = C3 * C3 * C3;
  const prob = new Array(64).fill(0n);
  for (let u0 = 0; u0 <= 3; u0++) for (let u1 = 0; u1 <= 3; u1++) for (let u2 = 0; u2 <= 3; u2++)
    prob[u0 * 16 + u1 * 4 + u2] = binom(m - u0, 3 - u0) * binom(m - u1, 3 - u1) * binom(m - u2, 3 - u2);
  // published (32-bit aliased) masks
  const mkRef = new Int32Array(N * 3);
  // true (64-bit, two-word) masks
  const mkLo = new Int32Array(N * 3), mkHi = new Int32Array(N * 3);
  let atomsWithCol32 = 0, atomsMerged = 0, profDiffer = 0;
  for (let i = 0; i < N; i++) {
    let hasCol32 = false;
    for (const p of atoms[i].pts) {
      const r = (p / 4096) | 0, col = p % 4096;
      mkRef[i * 3 + r] |= 1 << col;           // published: aliases col 32 -> bit 0
      if (col < 32) mkLo[i * 3 + r] |= 1 << col; else { mkHi[i * 3 + r] |= 1 << (col - 32); hasCol32 = true; }
    }
    if (hasCol32) {
      atomsWithCol32++;
      let merged = false;
      for (let r = 0; r < 3; r++) {
        const refBits = pc32(mkRef[i * 3 + r]);
        const trueBits = pc32(mkLo[i * 3 + r]) + pc32(mkHi[i * 3 + r]);
        if (refBits !== trueBits) { merged = true; profDiffer++; }
      }
      if (merged) atomsMerged++;
    }
  }
  // d1 both ways
  let d1ref = 0n, d1true = 0n;
  for (let i = 0; i < N; i++) {
    const pr = pc32(mkRef[i * 3]) * 16 + pc32(mkRef[i * 3 + 1]) * 4 + pc32(mkRef[i * 3 + 2]);
    const pt = (pc32(mkLo[i * 3]) + pc32(mkHi[i * 3])) * 16 + (pc32(mkLo[i * 3 + 1]) + pc32(mkHi[i * 3 + 1])) * 4 + (pc32(mkLo[i * 3 + 2]) + pc32(mkHi[i * 3 + 2]));
    d1ref += prob[pr];
    d1true += prob[pt];
  }
  return {
    m, atoms: N,
    atomsWithCol32, atomsMerged, profDifferAtoms: profDiffer,
    d1_ref: frStr(frNorm([d1ref, D])), d1_true: frStr(frNorm([d1true, D])),
    d1_equal: String(d1ref === d1true),
  };
}
function main() {
  const out = [];
  for (const m of [32, 33]) {
    const r = analyze(m);
    out.push(r);
    console.log(JSON.stringify(r));
  }
  console.log('VERDICT: m=32 control identical=' + out[0].d1_equal + '; m=33 published-mask d1 DIFFERS from true d1: ' + (out[1].d1_equal === 'false' ? 'YES (INVALID)' : 'NO (unexpected)'));
}
main();
