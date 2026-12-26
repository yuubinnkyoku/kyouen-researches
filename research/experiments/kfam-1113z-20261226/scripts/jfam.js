#!/usr/bin/env node
// jfam.js — j-family (k = jh+1, K-DIV-H of K3448) coverage scan and parity-NEC check.
//
// J-FAM-REDUCE (K3448): every witness lies in family j = (k-1)/h and its (t,b)
// solve (jt+jh+1)(jb+jh+1) = N(h,j) = (jh+1)((jh+1)^2+(jh)^2).
// J-PARITY-NEC (universal corollary of K-2ADIC + K-DIV-H): h odd forces
// k = jh+1 even hence = 0 mod 4, i.e. j odd and j*h = 3 (mod 4); j even forces
// h even. (j=1 recovers FAMA-NEC: h = 3 mod 4.)
//
// Modes:
//   jfam J HMIN HMAX [verify]   — coverage scan for family J over h in [HMIN,HMAX]:
//                                 divisor splits of N(h,J), full ladder, verifyTB
//   jfam parity <mscan.json>...  — check J-PARITY-NEC on published witnesses
// Usage: node jfam.js 2 4 200 verify
'use strict';
const L = require('./ksmall-lib.js');
const gcd = L.gcd;

function divisors(n) {
  const ds = [];
  for (let d = 1; d * d <= n; d++) if (n % d === 0) { ds.push(d); if (d * d !== n) ds.push(n / d); }
  return ds;
}

// all (t,b) solving the j-family equation with window t > h, b > t
function jfamSolutions(h, j) {
  const k = j * h + 1;
  const N = k * (k * k + (k - 1) * (k - 1));          // (jh+1)((jh+1)^2+(jh)^2)
  const out = [];
  for (const F of divisors(N)) {
    const G = N / F;
    if (G <= F) continue;                              // b > t
    if ((F - (j * h + 1)) % j !== 0) continue;        // F = jt+jh+1
    if ((G - (j * h + 1)) % j !== 0) continue;
    const t = (F - j * h - 1) / j, b = (G - j * h - 1) / j;
    if (t <= h || b <= t) continue;
    out.push({ t, b });
  }
  return out;
}

function jfamBand(h, j, verify) {
  const cands = jfamSolutions(h, j);
  let passGeo = 0;
  const witnesses = [], nonWit = [];
  for (const { t, b } of cands) {
    if ((t - b) % 2 !== 0) continue;
    const A1 = t * b + h * h;
    if (A1 % 2 !== 1) continue;
    const q0 = 2 * h, kx = ((A1 % q0) + q0) % q0;
    if (kx === 0 || gcd(kx, q0) !== 1) continue;
    const k = j * h + 1;
    if ((t * b) % k !== 0) continue;                   // k | tb (KSCAN-EQUIV)
    // MN reconstruction automatic by KSCAN-EQUIV; verify directly:
    const m = (t * b) / k, n = 2 * k * h * h, U = (t + h) * (b + h);
    if (m + n !== U || m < 1) continue;
    passGeo++;
    if (verify) {
      const wit = L.verifyTB(h, t, b);
      if (wit.length) witnesses.push({ h, t, b, k, kx, m, n });
      else nonWit.push({ h, t, b, k, kx });
    } else {
      witnesses.push({ h, t, b, k, kx, m, n });       // geometric survivors
    }
  }
  return { h, nCands: cands.length, passGeo, witnesses, nonWit };
}

function cmdJfam(j, hmin, hmax, verify) {
  const res = { mode: 'jfam', j, hmin, hmax, verify: !!verify, bands: [], covered: [] };
  for (let h = Math.max(1, hmin); h <= hmax; h++) {
    const band = jfamBand(h, j, verify);
    res.bands.push({ h, nCands: band.nCands, passGeo: band.passGeo, nWit: band.witnesses.length,
      wit: band.witnesses.map(w => `${w.t}/${w.b}`) });
    if (band.witnesses.length) {
      res.covered.push({ h, witnesses: band.witnesses });
      res.allWit = (res.allWit || []).concat(band.witnesses);
    }
  }
  res.nCovered = res.covered.length;
  res.nWitnesses = (res.allWit || []).length;
  delete res.allWit;
  console.log(JSON.stringify(res));
}

function cmdParity(files) {
  let n = 0, viol = [];
  const dist = {};
  for (const f of files) {
    const d = JSON.parse(require('fs').readFileSync(f, 'utf8'));
    for (const band of d.perH) {
      const h = band.h;
      for (const w of band.hits) {
        if (!w.kInt) continue;
        n++;
        const k = BigInt(w.k);
        const j = (k - 1n) / BigInt(h);
        // J-PARITY-NEC
        let ok;
        if (h % 2 === 1) ok = (j % 2n === 1n) && ((j * BigInt(h)) % 4n === 3n);
        else ok = true;                                 // h even: k odd automatic
        if (!ok) viol.push({ h, t: w.t, b: w.b, k: w.k, j: j.toString() });
        const key = h % 2 === 1 ? ('h-odd,j%4=' + (j % 4n)) : ('h-even,j%4=' + (j % 4n));
        dist[key] = (dist[key] || 0) + 1;
      }
    }
  }
  console.log(JSON.stringify({ mode: 'jparity', files, witnesses: n, violations: viol.length, allPass: viol.length === 0, samples: viol.slice(0, 5), dist }));
}

const a = process.argv[2];
if (a === 'parity') cmdParity(process.argv.slice(3));
else cmdJfam(+a, +process.argv[3], +process.argv[4], process.argv[5] === 'verify');
