#!/usr/bin/env node
// class-sign-verify.js — CLASS-SIGN仮説の全候補検証 (h≡3 mod 4, h<=HMAX)
// 全good pair (o,y) について:
//  (a) o^2 ≡ A1^2 (mod 4h^2)  [good-pair congruence]
//  (b) 各奇素数 p^a || h で o ≡ ±A1 (mod p^a) がwell-defined (primitive候補なので gcd(A1,h)=1)
//  (c) inClass (o≡±kx mod 2h) ⟺ 符号ベクトルが定数 (全素数で同符号)
//  (d) クラス要素の p^{2a} レベル符号: Z1,Z2=all+, Z3=all-, Z4=定数(all+またはall-)
//  (e) クラス外good pair は混合符号 (定数なら違反)
'use strict';
const { repRoster, goodPairsFromRoster, whyTB } = require('./ksmall-lib.js');
const { factorBig } = require('./lib-extra.js');

function gcdBigB(a, b) { while (b) { [a, b] = [b, a % b]; } return a; }

function famBand(h) {
  const A = BigInt(h + 1);
  const Q = 2n * BigInt(h) * BigInt(h) + 2n * BigInt(h) + 1n;
  const N = A * Q;
  const fac = factorBig(N);
  const ps = [...fac.entries()];
  const divs = [];
  (function rec(i, d) {
    if (i === ps.length) { divs.push(d); return; }
    const [p, e] = ps[i];
    for (let k = 0; k <= e; k++) rec(i + 1, d * p ** BigInt(k));
  })(0, 1n);
  let v2A = 0n, aa = A;
  while (aa % 2n === 0n) { aa /= 2n; v2A++; }
  const out = [];
  for (const F of divs) {
    if (F < 2n * A) continue;
    if (F * F >= N) continue;
    let v2F = 0n, ff = F;
    while (ff % 2n === 0n) { ff /= 2n; v2F++; }
    if (v2F < 1n || v2F > v2A - 1n) continue;
    if (gcdBigB(F - 1n, BigInt(h)) !== 1n) continue;
    const G = N / F;
    const t = Number(F - A), b = Number(G - A);
    out.push({ F: F.toString(), t, b });
  }
  return out;
}

const HMAX = Number(process.argv[2] || 999);
const OUT = process.argv[3] || null;
const stats = { HMAX, cand: 0, pairs: 0, classEls: 0, extEls: 0,
  congruenceViol: 0, signUndef: 0, classSignMismatch: 0, extConstSign: 0, hPrimeBands: 0,
  sector: { 'Z1': 0, 'Z2': 0, 'Z3': 0, 'Z4+': 0, 'Z4-': 0, 'other+': 0, 'other-': 0 },
  z3Check: 0, z3Neg: 0, mismatchDetails: [] };
const t0 = Date.now();

for (let h = 3; h <= HMAX; h += 4) {
  const hf = factorBig(BigInt(h));
  const hFac = [...hf.entries()].map(([p, e]) => [p, Number(e)]);
  for (const c of famBand(h)) {
    stats.cand++;
    const { t, b } = c;
    const q0 = 2 * h;
    const A1 = BigInt(t) * BigInt(b) + BigInt(h * h);
    const kx = Number(A1 % BigInt(q0));
    const k = h + 1;
    const y1 = (b - t) / 2, y2 = (b + t) / 2;
    const y3c = k * h - y2;
    const A3 = A1 - 2n * BigInt(k) * BigInt(h * h);
    const roster = repRoster(h, t, b);
    const pairs = goodPairsFromRoster(roster, h);
    for (const [o, y] of pairs) {
      stats.pairs++;
      const M4 = 4n * BigInt(h) * BigInt(h);
      if ((o * o - A1 * A1) % M4 !== 0n) { stats.congruenceViol++; continue; }
      // 符号ベクトル (p^a レベル)
      let defined = true, nPlus = 0, nMinus = 0;
      const sv2 = {};
      for (const [p, a] of hFac) {
        const pa = p ** BigInt(a);
        const om = ((o % pa) + pa) % pa, am = ((A1 % pa) + pa) % pa;
        const neg = ((-am) % pa + pa) % pa;
        let s;
        if (om === am) s = '+';
        else if (om === neg) s = '-';
        else { defined = false; s = '?'; }
        if (s === '+') nPlus++; else if (s === '-') nMinus++;
        // p^{2a} レベル
        const p2a = p ** BigInt(2 * a);
        const om2 = ((o % p2a) + p2a) % p2a, am2 = ((A1 % p2a) + p2a) % p2a;
        const neg2 = ((-am2) % p2a + p2a) % p2a;
        sv2['p' + p] = om2 === am2 ? '+' : (om2 === neg2 ? '-' : '?');
      }
      if (!defined) { stats.signUndef++; continue; }
      const constSign = (nPlus === hFac.length || nMinus === hFac.length);
      const r = Number(o % BigInt(q0));
      const inClass = (r === kx || r === (q0 - kx) % q0);
      if (inClass !== constSign) {
        stats.classSignMismatch++;
        if (stats.mismatchDetails.length < 10) stats.mismatchDetails.push({ h, t, b, o: o.toString(), inClass, constSign });
      }
      if (inClass) {
        stats.classEls++;
        // sector at p^{2a}
        const vals = Object.values(sv2);
        const allP = vals.every(v => v === '+'), allM = vals.every(v => v === '-');
        let type = 'other';
        if (o === A1 && y === BigInt(y1)) type = 'Z1';
        else if (o === A1 - 2n * BigInt(h * h) && y === BigInt(y2)) type = 'Z2';
        else if (y === BigInt(y3c) && o === (A3 < 0n ? -A3 : A3)) type = 'Z3';
        else if (allP) type = 'Z4+'; else if (allM) type = 'Z4-';
        else type = 'other' + (Object.values(sv2).join(''));
        stats.sector[type] = (stats.sector[type] || 0) + 1;
        if (type === 'Z3') { stats.z3Check++; if (A3 < 0n) stats.z3Neg++; }
      } else {
        stats.extEls++;
        if (constSign) stats.extConstSign++;
      }
    }
  }
}
stats.ms = Date.now() - t0;
const out = JSON.stringify(stats, null, 1);
if (OUT) require('fs').writeFileSync(OUT, out + '\n'); else console.log(out);
