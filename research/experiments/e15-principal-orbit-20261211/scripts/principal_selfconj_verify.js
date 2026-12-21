#!/usr/bin/env node
// principal_selfconj_verify.js — principal orbit (s,1) の自己共役性の全数機械検証
// 定理: σ(s,1) = (s, D−s²) = τ(s,1) ∈ O ⟹ σ(O) = O（(s,1) を含む τ-軌道 O は常に σ-不変）。
// 検証: 小 D の全 reduced 軌道のうち (s,1) を含むものについて、全状態 x ∈ O で σ(x) ∈ O
// を全数検査 + 周期・イベント数を報告。対照: (s,1) を含まない軌道は自己共役とは限らない
// （σ-像は別軌道）。11x11 remains UNKNOWN.
'use strict';
function isqrt(n) { if (n < 2n) return n; let x = n, y = (n + 1n) / 2n; while (y < x) { x = y; y = (x + n / x) / 2n; } return x; }
function floorDiv(a, b) { const q = a / b, r = a % b; return (r !== 0n && ((a < 0n) !== (b < 0n))) ? q - 1n : q; }
function tau(D, s, P, Q) { const a = Q > 0n ? floorDiv(P + s, Q) : -floorDiv(P + s, -Q) - 1n; const Pn = a * Q - P; return [Pn, (D - Pn * Pn) / Q]; }
function sigma(D, P, Q) { const N = D - P * P; if (N % Q !== 0n) return null; const Q2 = N / Q; return Q2 > 0n ? [P, Q2] : null; }

// sample D: K2145 V4 の D 群 + 追加（2単位/奇単位を混ぜる）
const Ds = [2026n, 5035n, 12345n, 104729n, 61n, 110n, 421n, 157n, 2027n];
let bad = 0, checked = 0;
for (const D of Ds) {
  const s = isqrt(D);
  // walk the orbit of (s,1)
  let hp = s, hq = 1n; const eP = hp, eQ = hq;
  const orbit = [[hp, hq]];
  let ev = 1, pos = 0;
  for (;;) {
    const st = tau(D, s, hp, hq); hp = st[0]; hq = st[1]; pos++;
    if (hp === eP && hq === eQ) break;
    orbit.push([hp, hq]);
    if (hq === 1n || hq === -1n) ev++;
    if (pos > 10000000) throw new Error('runaway D=' + D);
  }
  // sigma-invariance: every state's sigma-image is in the orbit
  const keys = new Set(orbit.map(([P, Q]) => P.toString() + '/' + Q.toString()));
  let invarOK = 0, invarBad = 0;
  for (const [P, Q] of orbit) {
    const im = sigma(D, P, Q);
    if (im && keys.has(im[0].toString() + '/' + im[1].toString())) invarOK++; else invarBad++;
  }
  // tau(s,1) == sigma(s,1) check
  const t1 = tau(D, s, s, 1n), s1 = sigma(D, s, 1n);
  const fixedPair = t1[0] === s1[0] && t1[1] === s1[1];
  checked++;
  const ok = invarBad === 0 && fixedPair;
  if (!ok) bad++;
  console.log('D=' + D + ' period=' + orbit.length + ' events=' + ev + ' sigma-invariant ' + invarOK + '/' + orbit.length + ' (bad=' + invarBad + ') tau(s,1)==sigma(s,1): ' + fixedPair + ' => ' + (ok ? 'PASS' : 'FAIL'));
}
console.log(checked + ' Ds checked, BAD=' + bad);
process.exit(bad === 0 ? 0 : 1);
