#!/usr/bin/env node
// hjcensus.js — HJ-CENSUS-200: complete (h,j) plane census of the kernel-D=h k=3
// witness roster h in {4..200} (4653 witnesses: published 1831 at h=4..120 +
// K3451 ROSTER-200-EXACT 2822 at h=121..200), plus the J-PARITY-DUAL regression.
// BigInt-exact, deterministic, read-only over published outputs.
'use strict';
const fs = require('fs');
const path = require('path');

const ROSTERS = [
  // [path, kind] kind: raw (published dmin kit, full fields) | compact (mscan200 kit)
  ['../dmin-mnscan-1015z-20261226/outputs/mscan-4-60.json', 'raw'],
  ['../dmin-mnscan-1015z-20261226/outputs/mscan-61-90.json', 'raw'],
  ['../dmin-mnscan-1015z-20261226/outputs/mscan-91-120.json', 'raw'],
  ['../mscan200-1213z-20261226/outputs/mscan200-121-160.json', 'compact'],
  ['../mscan200-1213z-20261226/outputs/mscan200-161-200.json', 'compact']
];

const wits = [];
for (const [p, kind] of ROSTERS) {
  const j = JSON.parse(fs.readFileSync(path.resolve(__dirname, '..', p), 'utf8'));
  for (const band of j.perH) {
    for (const w of band.hits) {
      wits.push({ h: band.h, t: w.t, b: w.b, k: BigInt(w.k), M: w.M, kInt: w.kInt });
    }
  }
}

// ---- global regressions on the FULL roster (4653) ----
let nonIntK = 0, dualViol = 0, hdivViol = 0, necViol = 0, dualEvenViol = 0;
const jmod = {}; // "h%m4,j%m4" -> count
const parityTable = {}; // "h%m2,j%m2" -> count
let maxJ = 0n, maxJWit = null;
const perH = new Map(); // h -> {nWit, jset: Map(j -> count), minJ, maxJ}
const hj = new Map(); // "h|j" -> count
for (const w of wits) {
  const h = BigInt(w.h), k = w.k;
  if (w.kInt !== true) nonIntK++;
  // K-2ADIC
  if ((h % 2n === 1n) !== (k % 4n === 0n)) dualViol++;
  if ((h % 2n === 0n) !== (k % 4n === 1n)) dualViol++;
  if ((k - 1n) % h !== 0n) { hdivViol++; continue; }
  const j = (k - 1n) / h;
  w.j = j;
  // J-PARITY-NEC (K3449)
  if (h % 2n === 1n && (j % 2n === 0n || (j * h) % 4n !== 3n)) necViol++;
  // J-PARITY-DUAL (this work): j === h (mod 2), BOTH directions
  if ((j % 2n) !== (h % 2n)) { dualEvenViol++; }
  const key4 = (h % 4n) + ',' + (j % 4n);
  jmod[key4] = (jmod[key4] || 0) + 1;
  const key2 = (h % 2n) + ',' + (j % 2n);
  parityTable[key2] = (parityTable[key2] || 0) + 1;
  if (j > maxJ) { maxJ = j; maxJWit = { h: w.h, t: w.t, b: w.b, k: w.k.toString(), j: j.toString() }; }
  if (!perH.has(w.h)) perH.set(w.h, { h: w.h, nWit: 0, jmap: new Map() });
  const rec = perH.get(w.h);
  rec.nWit++;
  rec.jmap.set(j.toString(), (rec.jmap.get(j.toString()) || 0) + 1);
  const hjk = w.h + '|' + j.toString();
  hj.set(hjk, (hj.get(hjk) || 0) + 1);
}

// ---- per-j small coverage (j <= 64) ----
const perJ = [];
for (let jj = 1; jj <= 64; jj++) {
  let bands = 0, n = 0, hmin = null, hmax = null;
  for (const [h, rec] of perH) {
    const c = rec.jmap.get(String(jj));
    if (c) { bands++; n += c; hmin = hmin === null ? h : Math.min(hmin, h); hmax = hmax === null ? h : Math.max(hmax, h); }
  }
  if (n > 0) perJ.push({ j: jj, bands, witnesses: n, hmin, hmax });
}

// ---- multiplicity of (h,j) ----
let distinctHJ = 0;
const multDist = {};
let maxMult = 0; const maxMultPairs = [];
for (const [k, c] of hj) {
  distinctHJ++;
  multDist[c] = (multDist[c] || 0) + 1;
  if (c > maxMult) { maxMult = c; maxMultPairs.length = 0; maxMultPairs.push(k); }
  else if (c === maxMult) maxMultPairs.push(k);
}

// ---- per-h profiles for small j ----
const perHProfiles = [...perH.values()].map(r => {
  const js = [...r.jmap.keys()].map(Number).sort((a, b) => a - b);
  return { h: r.h, nWit: r.nWit, distinctJ: js.length, minJ: js[0], maxJ: js[js.length - 1], smallJ: js.filter(x => x <= 64) };
}).sort((a, b) => a.h - b.h);

// ---- regressions vs published tables ----
const j1 = perJ.find(x => x.j === 1) || { bands: 0, witnesses: 0 };
const jle8 = perJ.filter(x => x.j <= 8);
const jle8Wit = jle8.reduce((s, x) => s + x.witnesses, 0);
const jle8Bands = jle8.reduce((s, x) => s + x.bands, 0);

// K3449 J-COVERAGE exact per-j regression (bands/witnesses, j=1..8, h<=200)
const K3449 = { 1: [27, 84], 2: [20, 48], 3: [32, 68], 4: [60, 87], 5: [16, 23], 6: [13, 22], 7: [18, 23], 8: [27, 36] };
const jcrossOK = jle8.every(x => K3449[x.j][0] === x.bands && K3449[x.j][1] === x.witnesses);

// K3449 jparity-1831 distribution regression on the h<=120 slice (j mod 4 x h odd/even)
const sub = { 'h1,j3': 0, 'h3,j1': 0, 'hEven,j0': 0, 'hEven,j2': 0 };
for (const w of wits) {
  if (w.h > 120 || w.j === undefined) continue;
  const hm = w.h % 4, jm = Number(w.j % 4n);
  if (hm === 1 && jm === 3) sub['h1,j3']++;
  else if (hm === 3 && jm === 1) sub['h3,j1']++;
  else if (hm % 2 === 0 && jm === 0) sub['hEven,j0']++;
  else if (hm % 2 === 0 && jm === 2) sub['hEven,j2']++;
}
const subOK = sub['h1,j3'] === 432 && sub['h3,j1'] === 452 && sub['hEven,j0'] === 517 && sub['hEven,j2'] === 430;

const summary = {
  mode: 'hjcensus-200',
  totalWitnesses: wits.length,
  hRange: [Math.min(...[...perH.keys()]), Math.max(...[...perH.keys()])],
  bands: perH.size,
  regressions: { nonIntK, dualViol, hdivViol, necViol, jParityDualViol: dualEvenViol },
  jParityDualUniversal: dualEvenViol === 0 && necViol === 0,
  parityTable,
  jmod4Table: jmod,
  maxJ: maxJ.toString(), maxJWit,
  distinctHJ, multiplicityDistribution: multDist, maxMultiplicity: maxMult, maxMultiplicityPairs: maxMultPairs.slice(0, 20),
  j1: j1, jle8Witnesses: jle8Wit, jle8BandsSum: jle8Bands,
  jcrossPerJRegression: jcrossOK,
  jparity1831Subtable: sub, jparity1831Regression: subOK,
  perJ, perHProfiles
};
fs.writeFileSync(path.resolve(__dirname, '..', 'outputs', 'hjcensus-200.json'), JSON.stringify(summary, null, 1) + '\n');
// console digest
const digest = {
  totalWitnesses: summary.totalWitnesses, bands: summary.bands,
  regressions: summary.regressions,
  parityTable, jmod4Table: jmod,
  maxJ: summary.maxJ, maxJWit,
  distinctHJ, multiplicityDistribution: multDist, maxMultiplicity: maxMult, maxMultiplicityPairs: maxMultPairs.slice(0, 10),
  j1, jle8Witnesses: jle8Wit,
  jcrossPerJRegression: jcrossOK, jparity1831Subtable: sub, jparity1831Regression: subOK,
  perJ: perJ.map(x => ({ j: x.j, bands: x.bands, w: x.witnesses }))
};
console.log(JSON.stringify(digest, null, 1));
