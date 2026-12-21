'use strict';
// w_measure_test.js -- K2085: empirical measurement of the n-first measure
// W(m') on the cofactor branch, and discrimination between candidate
// measures (A: m'^(-1/2); B: 2^w m'^(-1/2); C: 2^w m'^(-1/2) prod(l-1)/(l-2)
// [the derived measure, c3_derivation.js]; D: 2^w/m').
// Method: complete enumeration of the cofactor branch (rest > X), histogram
// W(m') per v-bin; per-m' empirical ratios W(m')/W(1) vs each candidate's
// prediction; mean |emp/pred-1| over the well-populated range m' <= 200.
// (The P(elig|v) prediction is NOT done here -- use c3_derivation.js, which
// sums the measure over ALL m' <= w; truncating to observed m' biases it.)
const X = Number(process.argv[2] || 100000);

const sieve = new Uint8Array(X + 1);
const primes = [];
for (let i = 2; i <= X; i++) if (!sieve[i]) { primes.push(i); for (let j = i * i; j <= X; j += i) sieve[j] = 1; }

const MCAP = 20000;
const spf = new Int32Array(MCAP + 1);
for (let i = 2; i <= MCAP; i++) if (!spf[i]) for (let j = i; j <= MCAP; j += i) if (!spf[j]) spf[j] = i;
const om = new Uint8Array(MCAP + 1), bhc = new Float64Array(MCAP + 1);
bhc.fill(1);
for (let m = 2; m <= MCAP; m++) {
  let mm = m, o = 0, bh = 1;
  while (mm > 1) { const p = spf[mm]; let e = 0; while (mm % p === 0) { mm /= p; e++; } o++; if ((p & 7) === 1 || (p & 7) === 3) bh *= (p - 1) / (p - 2); }
  om[m] = o; bhc[m] = bh;
}

const UB = 50;
const Wm = []; for (let u = 0; u < UB; u++) Wm.push(new Map());
const binAll = new Float64Array(UB), binEl = new Float64Array(UB);
for (let n = 1; n <= X; n++) {
  if (!((n & 1) === 1 || (n & 7) === 0)) continue;
  let m = n * n + 8;
  while (m % 2 === 0) m /= 2;
  let rest = m, ok = true;
  for (let k = 0; k < primes.length; k++) {
    const p = primes[k]; if (p * p > rest) break;
    if (rest % p === 0) { let v = 0; while (rest % p === 0) { rest /= p; v++; } if (p >= 11 && (p & 7) === 3 && (v & 1) === 1) ok = false; }
  }
  if (rest <= X || rest === 1) continue;
  const ub = Math.min(UB - 1, Math.floor((Math.log(rest) / Math.log(X) - 1) * UB));
  if (ub < 0) continue;
  const mp = m / rest;
  binAll[ub]++;
  if (ok && !(rest % 8 === 3)) binEl[ub]++;
  if (mp <= MCAP) { const c = Wm[ub].get(mp) || 0; Wm[ub].set(mp, c + 1); }
}
console.log('# w_measure_test.js X=' + X + '  (cofactor branch, empirical W(m\') per v-bin)');
console.log('# candidates: A=m^(-1/2)  B=2^w m^(-1/2)  C=2^w m^(-1/2) prod(l-1)/(l-2)  D=2^w/m');
const muA = (m) => 1 / Math.sqrt(m);
const muB = (m) => Math.pow(2, om[m]) / Math.sqrt(m);
const muC = (m) => Math.pow(2, om[m]) * bhc[m] / Math.sqrt(m);
const muD = (m) => Math.pow(2, om[m]) / m;
for (const ub of [8, 12, 16, 20, 24, 28, 32]) {
  const h = Wm[ub];
  let tot = 0; for (const c of h.values()) tot += c;
  if (tot < 200) { console.log('  bin ' + ub + ' skipped (pairs=' + tot + ')'); continue; }
  const v = 1 + (ub + 0.5) / UB;
  console.log('  bin ' + ub + ' (v~' + v.toFixed(2) + ', pairs=' + tot + ', P(elig|v)_emp=' + (binEl[ub] / binAll[ub]).toFixed(4) + ')');
  const top = [...h.entries()].sort((a, b) => b[1] - a[1]).slice(0, 10);
  const W1 = h.get(1) || 0;
  for (const e of top) {
    const m = e[0], c = e[1];
    console.log('    m\'=' + m + ' emp=' + c + ' emp/W(1)=' + (c / W1).toFixed(3) +
      '  predA=' + (muA(m) / muA(1)).toFixed(3) + ' predB=' + (muB(m) / muB(1)).toFixed(3) +
      ' predC=' + (muC(m) / muC(1)).toFixed(3) + ' predD=' + (muD(m) / muD(1)).toFixed(3));
  }
  // mean |emp/pred-1| over m'<=200, candidates scaled by totals over that range
  let sA = 0, sB = 0, sC = 0, sD = 0, n = 0;
  for (let m = 1; m <= 200; m++) { const c = h.get(m) || 0; if (!c) continue; sA += c * muA(m); sB += c * muB(m); sC += c * muC(m); sD += c * muD(m); n += c; }
  let dA = 0, dB = 0, dC = 0, dD = 0;
  for (let m = 1; m <= 200; m++) { dA += muA(m); dB += muB(m); dC += muC(m); dD += muD(m); }
  let lA = 0, lB = 0, lC = 0, lD = 0;
  for (let m = 1; m <= 200; m++) {
    const c = h.get(m) || 0;
    lA += Math.abs(c - n * muA(m) / dA); lB += Math.abs(c - n * muB(m) / dB);
    lC += Math.abs(c - n * muC(m) / dC); lD += Math.abs(c - n * muD(m) / dD);
  }
  console.log('    L1/total m\'<=200: A=' + (lA / n).toFixed(3) + ' B=' + (lB / n).toFixed(3) + ' C=' + (lC / n).toFixed(3) + ' D=' + (lD / n).toFixed(3));
}
