'use strict';
// Lemma S verification (inert/ramified scaling):
//   For q = 2 or q prime ≡ 3 (mod 4):  X_{q*m} = q * X_m  (exact set identity),
//   where X_m = { (x,y) in Z^2 : x^2+y^2 = m^2 }.
// Method: independent direct scans of both circles, set equality.
// Then W/D/failure invariance follows arithmetically (W(qY)=qW(Y) is an identity);
// we additionally verify it numerically on the fam20 family with inert rests.
const L = require('./lib.js');
const fs = require('fs');

const out = { lemmaS: {}, family: [], meta: {} };
const t0 = Date.now();

// ---------- Part 1: set identity by direct scan, all m <= 2000 ----------
const MMAX = 2000;
const QS = [2, 3, 7, 11, 19, 23]; // 2 and 3 mod 4 primes
let checked = 0, bad = 0;
const key = s => s.map(p => p.join(',')).sort().join(';');
for (let m = 1; m <= MMAX; m++) {
  const Xm = L.scanCircleClass(m);
  for (const q of QS) {
    const Xqm = L.scanCircleClass(q * m);
    const scaled = Xm.map(p => [q * p[0], q * p[1]]);
    if (key(Xqm) !== key(scaled)) {
      console.log('IDENTITY FAIL m=' + m + ' q=' + q); bad++;
    }
    checked++;
  }
}
out.lemmaS.scanIdentity = { MMAX, QS, pairsChecked: checked, failures: bad };
console.log('Part1 scan identity: checked', checked, 'bad', bad, 'ms', Date.now() - t0);

// ---------- Part 2: fam20 family with inert rests ----------
// m = rest * p^2, rest in {2,3,6,7,11,14,19,21,22,33,42}, all 211 primes p<=3000.
// Independent direct scan for rest*p^2 <= 100000; Gaussian assembly otherwise
// (assembly validated: equals direct scan for all 211 p^2 and all small classes).
const anchor = JSON.parse(fs.readFileSync('anchor-fam20-pmax3000.json', 'utf8'));
const RESTS = [2, 3, 6, 7, 11, 14, 19, 21, 22, 33, 42];
let famBad = 0, famChecked = 0, scanChecked = 0;
for (const rec of anchor) {
  const { p, u, v, W, D, fail } = rec;
  const base = L.assembleCircleClass([[u, v, 2]], 1);
  for (const rest of RESTS) {
    const m = rest * p * p;
    let pts;
    let viaScan = false;
    if (m <= 100000) {
      pts = L.scanCircleClass(m);
      viaScan = true;
      const scaled = base.map(pt => [rest * pt[0], rest * pt[1]]);
      if (key(pts) !== key(scaled)) { console.log('FAM SCAN MISMATCH', p, rest); famBad++; }
      scanChecked++;
    } else {
      pts = base.map(pt => [rest * pt[0], rest * pt[1]]);
    }
    const r = L.WD(pts);
    const ok = r.W === rest * W && r.D === rest * D && r.fail === fail;
    // criterion: b^2 >= 15 a^2
    const a = Math.min(Math.abs(u * u - v * v), 2 * u * v);
    const b = Math.max(Math.abs(u * u - v * v), 2 * u * v);
    const crit = (BigInt(b) * BigInt(b) >= 15n * BigInt(a) * BigInt(a));
    if (!ok || crit !== r.fail) {
      console.log('FAM MISMATCH', p, rest, JSON.stringify(r), 'expect W', rest * W, 'D', rest * D, 'fail', fail, 'crit', crit);
      famBad++;
    }
    famChecked++;
    out.family.push({ p, rest, m, size: pts.length, W: r.W, D: r.D, fail: r.fail, viaScan });
  }
}
out.lemmaS.family = { RESTS, primes: anchor.length, checked: famChecked, scanChecked, failures: famBad };
console.log('Part2 family: checked', famChecked, '(scan-verified', scanChecked, ') bad', famBad, 'ms', Date.now() - t0);

// ---------- Part 3: W/D invariance for arbitrary m <= 600 (beyond family) ----------
// (set identity already proven by scan in Part 1; here we check the arithmetic
//  consequence W(X_{qm}) = q W(X_m), D likewise, on scanned classes)
let wBad = 0, wChecked = 0;
for (let m = 1; m <= 600; m++) {
  const Xm = L.scanCircleClass(m);
  if (Xm.length < 5) continue;
  const r0 = L.WD(Xm);
  for (const q of [2, 3, 7]) {
    const Xqm = L.scanCircleClass(q * m);
    if (Xqm.length < 5) continue;
    const r1 = L.WD(Xqm);
    if (r1.W !== q * r0.W || r1.D !== q * r0.D || r1.fail !== r0.fail) {
      console.log('WD SCALING FAIL m=' + m + ' q=' + q, JSON.stringify(r0), JSON.stringify(r1)); wBad++;
    }
    wChecked++;
  }
}
out.lemmaS.wdScaling = { MMAX: 600, QS: [2, 3, 7], checked: wChecked, failures: wBad };
console.log('Part3 wd scaling: checked', wChecked, 'bad', wBad, 'ms', Date.now() - t0);

out.meta.elapsedMs = Date.now() - t0;
out.meta.summary = {
  identityFailures: bad, familyFailures: famBad, wdFailures: wBad,
  allZero: bad === 0 && famBad === 0 && wBad === 0,
};
fs.writeFileSync('out-inert-scaling.json', JSON.stringify(out));
console.log('ALL ZERO:', out.meta.summary.allZero);