#!/usr/bin/env node
// verify_witness_180.js — independent machine check of the K2603 square-M
// witness for q0=180 (m=87061, w0=(59,0) axis d, sqMin=811, span 810).
// Hand-derived origin-form g vectors (translation of the census class circle
// by a witness point), no shared code with sqm_census.js / config_enum_chunk.js.
// Modeled on the published verify_witness_168_176.js (0015z kit), with the box
// radius raised to R=900 (witness extent |x|=810 exceeds the 168/176 R=400).
'use strict';
const gcd = (a, b) => { a = Math.abs(a); b = Math.abs(b); while (b) { const t = a % b; a = b; b = t; } return a; };

function check(q0, g, m, spanExpected, censusPts, censusAnchor) {
  const [gx, gy] = g;
  const M = gx * gx + gy * gy;
  const ok = [];
  ok.push(['M = m^2', M === m * m, M + ' vs ' + (m * m)]);
  const rx = ((gx % q0) + q0) % q0, ry = ((gy % q0) + q0) % q0;
  ok.push(['denomExact', gcd(gcd(rx, ry), q0) === 1, 'g mod q0 = (' + rx + ',' + ry + ')']);
  // full box scan: point P on circle iff |q0*P - g|^2 = M
  const pts = [];
  const R = 900; // box larger than witness extent (|x| max 810)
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
  ok.push(['sqMin-1 = span (K2603 sqMin=811)', span === 811 - 1, '']);
  // translated census points: census pts are on the circle centered at w0/q0;
  // translating by the census anchor point gives the origin-form point set.
  const translated = censusPts.map(p => [p[0] - censusAnchor[0], p[1] - censusAnchor[1]]).sort((a, b) => a[0] - b[0] || a[1] - b[1]);
  const scanned = pts.slice().sort((a, b) => a[0] - b[0] || a[1] - b[1]);
  ok.push(['point set == translated census class', JSON.stringify(translated) === JSON.stringify(scanned), '']);
  // factorize m: all prime factors 1 mod 4?
  let n = m, fac = [];
  for (let d = 2; d * d <= n; d++) while (n % d === 0) { fac.push(d); n /= d; }
  if (n > 1) fac.push(n);
  ok.push(['m factors all 1 mod 4', fac.every(p => p % 4 === 1), fac.join('*')]);
  console.log('q0=' + q0 + ' g=(' + gx + ',' + gy + ') M=' + M + ' m=' + m);
  for (const [name, pass, info] of ok) console.log('  ' + (pass ? 'PASS' : 'FAIL') + ' ' + name + (info ? ' [' + info + ']' : ''));
  if (ok.some(o => !o[1])) process.exit(1);
  console.log('  points: ' + JSON.stringify(pts));
}

// K2603 census winners for q0=180 (m=87061, M=7579617721, ncut5=811, span 810):
// w0=(59,0) axis d, census pts (circle centered at w0/q0), anchor (484,0):
const c1 = [[-326, -357], [394, 281], [484, 0], [394, -281], [-326, 357]];
check(180, [-87061, 0], 87061, 810, c1, [484, 0]);
// w0=(0,59) axis c, anchor (0,484):
const c2 = [[357, -326], [-281, 394], [0, 484], [281, 394], [-357, -326]];
check(180, [0, -87061], 87061, 810, c2, [0, 484]);
// w0=(121,0) axis d, anchor (-483,0):
const c3 = [[327, 357], [-393, -281], [-483, 0], [-393, 281], [327, -357]];
check(180, [87061, 0], 87061, 810, c3, [-483, 0]);
// w0=(0,121) axis c, anchor (0,-483):
const c4 = [[-357, 327], [281, -393], [0, -483], [-281, -393], [357, 327]];
check(180, [0, 87061], 87061, 810, c4, [0, -483]);
console.log('ALL WITNESS CHECKS PASS');
