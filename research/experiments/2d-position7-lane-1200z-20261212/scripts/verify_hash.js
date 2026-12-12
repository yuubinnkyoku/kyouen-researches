'use strict';
// verify_hash.js — INDEPENDENT witness verifier: line-hash (>=4 collinear) and
// circle-hash (>=4 concyclic). Usage: node verify_hash.js a b '[[x,y],...]'
const a = +process.argv[2], b = +process.argv[3];
const pts = JSON.parse(process.argv[4]);
for (const [x, y] of pts) if (x < 0 || x >= a || y < 0 || y >= b) { console.log('OFFBOARD', x, y); process.exit(1); }
if (new Set(pts.map(p => p.join(','))).size !== pts.length) { console.log('DUPLICATE POINTS'); process.exit(1); }
const n = pts.length;
function gcd(x, y) { x = Math.abs(x); y = Math.abs(y); while (y) { const t = x % y; x = y; y = t; } return x; }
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
for (const [k, s] of lineMap) if (s.size >= 4) { badL++; console.log('BAD LINE', k, [...s].map(t=>pts[t])); }
const circMap = new Map();
let collTrip = 0;
for (let i = 0; i < n; i++) for (let j = i+1; j < n; j++) for (let k = j+1; k < n; k++) {
  const [x1,y1] = pts[i], [x2,y2] = pts[j], [x3,y3] = pts[k];
  const d = 2*((x2-x1)*(y3-y1) - (y2-y1)*(x3-x1));
  if (d === 0) { collTrip++; continue; }
  const m1 = x2*x2+y2*y2-x1*x1-y1*y1, m2 = x3*x3+y3*y3-x1*x1-y1*y1;
  const cxN = m1*(y3-y1)-m2*(y2-y1), cyN = (x2-x1)*m2-(x3-x1)*m1;
  const rN = (cxN-x1*d)**2 + (cyN-y1*d)**2;
  let dd = d, ccx = cxN, ccy = cyN, rr = rN;
  if (dd < 0) { dd=-dd; ccx=-ccx; ccy=-ccy; }
  // FIXED canonical key: center fraction (ccx,ccy,dd)/g1, radius fraction (rr,dd^2)/g2
  // (old form reduced rr together with dd, merging distinct concentric circles; false positive at (29,29))
  const g1 = gcd(gcd(Math.abs(ccx), Math.abs(ccy)), dd) || 1;
  const g2 = gcd(Math.abs(rr), dd*dd) || 1;
  const key = `C${ccx/g1},${ccy/g1},${dd/g1};${rr/g2},${dd*dd/g2}`;
  if (!circMap.has(key)) circMap.set(key, new Set());
  circMap.get(key).add(i); circMap.get(key).add(j); circMap.get(key).add(k);
}
let badC = 0;
for (const [k, s] of circMap) if (s.size >= 4) { badC++; if (badC <= 3) console.log('BAD CIRCLE', k, [...s].map(t=>pts[t])); }
console.log(`hash-verify: n=${n} badLines=${badL} badCircles=${badC} collinearTriples=${collTrip} -> ${badL+badC === 0 ? 'VALID' : 'INVALID'}`);
