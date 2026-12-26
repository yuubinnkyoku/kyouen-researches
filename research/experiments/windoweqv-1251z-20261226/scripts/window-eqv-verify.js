#!/usr/bin/env node
// window-eqv-verify.js — WINDOW-EQV定理の機械検証
// 主張張 (k=jh+1 >= 5): F>=2k ⟺ b<kh ⟺ t+b<kh （3条件一致）
//   (1) window ⟹ b<kh:  G <= R/2 = k^2-k+1/2 < k^2
//   (2) b<kh ⟹ window:  G <= k^2-1 ⟹ F = kR/G >= kR/(k^2-1) > 2k-1
//   (3) window ⟹ t+b<kh: F≠2k (j>=2: k≡1 mod j; j=1: 2∤R) ⟹ F>=2k+1
//        ⟹ F+G <= f(2k+1) < k^2+k  ⟺ k^2-4k-1>0 ⟺ k>=5
//   (4) out-window ⟹ t+b>=kh: F<=2k-2 ⟹ F+G >= f(2k-2) >= k^2+k (2k^2-5k+4>0)
//        F=2k-1 ⟹ F+G >= k^2+k ((k-1)^2>=0, k>=2 で strict)
// 検証: 族jの全解 (F>=k, G>=F, F≡G≡k mod j, t,b>=1, t≡b mod 2) で
//   3条件の同値を直接確認 + 境界ケースの列挙
'use strict';
const { factorBig } = require('./lib-extra.js');

function famJSolutions(j, h) {
  const k = j * h + 1;
  const R = k * k + (k - 1) * (k - 1);
  const N = BigInt(k) * BigInt(R);
  const fac = factorBig(N);
  const ps = [...fac.entries()];
  const divs = [];
  (function rec(i, d) {
    if (i === ps.length) { divs.push(d); return; }
    const [p, e] = ps[i];
    for (let x = 0; x <= e; x++) rec(i + 1, d * p ** BigInt(x));
  })(0, 1n);
  const out = [];
  for (const F of divs) {
    if (F < BigInt(k)) continue;
    const G = N / F;
    if (G < F) continue;
    if ((F - BigInt(k)) % BigInt(j) !== 0n) continue;
    if ((G - BigInt(k)) % BigInt(j) !== 0n) continue;
    const t = Number((F - BigInt(k)) / BigInt(j));
    const b = Number((G - BigInt(k)) / BigInt(j));
    if (t < 1 || b < 1) continue;
    out.push({ F, t, b });
  }
  return out;
}

const JMAX = Number(process.argv[2] || 8);
const HMAX = Number(process.argv[3] || 240);
const res = { sols: 0, parSols: 0, kGE5: 0, eqB: 0, eqTB: 0, violB: [], violTB: [], kLT5: [] };
for (let j = 1; j <= JMAX; j++) {
  for (let h = 1; h <= HMAX; h++) {
    const k = j * h + 1;
    const kh = k * h;
    for (const s of famJSolutions(j, h)) {
      res.sols++;
      const parity = (s.t - s.b) % 2 === 0;
      if (parity) res.parSols++;
      const inWin = s.F >= 2n * BigInt(k);
      const bOK = BigInt(s.b) < BigInt(kh);
      const tbOK = BigInt(s.t + s.b) < BigInt(kh);
      if (k >= 5) {
        res.kGE5++;
        if (inWin !== bOK) res.violB.push({ j, h, t: s.t, b: s.b, inWin, bOK });
        else res.eqB++;
        if (inWin !== tbOK) res.violTB.push({ j, h, t: s.t, b: s.b, inWin, tbOK });
      } else {
        res.kLT5.push({ j, h, k, t: s.t, b: s.b, inWin, bOK, tbOK });
      }
    }
  }
}
console.log(JSON.stringify({
  JMAX, HMAX, sols: res.sols, parSols: res.parSols, kGE5: res.kGE5,
  eqB: res.eqB, violB: res.violB.length, violBDetail: res.violB.slice(0, 5),
  violTB: res.violTB.length, violTBDetail: res.violTB.slice(0, 5),
  kLT5: res.kLT5
}, null, 1));
