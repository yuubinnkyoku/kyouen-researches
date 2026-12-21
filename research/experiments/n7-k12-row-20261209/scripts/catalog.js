'use strict';
// Catalog of rich curves (>=4 grid points) on the N x N grid (circles + lines).
// Curve: k*(x^2+y^2) + D*x + E*y + F = 0, normalized (k>=0, gcd=1, canonical sign).
const N = parseInt(process.argv[2] || '11');
const OUT = process.argv[3] || `/home/user/knowledge/kyouen-research/_s11-20261208/output/catalog_n${N}.json`;
const pts = [];
for (let y = 0; y < N; y++) for (let x = 0; x < N; x++) pts.push([x, y]);
const NP = pts.length;
function gcd2(a, b) { a = Math.abs(a); b = Math.abs(b); while (b) { const t = a % b; a = b; b = t; } return a; }
function curve3(p1, p2, p3) {
  const [x1, y1] = p1, [x2, y2] = p2, [x3, y3] = p3;
  const a11 = x2 - x1, a12 = y2 - y1, b1 = -(x2*x2 + y2*y2) + (x1*x1 + y1*y1);
  const a21 = x3 - x1, a22 = y3 - y1, b2 = -(x3*x3 + y3*y3) + (x1*x1 + y1*y1);
  const det = a11 * a22 - a21 * a12;
  if (det === 0) {
    let a = y2 - y1, b = x1 - x2, c = x2 * y1 - x1 * y2;
    if (a === 0 && b === 0) return null;
    const g = gcd2(gcd2(a, b), c);
    a /= g; b /= g; c /= g;
    if (a < 0 || (a === 0 && b < 0)) { a = -a; b = -b; c = -c; }
    return [0, a, b, c];
  }
  const Dn = b1 * a22 - b2 * a12;
  const En = a11 * b2 - a21 * b1;
  const Fn = -(det * (x1*x1 + y1*y1) + Dn * x1 + En * y1);
  let k = det, D = Dn, E = En, F = Fn;
  const g = gcd2(gcd2(gcd2(k, D), E), F);
  k /= g; D /= g; E /= g; F /= g;
  if (k < 0) { k = -k; D = -D; E = -E; F = -F; }
  return [k, D, E, F];
}
const curveMap = new Map();
const curveKey = [];
const tripleCurve = new Int32Array(NP * NP * NP).fill(-1);
{
  let nCurves = 0;
  for (let i = 0; i < NP; i++)
    for (let j = i + 1; j < NP; j++)
      for (let l = j + 1; l < NP; l++) {
        const c = curve3(pts[i], pts[j], pts[l]);
        if (!c) continue;
        const kk = c.join(',');
        let id = curveMap.get(kk);
        if (id === undefined) { id = nCurves++; curveMap.set(kk, id); curveKey.push(kk); }
        tripleCurve[(i * NP + j) * NP + l] = id;
      }
  console.log('unique curves from all triples:', nCurves);
}
const NC = curveKey.length;
const curvePts = new Array(NC);
const curveCounts = new Int32Array(NC);
for (let id = 0; id < NC; id++) {
  const [k, D, E, F] = curveKey[id].split(',').map(Number);
  const on = [];
  for (let p = 0; p < NP; p++) {
    const [x, y] = pts[p];
    if (k * (x * x + y * y) + D * x + E * y + F === 0) on.push(p);
  }
  curvePts[id] = on;
  curveCounts[id] = on.length;
}
const rich = [];
let quadSum = 0;
const sizeHist = new Map();
for (let id = 0; id < NC; id++) {
  const s = curveCounts[id];
  sizeHist.set(s, (sizeHist.get(s) || 0) + 1);
  if (s >= 4) { rich.push(id); quadSum += s * (s - 1) * (s - 2) * (s - 3) / 24; }
}
let maxC = 0; for (let i = 0; i < NC; i++) if (curveCounts[i] > maxC) maxC = curveCounts[i];
const compHist = new Map();
for (let i = 0; i < NP; i++) for (let j = i + 1; j < NP; j++) for (let l = j + 1; l < NP; l++) {
  const id = tripleCurve[(i * NP + j) * NP + l];
  if (id >= 0) { const c = curveCounts[id] - 3; compHist.set(c, (compHist.get(c) || 0) + 1); }
}
const onRich = new Int32Array(NP).fill(0);
for (const id of rich) for (const p of curvePts[id]) onRich[p]++;
let noRich = []; for (let p = 0; p < NP; p++) if (onRich[p] === 0) noRich.push(p);
console.log('curve size histogram:', JSON.stringify([...sizeHist.entries()].sort((a, b) => a[0] - b[0])));
console.log('rich curves (>=4 pts):', rich.length, ' sum C(|C|,4) =', quadSum);
console.log('max curve size:', maxC);
console.log('points on no rich curve:', noRich.length, JSON.stringify(noRich));
console.log('comp histogram over triples:', JSON.stringify([...compHist.entries()].sort((a, b) => a[0] - b[0])));
const fs = require('fs');
const out = { N, NP, quadSum, maxCurveSize: maxC, sizeHist: [...sizeHist.entries()], compHist: [...compHist.entries()], noRich,
  rich: rich.map(id => ({ pts: curvePts[id], size: curveCounts[id] })) };
fs.writeFileSync(OUT, JSON.stringify(out));
console.log('saved', OUT, fs.statSync(OUT).size, 'bytes');
