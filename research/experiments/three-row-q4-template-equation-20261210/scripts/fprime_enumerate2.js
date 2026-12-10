// fprime_enumerate2.js (v2): full enumeration of f' classes from surfaces.
//  Type M: unordered SETS {K,W} (both signs!) with K^2+W^2 = 2u^2-8,
//    K~=W~=u (mod 2), u>=1, K!=W, K+W!=0. T = max(-K,-W,u),
//    span = (max(K,W,u)+max(-K,-W,u))/2. 1 class per set. per-U (0,1).
//  Type O: (D,u,d): D^2-u^2-8d^2 = 8, D+u even, d>=1, u>=1.
//    g = (4d-D-u)/2 FORCED. far {0,4d}, near {d,3d}, odd {g, g+u}
//    (far-left normalization). span = max(4d, g+u) - min(0, g).
//    2 classes per solution (k=0 / k=2 mirrors). per-U (0,1).
//  f'(m) = sum_M n_M(s)(m-s) + sum_O 2*n_O(s)(m-s).
// Verify vs m=54 dump (130 classes), predict f'(m) m=55..100, and check
// against the counter log's fp field if present.
'use strict';
const fs = require('fs');
const UMAX = 130;
// Type M: signed sets
const clsM = new Map();
for (let u = 1; u <= UMAX; u++) {
  for (let K = -2*UMAX; K <= 2*UMAX; K++) {
    if (Math.abs(K - u) % 2 !== 0) continue;
    const W2 = 2*u*u - 8 - K*K;
    if (W2 < 0) continue;
    const W0 = Math.round(Math.sqrt(W2));
    if (W0*W0 !== W2) continue;
    for (const W of (W0 === 0 ? [0] : [W0, -W0])) {
      if ((W - u) % 2 !== 0) continue;
      if (K === W || K + W === 0) continue;
      const key = K < W ? K + ',' + W : W + ',' + K;
      const Mp = Math.max(K, W, u), Mm = Math.max(-K, -W, u);
      const sp = (Mp + Mm) / 2;
      if (!Number.isInteger(sp)) continue;
      if (K > W) continue; // count each set once (K<W after sort)
      clsM.set(sp, (clsM.get(sp)||0) + 1);
    }
  }
}
// Type O
const clsO = new Map();
for (let d = 1; d <= UMAX; d++) {
  for (let u = 1; u <= 2*UMAX; u++) {
    const D2 = u*u + 8*d*d + 8;
    const D = Math.round(Math.sqrt(D2));
    if (D*D !== D2) continue;
    for (const Ds of [D, -D]) {
      if ((Ds + u) % 2 !== 0) continue;
      const g = (4*d - Ds - u) / 2;
      if (!Number.isInteger(g)) continue;
      const span = Math.max(4*d, g + u) - Math.min(0, g);
      clsO.set(span, (clsO.get(span)||0) + 1);
    }
  }
}
// compare with dump
const d54 = JSON.parse(fs.readFileSync('output/classes_54.json', 'utf8'));
const dumpM = new Map(), dumpO = new Map();
for (const e of d54) {
  const rows = e.cls.split('|');
  const prof = rows.map(r => r.length ? r.split(',').length : 0).join(',');
  if (prof !== '2,2,2' || e.c[3] > 0) continue;
  const rr = rows.map(r => r.split(',').map(Number));
  const S = rr.map(p => p[0]+p[1]);
  if (S[0] === S[2] && S[1] !== S[0]) dumpM.set(e.span, (dumpM.get(e.span)||0)+1);
  else if ((S[0] === S[1] && S[2] !== S[0]) || (S[1] === S[2] && S[0] !== S[1])) dumpO.set(e.span, (dumpO.get(e.span)||0)+1);
}
let okM = true, okO = true;
for (const s of new Set([...clsM.keys(), ...dumpM.keys()])) {
  if (s > 53) continue;
  if ((clsM.get(s)||0) !== (dumpM.get(s)||0)) { okM = false; console.log('M span ' + s + ': surf=' + (clsM.get(s)||0) + ' dump=' + (dumpM.get(s)||0)); }
}
for (const s of new Set([...clsO.keys(), ...dumpO.keys()])) {
  if (s > 53) continue;
  if (2*(clsO.get(s)||0) !== (dumpO.get(s)||0)) { okO = false; console.log('O span ' + s + ': surf=2x' + (clsO.get(s)||0) + ' dump=' + (dumpO.get(s)||0)); }
}
console.log('Type M table vs dump (<=53): ' + (okM ? 'PASS' : 'FAIL'));
console.log('Type O table (x2 mirrors) vs dump (<=53): ' + (okO ? 'PASS' : 'FAIL'));
// f'(m) prediction and check against counter log fp
function fprime(m) {
  let t = 0;
  for (const [s, n] of clsM) if (s <= m-1) t += n * (m - s);
  for (const [s, n] of clsO) if (s <= m-1) t += 2 * n * (m - s);
  return t;
}
for (const f of ['../output/counter_31_60.log', '../output/counter_55_100.log']) {
  const lines = fs.readFileSync(f, 'utf8').split('\n');
  let ok = true, cnt = 0;
  for (const line of lines) {
    if (!line.startsWith('{')) continue;
    const r = JSON.parse(line);
    const fp = r.identities && r.identities.fp;
    if (fp === undefined || fp === null) continue;
    cnt++;
    if (fprime(r.m) !== fp) { ok = false; console.log('f\' m=' + r.m + ': surf=' + fprime(r.m) + ' actual=' + fp); }
  }
  console.log(f + ': f\' surface prediction vs fp on ' + cnt + ' pts: ' + (ok ? 'ALL PASS' : 'FAIL/NO-DATA'));
}
// predictions
const pr = [];
for (let m = 74; m <= 100; m++) pr.push(m + ':' + fprime(m));
console.log("f'(m) predictions m=74..100:");
for (let i = 0; i < pr.length; i += 9) console.log('  ' + pr.slice(i, i+9).join(' '));
// span tables
const tM = [], tO = [];
for (const [s,n] of clsM) if (s <= 99) tM.push(s+':'+n);
for (const [s,n] of clsO) if (s <= 99) tO.push(s+':'+(2*n));
tM.sort((a,b)=>parseInt(a)-parseInt(b)); tO.sort((a,b)=>parseInt(a)-parseInt(b));
console.log('Type M span table (<=99): ' + tM.join(' '));
console.log('Type O span table x2 (<=99): ' + tO.join(' '));
