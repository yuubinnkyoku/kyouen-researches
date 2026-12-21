#!/usr/bin/env node
// verify_witness_odd.js — independent machine check of the K2603 square-M
// witnesses for q0=113, 119, 127 (class framework: pts = (z + w0)/q0 with
// |z|^2 = m^2, so the circle has center w0/q0 and radius m/q0).
// No shared code with sqm_census.js or config_enum_chunk.js.
'use strict';
const gcd = (a, b) => { a = Math.abs(a); b = Math.abs(b); while (b) { const t = a % b; a = b; b = t; } return a; };

function check(q0, w0, m, spanExpected, pts) {
  const [wx, wy] = w0;
  const ok = [];
  ok.push(['primitive class gcd(w0,q0)=1', gcd(gcd(wx, wy), q0) === 1, `w0=(${wx},${wy})`]);
  ok.push(['5 distinct points', new Set(pts.map(p => p.join(','))).size === 5, 'n=' + new Set(pts.map(p => p.join(','))).size]);
  // every point at distance m/q0 from w0/q0  <=>  |q0*p - w0| = m
  for (const [x, y] of pts) {
    const zx = q0 * x - wx, zy = q0 * y - wy;
    ok.push([`|z(${x},${y})|^2 = m^2`, zx * zx + zy * zy === m * m, `${zx * zx + zy * zy} vs ${m * m}`]);
  }
  // denomExact of the center g = w0 (up to sign): gcd(w0 mod q0, q0) = 1
  const rx = ((wx % q0) + q0) % q0, ry = ((wy % q0) + q0) % q0;
  ok.push(['denomExact(center)', gcd(gcd(rx, ry), q0) === 1, `center residue (${rx},${ry})`]);
  // span
  const xs = pts.map(p => p[0]), ys = pts.map(p => p[1]);
  const span = Math.max(Math.max(...xs) - Math.min(...xs), Math.max(...ys) - Math.min(...ys));
  ok.push(['span', span === spanExpected, span + ' vs ' + spanExpected]);
  // factorize m: all prime factors 1 mod 4 (square-M family)
  let n = m, fac = [];
  for (let d = 2; d * d <= n; d++) while (n % d === 0) { fac.push(d); n /= d; }
  if (n > 1) fac.push(n);
  ok.push(['m factors all 1 mod 4', fac.every(p => p % 4 === 1), fac.join('*')]);
  console.log(`q0=${q0} w0=(${wx},${wy}) m=${m} M=${m * m}`);
  for (const [name, pass, info] of ok) if (!pass) console.log('  FAIL ' + name + ' [' + info + ']');
  const fails = ok.filter(o => !o[1]).length;
  console.log(`  ${ok.length - fails}/${ok.length} PASS (span=${span}, m=${fac.join('*')})`);
  if (fails) process.exitCode = 1;
}
check(113, [15, 0], 14705, 258, [[96, -88], [-17, -129], [-130, 0], [-17, 129], [96, 88]]);
check(119, [8, 0], 14645, 246, [[115, -44], [-4, 123], [-123, 0], [-4, -123], [115, 44]]);
check(127, [2, 0], 16385, 258, [[-2, 129], [125, -32], [-129, 0], [125, 32], [-2, -129]]);
console.log('WITNESS CHECKS ' + (process.exitCode ? 'FAILED' : 'ALL PASS'));
