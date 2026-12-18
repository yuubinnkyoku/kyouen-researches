'use strict';
// Independent re-verification of ALL published q0=1 census failures (1,115)
// with a completely different code path: general-M Gaussian assembly +
// span-based W/D (the census used q012_hunt.js ncut5/ndiagMin + witness).
const L = require('./lib.js');
const fs = require('fs');

const census = JSON.parse(fs.readFileSync('anchor-q012-census.json', 'utf8'));

function factorize(n) {
  const f = {};
  for (let d = 2; d * d <= n; d++) { while (n % d === 0) { f[d] = (f[d] || 0) + 1; n /= d; } }
  if (n > 1) f[n] = (f[n] || 0) + 1;
  return f;
}

// general-M circle class: {z : |z|^2 = M}
function assembleGeneral(M) {
  const fac = factorize(M);
  let inert = 1;
  const splitList = [];
  for (const [ps, es] of Object.entries(fac)) {
    const p = +ps, e = es;
    if (p === 2) {
      if (e % 2 !== 0) throw new Error('odd 2-exponent');
      inert *= Math.pow(2, e / 2);
    } else if (p % 4 === 3) {
      if (e % 2 !== 0) throw new Error('odd inert exponent ' + p);
      inert *= Math.pow(p, e / 2);
    } else {
      const [u, v] = L.cornacchia(p);
      splitList.push([u, v, e]); // exponent in M (may be odd)
    }
  }
  return L.assembleMClass(splitList, inert);
}

let checked = 0, bad = 0;
const t0 = Date.now();
const rows = [];
for (const f of census.allFailures) {
  if (f.q0 !== 1) continue;
  const M = f.M;
  const pts = assembleGeneral(M);
  if (pts.length !== f.size) { console.log('SIZE BAD M=' + M, pts.length, f.size); bad++; continue; }
  const r = L.WD(pts);
  const wc = L.witnessCheck(pts, r.W);
  checked++;
  const ok = r.W === f.W && r.D === f.d && r.fail === true && wc.witness === true;
  if (!ok) { console.log('MISMATCH M=' + M, JSON.stringify(r), 'census', f.W, f.d, 'witness', wc.witness); bad++; }
  rows.push({ M, m: f.m, size: f.size, W: r.W, D: r.D, witness: wc.witness });
}
console.log('re-verified', checked, 'q0=1 census failures, bad:', bad, 'ms', Date.now() - t0);

// also verify a control sample of NON-failures: all m <= 6324 whose class has
// signature (1,2) or (2) or (1,3) or (1,1) (same families as the failures)
// must NOT fail except the census ones.
const censusFailM = new Set(census.allFailures.filter(f => f.q0 === 1).map(f => f.M));
let ctrlChecked = 0, ctrlBad = 0;
for (let m = 1; m <= 6324; m++) {
  const fac = factorize(m);
  const sig = Object.entries(fac).filter(([p]) => +p % 4 === 1).map(([, e]) => e).sort().join(',');
  if (!['1', '2', '1,1', '1,2', '1,3'].includes(sig)) continue;
  const M = m * m;
  const pts = assembleGeneral(M);
  if (pts.length < 5) continue;
  const r = L.WD(pts);
  const isFail = r.W === r.D;
  const inCensus = censusFailM.has(M);
  ctrlChecked++;
  if (isFail !== inCensus) {
    console.log('CONTROL MISMATCH m=' + m, 'myFail=' + isFail, 'census=' + inCensus, 'W', r.W, 'D', r.D);
    ctrlBad++;
  }
}
console.log('control: all family-signature m <= 6324 checked:', ctrlChecked, 'bad:', ctrlBad, 'ms', Date.now() - t0);
fs.writeFileSync('out-census-reverify.json', JSON.stringify({ failures: { checked, bad }, control: { checked: ctrlChecked, bad: ctrlBad }, rows }, null, 1));