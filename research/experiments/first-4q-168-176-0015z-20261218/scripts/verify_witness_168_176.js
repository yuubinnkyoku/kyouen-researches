#!/usr/bin/env node
// verify_witness_168_176.js — independent machine check of the K2603 square-M
// witnesses for q0=168 and q0=176 (hand-derived g vectors, no shared code with
// sqm_census.js or config_enum_chunk.js).
'use strict';
const gcd = (a, b) => { a = Math.abs(a); b = Math.abs(b); while (b) { const t = a % b; a = b; b = t; } return a; };
const isqrt = (n) => { let m = Math.round(Math.sqrt(n)); while (m * m > n) m--; while ((m + 1) * (m + 1) <= n) m++; return m; };

function check(q0, g, m, sExpected, spanExpected) {
  const [gx, gy] = g;
  const M = gx * gx + gy * gy;
  const ok = [];
  ok.push(['M = m^2', M === m * m, M + ' vs ' + (m * m)]);
  const rx = ((gx % q0) + q0) % q0, ry = ((gy % q0) + q0) % q0;
  ok.push(['denomExact', gcd(gcd(rx, ry), q0) === 1, 'g mod q0 = (' + rx + ',' + ry + ')']);
  // full box scan: point P on circle iff |q0*P - g|^2 = M
  const pts = [];
  const R = 400; // box larger than witness extent
  for (let x = -R; x <= R; x++) for (let y = -R; y <= R; y++) {
    const dx = q0 * x - gx, dy = q0 * y - gy;
    if (dx * dx + dy * dy === M) pts.push([x, y]);
  }
  ok.push(['nPoints = 5 (full plane scan in box)', pts.length === 5, 'n=' + pts.length]);
  ok.push(['origin on circle', pts.some(p => p[0] === 0 && p[1] === 0), '']);
  // span over all 5 (C(5,5)=1)
  const xs = pts.map(p => p[0]), ys = pts.map(p => p[1]);
  const span = Math.max(Math.max(...xs) - Math.min(...xs), Math.max(...ys) - Math.min(...ys));
  ok.push(['span', span === spanExpected, span + ' vs ' + spanExpected]);
  ok.push(['s = span (witness span)', span === sExpected, '']);
  // factorize m: all prime factors 1 mod 4?
  let n = m, fac = [];
  for (let d = 2; d * d <= n; d++) while (n % d === 0) { fac.push(d); n /= d; }
  if (n > 1) fac.push(n);
  ok.push(['m factors all 1 mod 4', fac.every(p => p % 4 === 1), fac.join('*')]);
  // M factors (square of m factors)
  console.log('q0=' + q0 + ' g=(' + gx + ',' + gy + ') M=' + M + ' m=' + m);
  for (const [name, pass, info] of ok) console.log('  ' + (pass ? 'PASS' : 'FAIL') + ' ' + name + (info ? ' [' + info + ']' : ''));
  if (ok.some(o => !o[1])) process.exit(1);
  console.log('  points: ' + JSON.stringify(pts));
}
check(168, [17593, 26376], 31705, 336, 336);
check(176, [20817, 29744], 36305, 352, 352);
console.log('ALL WITNESS CHECKS PASS');
