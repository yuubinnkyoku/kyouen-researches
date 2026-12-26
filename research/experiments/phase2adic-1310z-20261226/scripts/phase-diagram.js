#!/usr/bin/env node
// phase-diagram.js — (h mod 4, j mod 4) 16 セルのパイプライン障害ダイアグラムの
// 実測。j ∈ [1,JMAX]・h ∈ [HMIN,HMAX] の族候補を走査し、セルごとに
//   win / par / killedA1 / killedKx / wit
// を集計し、理論予測（ALLOWED / PARITY / A1ODD）と照合する。
// 使い方: node phase-diagram.js JMAX HMIN HMAX
'use strict';
const L = require('/home/user/work/kit/kfam-1113z-20261226/scripts/ksmall-lib.js');
const gcd = L.gcd;

function divisors(n) {
  const ds = [];
  for (let d = 1; d * d <= n; d++) if (n % d === 0) { ds.push(d); if (d * d !== n) ds.push(n / d); }
  return ds;
}

// 16 セルの理論予測（PHASE-2ADIC）
function predict(hm, jm) {
  const hOdd = hm % 2 === 1, jOdd = jm % 2 === 1;
  if (hOdd && jOdd) return ((jm * hm) % 4 === 3) ? 'ALLOWED-interior' : 'PARITY-empty-interior';
  if (!hOdd && jOdd) return 'A1ODD-even-forced';
  if (hOdd && !jOdd) return 'PARITY-valuation-contradiction';
  return 'ALLOWED-exact-valuation';
}

function survey(h, j) {
  const k = j * h + 1;
  const N = k * (k * k + (k - 1) * (k - 1));
  let win = 0, par = 0, killedA1 = 0, killedKx = 0, wit = 0;
  for (const F of divisors(N)) {
    const G = N / F;
    if (G <= F) continue;
    if ((F - k) % j !== 0 || (G - k) % j !== 0) continue;
    const t = (F - k) / j, b = (G - k) / j;
    if (t <= h || b <= t) continue;
    win++;
    if ((t - b) % 2 !== 0) continue;
    par++;
    const A1 = t * b + h * h;
    if (A1 % 2 !== 1) { killedA1++; continue; }
    const q0 = 2 * h, kx = ((A1 % q0) + q0) % q0;
    if (kx === 0 || gcd(kx, q0) !== 1) { killedKx++; continue; }
    if (L.verifyTB(h, t, b).length) wit++;
  }
  return { win, par, killedA1, killedKx, wit };
}

const JMAX = +process.argv[2], HMIN = +process.argv[3], HMAX = +process.argv[4];
const cells = {};
let theoryOK = true;
for (let j = 1; j <= JMAX; j++) {
  for (let h = HMIN; h <= HMAX; h++) {
    const key = `h${h % 4}j${j % 4}`;
    const c = cells[key] || (cells[key] = { win: 0, par: 0, killedA1: 0, killedKx: 0, wit: 0 });
    const s = survey(h, j);
    c.win += s.win; c.par += s.par; c.killedA1 += s.killedA1; c.killedKx += s.killedKx; c.wit += s.wit;
  }
}
for (const key of Object.keys(cells)) {
  const hm = +key[1], jm = +key[3];
  const c = cells[key];
  const pred = predict(hm, jm);
  let verdict;
  if (pred.startsWith('ALLOWED')) verdict = c.wit > 0 ? 'OK-allowed-with-witness' : (c.par > 0 ? 'NOTE-no-witness-but-pipeline-open' : 'NOTE-empty-in-range');
  else if (pred === 'PARITY-empty-interior' || pred === 'PARITY-valuation-contradiction')
    verdict = c.par === 0 ? 'OK-parity-kills-all' : 'VIOLATION-parity-passed';
  else if (pred === 'A1ODD-even-forced')
    verdict = (c.par === c.win && c.killedA1 === c.win && c.wit === 0) ? 'OK-a1odd-kills-all' : 'VIOLATION-a1odd';
  if (verdict.startsWith('VIOLATION')) theoryOK = false;
  cells[key].predict = pred;
  cells[key].verdict = verdict;
}
console.log(JSON.stringify({ mode: 'phase-diagram', JMAX, HMIN, HMAX, cells, theoryOK }, null, 1));
