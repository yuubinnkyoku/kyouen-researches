#!/usr/bin/env node
// verify_witness_q103.js — independent machine check of the K2603 square-M
// witnesses for q0=103 (same framework as verify_witness_odd2.js, K2603
// census.json perQ0.103 winners: m=14965, M=223,951,225, span 278, 4 classes).
'use strict';
const gcd = (a, b) => { a = Math.abs(a); b = Math.abs(b); while (b) { const t = a % b; a = b; b = t; } return a; };
function check(q0, w0, m, spanExpected, pts) {
  const [wx, wy] = w0;
  const ok = [];
  ok.push(['primitive class gcd(w0,q0)=1', gcd(gcd(wx, wy), q0) === 1, `w0=(${wx},${wy})`]);
  ok.push(['5 distinct points', new Set(pts.map(p => p.join(','))).size === 5, '']);
  for (const [x, y] of pts) {
    const zx = q0 * x - wx, zy = q0 * y - wy;
    ok.push([`|z(${x},${y})|^2 = m^2`, zx * zx + zy * zy === m * m, '']);
  }
  const rx = ((wx % q0) + q0) % q0, ry = ((wy % q0) + q0) % q0;
  ok.push(['denomExact(center)', gcd(gcd(rx, ry), q0) === 1, `(${rx},${ry})`]);
  const xs = pts.map(p => p[0]), ys = pts.map(p => p[1]);
  const span = Math.max(Math.max(...xs) - Math.min(...xs), Math.max(...ys) - Math.min(...ys));
  ok.push(['span', span === spanExpected, span + ' vs ' + spanExpected]);
  let n = m, fac = [];
  for (let d = 2; d * d <= n; d++) while (n % d === 0) { fac.push(d); n /= d; }
  if (n > 1) fac.push(n);
  ok.push(['m factors all 1 mod 4', fac.every(p => p % 4 === 1), fac.join('*')]);
  const fails = ok.filter(o => !o[1]).length;
  console.log(`q0=${q0} w0=(${wx},${wy}) m=${m} M=${m * m}: ${ok.length - fails}/${ok.length} PASS (span=${span}, m=${fac.join('*')})`);
  if (fails) process.exitCode = 1;
}
// K2603 census.json perQ0["103"].winners (4 D4-orbit classes, all span 278)
check(103, [0, 30], 14965, 278, [[139, -42], [-132, 61], [0, -145], [132, 61], [-139, -42]]);
check(103, [73, 0], 14965, 278, [[43, 139], [-60, -132], [146, 0], [-60, 132], [43, -139]]);
check(103, [0, 73], 14965, 278, [[-139, 43], [132, -60], [0, 146], [-132, -60], [139, 43]]);
check(103, [30, 0], 14965, 278, [[-42, -139], [61, 132], [-145, 0], [61, -132], [-42, 139]]);
console.log('WITNESS CHECKS ' + (process.exitCode ? 'FAILED' : 'ALL PASS'));
