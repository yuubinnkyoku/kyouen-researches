'use strict';
// reverify.js — re-verify witness records with the FIXED hash verifier
// (bug: radius component rr/dd^2 was reduced together with the center
// denominator dd, merging distinct concentric circles into one bucket —
// false positive at (29,29); fixed: center fraction reduced by
// gcd(|ccx|,|ccy|,dd), radius fraction rr/dd^2 reduced by gcd(rr,dd^2)).
// Also re-runs the ablib full scan. Rewrites records in place.
const fs = require('fs');
const { forbidden4, forbidden4_rat } = require('./ablib.js');
function gcd(x, y) { x = Math.abs(x); y = Math.abs(y); while (y) { const t = x % y; x = y; y = t; } return x; }
function hashVerifyFixed(pts) {
  const n = pts.length;
  const lineMap = new Map();
  for (let i = 0; i < n; i++) for (let j = i+1; j < n; j++) {
    let A = pts[j][1]-pts[i][1], B = pts[i][0]-pts[j][0], C = pts[j][0]*pts[i][1]-pts[i][0]*pts[j][1];
    const g = gcd(gcd(Math.abs(A), Math.abs(B)), Math.abs(C)) || 1;
    A/=g; B/=g; C/=g;
    if (A < 0 || (A === 0 && B < 0)) { A=-A; B=-B; C=-C; }
    const key = `L${A},${B},${C}`;
    if (!lineMap.has(key)) lineMap.set(key, new Set());
    lineMap.get(key).add(i); lineMap.get(key).add(j);
  }
  let badL = 0;
  for (const s of lineMap.values()) if (s.size >= 4) badL++;
  const circMap = new Map();
  for (let i = 0; i < n; i++) for (let j = i+1; j < n; j++) for (let k = j+1; k < n; k++) {
    const [x1,y1] = pts[i], [x2,y2] = pts[j], [x3,y3] = pts[k];
    const d = 2*((x2-x1)*(y3-y1) - (y2-y1)*(x3-x1));
    if (d === 0) continue;
    const m1 = x2*x2+y2*y2-x1*x1-y1*y1, m2 = x3*x3+y3*y3-x1*x1-y1*y1;
    const cxN = m1*(y3-y1)-m2*(y2-y1), cyN = (x2-x1)*m2-(x3-x1)*m1;
    const rN = (cxN-x1*d)**2 + (cyN-y1*d)**2;
    let dd = d, ccx = cxN, ccy = cyN;
    if (dd < 0) { dd=-dd; ccx=-ccx; ccy=-ccy; }
    // FIXED canonical key: center fraction (ccx,ccy,dd)/g1, radius fraction (rN, dd^2)/g2
    const g1 = gcd(gcd(Math.abs(ccx), Math.abs(ccy)), dd) || 1;
    const g2 = gcd(Math.abs(rN), dd*dd) || 1;
    const key = `C${ccx/g1},${ccy/g1},${dd/g1};${rN/g2},${dd*dd/g2}`;
    if (!circMap.has(key)) circMap.set(key, new Set());
    circMap.get(key).add(i); circMap.get(key).add(j); circMap.get(key).add(k);
  }
  let badC = 0;
  for (const s of circMap.values()) if (s.size >= 4) badC++;
  return { badLines: badL, badCircles: badC };
}
function ablibFull(pts) {
  const W = pts.map(p => [p[0], p[1], 0]);
  const N = W.length; let bad = 0, quads = 0;
  for (let i = 0; i < N; i++) for (let j = i+1; j < N; j++) for (let k = j+1; k < N; k++) for (let l = k+1; l < N; l++) {
    quads++;
    if (forbidden4(W[i],W[j],W[k],W[l]) || forbidden4_rat(W[i],W[j],W[k],W[l])) bad++;
  }
  return { bad, quads };
}
const dir = process.argv[2];
for (const fn of fs.readdirSync(dir).filter(f => f.endsWith('.json')).sort()) {
  const rec = JSON.parse(fs.readFileSync(`${dir}/${fn}`, 'utf8'));
  const pts = rec.witnessXY;
  const ab = ablibFull(pts);
  const hv = hashVerifyFixed(pts);
  rec.ablibFullScan = ab;
  rec.hashVerifyFixed = hv;
  const oldHv = rec.hashVerify;
  rec.hashVerifyBugNote = 'the original hashVerify field used a broken canonical form (radius reduced with the center denominator, merging concentric circles; false positive at (29,29)); superseded by hashVerifyFixed';
  rec.verified = ab.bad === 0 && hv.badLines === 0 && hv.badCircles === 0;
  fs.writeFileSync(`${dir}/${fn}`, JSON.stringify(rec, null, 1));
  console.log(`${fn}: T=${rec.T} ablibBad=${ab.bad}/${ab.quads} fixedHashBad=${hv.badLines+hv.badCircles} (oldHashBad=${oldHv.badLines+oldHv.badCircles}) -> ${rec.verified ? 'VALID' : 'INVALID'}`);
}
