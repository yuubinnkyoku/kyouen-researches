#!/usr/bin/env node
// verify_witness_0445z.js — independent machine check of the FIRSTHIT-scan
// witnesses (non-square M) for q0=101,109,107,131 (0445z session).
// Convention (scan4q.js): class points p = (z + w0)/q0 for reps z of M with
// z = q0*p - w0; residue = -w0 mod q0; primitive iff gcd(residue, q0) = 1.
'use strict';
const gcd = (a, b) => { a = Math.abs(a); b = Math.abs(b); while (b) { const t = a % b; a = b; b = t; } return a; };
function check(q0, w0, M, spanExpected, pts) {
  const [wx, wy] = w0;
  const ok = [];
  const rx = ((-wx) % q0 + q0) % q0, ry = ((-wy) % q0 + q0) % q0;
  ok.push(['primitive class gcd(residue,q0)=1', gcd(gcd(rx, ry), q0) === 1, `residue=(${rx},${ry})`]);
  ok.push(['5 distinct points', new Set(pts.map(p => p.join(','))).size === 5, '']);
  for (const [x, y] of pts) {
    const zx = q0 * x - wx, zy = q0 * y - wy;
    ok.push([`|z(${x},${y})|^2 = M`, zx * zx + zy * zy === M, `${zx * zx + zy * zy} vs ${M}`]);
  }
  ok.push(['denomExact(center)', gcd(gcd(rx, ry), q0) === 1, '']);
  const xs = pts.map(p => p[0]), ys = pts.map(p => p[1]);
  const span = Math.max(Math.max(...xs) - Math.min(...xs), Math.max(...ys) - Math.min(...ys));
  ok.push(['span', span === spanExpected, span + ' vs ' + spanExpected]);
  let n = M, fac = [];
  for (let d = 2; d * d <= n; d++) while (n % d === 0) { fac.push(d); n /= d; }
  if (n > 1) fac.push(n);
  ok.push(['M factors all 1 mod 4', fac.every(p => p % 4 === 1), fac.join('*')]);
  ok.push(['M in F (odd, 1mod4-only)', M % 2 === 1 && fac.every(p => p % 4 === 1), '']);
  const fails = ok.filter(o => !o[1]).length;
  console.log(`q0=${q0} w0=(${wx},${wy}) M=${M}: ${ok.length - fails}/${ok.length} PASS (span=${span}, M=${fac.join('*')})`);
  if (fails) process.exitCode = 1;
}
check(101, [22, 97], 82681625, 165, [[-74, -50], [30, -84], [58, 70], [-41, 81], [87, -23]]);
check(109, [55, 9], 108958525, 162, [[-86, -41], [-68, 67], [76, 59], [33, -90], [-22, -93]]);
check(107, [105, 51], 116932205, 195, [[97, 32], [101, -14], [-94, 35], [-46, -89], [-76, -65]]);
check(131, [36, 128], 243061325, 204, [[77, -90], [-37, 114], [-86, -81], [-83, 86], [91, 78]]);
console.log('WITNESS CHECKS ' + (process.exitCode ? 'FAILED' : 'ALL PASS'));
