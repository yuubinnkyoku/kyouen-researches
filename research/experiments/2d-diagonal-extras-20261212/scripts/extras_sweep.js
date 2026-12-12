'use strict';
// extras_sweep.js — core+greedy-extras sweep over a list of board sizes.
// For each a: compute core-compatible positions, run K random greedy orders
// with FULL incremental verification (both ablib predicates), keep the best,
// re-verify fully, and ALSO verify with the independent line/circle hash
// verifier. Emits one JSON record per a.
// Usage: node extras_sweep.js <outdir> <orders> <a1,a2,...>
const fs = require('fs');
const { forbidden4, forbidden4_rat } = require('./ablib.js');
const CORE = [[0,0],[0,1],[0,5],[1,1],[1,2],[2,11],[2,12],[2,15],[3,3],[3,5],
              [4,0],[5,3],[5,4],[5,8],[6,0],[6,9],[6,13],[7,4],[7,6],[7,10],[8,3]];
const outdir = process.argv[2], orders = +process.argv[3];
const alist = process.argv[4].split(',').map(Number);
const core3 = CORE.map(p => [p[0], p[1], 0]);
const coreSet = new Set(CORE.map(p => p[0]*1000 + p[1]));

function addOK(W, e) {
  const n = W.length;
  for (let i = 0; i < n; i++) for (let j = i+1; j < n; j++) for (let k = j+1; k < n; k++)
    if (forbidden4(W[i], W[j], W[k], e) || forbidden4_rat(W[i], W[j], W[k], e)) return false;
  return true;
}
function fullVerify(W) {
  const N = W.length; let bad = 0, quads = 0;
  for (let i = 0; i < N; i++) for (let j = i+1; j < N; j++) for (let k = j+1; k < N; k++) for (let l = k+1; l < N; l++) {
    quads++;
    if (forbidden4(W[i], W[j], W[k], W[l]) || forbidden4_rat(W[i], W[j], W[k], W[l])) bad++;
  }
  return { bad, quads };
}
function gcd(x, y) { x = Math.abs(x); y = Math.abs(y); while (y) { const t = x % y; x = y; y = t; } return x; }
function hashVerify(pts) {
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
  for (const s of circMap.values()) if (s.size >= 4) badC++;
  return { badLines: badL, badCircles: badC };
}

for (const a of alist) {
  const t0 = Date.now();
  const compat = [];
  for (let x = 0; x < a; x++) for (let z = 0; z < a; z++) {
    if (coreSet.has(x*1000 + z)) continue;
    const e = [x, z, 0];
    let ok = true;
    for (let i = 0; i < 21 && ok; i++) for (let j = i+1; j < 21 && ok; j++) for (let k = j+1; k < 21 && ok; k++)
      if (forbidden4(core3[i], core3[j], core3[k], e) || forbidden4_rat(core3[i], core3[j], core3[k], e)) ok = false;
    if (ok) compat.push([x, z, 0]);
  }
  let seed = 12345;
  function rnd() { seed = (1103515245*seed + 12345) & 0x7fffffff; return seed / 0x80000000; }
  let best = null;
  for (let t = 0; t < orders; t++) {
    const order = compat.slice();
    for (let i = order.length - 1; i > 0; i--) { const j = Math.floor(rnd()*(i+1)); const tmp = order[i]; order[i] = order[j]; order[j] = tmp; }
    const W = core3.slice();
    for (const e of order) if (addOK(W, e)) W.push(e);
    if (!best || W.length > best.length) best = W;
  }
  const fv = fullVerify(best);
  const hv = hashVerify(best);
  const rec = {
    a, b: a, T: best.length, status: 'SAT',
    method: `core21 + greedy extras (${orders} random orders, full incremental verification, deterministic seed)`,
    witness: best.map(p => p[0]*a + p[1]),
    witnessXY: best.map(p => [p[0], p[1]]),
    compatiblePositions: compat.length,
    ablibFullScan: { bad: fv.bad, quads: fv.quads },
    hashVerify: hv,
    verified: fv.bad === 0 && hv.badLines === 0 && hv.badCircles === 0,
    ms: Date.now() - t0,
  };
  const fn = `${outdir}/extras_${a}x${a}.json`;
  fs.writeFileSync(fn, JSON.stringify(rec, null, 1));
  console.log(`a=${a}: T=${best.length} compat=${compat.length} ablibBad=${fv.bad} hashBad=${hv.badLines+hv.badCircles} -> ${rec.verified ? 'VALID' : 'INVALID'} (${rec.ms}ms)`);
}
