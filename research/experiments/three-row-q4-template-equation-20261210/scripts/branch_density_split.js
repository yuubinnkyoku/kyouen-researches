// branch_density_split.js: rigorous smooth-sum (H-type) limits of the even-branch split.
// THEOREM (K2085 amend 1, same epistemic level as K2073's c_odd/c_even):
//   H_dpod(X)/X  -> J'/pi   = c_odd      (d' odd part of the y=2z branch)
//   H_dpeven(X)/X -> J'/(2pi) = c/5       (d' = 2*odd part)
// Proof skeleton: rho(2m) = rho_1(m) (one odd lift per root of -1 mod m, m odd),
// window length len'(d') = sqrt(2d'^2+d'X)-(2+sqrt2)d' is the SAME function of delta=d'/X,
// closure delta* = (sqrt2-1)/4 for both, and Sum_{m<=Y,odd} rho_1(m) ~ Y/pi (Wiener-Ikehara, K2073).
//   d' odd:   (1/pi) Int_0^{delta*} [sqrt(2+1/delta)-(2+sqrt2)] ddelta = J'/pi
//   d' = 2m:  sum over m gives (1/(2pi)) * same integral = J'/(2pi)
// This script verifies the H-sums numerically at 1e5..1e7 (1e-6 level like K2073).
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
function isqrt(n) { if (n < 0) return -1; let r = Math.floor(Math.sqrt(n)); while (r > 0 && r * r > n) r--; while ((r + 1) * (r + 1) <= n) r++; return r; }

const XBIG = parseInt(process.env.XBIG || '10000000', 10);
const C = 5 * Math.log(1 + Math.SQRT2) / (4 * Math.SQRT2 * Math.PI);
const C_ODD = 2 * C / 5, C_EVEN = 3 * C / 5, C_FIFTH = C / 5;
const spf = spfSieve(Math.floor((Math.SQRT2 - 1) * XBIG / 4) + 3);

// H-type sums for the y=2z branch, split by d' parity (exact window bounds, real density)
function hevenSplit(X) {
  let Hpod = 0, Hpeven = 0;
  const DmaxE = Math.floor((Math.SQRT2 - 1) * X / 4) + 2;
  for (let dp = 1; dp <= DmaxE; dp++) {
    const g = -dp + Math.sqrt(2 * dp * dp + dp * X - 1); // real upper bound
    const h = dp + Math.sqrt(2 * dp * dp - 1);            // real lower bound
    if (g < h) continue;
    let R;
    if (dp % 2 === 1) R = dp === 1 ? 1 : rootsModN(-1, dp, spf).length;
    else {
      const dd = dp / 2;
      if (dd % 2 === 0) continue;
      R = dd === 1 ? 1 : rootsModN(-1, dd, spf).length; // rho(2m) = rho_1(m)
    }
    if (R === 0) continue;
    const term = R * (g - h) / dp;
    if (dp % 2 === 1) Hpod += term; else Hpeven += term;
  }
  return { Hpod, Hpeven };
}

console.log(`# branch_density_split.js XBIG=${XBIG}`);
console.log(`# c=${C.toFixed(10)} c_odd=${C_ODD.toFixed(10)} c_even=${C_EVEN.toFixed(10)} c/5=${C_FIFTH.toFixed(10)}`);
console.log(`# predicted: H_dpod/X -> c_odd = J'/pi, H_dpeven/X -> c/5 = J'/(2pi), sum -> c_even`);
for (const X of [1000, 10000, 100000, 1000000, 10000000]) {
  if (X > XBIG) break;
  const { Hpod, Hpeven } = hevenSplit(X);
  console.log(`X=${X}: H_dpod=${Hpod.toFixed(2)} /X=${(Hpod / X).toFixed(9)} (c_odd=${(C_ODD).toFixed(9)})  H_dpeven=${Hpeven.toFixed(2)} /X=${(Hpeven / X).toFixed(9)} (c/5=${(C_FIFTH).toFixed(9)})  sum/X=${((Hpod + Hpeven) / X).toFixed(9)} (c_even)`);
}
