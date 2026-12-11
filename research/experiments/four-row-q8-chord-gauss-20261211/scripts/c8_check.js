#!/usr/bin/env node
// c8_check.js — 型目録から C8(m)（4×m 盤内の8点円の個数）を計算し、
// 出版値（K0317: C8(1000001)=6783710、K2141 キット: m=2774 で N=8175）と照合。
// さらに m=74（最初の非局所円）・m=2773/2774 境界・m=105302 などを表示。
'use strict';
// 増加型の d3（=最小実現 k）と局所型
const D3 = [3, 73, 2773, 105301, 1067653, 1893727, 3998665, 75476575, 151843969];
function C8(m) {
  let c = Math.max(0, m - 3); // 局所型 (1,3,3,1)（回文・上下反転不動）
  for (const d of D3.slice(1)) c += 2 * Math.max(0, m - d);
  return c;
}
const checks = [
  [74, null], [73, null], [2773, null], [2774, 8175], [105301, null], [105302, null],
  [1000001, 6783710], [2000001, null],
];
let fail = 0;
for (const [m, expect] of checks) {
  const v = C8(m);
  const ok = expect === null || v === expect;
  if (!ok) fail++;
  console.log('C8(' + m + ') = ' + v + (expect !== null ? '  (expect ' + expect + ') ' + (ok ? 'OK' : 'FAIL') : ''));
}
// K0317 の 200万公式との整合: 6項版（census内）と 9項版の差は m ≤ 2000001 で 0
let diffAt2M = 0;
for (const m of [2000001]) {
  const census6 = Math.max(0, m-3) + 2*Math.max(0,m-73) + 2*Math.max(0,m-2773) + 2*Math.max(0,m-105301) + 2*Math.max(0,m-1067653) + 2*Math.max(0,m-1893727);
  diffAt2M = C8(m) - census6;
  console.log('C8(2000001) = ' + C8(m) + '  census-6-term formula = ' + census6 + '  diff = ' + diffAt2M + (diffAt2M === 0 ? ' OK' : ' FAIL'));
  if (diffAt2M !== 0) fail++;
}
console.log('== ' + (fail === 0 ? 'ALL MATCH' : fail + ' FAILURES') + ' ==');
