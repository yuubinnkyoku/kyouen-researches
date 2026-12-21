#!/usr/bin/env node
// verify_witness_0600z.js — independent machine check of the 0445z slab-scan
// best witnesses for q0 in {141,143,149,155,157,163,173,179,181,197} (0600z session).
// Generated programmatically from outputs/nonnull-1e9.json (sha256 7a87ad01...) —
// no hand transcription. Convention (scan4q.js): class points p = (z + w0)/q0 for
// reps z of M with z = q0*p - w0; residue = -w0 mod q0; primitive iff
// gcd(residue, q0) = 1; span = minSpan5 over the class points (>=5 points).
'use strict';
const gcd = (a, b) => { a = Math.abs(a); b = Math.abs(b); while (b) { const t = a % b; a = b; b = t; } return a; };
function minSpan5Of(pts) {
  const n = pts.length; let best = null;
  const idx = Array.from({length: 5}, (_, i) => i);
  let done = false;
  while (!done) {
    let minx = Infinity, maxx = -Infinity, miny = Infinity, maxy = -Infinity;
    for (const k of idx) { const p = pts[k];
      if (p[0] < minx) minx = p[0]; if (p[0] > maxx) maxx = p[0];
      if (p[1] < miny) miny = p[1]; if (p[1] > maxy) maxy = p[1]; }
    const sp = Math.max(maxx - minx, maxy - miny);
    if (best === null || sp < best) best = sp;
    let i = 4;
    while (i >= 0 && idx[i] === n - 5 + i) i--;
    if (i < 0) break;
    idx[i]++; for (let j = i + 1; j < 5; j++) idx[j] = idx[j-1] + 1;
  }
  return best;
}
function check(q0, w0, M, spanExpected, pts) {
  const [wx, wy] = w0;
  const ok = [];
  const rx = ((-wx) % q0 + q0) % q0, ry = ((-wy) % q0 + q0) % q0;
  ok.push(['primitive class gcd(residue,q0)=1', gcd(gcd(rx, ry), q0) === 1, `residue=(${rx},${ry})`]);
  ok.push(['>=5 distinct points', new Set(pts.map(p => p.join(','))).size >= 5, String(pts.length)]);
  for (const [x, y] of pts) {
    const zx = q0 * x - wx, zy = q0 * y - wy;
    ok.push([`|z(${x},${y})|^2 = M`, zx * zx + zy * zy === M, `${zx * zx + zy * zy} vs ${M}`]);
  }
  const sp = minSpan5Of(pts);
  ok.push(['minSpan5(points) = scan span', sp === spanExpected, sp + ' vs ' + spanExpected]);
  let n = M, fac = [];
  for (let d = 2; d * d <= n; d++) while (n % d === 0) { fac.push(d); n /= d; }
  if (n > 1) fac.push(n);
  ok.push(['M factors all 1 mod 4', fac.every(p => p % 4 === 1), fac.join('*')]);
  ok.push(['M in F (odd, 1mod4-only)', M % 2 === 1 && fac.every(p => p % 4 === 1), '']);
  ok.push(['M <= 1e9 (slab1 range)', M <= 1000000000, '']);
  const fails = ok.filter(o => !o[1]).length;
  console.log(`q0=${q0} w0=(${wx},${wy}) M=${M}: ${ok.length - fails}/${ok.length} PASS (span=${sp}, M=${fac.join('*')})`);
  if (fails) process.exitCode = 1;
}
check(141, [19, 38], 527702765, 317, [[-23, -161], [158, -40], [48, 156], [96, 132], [-115, -115]]);
check(143, [75, 0], 441887065, 286, [[144, -32], [144, 32], [1, 147], [1, -147], [-142, -36], [-142, 36]]);
check(149, [78, 138], 511266925, 281, [[24, -149], [-129, 80], [68, -135], [-108, 107], [77, 132]]);
check(155, [0, 17], 654281329, 310, [[165, 3], [-165, 3], [-64, -152], [64, -152], [48, 158], [-48, 158]]);
check(157, [96, 20], 444215525, 236, [[-91, -98], [-5, -134], [-118, 63], [107, 82], [118, -65]]);
check(163, [62, 145], 542213725, 249, [[-109, -91], [113, -87], [136, -44], [-93, 109], [24, -140]]);
check(173, [115, 36], 527620925, 241, [[21, -131], [-74, 110], [133, 11], [102, 86], [120, -58]]);
check(179, [69, 144], 859607125, 261, [[-155, -51], [-118, 114], [-108, -122], [-99, 131], [106, 126]]);
check(181, [136, 95], 901433585, 305, [[-37, -161], [-163, 27], [-165, 7], [84, 144], [92, -138]]);
check(197, [103, 163], 732355325, 259, [[-132, 37], [60, -123], [25, 136], [117, -72], [-134, -27]]);
check(135, [0, 71], 807596101, 405, [[70, -198], [-70, -198], [198, 72], [-198, 72], [-41, 207], [41, 207]]);
check(145, [133, 12], 914955653, 341, [[164, -130], [131, -163], [-108, 178], [-177, 109], [150, 146], [-145, -149]]);
check(147, [104, 61], 681507125, 353, [[-27, -175], [139, -111], [142, 108], [-123, -127], [2, 178]]);
check(159, [95, 31], 853684325, 359, [[-126, -133], [-176, 51], [47, 178], [115, 144], [-30, -181]]);
check(169, [139, 0], 835247065, 338, [[168, -36], [168, 36], [-1, 171], [-1, -171], [-170, -8], [-170, 8]]);
console.log('WITNESS CHECKS ' + (process.exitCode ? 'FAILED' : 'ALL PASS'));
