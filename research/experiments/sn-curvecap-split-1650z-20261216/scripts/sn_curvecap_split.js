#!/usr/bin/env node
'use strict';
// sn_curvecap_split.js — curve-type-split counting necessary condition for maximal
// safe sets of the kyouen game on the n x n lattice board.
//
// K2478: n^2 - k <= C(k,3)*(M(n)-3)   [every rich curve capped by M(n) = max(n, maxCircle(n))]
// NEW (this kit): split by curve type.
//   - a collinear stone-triple defines a LINE carrying <= n grid points;
//   - a non-collinear stone-triple defines a CIRCLE carrying <= maxCircle(n) <= K_P(n)
//     grid points, where K_P(n) = max{k : P_hi(k) <= B*(n-1)} with
//     B = pi*sqrt(2) <= 204835/46104 (K2534 Barbier budget) and
//     P = K2533 primitive-direction prefix sum;
//   - L := # collinear stone-triples (= # lines with exactly 3 stones, by safety)
//     satisfies 3L <= C(k,2), i.e. L <= floor(k(k-1)/6).
//   => n^2 - k <= Lmax*(n-3) + (C(k,3)-Lmax)*(K_P(n)-3),  Lmax = floor(k(k-1)/6).
// Exclusion: n^2 - k > R''(n,k)  =>  no maximal safe set of size k  =>  s_n >= LB''(n).
// Asymptotics: K_P(n) ~ 4.390 n^{2/3} => LB''(n) ~ 1.109 n^{4/9}  vs  LB'(n) ~ 1.817 n^{1/3}.
//
// All arithmetic: BigInt rationals. Deterministic. No dependencies.

const fs = require('fs');

// ---------- rational arithmetic ----------
function gcd(a, b) { a = a < 0n ? -a : a; b = b < 0n ? -b : b; while (b) { const t = a % b; a = b; b = t; } return a; }
function R(n, d = 1n) {
  if (d === 0n) throw new Error('zero denominator');
  if (d < 0n) { n = -n; d = -d; }
  const g = gcd(n, d) || 1n;
  return { n: n / g, d: d / g };
}
function mul(x, y) { return R(x.n * y.n, x.d * y.d); }
function cmp(x, y) { const l = x.n * y.d, r = y.n * x.d; return l < r ? -1 : l > r ? 1 : 0; }
function toDec(x, places = 12n) {
  places = BigInt(places);
  const scaled = (x.n * (10n ** places)) / x.d;
  let s = scaled.toString();
  if (s.length <= Number(places)) s = '0'.repeat(Number(places) - s.length + 1) + s;
  return `${s.slice(0, s.length - Number(places))}.${s.slice(s.length - Number(places))}`;
}
function isqrtBig(n) { if (n < 2n) return n; let x = n, y = (n + 1n) / 2n; while (y < x) { x = y; y = (x + n / x) / 2n; } return x; }

// ---------- checks plumbing ----------
const checks = [];
function check(name, fn) { checks.push({ name, fn }); }

// ---------- constants ----------
function atanBounds(x, K) {
  // atan(1/x) = sum_{k>=0} (-1)^k / ((2k+1) x^{2k+1}); alternating decreasing:
  // partial sum ending with a + term overestimates, ending with - underestimates.
  let acc = R(0n); let t = R(1n, BigInt(x)); let loB = R(0n), hiB = R(0n);
  for (let k = 0; k <= K; k++) {
    acc = R(acc.n * t.d + t.n * acc.d, acc.d * t.d);
    if (k % 2 === 0) hiB = acc; else loB = acc;
    t = R(((k % 2 === 0) ? -1n : 1n), BigInt(2 * k + 3) * BigInt(x) ** BigInt(2 * k + 3));
  }
  return { lo: loB, hi: hiB };
}
function piBounds(K = 60) {
  const a5 = atanBounds(5, K), a239 = atanBounds(239, K);
  const hi = R(16n * a5.hi.n * a239.lo.d - 4n * a239.lo.n * a5.hi.d, a5.hi.d * a239.lo.d);
  const lo = R(16n * a5.lo.n * a239.hi.d - 4n * a239.hi.n * a5.lo.d, a5.lo.d * a239.hi.d);
  return { lo, hi };
}
const B_NEW = R(204835n, 46104n); // = (355/113)*(577/408) >= pi*sqrt(2)  [K2534]

// ---------- primitive vectors (both orientations), |v| <= 35 ----------
const RP_P = 35, AMAX_P = 1225;
function igcd(a, b) { a = Math.abs(a); b = Math.abs(b); while (b) { const t = a % b; a = b; b = t; } return a; }
function buildPrim() {
  const pv = [];
  for (let x = -RP_P; x <= RP_P; x++) for (let y = -RP_P; y <= RP_P; y++) {
    if (x === 0 && y === 0) continue;
    const a = x * x + y * y; if (a > AMAX_P) continue;
    if (igcd(x, y) !== 1) continue;
    pv.push({ a, x, y });
  }
  pv.sort((p, q) => p.a - q.a || p.x - q.x || p.y - q.y);
  return pv;
}
const pvec = buildPrim();
const SCALE = 10n ** 12n;
function sqrtBounds(a) { const q = isqrtBig(BigInt(a) * SCALE * SCALE); return { lo: R(q, SCALE), hi: R(q + 1n, SCALE) }; }
const Phi = [R(0n)];
for (let i = 0; i < pvec.length; i++) { const h = sqrtBounds(pvec[i].a).hi; Phi.push(R(Phi[i].n * h.d + h.n * Phi[i].d, Phi[i].d * h.d)); }
function P_hi(n) { return Phi[n]; }

// K_P(n) = max{k : P_hi(k) <= B*(n-1)}  (maxCircle(n) <= K_P(n), universal, K2534)
function KcapP(n) {
  const lim = mul(B_NEW, R(BigInt(n - 1)));
  if (cmp(P_hi(1), lim) > 0) return 0;
  let lo = 1, hi = pvec.length;
  while (lo < hi) { const mid = (lo + hi + 1) >> 1; if (cmp(P_hi(mid), lim) <= 0) lo = mid; else hi = mid - 1; }
  return lo;
}

// ---------- counting bounds ----------
function Ck3(k) { return BigInt(k) * BigInt(k - 1) * BigInt(k - 2) / 6n; }
function Lmax(k) { return Math.floor(k * (k - 1) / 6); }
// R''(n,k) = Lmax*(n-3) + (C(k,3)-Lmax)*(capC-3), exact BigInt
function Rpp(n, k, capC) {
  const L = BigInt(Lmax(k));
  const C3 = Ck3(k);
  return L * BigInt(n - 3) + (C3 - L) * BigInt(capC - 3);
}
// LB''(n) with circle cap capC: min{k >= 4 : n^2 - k <= R''(n,k)}
function LBpp(n, capC) {
  const n2 = BigInt(n) * BigInt(n);
  for (let k = 4; k <= 400; k++) {
    if (n2 - BigInt(k) <= Rpp(n, k, capC)) return k;
  }
  return 401;
}
// LB'(n) (K2478 with M(n) = n): min{k >= 4 : n^2 - k <= C(k,3)*(n-3)}
function LBp(n) {
  const n2 = BigInt(n) * BigInt(n);
  for (let k = 4; k <= 400; k++) {
    if (n2 - BigInt(k) <= Ck3(k) * BigInt(n - 3)) return k;
  }
  return 401;
}
// ---------- precomputed tables (n = 17..NMAX) ----------
const NMAX = 10000;
const KPtab = new Array(NMAX + 1).fill(0);
const LBpTab = new Array(NMAX + 1).fill(0);
const LBppTab = new Array(NMAX + 1).fill(0);   // circle cap = K_P(n)
const LBppSelfTab = new Array(NMAX + 1).fill(0); // circle cap = n (K2478 reduction)
for (let n = 17; n <= NMAX; n++) {
  KPtab[n] = KcapP(n);
  LBpTab[n] = LBp(n);
  LBppTab[n] = LBpp(n, KPtab[n]);
  LBppSelfTab[n] = LBpp(n, n);
}
// up-set threshold: min n in [nMin, nMax] with bound(n) >= k
function Nk(k, nMin, nMax, boundFn) {
  for (let n = nMin; n <= nMax; n++) if (boundFn(n) >= k) return n;
  return -1;
}

// ================= CHECKS =================

check('CHK-PI', () => {
  const { hi } = piBounds(60);
  const okHi = cmp(hi, R(355n, 113n)) <= 0;
  const okLo = cmp(piBounds(60).lo, R(31415926535n, 10n ** 10n)) >= 0;
  return { pass: okHi && okLo, detail: { pi_le_355_113: okHi, pi_lo_ok: okLo } };
});

check('CHK-BUDGET', () => {
  // B = 204835/46104 must equal (355/113)*(577/408) exactly; 577^2 = 2*408^2+1; pi <= 355/113 (CHK-PI)
  const prod = mul(R(355n, 113n), R(577n, 408n));
  const ok = cmp(B_NEW, prod) === 0 && cmp(B_NEW, R(204835n, 46104n)) === 0;
  const sq = 577n * 577n - 2n * 408n * 408n === 1n;
  const piHi = piBounds(60).hi;
  const piOk = cmp(piHi, R(355n, 113n)) <= 0;
  // B >= pi*sqrt(2): pi <= 355/113 and sqrt2 < 577/408 (integer facts) => product is a certified upper bound
  return { pass: ok && sq && piOk, detail: { B_eq_product: ok, sqrt2_bound: sq, pi_le_355_113: piOk, B_decimal: toDec(B_NEW, 12), note: 'B = 204835/46104 = 4.442889987853... >= pi*sqrt(2) = 4.4428829...' } };
});

check('CHK-PRIM-ENUM', () => {
  // Möbius cross-check
  const mu = new Array(RP_P + 1).fill(0); mu[1] = 1;
  for (let i = 1; i <= RP_P; i++) for (let j = 2 * i; j <= RP_P; j += i) mu[j] -= mu[i];
  function countAll(M) { let c = 0; const r = Math.floor(Math.sqrt(M)); for (let x = -r; x <= r; x++) for (let y = -r; y <= r; y++) { if (!x && !y) continue; if (x * x + y * y <= M) c++; } return c; }
  let cross = 0;
  for (let d = 1; d <= RP_P; d++) cross += mu[d] * countAll(Math.floor(AMAX_P / (d * d)));
  let sortedOK = true;
  for (let i = 1; i < pvec.length; i++) if (pvec[i].a < pvec[i - 1].a) { sortedOK = false; break; }
  return { pass: cross === pvec.length && sortedOK && pvec.length >= 2000, detail: { n_prim: pvec.length, mobius_cross: cross, sortedOK, covers_rank_2000: pvec.length >= 2000 } };
});

check('CHK-KP', () => {
  // K_P(n) <= n-1 for all n in [89, 5000] (the K2534 threshold fact, re-verified here);
  // spot values cross vs the pushed K2534 kit: K_P(90)=89, K_P(664)=335
  let ok = true, firstBad = -1;
  for (let n = 89; n <= 5000; n++) { if (KPtab[n] > n - 1) { ok = false; firstBad = n; break; } }
  const k90 = KPtab[90], k664 = KPtab[664], k2000 = KPtab[2000];
  return { pass: ok && k90 === 89 && k664 === 335, detail: { all_n_89_5000_kp_le_n1: ok, firstBad, K_P_90: k90, K_P_664: k664, K_P_2000: k2000, note: 'K_P(90)=89 and K_P(664)=335 cross vs K2534 kit CHK-KTABLE-P' } };
});

check('CHK-LMAX', () => {
  // Lmax(k) = floor(k(k-1)/6): 3*Lmax <= C(k,2) and Lmax <= C(k,3) for k >= 3
  let ok = true, bad = -1;
  for (let k = 4; k <= 400; k++) {
    if (3 * Lmax(k) > k * (k - 1) / 2) { ok = false; bad = k; break; }
    if (BigInt(Lmax(k)) > Ck3(k)) { ok = false; bad = k; break; }
  }
  return { pass: ok, detail: { range: 'k=4..400', firstBad: bad, note: '3L <= C(k,2) (pair counting); L <= C(k,3)' } };
});

check('CHK-K2478-CROSS', () => {
  // with capC = n the split bound reduces EXACTLY to K2478's LB' (M(n)=n):
  // R'' = Lmax*(n-3) + (C(k,3)-Lmax)*(n-3) = C(k,3)*(n-3).
  // The up-set table must then match K2533's published table exactly.
  const pub = { 7: 17, 8: 32, 9: 53, 10: 82, 11: 118, 12: 163, 13: 218, 14: 284, 15: 362, 16: 453, 17: 558, 18: 678, 19: 814, 20: 967, 21: 1138, 22: 1328, 23: 1538, 24: 1769, 25: 2022, 26: 2298, 27: 2598, 28: 2923, 29: 3274, 30: 3652, 31: 4058, 32: 4493 };
  let ok = true; const mism = [];
  for (const [k, v] of Object.entries(pub)) {
    const n = Nk(Number(k), 17, 10000, n => LBppSelfTab[n]);
    if (n !== v) { ok = false; mism.push({ k, got: n, want: v }); }
  }
  // identity R''(n,k,n) == C(k,3)*(n-3) for a few (n,k)
  let ident = true;
  for (const [n, k] of [[100, 12], [163, 12], [500, 20]]) if (Rpp(n, k, n) !== Ck3(k) * BigInt(n - 3)) { ident = false; break; }
  return { pass: ok && ident, detail: { table_matches_k2533: ok, mismatches: mism, reduction_identity: ident, checked: 26 } };
});

check('CHK-LBPP-ORDER', () => {
  // LB''(n) >= LB'(n) for n >= 89 (K_P(n) <= n-1 there); LB''(n) <= LB'(n) for 17 <= n <= 88
  let okHi = true, badHi = -1, okLo = true, badLo = -1;
  for (let n = 89; n <= 5000; n++) { if (LBppTab[n] < LBpTab[n]) { okHi = false; badHi = n; break; } }
  for (let n = 17; n <= 88; n++) { if (LBppTab[n] > LBpTab[n]) { okLo = false; badLo = n; break; } }
  return { pass: okHi && okLo, detail: { lbpp_ge_lbp_for_n_ge_89: okHi, firstBad_hi: badHi, lbpp_le_lbp_for_17_88: okLo, firstBad_lo: badLo } };
});

check('CHK-UPTABLE-NEW', () => {
  // LB*(n) = max(LB'(n), LB''(n)); new up-set table k = 12..48, scan n in [17, 10000]
  const lbStar = n => Math.max(LBpTab[n], LBppTab[n]);
  const tableNew = {}, tableOld = {}, improved = [];
  const pub = { 12: 163, 13: 218, 14: 284, 15: 362, 16: 453, 17: 558, 18: 678, 19: 814, 20: 967, 21: 1138, 22: 1328, 23: 1538, 24: 1769, 25: 2022, 26: 2298, 27: 2598, 28: 2923, 29: 3274, 30: 3652, 31: 4058, 32: 4493, 33: 4958, 34: 5454, 35: 5982, 36: 6543, 37: 7138, 38: 7768, 39: 8434, 40: 9137 };
  for (let k = 12; k <= 48; k++) {
    const n = Nk(k, 17, 10000, lbStar);
    tableNew[k] = n;
    if (pub[k] !== undefined) { tableOld[k] = pub[k]; if (n !== pub[k]) improved.push({ k, old: pub[k], new: n }); }
  }
  return { pass: Object.values(tableNew).every(v => v > 0), detail: { Nk_star: tableNew, Nk_published: tableOld, improved, n_improved: improved.length, note: 'LB*(n) = max(LB\'(n), LB\'\'(n)); scan n in [17,10000]' } };
});

check('CHK-ASYMP', () => {
  // LB''(n) vs 1.109*n^{4/9} and vs LB'(n) ~ 1.817*n^{1/3}
  const rows = [];
  for (const n of [500, 1000, 2000, 5000, 10000]) {
    const lpp = LBppTab[n], lp = LBpTab[n];
    rows.push({ n, LBpp: lpp, LBp: lp, ratio: toDec(R(BigInt(lpp), BigInt(lp)), 4), n49: toDec(R(BigInt(lpp), BigInt(Math.round(Math.pow(n, 4 / 9)))), 4) });
  }
  const growing = rows[rows.length - 1].LBpp > rows[0].LBpp && rows[rows.length - 1].LBpp / rows[rows.length - 1].LBp >= rows[0].LBpp / rows[0].LBp;
  return { pass: growing, detail: { rows, note: 'LBpp ~ 1.109 n^{4/9} vs LBp ~ 1.817 n^{1/3}; ratio LBpp/LBp grows with n' } };
});

check('MUT-1-KP-CORRUPT', () => {
  // corrupt K_P at the binding n for N_12 (the scan's decisive row): LB'' must drop
  const n12 = Nk(12, 17, 10000, n => Math.max(LBpTab[n], LBppTab[n]));
  const save = KPtab[n12];
  const orig = Math.max(LBpTab[n12], LBpp(n12, save));
  const mutated = Math.max(LBpTab[n12], LBpp(n12, save + 5));
  const n12m = (() => { for (let n = 17; n <= 10000; n++) { const lb = Math.max(LBpTab[n], n === n12 ? mutated : LBppTab[n]); if (lb >= 12) return n; } return -1; })();
  return { pass: mutated < orig || n12m !== n12, detail: { n12: n12, K_P_n12: save, lb_star_n12: orig, lb_star_n12_corrupted: mutated, n12_after_mutation: n12m, killed: mutated < orig || n12m !== n12 } };
});

check('MUT-2-LMAX', () => {
  // overcounting lines (Lmax+1) must WEAKEN the bound at the decisive rows
  const n = 150, k = 12;
  const capC = KPtab[n];
  const Rok = Rpp(n, k, capC);
  const L = BigInt(Lmax(k) + 1);
  const Rbad = L * BigInt(n - 3) + (Ck3(k) - L) * BigInt(capC - 3);
  return { pass: Rbad > Rok, detail: { R_ok: Rok.toString(), R_overcounted: Rbad.toString(), note: 'Lmax+1 inflates the RHS: exclusion bound weakens (sanity of the worst-case direction)' } };
});

// ================= run =================
function run() {
  const results = [];
  let allPass = true;
  for (const c of checks) {
    const t0 = Date.now();
    let r;
    try { r = c.fn(); } catch (e) { r = { pass: false, detail: { error: String(e) } }; }
    const pass = r && r.pass === true;
    if (!pass) allPass = false;
    results.push({ name: c.name, pass, ms: Date.now() - t0, detail: r && r.detail });
  }
  return {
    meta: {
      script: 'sn_curvecap_split.js',
      desc: 'curve-type-split counting necessary condition: lines <= n, circles <= K_P(n) (K2534 Barbier budget x K2533 prefix sum); LB\'\' ~ 1.109 n^{4/9} vs LB\' ~ 1.817 n^{1/3}',
      B: '204835/46104', prim_vecs: pvec.length, amax_p: AMAX_P,
      generated: new Date().toISOString(),
    },
    checks: results, allPass, checkCount: results.length,
  };
}

const out = run();
fs.writeFileSync(process.argv[2] || '/home/user/scratch/sn-split/output/log.json', JSON.stringify(out, null, 1) + '\n');
console.log(`allPass=${out.allPass} checks=${out.checkCount}`);
