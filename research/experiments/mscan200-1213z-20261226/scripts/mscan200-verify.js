#!/usr/bin/env node
// mscan200-verify.js — ROSTER-200-EXACT verifier. BigInt-exact, deterministic.
//
// Usage (cwd = kit root research/experiments/mscan200-1213z-20261226/):
//   node scripts/mscan200-verify.js
//     Verify outputs/mscan200-{121-160,161-200}.json against the universal
//     theorems K-2ADIC (K3447), K-DIV-H (K3448), J-PARITY-NEC (K3449),
//     cross-check the j<=8 slice against the published kfam-1113z-20261226
//     family outputs, and write outputs/mscan200-summary.json.
//   node scripts/mscan200-verify.js compact <raw-mscan-stdout.json> <label> <out.json>
//     Regenerate the compact roster file from raw `ksolve.js mscan HMIN HMAX 0`
//     stdout (field subset M,k,kInt,t,b,kx,nGP; per-band h,nHits,tested,ms).
//
// Every mscan hit in the raw output was already accepted by the full
// factorization-based geometric verifier inside the PUBLISHED, UNCHANGED
// ksolve.js v2 (dmin-mnscan-1015z-20261226 kit): target class exactly the 3
// constructed points, shape (-h,h,0), D=h, primitivity, both D identities.
// This script adds the independent number-theoretic regression on top.
'use strict';
const fs = require('fs');
const path = require('path');

const ROSTERS = ['outputs/mscan200-121-160.json', 'outputs/mscan200-161-200.json'];
const KFAM_DIR = path.join('..', 'kfam-1113z-20261226', 'outputs');

function compact(rawPath, label, outPath) {
  const raw = JSON.parse(fs.readFileSync(rawPath, 'utf8'));
  const perH = raw.perH.map(b => ({
    h: b.h, nHits: b.nHits, tested: b.tested, ms: b.ms,
    hits: b.hits.map(w => ({ M: w.M, k: w.k, kInt: w.kInt, t: w.t, b: w.b, kx: w.kx, nGP: w.nGP }))
  }));
  const out = {
    mode: 'mscan200-' + label,
    source: 'ksolve.js mscan 121 160 0 / 161 200 0 (published dmin-mnscan-1015z kit, sha256-manifested)',
    perH
  };
  fs.writeFileSync(outPath, JSON.stringify(out, null, 1) + '\n');
  console.log('wrote ' + outPath + ' (' + perH.reduce((s, b) => s + b.nHits, 0) + ' witnesses)');
}

function verify() {
  let nonIntK = 0, dualViol = 0, hdivViol = 0, necViol = 0, total = 0;
  const jdist = {}; const bands = []; const wits = [];
  let maxM = 0n, maxK = 0n, minM = null, maxWit = null, minK = null, minKWit = null;
  for (const rp of ROSTERS) {
    const j = JSON.parse(fs.readFileSync(rp, 'utf8'));
    for (const band of j.perH) {
      bands.push({ h: band.h, nHits: band.nHits, tested: band.tested });
      if (band.hits.length !== band.nHits) throw new Error('hits!=nHits at h=' + band.h);
      for (const w of band.hits) {
        total++;
        const h = BigInt(band.h), k = BigInt(w.k);
        if (w.kInt !== true || !/^\d+$/.test(String(w.k))) nonIntK++;
        // K-2ADIC (K3447): h odd <=> k = 0 mod 4 ; h even <=> k = 1 mod 4
        if ((h % 2n === 1n) !== (k % 4n === 0n)) dualViol++;
        if ((h % 2n === 0n) !== (k % 4n === 1n)) dualViol++;
        // K-DIV-H (K3448): h | k-1, j = (k-1)/h
        if ((k - 1n) % h !== 0n) { hdivViol++; continue; }
        const jj = (k - 1n) / h;
        // J-PARITY-NEC (K3449): h odd => j odd and jh = 3 mod 4 ; j even => h even
        if (h % 2n === 1n && (jj % 2n === 0n || (jj * h) % 4n !== 3n)) necViol++;
        if (jj % 2n === 0n && h % 2n === 1n) necViol++;
        const jn = jj <= 8n ? 'j=' + jj.toString() : 'j>8';
        jdist[jn] = (jdist[jn] || 0) + 1;
        const M = BigInt(w.M);
        if (M > maxM) { maxM = M; maxWit = { h: band.h, t: w.t, b: w.b, k: w.k, M: w.M }; }
        if (minM === null || M < minM) minM = M;
        if (k > maxK) maxK = k;
        if (minK === null || k < minK) { if (k < (minK === null ? 1n << 400n : minK)) { minK = k; minKWit = { h: band.h, t: w.t, b: w.b, k: w.k, j: jj.toString() }; } }
        wits.push({ h: band.h, t: w.t, b: w.b, k });
      }
    }
  }
  const hmin = Math.min(...bands.map(b => b.h)), hmax = Math.max(...bands.map(b => b.h));
  const missingBands = [];
  for (let h = hmin; h <= hmax; h++) {
    const b = bands.find(x => x.h === h);
    if (!b || b.nHits === 0) missingBands.push(h);
  }
  // family cross vs published kfam jfam outputs (j = 1..8)
  const fam = [];
  for (let jj = 1; jj <= 8; jj++) {
    const f = JSON.parse(fs.readFileSync(path.join(KFAM_DIR, 'jfam-j' + jj + '-2-200.json'), 'utf8'));
    for (const band of f.bands) {
      if (band.h < 121 || band.h > 200) continue;
      for (const s of band.wit) {
        const [t, b] = s.split('/').map(Number);
        fam.push({ h: band.h, t, b, k: BigInt(jj) * BigInt(band.h) + 1n });
      }
    }
  }
  const key = w => w.h + '|' + w.t + '|' + w.b + '|' + w.k.toString();
  const famSet = new Set(fam.map(key));
  const mscanJ8 = wits.filter(w => (BigInt(w.k) - 1n) % BigInt(w.h) === 0n && (BigInt(w.k) - 1n) / BigInt(w.h) <= 8n);
  const mscanSet = new Set(mscanJ8.map(key));
  let mscanNotInFamily = 0, familyNotInMscan = 0;
  for (const k of mscanSet) if (!famSet.has(k)) mscanNotInFamily++;
  for (const k of famSet) if (!mscanSet.has(k)) familyNotInMscan++;

  const summary = {
    mode: 'mscan200-verify',
    witnesses: total,
    nonIntK, dualViol, hdivViol, necViol,
    allTheoremsPass: nonIntK === 0 && dualViol === 0 && hdivViol === 0 && necViol === 0,
    jdist,
    bands: bands.length,
    missingBands,
    totalWitnesses: total,
    maxM: maxM.toString(), maxK: maxK.toString(), minM: minM.toString(),
    maxWit, minK: minK.toString(), minKWit,
    familyCross: {
      familyWitnesses: fam.length,
      mscanJ8Slice: mscanJ8.length,
      mscanNotInFamily, familyNotInMscan,
      exactMatch: mscanNotInFamily === 0 && familyNotInMscan === 0 && fam.length === mscanJ8.length
    }
  };
  fs.writeFileSync('outputs/mscan200-summary.json', JSON.stringify(summary) + '\n');
  console.log(JSON.stringify(summary, null, 1));
}

const cmd = process.argv[2] || 'verify';
if (cmd === 'compact') compact(process.argv[3], process.argv[4], process.argv[5]);
else verify();
