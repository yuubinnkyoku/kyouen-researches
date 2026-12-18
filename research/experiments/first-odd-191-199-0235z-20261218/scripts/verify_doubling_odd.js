#!/usr/bin/env node
// verify_doubling_odd.js — machine check of the doubling reduction used for
// minM-side F-scan exhaustiveness at odd q0 (K2560(ii) scaling, minM side):
// for odd q0, the doubled circle (2g, 4M) of any config circle (g, M) has
// exactly the doubled point set (span doubles, denomExact preserved, M=4M'),
// so v2(M)>=2 circles are strictly dominated for minM by their halvings.
// Usage: node verify_doubling_odd.js merged1.json [merged2.json ...]
'use strict';
const fs = require('fs');
const gcd = (a, b) => { a = Math.abs(a); b = Math.abs(b); while (b) { const t = a % b; a = b; b = t; } return a; };
function boxPoints(gx, gy, q0, s) {
  const pts = [];
  const q0sq = q0 * q0;
  for (let y = -s; y <= s; y++) {
    const DP = gx * gx - q0sq * y * y + 2 * q0 * gy * y;
    if (DP < 0) continue;
    const m = Math.round(Math.sqrt(DP));
    if (m * m !== DP) continue;
    for (let k = 0; k < 2; k++) {
      const num = gx + (k === 0 ? m : -m);
      if (num % q0 !== 0) continue;
      const x = num / q0;
      if (x < -s || x > s) continue;
      pts.push([x, y]);
      if (m === 0) break;
    }
  }
  return pts;
}
function spanOf(pts) {
  let minx = Infinity, maxx = -Infinity, miny = Infinity, maxy = -Infinity;
  for (const [x, y] of pts) { if (x < minx) minx = x; if (x > maxx) maxx = x; if (y < miny) miny = y; if (y > maxy) maxy = y; }
  return Math.max(maxx - minx, maxy - miny);
}
let allOk = true, checked = 0;
for (const f of process.argv.slice(2)) {
  const d = JSON.parse(fs.readFileSync(f, 'utf8'));
  const q0 = d.q0, s = d.s;
  if (q0 % 2 === 0) { console.log(`${f}: q0 even, skipped`); continue; }
  // take up to 12 configs (deterministic: first 12 by M) and double them
  const cfgs = d.configs.slice().sort((a, b) => a.M - b.M || a.g[0] - b.g[0] || a.g[1] - b.g[1]).slice(0, 12);
  for (const c of cfgs) {
    const [gx, gy] = c.g;
    const M2 = 4 * c.M;
    const G = [2 * gx, 2 * gy];
    const pts2 = boxPoints(G[0], G[1], q0, 2 * s + 2); // doubled circle, doubled box
    const pts1 = boxPoints(gx, gy, q0, s);
    // (a) M
    const okA = G[0] * G[0] + G[1] * G[1] === M2;
    // (b) point set of doubled circle == 2x point set of original
    const expect = pts1.map(p => [2 * p[0], 2 * p[1]]).sort((a, b) => a[0] - b[0] || a[1] - b[1]);
    const got = pts2.slice().sort((a, b) => a[0] - b[0] || a[1] - b[1]);
    const okB = expect.length === got.length && expect.every((p, i) => p[0] === got[i][0] && p[1] === got[i][1]);
    const okSpan = okB && spanOf(got) === 2 * spanOf(pts1);
    // (c) denomExact preserved
    const rx = ((G[0] % q0) + q0) % q0, ry = ((G[1] % q0) + q0) % q0;
    const okC = gcd(gcd(rx, ry), q0) === 1;
    checked++;
    if (!(okA && okB && okSpan && okC)) {
      allOk = false;
      console.log(`FAIL g=(${gx},${gy}) q0=${q0}: A=${okA} B=${okB} span=${okSpan} C=${okC}`);
    }
  }
  console.log(`${f}: q0=${q0} checked ${cfgs.length} doubled circles (of ${d.configs.length} configs)`);
}
console.log(`DOUBLING-ODD ${allOk ? 'ALL PASS' : 'FAILED'} (${checked} instances)`);
process.exitCode = allOk ? 0 : 1;
