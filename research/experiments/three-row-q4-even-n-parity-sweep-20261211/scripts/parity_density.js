// parity_density.js: branch- and n-parity-resolved exact count of
// template-equation solutions
//
//   D(X) = #{(x,y,u): 1 <= y < x, x+y <= X, x^2+y^2+4 = u^2}
//
// Extends the published density_analysis.js (K2073 kit) with:
//   * the four-branch split of the K2085 branch-parity theorem
//       O      : y odd            -> n = x+y always odd
//       E-even : y = 2z, d' even  -> n always odd
//       E-odd  : y = 2z, d' odd   -> n even <=> z even
//         EzE  : E-odd with z even  (== the even-n solutions)
//         EzO  : E-odd with z odd
//     so Neven(X) = EzE(X) and Nodd(X) = O + Eeven + EzO.
//   * the even-n precision observation (K2085 main result 7):
//       errE(X) = EzE(X) - c_odd*X/2,  c_odd = asinh(1)/(2*sqrt(2)*pi)
//       errO(X) = Nodd(X) - sqrt(2)*asinh(1)/pi * X/2
//     measured on an X-ladder up to 1e9, together with the alternation
//     imbalance EzE - EzO and the E-odd branch total error, to decompose
//     errE (K2085 conjecture: cancellation of z-alternation rounding).
//
// Engineering differences vs the published per-d loop (output-validated,
// see VAL mode):
//   - O(1) arithmetic-progression counting per root (no inner y/z loops)
//   - eligible d (all prime factors = 1 mod 4) are enumerated directly as
//     products of 1-mod-4 prime powers with the factorization attached,
//     instead of an spf sieve + per-d refactoring (memory stays viable at
//     X = 1e9: one 2e8-byte composite array)
//   - hybrid exact floor-sqrt window boundaries: float first, BigInt
//     verification only when the float sqrt lands within 1e-3 of an
//     integer, because 2d^2+2dX-4 exceeds 2^53 at X = 1e9
//   - Kahan-compensated heuristic sums H (naive summation injects O(1)
//     noise at X = 1e9, the same order as the D-H signal)
//   - mulmod via 2^15 splitting (moduli < 2^28; plain products are
//     inexact above 2^53)
//   - exact-safe break guards in the enumeration: d0*p is either < 2^53
//     (exact) or so large that the rounded product still exceeds dmax
//
// Validation (VAL=1): reproduces the published density_analysis.log lines
// X = 1000, 20000, 100000, 1000000, 3000000, 10000000 exactly (D, y-odd,
// y-even, H/X, Hodd/X, Hex/X) and the published 1e7 four-branch counts
// O=991755, Eeven=495934, EzE=495940, EzO=495878 (K2085 main result 2).
//
// 11x11 empty-board outcome: UNKNOWN; verdicts not consumed.
'use strict';

// ---------- exact modular arithmetic (moduli < 2^28) ----------
function mulmod(a, b, m) {
  a %= m; if (a < 0) a += m;
  b %= m; if (b < 0) b += m;
  if (a < 0x2000000 && b < 0x2000000) return (a * b) % m; // < 2^50 exact
  const b1 = Math.floor(b / 0x8000), b0 = b - b1 * 0x8000;
  return (((a * b0) % m) + ((a * b1) % m) * 0x8000) % m;  // each term < 2^43
}
function powMod(b, e, m) {
  let r = 1; b %= m;
  while (e > 0) { if (e & 1) r = mulmod(r, b, m); b = mulmod(b, b, m); e >>>= 1; }
  return r;
}
function invMod(a, m) {
  let r = m, nr = ((a % m) + m) % m, s = 0, ns = 1;
  while (nr) {
    const q = Math.floor(r / nr);
    let t = r - q * nr; r = nr; nr = t;             // q*nr <= r < 2^28 exact
    t = s - mulmod(q, ns, m); s = ns; ns = ((t % m) + m) % m;
  }
  return ((s % m) + m) % m;
}
function sqrtModP(a, p) { // a in [1, p), p odd prime; -1 if non-residue
  if (powMod(a, (p - 1) / 2, p) !== 1) return -1;
  if ((p & 3) === 3) return powMod(a, (p + 1) / 4, p);
  let q = p - 1, s = 0;
  while (!(q & 1)) { q >>>= 1; s++; }
  let z = 2;
  while (powMod(z, (p - 1) / 2, p) !== p - 1) z++;
  let m = s, c = powMod(z, q, p), t = powMod(a, q, p), r = powMod(a, (q + 1) / 2, p);
  while (t !== 1) {
    let i = 0, t2 = t;
    while (t2 !== 1) { t2 = mulmod(t2, t2, p); i++; }
    const b = powMod(c, 1 << (m - i - 1), p);
    m = i; c = mulmod(b, b, p); t = mulmod(t, c, p); r = mulmod(r, b, p);
  }
  return r;
}
function hensel(r, a, pk, p) { // lift t^2 = a (mod pk) to mod pk*p; a = -1 or -4
  const m2 = pk * p;
  const fr = (mulmod(r, r, m2) - a + m2) % m2;
  const inv2r = invMod(mulmod(2, r, p), p);
  const j = (p - mulmod(Math.floor(fr / pk), inv2r, p)) % p;
  return (r + pk * j) % m2;
}

// ---------- hybrid exact floor sqrt ----------
function floorSqrt(vf, bigFn) {
  const s = Math.sqrt(Math.max(vf, 0));
  const k = Math.floor(s);
  if (s - k > 1e-3 && k + 1 - s > 1e-3) return k;
  const v = bigFn();
  let kb = BigInt(Math.max(k, 0));
  while (kb * kb > v) kb -= 1n;
  while ((kb + 1n) * (kb + 1n) <= v) kb += 1n;
  return Number(kb);
}

// ---------- O(1) AP counting ----------
function apCount(r, m, lo, hi) { // # z in [lo,hi] with z = r (mod m); r in [0,m)
  if (hi < lo) return 0;
  let z = r % m; if (z === 0) z = m;
  if (z < lo) z += m * Math.ceil((lo - z) / m);
  return z > hi ? 0 : Math.floor((hi - z) / m) + 1;
}
function apCountOdd(r, d, lo, hi) { // d odd; y = r (mod d) AND y odd
  let y = r % d; if (y === 0) y = d;
  if (y < lo) y += d * Math.ceil((lo - y) / d);
  if (!(y & 1)) y += d;
  return y > hi ? 0 : Math.floor((hi - y) / (2 * d)) + 1;
}
function apCountPar(r, d, lo, hi) { // d odd -> [countEven, countOdd]
  const n = apCount(r, d, lo, hi);
  if (n === 0) return [0, 0];
  let z = r % d; if (z === 0) z = d;
  if (z < lo) z += d * Math.ceil((lo - z) / d);
  return (z & 1) ? [Math.floor(n / 2), Math.ceil(n / 2)] : [Math.ceil(n / 2), Math.floor(n / 2)];
}

// ---------- Kahan ----------
function mkKahan() { let s = 0, c = 0; return { add(v) { const y = v - c, t = s + y; c = (t - s) - y; s = t; }, get() { return s + c; } }; }

// ---------- primes = 1 (mod 4) up to limit ----------
function sievePrimes1mod4(limit) {
  const comp = new Uint8Array(limit + 1);
  for (let p = 3; p * p <= limit; p += 2) {
    if (!comp[p]) for (let m = p * p; m <= limit; m += 2 * p) comp[m] = 1;
  }
  let cnt = 0;
  for (let p = 5; p <= limit; p += 4) if (!comp[p]) cnt++;
  const primes = new Int32Array(cnt);
  let w = 0;
  for (let p = 5; p <= limit; p += 4) if (!comp[p]) primes[w++] = p;
  return primes;
}

// ---------- globals ----------
let PRIMES = null;
let SM1 = null; // sqrt(-1) mod p per prime index; 0 = not computed yet

// windows (identical to published density_analysis.js):
//   O branch (d odd): yMin = (2d^2-4 > 0) ? floor(d+sqrt(2d^2-4))+1 : 1
//                     yMax = floor(-d+sqrt(2d^2+2dX-4))
//   E branch (d'):    zMin = floor(d'+sqrt(2d'^2-1))+1
//                     zMax = floor(-d'+sqrt(2d'^2+d'X-1))
function computeX(X) {
  const dmaxOdd = Math.floor((Math.SQRT2 - 1) * X / 2) + 2;
  const dmaxE = Math.floor((Math.SQRT2 - 1) * X / 4) + 2;
  const XB = BigInt(X);
  let O = 0, Eeven = 0, EzE = 0, EzO = 0;
  const Hodd = mkKahan(), HexEe = mkKahan(), HexEo = mkKahan();
  const fac = new Int32Array(3 * 8);   // [p, pk, primeIdx] per factor
  const lift = new Float64Array(8);    // lifted root of t^2 = a mod pk
  const np = PRIMES.length;
  const PROG = parseInt(process.env.PROGRESS || '0', 10);
  let visits = 0;

  function rootsCRT(nfac, a4) { // roots of t^2 = (a4 ? -4 : -1) mod d
    for (let j = 0; j < nfac; j++) {
      const p = fac[3 * j], pk = fac[3 * j + 1], idx = fac[3 * j + 2];
      let s = SM1[idx];
      if (s === 0) { s = sqrtModP(p - 1, p); if (s < 0) throw new Error('sqrt fail p=' + p); SM1[idx] = s; }
      let r = a4 ? mulmod(2, s, p) : s;
      let cur = p;
      while (cur < pk) { r = hensel(r, a4 ? -4 : -1, cur, p); cur *= p; }
      lift[j] = r % pk;
    }
    let roots = [0], mod = 1;
    for (let j = 0; j < nfac; j++) {
      const pk = fac[3 * j + 1], r = lift[j];
      const inv = invMod(mod % pk, pk);
      const nr = new Array(roots.length * 2); let w = 0;
      for (let c = 0; c < roots.length; c++) {
        const cc = roots[c];
        let rr = r;
        for (;;) { // rr = r, then pk - r
          const t = mulmod(((rr - cc) % pk + pk) % pk, inv, pk);
          nr[w++] = cc + t * mod;   // t*mod < pk*mod <= d < 2^28 exact
          if (rr !== r) break;
          rr = pk - r;
        }
      }
      roots = nr; mod *= pk;
    }
    return roots;
  }

  function winO(d) { // d odd >= 3; 2d^2-4 > 0
    const dB = BigInt(d);
    const yMin = floorSqrt(2 * d * d - 4, () => 2n * dB * dB - 4n) + d + 1;
    const yMax = floorSqrt(2 * d * d + 2 * d * X - 4,
      () => 2n * dB * dB + 2n * dB * XB - 4n) - d;
    return [yMin, yMax];
  }
  function winE(dp) { // d' >= 3
    const dB = BigInt(dp);
    const zMin = floorSqrt(2 * dp * dp - 1, () => 2n * dB * dB - 1n) + dp + 1;
    const zMax = floorSqrt(2 * dp * dp + dp * X - 1,
      () => 2n * dB * dB + dB * XB - 1n) - dp;
    return [zMin, zMax];
  }

  function visit(d, nfac) {
    visits++;
    if (PROG && (visits % 2000000 === 0)) console.error('PROG visits=' + visits + ' d=' + d);
    if (d <= dmaxOdd) { // O branch (d odd >= 3)
      const y = winO(d);
      if (y[1] >= y[0]) {
        const roots = rootsCRT(nfac, true);
        Hodd.add(roots.length * (y[1] - y[0] + 1) / (2 * d));
        for (const r of roots) O += apCountOdd(r, d, y[0], y[1]);
      }
    }
    if (d <= dmaxE) { // E-odd branch (d' = m odd >= 3)
      const z = winE(d);
      if (z[1] >= z[0]) {
        const roots = rootsCRT(nfac, false);
        HexEo.add(roots.length * (z[1] - z[0] + 1) / d);
        for (const r of roots) {
          const ce_co = apCountPar(r, d, z[0], z[1]);
          EzE += ce_co[0]; EzO += ce_co[1];
        }
      }
    }
    if (2 * d <= dmaxE) { // E-even branch (d' = 2m)
      const z = winE(2 * d);
      if (z[1] >= z[0]) {
        const roots = rootsCRT(nfac, false);
        HexEe.add(roots.length * (z[1] - z[0] + 1) / (2 * d));
        for (const r of roots) {
          const cand = (r & 1) ? r : r + d; // odd representative mod 2m
          Eeven += apCount(cand, 2 * d, z[0], z[1]);
        }
      }
    }
  }

  function rec(minIdx, d0, depth) {
    for (let i = minIdx; i < np; i++) {
      const p = PRIMES[i];
      if (d0 * p > dmaxOdd) break; // exact-safe (see header)
      let pk = p;
      for (;;) {
        fac[3 * depth] = p; fac[3 * depth + 1] = pk; fac[3 * depth + 2] = i;
        const d = d0 * pk; // <= dmaxOdd < 2^28, exact
        visit(d, depth + 1);
        rec(i + 1, d, depth + 1);
        if (d * p > dmaxOdd) break; // next power would exceed; exact-safe
        pk *= p; // pk*p <= dmaxOdd/d0 < 2^28, exact
      }
    }
  }

  // ---- special cases d = 1 (O), d' = 1 (E-odd), d' = 2 (E-even) ----
  {
    // O, d = 1: yMin = 1, yMax = floor(-1+sqrt(2X-2))
    const yMax = floorSqrt(2 * X - 2, () => 2n * XB - 2n) - 1;
    if (yMax >= 1) {
      O += Math.floor((yMax - 1) / 2) + 1;
      Hodd.add(yMax / 2);
    }
    // E, d' = 1: z in [3, floor(-1+sqrt(X+1))], both parities (E-odd)
    const zMax1 = floorSqrt(X + 1, () => XB + 1n) - 1;
    if (zMax1 >= 3) {
      EzO += Math.floor((zMax1 - 3) / 2) + 1;
      if (zMax1 >= 4) EzE += Math.floor((zMax1 - 4) / 2) + 1;
      HexEo.add(zMax1 - 2);
    }
    // E, d' = 2: z odd in [5, floor(-2+sqrt(2X+7))]
    if (dmaxE >= 2) {
      const zMax2 = floorSqrt(2 * X + 7, () => 2n * XB + 7n) - 2;
      if (zMax2 >= 5) {
        Eeven += Math.floor((zMax2 - 5) / 2) + 1;
        HexEe.add((zMax2 - 4) / 2);
      }
    }
  }

  rec(0, 1, 0);

  const Hex = HexEe.get() + HexEo.get();
  const D = O + Eeven + EzE + EzO;
  return { D, O, Eeven, EzE, EzO, Hodd: Hodd.get(), Hex, HexEe: HexEe.get(), HexEo: HexEo.get(), visits, dmaxOdd, dmaxE };
}

// ---------- analytic constants ----------
const C_AN = (1 / Math.PI + 3 / (2 * Math.PI)) * (Math.asinh(1) / (2 * Math.SQRT2)); // c
const C_ODD_N = (Math.asinh(1) / (2 * Math.SQRT2)) / Math.PI;  // even-n mean per X/2
const C_ODDN_HALF = Math.SQRT2 * Math.asinh(1) / Math.PI;      // odd-n mean per X/2

// ---------- main ----------
const xs = (process.env.XS || '1000,20000,100000,1000000,3000000,10000000').split(',').map(Number);
const VAL = process.env.VAL === '1';
const t00 = Date.now();
const maxX = Math.max(...xs);
const dmaxLimit = Math.floor((Math.SQRT2 - 1) * maxX / 2) + 2;
console.log('# parity_density.js: D(X) = #{(x,y,u): 1<=y<x, x+y<=X, x^2+y^2+4=u^2} (exact, 4-branch + n-parity resolved)');
console.log('# c=' + C_AN.toFixed(10) + ' c_odd(even-n mean)=' + C_ODD_N.toFixed(10) + ' odd-n mean=' + C_ODDN_HALF.toFixed(10));
console.log('# sieving primes=1(4) up to ' + dmaxLimit + ' ...');
const PR = sievePrimes1mod4(dmaxLimit);
PRIMES = PR;
SM1 = new Int32Array(PR.length);
console.log('# np=' + PR.length + ' [' + ((Date.now() - t00) / 1000).toFixed(1) + 's]');

const VAL_EXPECT = {
  1000: { D: 247, yo: 99, ye: 148, H: '0.246724', Ho: '0.0998147', He: '0.1469089' },
  20000: { D: 4949, yo: 1993, ye: 2956, H: '0.247918', Ho: '0.0992172', He: '0.1487003' },
  100000: { D: 24808, yo: 9920, ye: 14888, H: '0.247975', Ho: '0.0991982', He: '0.1487766' },
  1000000: { D: 247880, yo: 99087, ye: 148793, H: '0.247973', Ho: '0.0991897', He: '0.1487830' },
  3000000: { D: 744191, yo: 297670, ye: 446521, H: '0.247974', Ho: '0.0991895', He: '0.1487841' },
  10000000: { D: 2479507, yo: 991755, ye: 1487752, H: '0.247974', Ho: '0.0991896', He: '0.1487839' },
};
let valFail = 0;
for (const X of xs) {
  const t0 = Date.now();
  const r = computeX(X);
  const Nodd = r.O + r.Eeven + r.EzO;
  const errE = r.EzE - C_ODD_N * X / 2;
  const errO = Nodd - C_ODDN_HALF * X / 2;
  const imb = r.EzE - r.EzO;
  const errEodd = (r.EzE + r.EzO) - C_ODD_N * X;
  const DH = r.D - (r.Hodd + r.Hex);
  const Dc = r.D - C_AN * X;
  console.log('X=' + X + ': D=' + r.D + ' yodd=' + r.O + ' yeven=' + (r.Eeven + r.EzE + r.EzO) +
    ' O=' + r.O + ' Eeven=' + r.Eeven + ' EzE=' + r.EzE + ' EzO=' + r.EzO +
    ' Neven=' + r.EzE + ' Nodd=' + Nodd +
    ' H=' + (r.Hodd + r.Hex).toFixed(2) + ' Hodd=' + r.Hodd.toFixed(2) + ' Hex=' + r.Hex.toFixed(2) +
    ' HexEe=' + r.HexEe.toFixed(2) + ' HexEo=' + r.HexEo.toFixed(2) +
    ' errE=' + errE.toFixed(3) + ' errO=' + errO.toFixed(3) + ' imb=' + imb +
    ' errEodd=' + errEodd.toFixed(3) + ' DH=' + DH.toFixed(3) + ' Dc=' + Dc.toFixed(3) +
    ' [' + ((Date.now() - t0) / 1000).toFixed(1) + 's]');
  if (VAL) {
    const e = VAL_EXPECT[X];
    if (!e) { console.log('VAL X=' + X + ': no expectation'); continue; }
    const checks = [
      ['D', r.D, e.D], ['yodd', r.O, e.yo], ['yeven', r.Eeven + r.EzE + r.EzO, e.ye],
      ['H/X', ((r.Hodd + r.Hex) / X).toFixed(6), e.H],
      ['Hodd/X', (r.Hodd / X).toFixed(7), e.Ho],
      ['Hex/X', (r.Hex / X).toFixed(7), e.He],
    ];
    for (const [name, got, want] of checks) {
      const g = typeof got === 'number' ? String(got) : got;
      if (g !== String(want)) { console.log('VAL FAIL X=' + X + ' ' + name + ' got=' + g + ' want=' + want); valFail++; }
    }
    if (X === 10000000) {
      const bc = [['O', r.O, 991755], ['Eeven', r.Eeven, 495934], ['EzE', r.EzE, 495940], ['EzO', r.EzO, 495878]];
      for (const [name, got, want] of bc) if (got !== want) { console.log('VAL FAIL branch ' + name + ' got=' + got + ' want=' + want); valFail++; }
    }
  }
}
if (VAL) console.log(valFail === 0 ? 'VAL ALL PASS' : 'VAL FAILURES: ' + valFail);
