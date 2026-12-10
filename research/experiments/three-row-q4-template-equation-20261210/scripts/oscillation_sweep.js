// oscillation_sweep.js: error-term structure of D(X) = #{(x,y,u): 1<=y<x, x+y<=X, x^2+y^2+4=u^2}
// (K2078/K2073 density object). Decomposes the published +-1e-4 oscillation of D(X)/X:
//   D(X) - c*X = [Htilde(X) - cX - K] + [H(X) - Htilde(X)] + [D(X) - H(X)]
//     Htilde: smooth window sum (no floors, exact real window bounds) -> Mellin analysis
//             predicts Htilde(X) = cX + K + o(1) (NO sqrt(X) term: the F(s) pole at s=-1/2
//             is cancelled by the zero of zeta(2w)^{-1} at w=1/2; next pole s=-1 of F
//             (residue -(2+sqrt2)) times D(0)=1/4 (odd) / 1/2 (even) gives K1).
//     H: published equidistribution heuristic (floored integer windows).
//     D-H: lattice discrepancy (roots of quadratic congruences vs uniform in windows).
// Precomputes (d, roots) lists once, then sweeps many X with O(1)-per-root counting.
// Regression gates: D(20000)=4949 (published), D(1e6)=247880, D(1e7)=2479507 (published run),
//   H matches published 6-decimal prints; O(1) root counting verified vs published
//   in-window iteration at X=20000 and X=100000 (exact equality).
'use strict';

// ---------- sieve / roots (identical to published density_analysis.js) ----------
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
function isqrt(n) { if (n < 0) return -1; let r = Math.floor(Math.sqrt(n)); while (r > 0 && r * r > n) r--; while ((r + 1) * (r + 1) <= n) r++; return r; }

// ---------- constants ----------
const SQRT2 = Math.SQRT2;
const ASINH1 = Math.log(1 + SQRT2);
const C = 5 * ASINH1 / (4 * SQRT2 * Math.PI); // 0.2479734441064084
const C_ODD = ASINH1 / (2 * SQRT2 * Math.PI);   // c_odd  = J'/pi
const C_EVEN = 3 * ASINH1 / (4 * SQRT2 * Math.PI); // c_even = 3J'/(2pi)
// analytic constant of the smooth sum (idealized window f(t)=sqrt(2t^2+2t)-(2+sqrt2)t):
//   K1 = -(2+sqrt2) * [ (1/2)*D_rho(0) + D_e(0) ],  D_rho(0)=beta(0)/2=1/4, D_e(0)=beta(0)=1/2
const K1 = -(2 + SQRT2) * ((1 / 2) * (1 / 4) + (1 / 2));

// ---------- precompute (d, roots) lists ----------
const XBIG = parseInt(process.env.XBIG || '100000000', 10);
const DmaxOdd = Math.floor((SQRT2 - 1) * XBIG / 2) + 2;
const DmaxE = Math.floor((SQRT2 - 1) * XBIG / 4) + 2;
const t0 = Date.now();
const spf = spfSieve(Math.max(DmaxOdd, DmaxE) + 1);
// odd part: d odd, roots of -4 mod d
const oddD = [], oddR = [];
for (let d = 1; d <= DmaxOdd; d += 2) {
  if (d === 1) { oddD.push(1); oddR.push([1]); continue; }
  const r = rootsModN(-4, d, spf);
  if (r.length) { oddD.push(d); oddR.push(r); }
}
// even part: loop d' = 1..DmaxE (divisor of z^2+1); d' odd -> roots of -1 mod d';
// d' even = 2dd -> odd lifts of roots of -1 mod dd (published logic)
const evenD = [], evenR = [];
for (let d = 1; d <= DmaxE; d++) {
  if (d === 1) { evenD.push(1); evenR.push([1]); continue; }
  if (d % 2 === 1) {
    const r = rootsModN(-1, d, spf);
    if (r.length) { evenD.push(d); evenR.push(r); }
  } else {
    const dd = d / 2;
    let roots;
    if (dd === 1) roots = [1];
    else {
      const r2 = rootsModN(-1, dd, spf);
      if (r2.length === 0) continue;
      roots = [];
      for (const r of r2) { const cand = (r % 2 === 1) ? r : r + dd; roots.push(cand % 2 === 1 ? cand : cand + dd); }
    }
    evenD.push(d); evenR.push(roots);
  }
}
const nOdd = oddD.length, nEven = evenD.length;

// ---------- per-X computation ----------
// O(1) per root: #{y in [yMin,yMax]: y === r' mod M} with r' in [1,M]
function countProg(lo, hi, r, M) {
  if (hi < lo) return 0;
  let y = r; // r in [1, M]
  if (y < lo) y += Math.ceil((lo - y) / M) * M;
  if (y > hi) return 0;
  return Math.floor((hi - y) / M) + 1;
}

function compute(X) {
  // ---- odd part ----
  let Dodd = 0, Hodd = 0, Htodd = 0;
  for (let i = 0; i < nOdd; i++) {
    const d = oddD[i];
    const rad = 2 * d * d + 2 * d * X - 4;
    if (rad < 0) break;
    const g = -d + Math.sqrt(rad); // real upper bound
    const yMax = Math.floor(g);
    const yMin = d === 1 ? 1 : d + isqrt(2 * d * d - 4) + 1;
    if (yMax < yMin) continue;
    const roots = oddR[i];
    const hReal = d === 1 ? 0 : d + Math.sqrt(2 * d * d - 4); // smooth lower bound (d=1: y>=1, density 1/2 of odds => effective 0)
    const gReal = d === 1 ? Math.sqrt(2 * X - 2) - 1 + 1 : g; // d=1: count of odd y in [1,yMax] ~ yMax/2, yMax ~ sqrt(2X-2)-1
    Htodd += roots.length * (gReal - hReal) / (2 * d);
    if (d === 1) {
      let c = 0; for (let y = (yMin % 2 === 1 ? yMin : yMin + 1); y <= yMax; y += 2) c++;
      Dodd += c; Hodd += (yMax - yMin + 1) / 2; continue;
    }
    Hodd += roots.length * (yMax - yMin + 1) / (2 * d);
    for (const r0 of roots) {
      let y = ((r0 % d) + d) % d; if (y === 0) y = d;
      if (y % 2 === 0) y += d; // y odd, y in [1, 2d], y === r0 mod d
      Dodd += countProg(yMin, yMax, y, 2 * d);
    }
  }
  // ---- even part (y = 2z) ----
  let Deven = 0, Heven = 0, Hteven = 0;
  for (let i = 0; i < nEven; i++) {
    const d = evenD[i];
    const rad = 2 * d * d + d * X - 1;
    if (rad < 0) break;
    const g = -d + Math.sqrt(rad);
    const zMax = Math.floor(g);
    const zMin = d + isqrt(2 * d * d - 1) + 1;
    if (zMax < zMin) continue;
    const roots = evenR[i];
    const hReal = d + Math.sqrt(2 * d * d - 1);
    Hteven += roots.length * (g - hReal) / d;
    if (d === 1) {
      Deven += Math.max(0, zMax - zMin + 1); Heven += (zMax - zMin + 1); continue;
    }
    Heven += roots.length * (zMax - zMin + 1) / d;
    const step = (d % 2 === 1) ? d : d; // progression modulus: odd d' -> d; even d'=2dd -> 2dd = d
    for (const r0 of roots) {
      let z = ((r0 % step) + step) % step; if (z === 0) z = step;
      Deven += countProg(zMin, zMax, z, step);
    }
  }
  return { Dodd, Deven, Hodd, Heven, Htodd, Hteven };
}

// ---------- regression gates ----------
function gate() {
  const g1 = compute(20000);
  const ok1 = (g1.Dodd + g1.Deven) === 4949;
  // verify O(1) counting vs published in-window iteration at X=100000
  let DoddIter = 0;
  for (let i = 0; i < nOdd; i++) {
    const d = oddD[i];
    const rad = 2 * d * d + 2 * d * 100000 - 4;
    if (rad < 0) break;
    const yMax = Math.floor(-d + Math.sqrt(rad));
    const yMin = d === 1 ? 1 : d + isqrt(2 * d * d - 4) + 1;
    if (yMax < yMin) continue;
    if (d === 1) { for (let y = (yMin % 2 === 1 ? yMin : yMin + 1); y <= yMax; y += 2) DoddIter++; continue; }
    for (const r0 of oddR[i]) {
      let y = ((r0 % d) + d) % d; if (y === 0) y = d;
      if (y % 2 === 0) y += d;
      while (y < yMin) y += 2 * d;
      for (; y <= yMax; y += 2 * d) DoddIter++;
    }
  }
  const g2 = compute(100000);
  const ok2 = g2.Dodd === DoddIter;
  let ok3 = true, ok4 = true, ok5 = true;
  if (XBIG >= 1000000) {
    const g3 = compute(1000000);
    ok3 = (g3.Dodd + g3.Deven) === 247880;
    ok5 = Math.abs((g3.Hodd + g3.Heven) / 1000000 - 0.247973) < 5e-7;
  }
  if (XBIG >= 10000000) {
    const g4 = compute(10000000);
    ok4 = (g4.Dodd + g4.Deven) === 2479507;
    ok5 = ok5 && Math.abs((g4.Hodd + g4.Heven) / 10000000 - 0.247974) < 5e-7;
  }
  console.log(`# GATE D(20000)=4949:${ok1} O1vsIter(1e5):${ok2} D(1e6)=247880:${ok3} D(1e7)=2479507:${ok4} Hreg:${ok5}`);
  if (!(ok1 && ok2 && ok3 && ok4 && ok5)) { console.error('GATE FAILED'); process.exit(1); }
}

// ---------- main ----------
const MODE = process.env.MODE || 'sweep';
if (MODE === 'gate') {
  gate();
} else {
  gate();
  const geo = [];
  for (let e = 4; e <= Math.log10(XBIG); e += 0.5) geo.push(Math.round(Math.pow(10, e)));
  geo.push(XBIG);
  const cons = [];
  for (const X0 of [100000, 1000000, 10000000]) for (let j = 0; j < 16; j++) cons.push(X0 + j);
  const xs = [...new Set([...geo, ...cons])].sort((a, b) => a - b).filter(x => x <= XBIG);
  console.log(`# oscillation_sweep.js XBIG=${XBIG} c=${C.toFixed(16)} c_odd=${C_ODD.toFixed(16)} c_even=${C_EVEN.toFixed(16)} K1_ideal=${K1.toFixed(10)}`);
  console.log(`# lists: odd ${nOdd} moduli, even ${nEven} moduli; precompute ${((Date.now() - t0) / 1000).toFixed(1)}s`);
  console.log('# X D D/X E=D-cX Eodd Eeven Hdiff=H-cX HtildeDiff=Htilde-cX DH=D-H HHtilde=H-Htilde');
  for (const X of xs) {
    const r = compute(X);
    const D = r.Dodd + r.Deven, H = r.Hodd + r.Heven, Ht = r.Htodd + r.Hteven;
    const E = D - C * X, Eo = r.Dodd - C_ODD * X, Ee = r.Deven - C_EVEN * X;
    console.log(`X=${X} D=${D} D/X=${(D / X).toFixed(9)} E=${E.toFixed(4)} Eodd=${Eo.toFixed(4)} Eeven=${Ee.toFixed(4)} Hdiff=${(H - C * X).toFixed(4)} Htildiff=${(Ht - C * X).toFixed(6)} DH=${(D - H).toFixed(4)} HHtilde=${(H - Ht).toFixed(6)}`);
  }
}
