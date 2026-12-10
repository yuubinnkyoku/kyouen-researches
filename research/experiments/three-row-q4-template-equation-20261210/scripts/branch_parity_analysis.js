// branch_parity_analysis.js: rigorous parity structure of the template-solution branches.
// LEMMA (proved mod 4, this script machine-verifies):
//   Branch O  (d odd, y odd, x=(e-d)/2, e*d=y^2+4):      n = x+y is always ODD
//     Pf: y odd => y^2+4 = 5 mod 8 => e*d = 1 mod 4 => e = d mod 4 => x even => n odd.
//   Branch E  (y=2z, dp | z^2+1, x=e'-dp, n=e'-dp+2z):
//     dp even => dp = 2*dd (dd odd; v2(z^2+1)=1 forces z odd), e'*dd = (z^2+1)/2 = 1 mod 4
//       => e' = dd mod 4 => n odd.  So dp even => n always ODD.
//     dp odd  => n even <=> z even (n = e'-dp+2z; z even => e' odd => n even;
//               z odd => e' even => n odd).
// CONSEQUENCE: B(n) = 0 for even n unless the (dp odd, z even) branch fires.
// Also: residue-class densities of {n: B(n)>0} mod 18/72 (autocorr period-6 structure),
// and B(n) vs factorization of n^2+8 for n<=300 (multiplicative structure probe).
'use strict';
function spfSieve(n) {
  const spf = new Int32Array(n + 1);
  for (let i = 2; i <= n; i++) { if (!spf[i]) { for (let j = i; j <= n; j += i) if (!spf[j]) spf[j] = i; } }
  return spf;
}
function powMod(b, e, m) { let r = 1; b %= m; while (e > 0) { if (e & 1) r = r * b % m; b = b * b % m; e >>= 1; } return r; }
function invMod(a, m) { let [or_, r] = [a, m], [os, s] = [1, 0]; while (r) { const q = Math.floor(or_ / r); [or_, r] = [r, or_ - q * r]; [os, s] = [s, os - q * s]; } return ((os % m) + m) % m; }
function sqrtModP(a, p) {
  a = ((a % p) + p) % p;
  if (a === 0) return [0];
  if (powMod(a, (p - 1) / 2, p) !== 1) return [];
  let q = p - 1, s = 0;
  while (q % 2 === 0) { q /= 2; s++; }
  let z = 2;
  while (powMod(z, (p - 1) / 2, p) !== p - 1) z++;
  let m = s, c = powMod(z, q, p), t = powMod(a, q, p), r = powMod(a, (q + 1) / 2, p);
  while (t !== 1) { let i = 0, t2 = t; while (t2 !== 1) { t2 = t2 * t2 % p; i++; } const b = powMod(c, 1 << (m - i - 1), p); m = i; c = b * b % p; t = t * c % p; r = r * b % p; }
  return r * r % p === a ? [r] : [];
}
function hensel(r, a, pk, p) {
  const fr = ((r * r - a) % (pk * p) + pk * p) % (pk * p);
  const j = ((p - ((fr / pk) * invMod((2 * r) % p, p)) % p) % p + p) % p;
  return (r + pk * j) % (pk * p);
}
function rootsModN(a, n, spf) {
  if (n === 1) return [0];
  const fac = []; let m = n;
  while (m > 1) { const p = spf[m]; let pk = 1; while (m % p === 0) { m /= p; pk *= p; } fac.push([p, pk]); }
  const per = [];
  for (const [p, pk] of fac) {
    if (p % 4 !== 1) return [];
    const r0 = sqrtModP(a, p);
    if (r0.length === 0) return [];
    let r = r0[0], cur = p;
    while (cur < pk) { r = hensel(r, a, cur, p); cur *= p; }
    r %= pk;
    per.push(r === 0 ? [[0], pk] : [[r, pk - r], pk]);
  }
  let roots = [0], mod = 1;
  for (const [rlist, pk] of per) {
    const nr = [];
    for (const c of roots) for (const r of rlist) { const t = ((r - c) % pk + pk) % pk * invMod(mod % pk, pk) % pk; nr.push(c + t * mod); }
    roots = nr; mod *= pk;
  }
  return roots;
}
function rootsNeg1(m, spf) {
  if (m === 1) return [0];
  if (m % 4 === 0) return [];
  if (m % 2 === 0) { const m1 = m / 2; const r1 = rootsModN(-1, m1, spf); if (r1.length === 0) return []; return r1.map(r => (r % 2 === 1) ? r : r + m1); }
  return rootsModN(-1, m, spf);
}
function isqrt(n) { if (n < 0) return -1; let r = Math.floor(Math.sqrt(n)); while (r > 0 && r * r > n) r--; while ((r + 1) * (r + 1) <= n) r++; return r; }

const SMAX = parseInt(process.env.SMAX || '10000000', 10);
const spf = spfSieve(Math.floor((Math.SQRT2 - 1) * SMAX / 2) + 3);
const hO = new Int32Array(SMAX + 2);      // branch O, expect n odd only
const hEo_ze = new Int32Array(SMAX + 2);  // dp odd, z even, expect n even only
const hEo_zo = new Int32Array(SMAX + 2);  // dp odd, z odd,  expect n odd only
const hEe = new Int32Array(SMAX + 2);     // dp even, expect n odd only
const t0 = Date.now();

// branch O
const DmaxOdd = Math.floor((Math.SQRT2 - 1) * SMAX / 2) + 2;
for (let d = 1; d <= DmaxOdd; d += 2) {
  const yMax = -d + isqrt(2 * d * SMAX + 2 * d * d - 4);
  const yMin = d === 1 ? 1 : d + isqrt(2 * d * d - 4) + 1;
  if (yMax < yMin) continue;
  if (d === 1) {
    for (let y = (yMin % 2 === 1 ? yMin : yMin + 1); y <= yMax; y += 2) { const n = (y * y + 3) / 2 + y; hO[n]++; }
    continue;
  }
  for (const r0 of rootsModN(-4, d, spf)) {
    let y = ((r0 % d) + d) % d; if (y === 0) y = d;
    if (y % 2 === 0) y += d;
    while (y < yMin) y += 2 * d;
    for (; y <= yMax; y += 2 * d) { const e = (y * y + 4) / d; const n = (e - d) / 2 + y; hO[n]++; }
  }
}
// branch E
const DmaxE = Math.floor((Math.SQRT2 - 1) * SMAX / 4) + 2;
for (let dp = 1; dp <= DmaxE; dp++) {
  const zMax = -dp + isqrt(dp * SMAX + 2 * dp * dp - 1);
  const zMin = dp + isqrt(2 * dp * dp - 1) + 1;
  if (zMax < zMin) continue;
  if (dp === 1) {
    for (let z = zMin; z <= zMax; z++) { const n = (z * z + 1) - 1 + 2 * z; (z % 2 === 0 ? hEo_ze : hEo_zo)[n]++; }
    continue;
  }
  let roots;
  if (dp % 2 === 1) roots = rootsModN(-1, dp, spf);
  else {
    const dd = dp / 2;
    if (dd % 2 === 0) continue; // dp = 4k impossible (v2(z^2+1)=1)
    const r2 = dd === 1 ? [1] : rootsModN(-1, dd, spf);
    if (r2.length === 0) continue;
    roots = [];
    for (const r of r2) { const cand = (r % 2 === 1) ? r : r + dd; roots.push(cand % 2 === 1 ? cand : cand + dd); }
  }
  if (roots.length === 0) continue;
  for (const r0 of roots) {
    let z = ((r0 % dp) + dp) % dp; if (z === 0) z = dp;
    while (z < zMin) z += dp;
    for (; z <= zMax; z += dp) {
      const ep = (z * z + 1) / dp;
      const n = ep - dp + 2 * z;
      if (dp % 2 === 1) (z % 2 === 0 ? hEo_ze : hEo_zo)[n]++;
      else hEe[n]++;
    }
  }
}
console.log(`# branch_parity_analysis.js SMAX=${SMAX} [${((Date.now() - t0) / 1000).toFixed(1)}s]`);

// verify lemma: count violations
let vO = 0, vEe = 0, vEoze = 0, vEozo = 0;
let cO = 0, cEe = 0, cEoze = 0, cEozo = 0;
let oddO = 0, oddEe = 0, oddEozo = 0, evenEoze = 0;
for (let n = 0; n <= SMAX; n++) {
  if (hO[n]) { cO += hO[n]; if (n % 2 === 0) vO += hO[n]; else oddO += hO[n]; }
  if (hEe[n]) { cEe += hEe[n]; if (n % 2 === 0) vEe += hEe[n]; else oddEe += hEe[n]; }
  if (hEo_ze[n]) { cEoze += hEo_ze[n]; if (n % 2 === 1) vEoze += hEo_ze[n]; else evenEoze += hEo_ze[n]; }
  if (hEo_zo[n]) { cEozo += hEo_zo[n]; if (n % 2 === 0) vEozo += hEo_zo[n]; else oddEozo += hEo_zo[n]; }
}
console.log(`# LEMMA branch O:  total=${cO} odd-n=${oddO} even-n(violations)=${vO} ${vO === 0 ? 'VERIFIED' : 'REFUTED'}`);
console.log(`# LEMMA dp even:   total=${cEe} odd-n=${oddEe} even-n(violations)=${vEe} ${vEe === 0 ? 'VERIFIED' : 'REFUTED'}`);
console.log(`# LEMMA dp odd z even: total=${cEoze} even-n=${evenEoze} odd-n(violations)=${vEoze} ${vEoze === 0 ? 'VERIFIED' : 'REFUTED'}`);
console.log(`# LEMMA dp odd z odd:  total=${cEozo} odd-n=${oddEozo} even-n(violations)=${vEozo} ${vEozo === 0 ? 'VERIFIED' : 'REFUTED'}`);
const tot = cO + cEe + cEoze + cEozo;
console.log(`# total=${tot} (expect 2479507 at SMAX=1e7)`);
// branch densities vs analytic constants
const C_ODD = 0.0991893776279512, C_EVEN = 0.1487840664419268;
console.log(`# densities: O=${(cO / SMAX).toFixed(9)} (c_odd=${C_ODD.toFixed(9)})  E(dp odd)=${((cEoze + cEozo) / SMAX).toFixed(9)}  E(dp even)=${(cEe / SMAX).toFixed(9)}  E total=${((cEoze + cEozo + cEe) / SMAX).toFixed(9)} (c_even=${C_EVEN.toFixed(9)})`);
// even-n total and conjecture even-n-count ~ (c_odd/2)*X
let evenTot = 0;
for (let n = 0; n <= SMAX; n += 2) evenTot += hO[n] + hEe[n] + hEo_ze[n] + hEo_zo[n];
console.log(`# even-n total=${evenTot}  (c_odd/2)*SMAX=${(C_ODD / 2 * SMAX).toFixed(1)}  ratio=${(evenTot / (C_ODD / 2 * SMAX)).toFixed(6)}`);
// z-even vs z-odd split within dp-odd
console.log(`# dp-odd split: z-even=${cEoze} z-odd=${cEozo} ratio ze/zo=${(cEoze / cEozo).toFixed(6)}`);

// residue-class densities of B>0 mod 72 (and mod 18)
const hist = new Int32Array(SMAX + 2);
for (let n = 0; n <= SMAX + 1; n++) hist[n] = hO[n] + hEe[n] + hEo_ze[n] + hEo_zo[n];
{
  let s = 0; for (let k = 0; k <= 20000; k++) s += hist[k];
  console.log(`# identity D(20000)=${s} (expect 4949)`);
}
for (const M of [18, 72]) {
  const pos = new Float64Array(M), cnt = new Float64Array(M);
  for (let n = 3; n <= SMAX; n++) { const r = n % M; cnt[r]++; if (hist[n] > 0) pos[r]++; }
  let out = [];
  for (let r = 0; r < M; r++) out.push(`${r}:${(pos[r] / cnt[r]).toFixed(4)}`);
  console.log(`# B>0 density by n mod ${M}: ` + out.join(' '));
}
