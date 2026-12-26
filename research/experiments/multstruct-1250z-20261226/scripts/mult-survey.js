#!/usr/bin/env node
// mult-survey.js — j=1 (Family A) の全帯 h ≡ 3 (mod 4) で:
//   (1) window+parity 通過後、A1odd/kxg/kdiv/mn が 1 つも落とさないか
//   (2) verifyTB で落ちる候補の whyTB 失敗段階の分布
//   (3) 多重度 = parity生存者 - ladder失敗 の構造
// 使い方: node mult-survey.js HMAX
'use strict';
const L = require('/home/user/work/kit/kfam-1113z-20261226/scripts/ksmall-lib.js');
const gcd = L.gcd;

function divisors(n) {
  const ds = [];
  for (let d = 1; d * d <= n; d++) if (n % d === 0) { ds.push(d); if (d * d !== n) ds.push(n / d); }
  return ds;
}

function survey(h) {
  const A = h + 1, k = A;
  const N = k * (k * k + (k - 1) * (k - 1));
  let cand = 0, win = 0, par = 0;
  let killedA1 = 0, killedKx = 0, killedKdiv = 0, killedMn = 0;
  const ladderFails = [];
  let wit = 0;
  for (const F of divisors(N)) {
    const G = N / F;
    if (G <= F) continue;
    cand++;
    const t = F - A, b = G - A;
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
    const res = L.verifyTB(h, t, b);
    if (res.length) wit++;
    else {
      const why = L.whyTB(h, t, b);
      let stage = why.stage;
      if (why.branches) {
        const st = why.branches.map(x => x.stage);
        stage = st.every(s => s === 'WITNESS') ? 'WITNESS??' : st.join('+');
      }
      ladderFails.push({ F, t, b, stage });
    }
  }
  return { h, cand, win, par, killedA1, killedKx, killedKdiv, killedMn, wit, ladderFails };
}

const hmax = +process.argv[2];
const out = [];
for (let h = 3; h <= hmax; h += 4) out.push(survey(h));
console.log(JSON.stringify(out));
