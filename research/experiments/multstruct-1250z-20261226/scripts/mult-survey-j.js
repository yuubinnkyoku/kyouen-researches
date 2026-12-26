#!/usr/bin/env node
// mult-survey-j.js — 一般 j の族走査で、k|tb（kdiv）と MN 恒等式（mn）が
// window+parity 通過候補を 1 つも落とさないこと（J-FAM-AUTO の回帰検証）。
// 使い方: node mult-survey-j.js J HMIN HMAX
'use strict';
const L = require('/home/user/work/kit/kfam-1113z-20261226/scripts/ksmall-lib.js');
const gcd = L.gcd;

function divisors(n) {
  const ds = [];
  for (let d = 1; d * d <= n; d++) if (n % d === 0) { ds.push(d); if (d * d !== n) ds.push(n / d); }
  return ds;
}

function survey(h, j) {
  const k = j * h + 1;
  const N = k * (k * k + (k - 1) * (k - 1));
  let cand = 0, win = 0, par = 0, killedA1 = 0, killedKx = 0, killedKdiv = 0, killedMn = 0, wit = 0;
  for (const F of divisors(N)) {
    const G = N / F;
    if (G <= F) continue;
    if ((F - k) % j !== 0 || (G - k) % j !== 0) continue;
    cand++;
    const t = (F - k) / j, b = (G - k) / j;
    if (t <= h || b <= t) continue;
    win++;
    if ((t - b) % 2 !== 0) continue;
    par++;
    const A1 = t * b + h * h;
    if (A1 % 2 !== 1) { killedA1++; continue; }
    const q0 = 2 * h, kx = ((A1 % q0) + q0) % q0;
    if (kx === 0 || gcd(kx, q0) !== 1) { killedKx++; continue; }
    if ((t * b) % k !== 0) { killedKdiv++; continue; }
    const m = (t * b) / k, n = 2 * k * h * h, U = (t + h) * (b + h);
    if (m + n !== U || m < 1) { killedMn++; continue; }
    if (L.verifyTB(h, t, b).length) wit++;
  }
  return { h, cand, win, par, killedA1, killedKx, killedKdiv, killedMn, wit };
}

const j = +process.argv[2], hmin = +process.argv[3], hmax = +process.argv[4];
const out = [];
for (let h = hmin; h <= hmax; h++) out.push(survey(h, j));
const agg = { j, hmin, hmax, bands: out.length };
for (const k of ['cand','win','par','killedA1','killedKx','killedKdiv','killedMn','wit'])
  agg[k] = out.reduce((s, b) => s + b[k], 0);
agg.perH = out;
console.log(JSON.stringify(agg));
