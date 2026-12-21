// boundary_analysis.js: the boundary function B(n) = #{(x,y,u): x+y=n, 1<=y<x, x^2+y^2+4=u^2}
//   = #{(s,u): n^2+s^2+8=2u^2, 0<s<=n-2, s=n mod 2}  (s=x-y; template surface slice, K2070)
// and the error-term identity D(X) = sum_{n<=X} B(n)  (K2078 density object).
// The +-1e-4 oscillation of D(X)/X is exactly the partial-sum fluctuation of B(n)-c.
// Components:
//   (1) identity check: sum_{k<=X} hD[k] = D(X) at published values (4949, 247880, 2479507, ...)
//   (2) B(n) statistics: mean, variance, autocorrelation (lags 1..32), value histogram,
//       gap distribution, odd/even-n split
//   (3) Q(sqrt2) filter: B(n)>0 => every prime p=3,5 mod 8 divides n^2+8 to an EVEN power
//       (necessary condition; s^2-2u^2 = -(n^2+8) is a norm from Z[sqrt2]).
//       Machine-verified for all n <= NFILT (trial division complete there).
'use strict';
function spfSieve(n) {
  const spf = new Int32Array(n + 1);
  for (let i = 2; i <= n; i++) { if (!spf[i]) { for (let j = i; j <= n; j += i) if (!spf[j]) spf[j] = i; } }
  return spf;
}
function powMod(b, e, m) { let r = 1; b %= m; while (e > 0) { if (e & 1) r = r * b % m; b = b * b % m; e >>= 1; } return r; }
function invMod(a, m) { let [old_r, r] = [a, m], [old_s, s] = [1, 0]; while (r) { const q = Math.floor(old_r / r); [old_r, r] = [r, old_r - q * r]; [old_s, s] = [s, old_s - q * s]; } return ((old_s % m) + m) % m; }
function sqrtModP(a, p) {
  a = ((a % p) + p) % p;
  if (a === 0) return [0];
  if (powMod(a, (p - 1) / 2, p) !== 1) return [];
  let q = p - 1, s = 0;
  while (q % 2 === 0) { q /= 2; s++; }
  let z = 2;
  while (powMod(z, (p - 1) / 2, p) !== p - 1) z++;
  let m = s, c = powMod(z, q, p), t = powMod(a, q, p), r = powMod(a, (q + 1) / 2, p);
  while (t !== 1) {
    let i = 0, t2 = t;
    while (t2 !== 1) { t2 = t2 * t2 % p; i++; }
    const b = powMod(c, 1 << (m - i - 1), p);
    m = i; c = b * b % p; t = t * c % p; r = r * b % p;
  }
  return r * r % p === a ? [r] : [];
}
function hensel(r, a, pk, p) {
  const fr = ((r * r - a) % (pk * p) + pk * p) % (pk * p);
  const inv2r = invMod((2 * r) % p, p);
  const j = ((p - ((fr / pk) * inv2r) % p) % p + p) % p;
  return (r + pk * j) % (pk * p);
}
function rootsModN(a, n, spf) {
  if (n === 1) return [0];
  const fac = [];
  let m = n;
  while (m > 1) { const p = spf[m]; let pk = 1; while (m % p === 0) { m /= p; pk *= p; } fac.push([p, pk]); }
  const per = [];
  for (const [p, pk] of fac) {
    if (p % 4 !== 1) return [];
    const r0 = sqrtModP(a, p);
    if (r0.length === 0) return [];
    let r = r0[0];
    let cur = p;
    while (cur < pk) { r = hensel(r, a, cur, p); cur *= p; }
    r %= pk;
    per.push(r === 0 ? [[0], pk] : [[r, pk - r], pk]);
  }
  let roots = [0];
  let mod = 1;
  for (const [rlist, pk] of per) {
    const nr = [];
    for (const c of roots) { for (const r of rlist) { const t = ((r - c) % pk + pk) % pk * invMod(mod % pk, pk) % pk; nr.push(c + t * mod); } }
    roots = nr;
    mod *= pk;
  }
  return roots;
}
function rootsNeg1(m, spf) {
  if (m === 1) return [0];
  if (m % 4 === 0) return [];
  if (m % 2 === 0) {
    const m1 = m / 2;
    const r1 = rootsModN(-1, m1, spf);
    if (r1.length === 0) return [];
    return r1.map(r => (r % 2 === 1) ? r : r + m1);
  }
  return rootsModN(-1, m, spf);
}
function isqrt(n) { if (n < 0) return -1; let r = Math.floor(Math.sqrt(n)); while (r > 0 && r * r > n) r--; while ((r + 1) * (r + 1) <= n) r++; return r; }
function yMinOdd(d) { return d === 1 ? 1 : d + isqrt(2 * d * d - 4) + 1; }
function zMinEven(dp) { return dp + isqrt(2 * dp * dp - 1) + 1; }

// fill hist[k] += 1 for each solution with x+y=k (k <= SMAX), return total count
function fillHisto(X, spf, hist) {
  let count = 0;
  const DmaxOdd = Math.floor((Math.SQRT2 - 1) * X / 2) + 2;
  for (let d = 1; d <= DmaxOdd; d += 2) {
    const rad = 2 * d * X + 2 * d * d - 4;
    const yMax = -d + isqrt(rad);
    const yMin = yMinOdd(d);
    if (yMax < yMin) continue;
    if (d === 1) {
      for (let y = (yMin % 2 === 1 ? yMin : yMin + 1); y <= yMax; y += 2) {
        count++;
        const sp = (y * y + 3) / 2 + y; // (e-1)/2 + y with e=y^2+4
        if (sp >= hist.length) throw new Error('sp overflow odd d=1');
        hist[sp]++;
      }
      continue;
    }
    const roots = rootsModN(-4, d, spf);
    for (const r of roots) {
      let y = ((r % d) + d) % d; if (y === 0) y = d;
      if (y % 2 === 0) y += d;
      while (y < yMin) y += 2 * d;
      for (; y <= yMax; y += 2 * d) {
        count++;
        const e = (y * y + 4) / d;
        const sp = (e - d) / 2 + y;
        if (sp >= hist.length) throw new Error('sp overflow odd d=' + d);
        hist[sp]++;
      }
    }
  }
  const cOdd = count;
  const DmaxE = Math.floor((Math.SQRT2 - 1) * X / 4) + 2;
  for (let dp = 1; dp <= DmaxE; dp++) {
    const rad = dp * X + 2 * dp * dp - 1;
    const zMax = -dp + isqrt(rad);
    const zMin = zMinEven(dp);
    if (zMax < zMin) continue;
    if (dp === 1) {
      for (let z = zMin; z <= zMax; z++) {
        count++;
        const sp = (z * z + 1) - 1 + 2 * z;
        if (sp >= hist.length) throw new Error('sp overflow even dp=1');
        hist[sp]++;
      }
      continue;
    }
    const roots = rootsNeg1(dp, spf);
    if (roots.length === 0) continue;
    for (const r of roots) {
      let z = ((r % dp) + dp) % dp; if (z === 0) z = dp;
      while (z < zMin) z += dp;
      for (; z <= zMax; z += dp) {
        count++;
        const ep = (z * z + 1) / dp;
        const sp = ep - dp + 2 * z;
        if (sp >= hist.length) throw new Error('sp overflow even dp=' + dp);
        hist[sp]++;
      }
    }
  }
  return { count, cOdd, cEven: count - cOdd };
}

const SMAX = parseInt(process.env.SMAX || '10000000', 10);
const NFILT = Math.min(parseInt(process.env.NFILT || '100000', 10), 100000);
const t0 = Date.now();
const spf = spfSieve(Math.floor((Math.SQRT2 - 1) * SMAX / 2) + 3);
const hist = new Int32Array(SMAX + 2);
const r = fillHisto(SMAX, spf, hist);
console.log(`# boundary_analysis.js SMAX=${SMAX} solutions(with x+y<=SMAX)=${r.count} (odd=${r.cOdd} even=${r.cEven}) [${((Date.now() - t0) / 1000).toFixed(1)}s]`);

// (1) identity checks against published D(X)
const pubD = { 20000: 4949, 1000000: 247880, 10000000: 2479507 };
let idOK = true;
for (const X of Object.keys(pubD).map(Number).sort((a, b) => a - b)) {
  if (X > SMAX) continue;
  let s = 0; for (let k = 0; k <= X; k++) s += hist[k];
  const ok = s === pubD[X];
  idOK = idOK && ok;
  console.log(`# IDENTITY X=${X}: sum hD = ${s} published D = ${pubD[X]} ${ok ? 'PASS' : 'FAIL'}`);
}
if (!idOK) { console.log('# IDENTITY FAILED - aborting'); process.exit(1); }

// (2) B(n) statistics over n in [3, SMAX]
const C = 5 * Math.log(1 + Math.SQRT2) / (4 * Math.SQRT2 * Math.PI);
let n_tot = 0, sumB = 0, sumB2 = 0, maxB = 0;
const bhist = new Map();
let oddPos = 0, oddN = 0, evenPos = 0, evenN = 0;
let sumBodd = 0, sumBeven = 0;
for (let n = 3; n <= SMAX; n++) {
  const b = hist[n];
  n_tot++; sumB += b; sumB2 += b * b; if (b > maxB) maxB = b;
  bhist.set(b, (bhist.get(b) || 0) + 1);
  if (n % 2 === 1) { oddN++; sumBodd += b; if (b > 0) oddPos++; }
  else { evenN++; sumBeven += b; if (b > 0) evenPos++; }
}
const meanB = sumB / n_tot, varB = sumB2 / n_tot - meanB * meanB;
console.log(`# STATS n=[3,${SMAX}] mean(B)=${meanB.toFixed(9)} (c=${C.toFixed(9)}) var(B)=${varB.toFixed(6)} max(B)=${maxB}`);
console.log(`#   odd n: mean=${(sumBodd / oddN).toFixed(9)} pos-rate=${(oddPos / oddN).toFixed(6)}  even n: mean=${(sumBeven / evenN).toFixed(9)} pos-rate=${(evenPos / evenN).toFixed(6)}`);
const bh = [...bhist.entries()].sort((a, b) => a[0] - b[0]);
console.log('#   B-value histogram (B:count): ' + bh.map(([v, c2]) => `${v}:${c2}`).join(' '));

// autocorrelation of the centered sequence (B(n)-mean) for lags 1..32
const LAGS = 32;
const ac = [];
let dsum = 0; for (let n = 3; n <= SMAX; n++) { const t = hist[n] - meanB; dsum += t * t; }
for (let lag = 1; lag <= LAGS; lag++) {
  let num = 0;
  for (let n = 3; n + lag <= SMAX; n++) num += (hist[n] - meanB) * (hist[n + lag] - meanB);
  ac.push(num / dsum);
}
console.log('#   autocorr(B-mean) lags 1..32: ' + ac.map(v => v.toFixed(4)).join(' '));

// gap distribution between positive B(n)
const gaps = new Map(); let lastPos = -1, maxGap = 0, nGap = 0, sumGap = 0;
for (let n = 3; n <= SMAX; n++) {
  if (hist[n] > 0) {
    if (lastPos >= 0) { const g = n - lastPos; gaps.set(g, (gaps.get(g) || 0) + 1); nGap++; sumGap += g; if (g > maxGap) maxGap = g; }
    lastPos = n;
  }
}
const gk = [...gaps.entries()].sort((a, b) => a[0] - b[0]);
console.log(`#   gaps between B>0: count=${nGap} mean=${(sumGap / nGap).toFixed(4)} max=${maxGap}`);
console.log('#   gap histogram (first 25): ' + gk.slice(0, 25).map(([g, c2]) => `${g}:${c2}`).join(' '));

// partial-sum process S(X) = sum_{n<=X}(B(n)-c): extremes and sign changes
let S = 0, sMin = 0, sMax = 0, sMinAt = 0, sMaxAt = 0, signCh = 0, lastSign = 0;
for (let n = 3; n <= SMAX; n++) {
  S += hist[n] - C;
  if (S < sMin) { sMin = S; sMinAt = n; }
  if (S > sMax) { sMax = S; sMaxAt = n; }
  const sg = S > 0 ? 1 : S < 0 ? -1 : 0;
  if (sg !== 0 && lastSign !== 0 && sg !== lastSign) signCh++;
  if (sg !== 0) lastSign = sg;
}
console.log(`#   partial-sum S(X)=D-cX: min=${sMin.toFixed(2)} @${sMinAt} max=${sMax.toFixed(2)} @${sMaxAt} sign-changes=${signCh} final=${S.toFixed(2)}`);

// (3) Q(sqrt2) filter: B(n)>0 => primes p=3,5 mod 8 divide n^2+8 to even powers
// trial division complete for n <= 1e5 (n^2+8 <= 1e10+8, cofactor after 1e5 is 1 or prime)
const primes = [];
{
  const N = 100000;
  const sv = new Uint8Array(N + 1);
  for (let i = 2; i <= N; i++) { if (!sv[i]) { primes.push(i); for (let j = i; j <= N; j += i) sv[j] = 1; } }
}
const badPrimes = primes.filter(p => p % 8 === 3 || p % 8 === 5);
let viol = 0, passNoB = 0, passB = 0, failB = 0;
for (let n = 3; n <= NFILT; n++) {
  let m = n * n + 8;
  let ok = true;
  for (const p of badPrimes) {
    if (p * p > m && m > 1) { /* m is prime; check class */ if ((m % 8 === 3 || m % 8 === 5)) { /* prime to odd power */ ok = false; } m = 1; break; }
    if (m % p === 0) {
      let e = 0; while (m % p === 0) { m /= p; e++; }
      if (e % 2 === 1) { ok = false; break; }
    }
  }
  if (m > 1 && ok && (m % 8 === 3 || m % 8 === 5)) ok = false; // leftover prime
  const b = hist[n] > 0;
  if (b) { if (ok) passB++; else { viol++; if (viol <= 5) console.log(`#   VIOLATION n=${n} n^2+8=${n * n + 8} B=${hist[n]}`); } }
  else { if (ok) passNoB++; else failB++; }
}
console.log(`# FILTER n<=${NFILT}: B>0&pass=${passB} B>0&FAIL=${viol} (must be 0) B=0&pass=${passNoB} B=0&fail=${failB}`);
console.log(`#   => necessity ${viol === 0 ? 'VERIFIED' : 'REFUTED'}; filter pass but B=0 rate: ${(passNoB / (passNoB + passB) * 100).toFixed(2)}%`);
