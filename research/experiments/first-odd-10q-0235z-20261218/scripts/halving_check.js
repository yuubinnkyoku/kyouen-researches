'use strict';
// halving_check.js — exercise the minM-side reduction direction on real
// enumeration data: every emitted circle with v2(M)>=2 must be the exact
// doubling of the M/4 circle (point set halves exactly, span halves,
// denomExact preserved). Also report the v2 distribution over ALL >=5-point
// circles (not just configs).
const fs = require('fs');
const gcd = (a, b) => { a = Math.abs(a); b = Math.abs(b); while (b) { const t = a % b; a = b; b = t; } return a; };
function v2(n) { let c = 0; while (n % 2 === 0) { n /= 2; c++; } return c; }
function boxPoints(gx, gy, q0, s) {
  const pts = []; const q0sq = q0 * q0;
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
  let a = Infinity, b = -Infinity, c = Infinity, d = -Infinity;
  for (const [x, y] of pts) { if (x < a) a = x; if (x > b) b = x; if (y < c) c = y; if (y > d) d = y; }
  return Math.max(b - a, d - c);
}
for (const f of process.argv.slice(2)) {
  const d = JSON.parse(fs.readFileSync(f, 'utf8'));
  const q0 = d.q0, s = d.s;
  const circles = d.circles;
  const dist = {};
  let nGe2 = 0, checked = 0, fails = 0;
  for (const c of circles) {
    const v = v2(c.M);
    dist[v] = (dist[v] || 0) + 1;
    if (v < 2) continue;
    nGe2++;
    // halving: g must be even; h = g/2, M' = M/4
    if (c.g[0] % 2 || c.g[1] % 2) { console.log(`FAIL odd g with v2>=2: ${JSON.stringify(c.g)} M=${c.M}`); fails++; continue; }
    const hx = c.g[0] / 2, hy = c.g[1] / 2;
    const Mp = c.M / 4;
    if (hx * hx + hy * hy !== Mp) { console.log('FAIL M/4 mismatch'); fails++; continue; }
    const ptsH = boxPoints(hx, hy, q0, s);
    if (ptsH.length < 5) { console.log(`FAIL halved circle <5 pts (orig ${c.nPoints})`); fails++; continue; }
    // doubled point set of h must equal the original circle's point set
    const expect = ptsH.map(p => [2 * p[0], 2 * p[1]]).sort((a, b) => a[0] - b[0] || a[1] - b[1]);
    const got = boxPoints(c.g[0], c.g[1], q0, 2 * s + 2).sort((a, b) => a[0] - b[0] || a[1] - b[1]);
    const okB = expect.length === got.length && expect.every((p, i) => p[0] === got[i][0] && p[1] === got[i][1]);
    const okSpan = okB && spanOf(got) === 2 * spanOf(ptsH);
    const rx = ((hx % q0) + q0) % q0, ry = ((hy % q0) + q0) % q0;
    const okDe = gcd(gcd(rx, ry), q0) === 1;
    checked++;
    if (!(okB && okSpan && okDe)) { console.log(`FAIL halving g=${JSON.stringify(c.g)} B=${okB} span=${okSpan} de=${okDe}`); fails++; }
  }
  console.log(`${f}: circles=${circles.length} v2dist=${JSON.stringify(dist)} v2ge2=${nGe2} halvingChecked=${checked} fails=${fails}`);
  if (fails > 0) process.exitCode = 1;
}
