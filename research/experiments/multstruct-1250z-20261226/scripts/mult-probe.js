#!/usr/bin/env node
// mult-probe.js — 多重度の正体: j=1 (Family A) の帯 h で、族方程式の
// 各候補除数 F がどのフィルタ段階で落ちるかを段階別に記録する。
// 使い方: node mult-probe.js HMIN HMAX
'use strict';
const L = require('/home/user/work/kit/kfam-1113z-20261226/scripts/ksmall-lib.js');
const gcd = L.gcd;

function divisors(n) {
  const ds = [];
  for (let d = 1; d * d <= n; d++) if (n % d === 0) { ds.push(d); if (d * d !== n) ds.push(n / d); }
  return ds;
}

function probe(h) {
  const j = 1, A = h + 1, k = A;
  const N = k * (k * k + (k - 1) * (k - 1));
  const stages = { cand: 0, window: 0, parity: 0, A1odd: 0, kxg: 0, kdiv: 0, mn: 0, wit: 0 };
  const pass = [], failAt = [];
  for (const F of divisors(N)) {
    const G = N / F;
    if (G <= F) continue;
    stages.cand++;
    const t = F - A, b = G - A;                    // j=1: F ≡ 0 mod 1 自動
    if (t <= h || b <= t) { failAt.push({ F, stage: 'window' }); continue; }
    stages.window++;
    if ((t - b) % 2 !== 0) { failAt.push({ F, stage: 'parity' }); continue; }
    stages.parity++;
    const A1 = t * b + h * h;
    if (A1 % 2 !== 1) { failAt.push({ F, stage: 'A1odd' }); continue; }
    stages.A1odd++;
    const q0 = 2 * h, kx = ((A1 % q0) + q0) % q0;
    if (kx === 0 || gcd(kx, q0) !== 1) { failAt.push({ F, stage: 'kxgcd', kx }); continue; }
    stages.kxg++;
    if ((t * b) % k !== 0) { failAt.push({ F, stage: 'kdiv' }); continue; }
    stages.kdiv++;
    const m = (t * b) / k, n = 2 * k * h * h, U = (t + h) * (b + h);
    if (m + n !== U || m < 1) { failAt.push({ F, stage: 'mn' }); continue; }
    stages.mn++;
    const wit = L.verifyTB(h, t, b);
    if (wit.length) { stages.wit++; pass.push({ F, G, t, b, kx }); }
    else failAt.push({ F, stage: 'verifyTB' });
  }
  return { h, N, stages, pass, failAt };
}

const hmin = +process.argv[2], hmax = +process.argv[3];
const out = [];
for (let h = hmin; h <= hmax; h++) out.push(probe(h));
console.log(JSON.stringify(out));
