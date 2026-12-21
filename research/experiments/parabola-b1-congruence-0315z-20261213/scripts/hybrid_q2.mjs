// hybrid_q2.mjs — moment-constrained exact-accounting check at q=2 for
// budget-1 boards, by DIRECT enumeration of the residue distribution
// (0315z fast-lane session, 2026-12-13).
//
// At q=2 the distribution c of T is determined by c[0] (# even elements),
// c[1] = k - c[0], so the full space is c[0] = 0..k — no DP needed. This is
// a third algorithm for the K2227/K2228/K2230 kill logic (published:
// joint-DP JS in modpigeon_b1.mjs; Python full-distribution enumeration in
// verify_modpigeon_b1.py; here: direct c[0] scan).
//
// Conditions per published modpigeon_b1.mjs (paper lemmas K2226+K2227):
//   (1) moment S-candidates: |S| <= Smax, D | N + 2A*S^2, sumsq = S (mod 2)
//   (2) residue moment: c[1] = S (mod 2)  (and c[1] = sumsq mod 2, implied)
//   (3) exact accounting: tri[s] = ext[-s mod q] + [s = sum(u) mod q]
//       with tri = 3-subset sum-residue counts, ext = exterior residue
//       counts, sum(u) = S*k*(k-3)/2.
// If no distribution passes for a given S, that S is infeasible; if no S
// has a feasible distribution, the board is KILLED at q=2.
//
// Usage: node hybrid_q2.mjs <k> [qmaxNotUsed]
//   (n = n_max(k), moment S-candidates computed internally by the same
//   congruence method as b1fast_scan.mjs — cross-checked against it.)
'use strict';

function gcdNum(a, b) { a = Math.abs(a); b = Math.abs(b); while (b) { const t = a % b; a = b; b = t; } return a; }
function invNum(a, m) {
  let [old_r, r] = [m, a % m], [old_s, s] = [0, 1];
  while (r !== 0) { const q = Math.floor(old_r / r); [old_r, r] = [r, old_r - q * r]; [old_s, s] = [s, old_s - q * s]; }
  return ((old_s % m) + m) % m;
}
function isqrtNum(T) {
  if (T < 0) return -1;
  let s = Math.floor(Math.sqrt(T));
  while (s > 0 && s * s > T) s--;
  while ((s + 1) * (s + 1) <= T) s++;
  return s;
}
const Cbig = (a, b) => { // BigInt binomial
  if (b < 0n || b > a) return 0n;
  let r = 1n;
  for (let i = 0n; i < b; i++) r = (r * (a - i)) / (i + 1n);
  return r;
};

function momentCandidates(k) {
  const K = BigInt(k);
  const C3 = (K * BigInt(k - 1) * BigInt(k - 2)) / 6n;
  const n = (C3 + K - 2n) / 2n;
  const D = k * k - 5 * k + 8;
  const DB = BigInt(D);
  const A2 = (K * K * BigInt(k - 3) * BigInt(k - 3)) / 2n - 2n * BigInt(k - 2);
  const N = (2n * n * (n + 1n) * (2n * n + 1n)) / 3n;
  const Smax = Number((6n * n) / (K * BigInt(k - 3)));
  const g = gcdNum(Number(A2 % DB), D);
  if (N % BigInt(g) !== 0n) return { n, cands: [] };
  const Dp = D / g;
  if (Dp === 1) {
    const out = [];
    for (let S = 0; S <= Smax; S++) {
      const sumsq = (N + A2 * BigInt(S) * BigInt(S)) / DB;
      if (((sumsq % 2n) + 2n) % 2n === BigInt(S % 2)) out.push({ S, sumsq });
      if (out.length > 4096) break;
    }
    return { n, cands: out };
  }
  const ap = Number((A2 / BigInt(g)) % BigInt(Dp));
  const inv = invNum(ap, Dp);
  const cm = Number((((-N / BigInt(g)) % BigInt(Dp)) + BigInt(Dp)) % BigInt(Dp));
  const c = Number((BigInt(cm) * BigInt(inv)) % BigInt(Dp));
  const J = Math.floor((Smax * Smax - c) / Dp);
  const out = [];
  for (let j = 0; j <= J; j++) {
    const T = c + j * Dp;
    const S = isqrtNum(T);
    if (S * S === T && S <= Smax) {
      const sumsq = (N + A2 * BigInt(S) * BigInt(S)) / DB;
      if (((sumsq % 2n) + 2n) % 2n === BigInt(S % 2)) out.push({ S, sumsq });
    }
  }
  return { n, cands: out };
}

function boardResidueCounts2(n) { // published closed form (modpigeon_b1.mjs)
  const q = 2;
  const B = new Array(q).fill(0);
  for (let r = 0; r < q; r++) {
    const nonneg = Math.floor((Number(n) - r) / q) + 1;
    const rr = (q - r) % q;
    const neg = rr === 0 ? Math.floor(Number(n) / q) : Math.floor((Number(n) - rr) / q) + 1;
    B[r] = nonneg + neg;
  }
  return B;
}

function q2Feasible(k, nB, S, sumsqBig) {
  // board counts in BigInt (n can exceed 2^53 for large k)
  const B0 = (nB / 2n) * 2n + 1n;        // evens in [-n,n]: 0,+-2,...: 2*floor(n/2)+1
  const total = 2n * nB + 1n;
  const BOdd = total - B0;              // odds in [-n,n]
  const su = (BigInt(S) * BigInt(k * (k - 3) / 2)) % 2n; // sum(u) mod 2
  const Smod = BigInt(((S % 2) + 2) % 2);
  const sqmod = ((sumsqBig % 2n) + 2n) % 2n;
  const KB = BigInt(k);
  const feasible = [];
  // incremental scan over c0 (c1 = k - c0):
  //   C(c0,3), C(c0,2), C(c1,2), C(c1,3) updated by add/subtract only
  let C0_3 = 0n, C0_2 = 0n, C1_2 = Cbig(KB, 2n), C1_3 = Cbig(KB, 3n);
  for (let c0 = 0; c0 <= k; c0++) {
    const c0b = BigInt(c0), c1b = KB - c0b;
    if (c1b % 2n === Smod && c1b % 2n === sqmod && c0b <= B0 && c1b <= BOdd) {
      const tri0 = C0_3 + C1_2 * c0b;      // even-sum triples
      const tri1 = C0_2 * c1b + C1_3;      // odd-sum triples
      const want0 = (B0 - c0b) + (su === 0n ? 1n : 0n);
      const want1 = (BOdd - c1b) + (su === 1n ? 1n : 0n);
      if (tri0 === want0 && tri1 === want1) feasible.push([c0, Number(c1b)]);
    }
    // advance C(c0,*) and retreat C(c1,*)
    const C0_2n = C0_2 + c0b;          // C(c0+1,2)
    C0_3 = C0_3 + C0_2;               // C(c0+1,3) = C(c0,3)+C(c0,2)
    C0_2 = C0_2n;
    // c1 -> c1-1: C(c1-1,2) = C(c1,2)-(c1-1); C(c1-1,3) = C(c1,3)-C(c1-1,2)_old
    const C1_2n = C1_2 - (c1b - 1n);
    C1_3 = C1_3 - C1_2n;              // C(c1-1,3) = C(c1,3) - C(c1-1,2)
    C1_2 = C1_2n;
  }
  return feasible;
}

const k = parseInt(process.argv[2], 10);
const { n, cands } = momentCandidates(k);
const nB = BigInt(n);
console.log(`# hybrid_q2: k=${k} n=${n} (budget-1)`);
console.log(`# moment S-candidates (S>=0): ${cands.map(c => `S=±${c.S} sumsq=${c.sumsq}`).join(', ') || 'NONE -> integrality kill'}`);
if (cands.length === 0) {
  console.log(`RESULT: k=${k}: KILLED by moment integrality`);
  process.exit(0);
}
let tot = 0;
for (const cand of cands) {
  const f = q2Feasible(k, nB, cand.S, cand.sumsq);
  tot += f.length;
  console.log(`S=±${cand.S}: q=2 feasible distributions = ${f.length}${f.length ? ' e.g. c=' + f[0] : ''}`);
}
console.log(tot === 0
  ? `RESULT: k=${k} n=${n}: KILLED at q=2 (moment-constrained exact accounting, direct enumeration)`
  : `RESULT: k=${k} n=${n}: survives q=2 (${tot} feasible) — counting-feasible, NOT an existence claim`);
