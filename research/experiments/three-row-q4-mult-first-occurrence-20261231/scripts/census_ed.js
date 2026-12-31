// census_ed.js — scope (e) part 2: s-side dual route measurements.
// Instrumented K8269 root-sieve census (same algorithm as the kit's
// factor_mult.js census): for every 3 <= s <= Smax factor s^2+8 by the root
// sieve and accumulate, at checkpoints S,
//   N(S), T(S), mu_rho = T/S                     (published census quantities)
//   E[D](S)        = (sum_{3<=s<=S} D(s)) / (S-2)
//   E[D|span](S)   = (sum_{spans} D(s)) / N
//   E[D*1_span](S) = (sum_{spans} D(s)) / (S-2)
//   A(S)           = #spans with all split exponents even (S-flag = 1)
// and check the exact identity  sum_{spans}(D - S_flag) = 2 T  (definition of
// mult), i.e. SDspan - A = 2T, plus the heuristic E[D] ~ C_M * sqrt(2 log S)
// with C_M the Mertens constant of prod_{p=1(8)}(1+p^-1)/(1-p^-1)
// (see cg_closed_form.js [IV]).
// D(s) = prod_{p=1(8), p^e || s^2+8} (e+1); span = s with mult(s) > 0.
'use strict';
const fs = require('fs');
const OUT = __dirname + '/../output/ed_instrumentation_report.txt';

const CM = 0.564010293737; // from cg_closed_form.js [IV]
const Smax = Number(process.argv[2] || 90000000);
const checkpoints = [10000, 30000, 100000, 300000, 1000000, 3000000, 10000000, 30000000, 60000000, 90000000].filter((x) => x <= Smax);

function powmod(b, e, m) { b %= m; let r = 1; while (e > 0) { if (e & 1) r = (r * b) % m; b = (b * b) % m; e = Math.floor(e / 2); } return r; }
function sqrtModP(a, p) {
  a = ((a % p) + p) % p;
  if (powmod(a, (p - 1) / 2, p) !== 1) return null;
  if (p % 4 === 3) return powmod(a, (p + 1) / 4, p);
  let q = p - 1, s = 0;
  while (q % 2 === 0) { q /= 2; s++; }
  let z = 2;
  while (powmod(z, (p - 1) / 2, p) !== p - 1) z++;
  let m = s, c = powmod(z, q, p), t = powmod(a, q, p), r = powmod(a, (q + 1) / 2, p);
  while (t !== 1) {
    let i = 0; let tt = t;
    while (tt !== 1) { tt = (tt * tt) % p; i++; }
    const b = powmod(c, 1 << (m - i - 1), p);
    m = i; c = (b * b) % p; t = (t * c) % p; r = (r * b) % p;
  }
  return r;
}

let t0 = Date.now();
const B = Math.ceil(Math.sqrt(Smax * Smax + 8)) + 3;
const comp = new Uint8Array(B + 1);
let nRT = 0;
for (let i = 2; i <= B; i++) if (!comp[i]) { const m8 = i % 8; if (i > 2 && (m8 === 1 || m8 === 3)) nRT++; for (let j = i * i; j <= B; j += i) comp[j] = 1; }
const rtP = new Uint32Array(nRT), rtA = new Uint32Array(nRT), rtR = new Uint32Array(nRT);
{
  let idx = 0;
  for (let p = 3; p <= B; p++) {
    if (!comp[p]) {
      const m8 = p % 8;
      if (m8 === 1 || m8 === 3) {
        const r = sqrtModP(-8, p);
        if (r === null || (r * r) % p !== ((-8) % p + p) % p) throw new Error('root fail p=' + p);
        rtP[idx] = p; rtA[idx] = r; rtR[idx] = p - r; idx++;
      }
    }
  }
  if (idx !== nRT) throw new Error('count mismatch');
}
const rtMs = Date.now() - t0;
fs.writeFileSync(OUT, `census_ed.js — E[D]/E[D|span] instrumentation, 2026-12-31 0200z fast lane\n` +
  `Smax=${Smax} B=${B} root primes=${nRT} (rootTable ${rtMs}ms)\n` +
  `C_M (Mertens, from cg_closed_form.js) = ${CM}\n` +
  `columns: S | N | T | mu_rho=T/S | E_D | E_D_span | E_D_1span | A | SDspan-A-2T | heur=C_M*sqrt(2 ln S) | E_D/heur\n`);

let T = 0, N = 0, SDall = 0, SDspan = 0, Aev = 0;
let nextCp = 0;
function emit(S) {
  const cnt = S - 2;
  const ED = SDall / cnt, EDspan = N > 0 ? SDspan / N : 0, ED1 = SDspan / cnt;
  const ident = SDspan - Aev - 2 * T;
  const heur = CM * Math.sqrt(2 * Math.log(S));
  const line = `${S} | ${N} | ${T} | ${(T / S).toFixed(6)} | ${ED.toFixed(6)} | ${EDspan.toFixed(6)} | ${ED1.toFixed(6)} | ${Aev} | ${ident} | ${heur.toFixed(6)} | ${(ED / heur).toFixed(4)}`;
  fs.appendFileSync(OUT, line + '\n');
  console.log(line + `   [${((Date.now() - t0) / 1000).toFixed(0)}s]`);
  if (S === 1000000) console.log(N === 130262 && T === 247880 ? '  (matches published census 1e6: N=130262 T=247880)' : '  MISMATCH vs published census 1e6!!');
}

const BLOCK = 2000000;
for (let s0 = 3; s0 <= Smax; s0 += BLOCK) {
  const s1 = Math.min(s0 + BLOCK, Smax + 1);
  const len = s1 - s0;
  const nArr = new Float64Array(len);
  for (let i = 0; i < len; i++) { const s = s0 + i; let n = s * s + 8; while (n % 2 === 0) n /= 2; nArr[i] = n; }
  const Dv = new Uint32Array(len).fill(1);
  const allEven = new Uint8Array(len).fill(1);
  const inertOdd = new Uint8Array(len);
  for (let k = 0; k < nRT; k++) {
    const p = rtP[k];
    const split = p % 8 === 1;
    for (let w = 0; w < 2; w++) {
      const r = w === 0 ? rtA[k] : rtR[k];
      let s = r + p * Math.ceil((s0 - r) / p);
      if (s < s0) s += p;
      for (; s < s1; s += p) {
        const i = s - s0;
        let e = 0;
        let n = nArr[i];
        while (n % p === 0) { n /= p; e++; }
        if (e > 0) {
          nArr[i] = n;
          if (split) { Dv[i] *= (e + 1); if (e & 1) allEven[i] = 0; }
          else if (e & 1) inertOdd[i] = 1;
        }
      }
    }
  }
  for (let i = 0; i < len; i++) {
    const L = nArr[i];
    if (L > 1) {
      const m8 = L % 8;
      if (m8 === 1) { Dv[i] *= 2; allEven[i] = 0; }
      else if (m8 === 3) inertOdd[i] = 1;
      else throw new Error('leftover residue impossible s=' + (s0 + i) + ' L=' + L);
    }
    const s = s0 + i;
    const D = Dv[i];
    const m = inertOdd[i] ? 0 : (D - allEven[i]) / 2;
    SDall += D;
    if (m > 0) { T += m; N++; SDspan += D; if (allEven[i]) Aev++; }
    while (nextCp < checkpoints.length && s >= checkpoints[nextCp]) { emit(checkpoints[nextCp]); nextCp++; }
  }
}
fs.appendFileSync(OUT, `done in ${((Date.now() - t0) / 1000).toFixed(1)}s (Smax=${Smax})\n`);
console.log('DONE ' + ((Date.now() - t0) / 1000).toFixed(1) + 's');