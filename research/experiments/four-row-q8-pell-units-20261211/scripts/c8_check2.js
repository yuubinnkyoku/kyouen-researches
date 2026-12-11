#!/usr/bin/env node
// c8_check2.js — C8(m) 12項公式（K0317 第2ラウンド）の独立スポット検証。
//   C8(m) = [m−3]₊ + Σ_{増加型} 2[m−d₃]₊
// 出版値との照合: C8(2774)=8175（K2141 キットの N=8175）・
// C8(1000001)=6,783,710（K0317 出版値）・C8(2000001)=15,860,954・
// 境界ステップ C8(315585972)−C8(315585971)=19・
// C8(2153664774)−C8(2153664773)=21・C8(5766072158)−C8(5766072157)=23。
'use strict';
const D3 = [3, 73, 2773, 105301, 1067653, 1893727, 3998665, 75476575, 151843969, 315585971, 2153664773, 5766072157];
// 最初の項 [m−3]₊ は局所型（回文・係数1）。残り11型は増加型（係数2）。
function C8(m) {
  let s = Math.max(0, m - 3);
  for (let i = 1; i < D3.length; i++) s += 2 * Math.max(0, m - D3[i]);
  return s;
}
const checks = [
  [2774, 8175],
  [1000001, 6783710],
  [2000001, 15860954],
];
let all = true;
for (const [m, expect] of checks) {
  const v = C8(m);
  const ok = v === expect;
  if (!ok) all = false;
  console.log('C8(' + m + ') = ' + v + '  expect ' + expect + '  ' + (ok ? 'OK' : 'FAIL'));
}
// 境界ステップ（新3型の初出盤）
const steps = [
  [315585972, 19],
  [2153664774, 21],
  [5766072158, 23],
];
for (const [m, expect] of steps) {
  const v = C8(m) - C8(m - 1);
  const ok = v === expect;
  if (!ok) all = false;
  console.log('step at m=' + m + ': C8(m)−C8(m−1) = ' + v + '  expect ' + expect + '  ' + (ok ? 'OK' : 'FAIL'));
}
// 追加: 境界直前はステップ 1+2k（k=活性増加型数・[m−d₃]₊ は m=d₃ では未活性）
for (const [m, k] of [[315585971, 8], [2153664773, 9], [5766072157, 10]]) {
  const v = C8(m) - C8(m - 1);
  const ok = v === 1 + 2 * k;
  if (!ok) all = false;
  console.log('pre-boundary step at m=' + m + ': ' + v + ' = 1+2·' + k + '  ' + (ok ? 'OK' : 'FAIL'));
}
console.log('== c8_check2: ' + (all ? 'ALL OK' : 'SOME FAIL') + ' ==');
