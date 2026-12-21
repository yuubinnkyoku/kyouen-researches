#!/usr/bin/env node
// verify_witness_slab.js — independent machine check of the slab-scan
// witnesses (0445z part3, slab (4e8,1e9]). Same convention as
// verify_witness_0445z.js; F-membership check extended to allow v2(M) <= 1
// (family F = 2^s*m, s in {0,1}, all odd prime factors of m 1 mod 4).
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
  const v2 = fac.filter(p => p === 2).length;
  const oddFacs = fac.filter(p => p !== 2);
  ok.push(['M in F (v2<=1, odd factors all 1 mod 4)', v2 <= 1 && oddFacs.every(p => p % 4 === 1), fac.join('*')]);
  const fails = ok.filter(o => !o[1]).length;
  console.log(`q0=${q0} w0=(${wx},${wy}) M=${M}: ${ok.length - fails}/${ok.length} PASS (span=${span}, M=${fac.join('*')})`);
  if (fails) process.exitCode = 1;
}
// loophole beating witnesses (first upper bounds via explicit in-range circles)
check(145, [133, 12], 914955653, 341, [[164, -130], [131, -163], [-108, 178], [-177, 109], [150, 146]]);
check(157, [96, 20], 444215525, 236, [[-91, -98], [-5, -134], [-118, 63], [107, 82], [118, -65]]);
check(161, [146, 0], 830753785, 322, [[159, -84], [159, 84], [-163, -72], [-163, 72], [-2, 179]]);
check(179, [69, 144], 859607125, 261, [[-155, -51], [-118, 114], [-108, -122], [-99, 131], [106, 126]]);
// minM-circle witnesses (M* = minM candidates)
check(151, [25, 69], 444215525, 279, [[6, -139], [102, -95], [-127, 58], [137, 28], [-3, 140]]);
check(167, [24, 108], 631959445, 269, [[-130, -75], [-121, 90], [118, -93], [-39, 146], [86, -123]]);
check(173, [115, 36], 527620925, 241, [[21, -131], [-74, 110], [133, 11], [102, 86], [120, -58]]);
check(181, [136, 95], 901433585, 305, [[-37, -161], [-163, 27], [-165, 7], [84, 144], [92, -138]]);
check(191, [163, 162], 592197125, 239, [[-125, -19], [60, -112], [-114, 56], [-17, 127], [103, 77]]);
check(197, [103, 163], 732355325, 259, [[-132, 37], [60, -123], [25, 136], [117, -72], [-134, -27]]);
check(199, [116, 36], 883659725, 289, [[-42, -143], [-134, 65], [-137, -58], [33, 146], [145, -38]]);
console.log('WITNESS CHECKS ' + (process.exitCode ? 'FAILED' : 'ALL PASS'));
