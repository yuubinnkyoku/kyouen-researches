'use strict';
// verify_witness_odd5.js — independent machine verification of the 0445z scan
// witnesses (general M, not necessarily square) for the 10 odd denominators
// with minM<=4e8 and first undetermined: 105,111,115,117,121,123,125,129,133,139.
// Source: odd-band-minm-slab-firsts-0445z-20261218/outputs/scanA-4e8.json (best).
// Checks per witness:
//   1. primitive class: gcd(w0 components, q0) == 1
//   2. 5 distinct points
//   3. |q0*p - w0|^2 == M for all 5 points (full integer quadratic)
//   4. span == expected (max of x-range, y-range over the 5 points)
//   5. M in family F: v2(M)<=1 and no odd prime factor 3 mod 4 (K2560 support)
//   6. denomExact(center): gcd(w0 mod q0, q0) == 1 (same as 1, kept for
//      consistency with the odd4 battery)
const gcd = (a, b) => { a = Math.abs(a); b = Math.abs(b); while (b) { const t = a % b; a = b; b = t; } return a; };
function factor(n) {
  const f = {}; let m = n;
  for (let p = 2; p * p <= m; p += (p === 2 ? 1 : 2)) while (m % p === 0) { f[p] = (f[p] || 0) + 1; m /= p; }
  if (m > 1) f[m] = (f[m] || 0) + 1;
  return f;
}
function check(q0, w0, M, spanExpected, pts, tag) {
  const [wx, wy] = w0;
  const ok = [];
  ok.push(['primitive gcd(w0,q0)=1', gcd(gcd(wx, wy), q0) === 1, `w0=(${wx},${wy})`]);
  ok.push(['5 distinct points', new Set(pts.map(p => p.join(','))).size === 5, '']);
  for (const [x, y] of pts) {
    const zx = q0 * x - wx, zy = q0 * y - wy;
    ok.push([`|z(${x},${y})|^2=M`, zx * zx + zy * zy === M, `${zx * zx + zy * zy} vs ${M}`]);
  }
  const rx = ((wx % q0) + q0) % q0, ry = ((wy % q0) + q0) % q0;
  ok.push(['denomExact(center)', gcd(gcd(rx, ry), q0) === 1, `(${rx},${ry})`]);
  const xs = pts.map(p => p[0]), ys = pts.map(p => p[1]);
  const span = Math.max(Math.max(...xs) - Math.min(...xs), Math.max(...ys) - Math.min(...ys));
  ok.push(['span', span === spanExpected, span + ' vs ' + spanExpected]);
  const fac = factor(M);
  const v2 = fac[2] || 0;
  let inF = v2 <= 1;
  for (const p in fac) if (Number(p) % 4 === 3) inF = false;
  ok.push(['M in family F', inF, JSON.stringify(fac)]);
  const fails = ok.filter(o => !o[1]).length;
  console.log(`q${q0} ${tag}: M=${M} w0=(${wx},${wy}): ${ok.length - fails}/${ok.length} PASS (span=${span}, M=${JSON.stringify(fac)})`);
  if (fails) { for (const o of ok) if (!o[1]) console.log(`  FAIL ${o[0]} ${o[2]}`); process.exitCode = 1; }
}
// witnesses from 0445z scanA-4e8.json (best), span = ncut5-1
check(105, [0, 79], 309491221, 315, [[79, -147], [-79, -147], [-162, -42], [10, 168], [-10, 168]], 'scan-best');
check(111, [98, 85], 345153125, 299, [[-49, -159], [109, -127], [-92, 140], [-97, -135], [168, 10]], 'scan-best');
check(115, [38, 0], 245469289, 231, [[-18, -135], [-133, 28], [-133, -28], [97, 96], [97, -96]], 'scan-best');
check(117, [86, 112], 329878625, 281, [[-90, -125], [-149, -40], [-125, 92], [130, -85], [-7, 156]], 'scan-best');
check(121, [31, 0], 288022585, 242, [[-102, -96], [-102, 96], [19, 139], [140, -12], [140, 12]], 'scan-best');
check(123, [94, 65], 337260365, 283, [[-68, -132], [-15, 149], [-125, 81], [129, 77], [-64, -134]], 'scan-best');
check(125, [0, 42], 286434889, 250, [[4, -135], [-4, -135], [-135, -10], [72, 115], [-72, 115]], 'scan-best');
check(129, [124, 6], 361627825, 284, [[-48, -139], [120, 87], [-51, 138], [141, -46], [21, -146]], 'scan-best');
check(133, [39, 0], 352170625, 266, [[-5, -141], [-138, -28], [-138, 28], [128, -60], [128, 60]], 'scan-best');
check(139, [32, 80], 348168925, 261, [[42, -127], [-118, -63], [-134, -1], [15, 134], [118, 65]], 'scan-best');
console.log('WITNESS CHECKS ' + (process.exitCode ? 'FAILED' : 'ALL PASS'));
