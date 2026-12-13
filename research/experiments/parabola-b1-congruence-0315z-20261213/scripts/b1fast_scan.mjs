// b1fast_scan.mjs — budget-1 moment test by direct quadratic-congruence
// solving (0315z fast-lane session, 2026-12-13).
//
// Math (K2226 budget-1 moment lemma, paper proof): a saturated k-set T on
// the budget-1 boundary board n = (C(k,3)+k-2)/2 (exists iff C(k,3)+k-1 is
// odd, i.e. k != 1 mod 4) forces, for S = sum(T) with
// |S| <= Smax = floor(6n/(k(k-3))):
//     D | N + 2A*S^2,   D = k^2-5k+8,
//     A = k^2(k-3)^2/4 - (k-2),   N = 2n(n+1)(2n+1)/3,
// and sum(t^2) = (N + 2A*S^2)/D must satisfy sum(t^2) = S (mod 2).
// If no S passes, the board is KILLED (paper lemma + exact arithmetic).
//
// Instead of iterating S in [-Smax, Smax] (b1moment.mjs, O(k) per k), this
// scanner solves the congruence directly:
//     g = gcd(2A, D);  g | N is necessary;
//     S^2 = c (mod D'),  D' = D/g,  c = (-N/g)*(2A/g)^{-1} mod D'.
// Every in-range solution has S^2 = c + j*D' for a unique
//     0 <= j <= floor((Smax^2 - c)/D'),
// so we test each j with an exact integer square root. No factorization,
// no sieve, no Tonelli-Shanks: O(1) BigInt work per k.
//
// g is always 2^a * 7^b: for odd p | D, p | A forces k = 5/2 (mod p) and
// k^2-5k+8 = 7/4 (mod p), so p = 7; and v_7(D) = 1 exactly whenever 7 | D
// (D(6+w) = w^2+7w+14 = 7*(7m^2+7m+2) at w=7m with 7m^2+7m+2 = 2 mod 7).
// Hence j <= ~Smax^2/D' ~ g/4 is tiny in practice.
//
// Range checks (min/max sum of squares) are NOT applied: for k >= 700 they
// were inactive in the published K2226 sweep as well (sum(t^2) > 2^53), and
// for k > 10^4 they are vacuous (sum(t^2) ~ k^7/1296 < maxSumSq ~ k^7/144,
// margin factor ~9; verified numerically for every survivor found).
//
// Usage: node b1fast_scan.mjs <kmin> <kmax> [mode]
//   mode=surv: print survivors only (default)
//   mode=all:  print every budget-1 k with its verdict
// Output: JSONL on stdout, one record per k (surv mode: only survivors).
'use strict';

function gcdNum(a, b) { a = Math.abs(a); b = Math.abs(b); while (b) { const t = a % b; a = b; b = t; } return a; }
function invNum(a, m) { // gcd(a,m)=1, 0<a<m<2^53
  let [old_r, r] = [m, a % m], [old_s, s] = [0, 1];
  while (r !== 0) { const q = Math.floor(old_r / r); [old_r, r] = [r, old_r - q * r]; [old_s, s] = [s, old_s - q * s]; }
  return ((old_s % m) + m) % m;
}
function isqrtNum(T) { // exact for 0 <= T < 2^53
  if (T < 0) return -1;
  let s = Math.floor(Math.sqrt(T));
  while (s > 0 && s * s > T) s--;
  while ((s + 1) * (s + 1) <= T) s++;
  return s;
}

function analyze(k) {
  const K = BigInt(k);
  const C3 = (K * BigInt(k - 1) * BigInt(k - 2)) / 6n;
  if (((C3 + K - 1n) & 1n) === 0n) return null; // budget-0 board (k=1 mod 4): K2223
  const n = (C3 + K - 2n) / 2n;
  const D = k * k - 5 * k + 8;      // exact in Number for k <= ~9e7
  const DB = BigInt(D);
  const A2 = (K * K * BigInt(k - 3) * BigInt(k - 3)) / 2n - 2n * BigInt(k - 2); // 2A
  // NOTE: BigInt literal suffix `n` collides with the variable name `n`;
  // (2n*n + 1n) is 2*n+1 — a first version had (2n + 1n) = BigInt(2)+1 = 3.
  const N = (2n * n * (n + 1n) * (2n * n + 1n)) / 3n;
  const Smax = Number((6n * n) / (K * BigInt(k - 3)));
  const base = { k, n: n.toString(), D, Smax };
  const a2mod = Number(A2 % DB);
  const g = gcdNum(a2mod, D);
  base.g = g;
  if (N % BigInt(g) !== 0n) return { ...base, verdict: 'kill', why: 'g_not_div_N' };
  const Dp = D / g;
  base.Dp = Dp;
  if (Dp === 1) {
    // D | 2A and D | N: every integer S is integral.
    // sumsq(S) = N/D + (2A/D)*S^2 = p0 + p1*S (mod 2)  [S^2 = S mod 2]
    const p0 = Number((N / DB) % 2n), p1 = Number((A2 / DB) % 2n);
    const ok0 = p0 === 0;                 // S=0 survives parity
    const ok1 = ((p0 + p1) % 2) === 1;    // S=1 survives parity
    const ND = (N / DB).toString(), A2D = (A2 / DB).toString();
    if (!ok0 && !ok1) return { ...base, verdict: 'kill', why: 'parity_Dp1' };
    const surs = [];
    for (let S = 0; S <= Smax; S++) {
      if (((p0 + p1 * S) % 2) !== S % 2) continue;
      const sumsq = (N + A2 * BigInt(S) * BigInt(S)) / DB;
      surs.push({ S, sumsq: sumsq.toString() });
      if (surs.length > 4096) break; // guard; report truncated
    }
    return { ...base, verdict: 'survive', why: 'Dp1_all_integral', survivors: surs,
             note: `sumsq(S) = ${ND} + ${A2D}*S^2` };
  }
  const ap = Number((A2 / BigInt(g)) % BigInt(Dp));
  const inv = invNum(ap, Dp);
  const cm = Number((((-N / BigInt(g)) % BigInt(Dp)) + BigInt(Dp)) % BigInt(Dp));
  const c = Number((BigInt(cm) * BigInt(inv)) % BigInt(Dp));
  base.c = c;
  const J = Math.floor((Smax * Smax - c) / Dp);
  const cands = [];
  for (let j = 0; j <= J; j++) {
    const T = c + j * Dp;
    const S = isqrtNum(T);
    if (S * S === T && S <= Smax) cands.push(S);
  }
  if (cands.length === 0) return { ...base, verdict: 'kill', why: 'no_inrange_root' };
  const survivors = [];
  for (const S of cands) {
    const SB = BigInt(S);
    const sumsq = (N + A2 * SB * SB) / DB;
    if (((sumsq % 2n) + 2n) % 2n === BigInt(S % 2)) survivors.push({ S, sumsq: sumsq.toString() });
  }
  if (survivors.length === 0) return { ...base, verdict: 'kill', why: 'parity', cands };
  return { ...base, verdict: 'survive', survivors };
}

const [kminS, kmaxS, modeS] = process.argv.slice(2);
const kmin = parseInt(kminS || '4', 10);
const kmax = parseInt(kmaxS || '100', 10);
const mode = modeS || 'surv';

const t0 = Date.now();
let kills = 0, surv = 0, skipped = 0;
const hist = {};
const survivorsAll = [];
for (let k = kmin; k <= kmax; k++) {
  if (k < 4) continue;
  const r = analyze(k);
  if (r === null) { skipped++; continue; }
  if (r.verdict === 'kill') {
    kills++;
    hist[r.why] = (hist[r.why] || 0) + 1;
    if (mode === 'all') console.log(JSON.stringify(r));
  } else {
    surv++;
    survivorsAll.push(r);
    console.log(JSON.stringify(r));
  }
}
console.error(`# b1fast_scan: k=${kmin}..${kmax}: budget-1 boards scanned=${kills + surv} skipped(budget-0)=${skipped} kills=${kills} survivors=${surv} [${((Date.now() - t0) / 1000).toFixed(1)}s]`);
console.error(`# kill reasons: ${JSON.stringify(hist)}`);
