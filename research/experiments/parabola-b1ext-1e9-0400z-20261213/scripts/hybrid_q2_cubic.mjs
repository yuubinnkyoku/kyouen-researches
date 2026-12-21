// hybrid_q2_cubic.mjs — moment-constrained exact-accounting check at q=2
// for budget-1 boards at LARGE k, by solving the c0-cubic exactly
// (0400z long-term lane session, 2026-12-13).
//
// The published hybrid_q2.mjs (0315z kit, sha256 c086ee3f...) scans
// c0 = 0..k with incremental binomials — O(k) BigInt work, practical to
// k ~ 4.6e6 — and computes k*(k-3)/2 in Number, which loses exactness for
// k > ~9.5e7. This solver keeps the identical mathematical content
// (K2226 moment + K2227 exact-accounting, q=2) but:
//   - moment S-candidates via the BigInt congruence method
//     (b1fast_scan_bigint.mjs; identical math to b1fast_scan.mjs);
//   - k*(k-3)/2, board counts and all arithmetic in BigInt;
//   - instead of scanning c0, note that for fixed S the equality
//       tri0(c0) = want0(c0)
//     with c1 = k - c0 is the integer cubic
//       G(x) = 4x^3 - 6k x^2 + (3k^2 - 3k + 8) x - 6*(B0 + delta) = 0,
//     where B0 = #even points of board(n) = 2*floor(n/2)+1 and
//     delta = [sum(u) = S*k(k-3)/2 ≡ 0 (mod 2)]
//     (G = 6*(tri0 - want0) on integers x in [0,k]:
//      6*C(x,3) = x(x-1)(x-2), 6*C(k-x,2)*x = 3x(k-x)(k-x-1)).
//     G' = 12x^2 - 12k x + (3k^2-3k+8) has discriminant 48*(3k-8) > 0,
//     critical points x± = k/2 ± sqrt(9k-24)/6, so G is strictly monotone
//     on each of the 3 segments -> integer bisection finds EVERY integer
//     root (a cubic has <= 3 real roots, <= 1 per monotone segment).
//     Every feasible distribution must satisfy tri0 = want0, hence must be
//     one of these roots; each root is then verified definitionally against
//     the FULL condition set (tri1 = want1, parity of c1 vs S and sumsq,
//     bounds c0 <= B0, c1 <= BOdd). Completeness is exact, no scanning.
//
// Cross-validated against published hybrid_q2.mjs (O(k) scan) on all 18
// known moment-surviving boards: feasible lists identical (see
// q2cubic_vs_published.log).
//
// Usage: node hybrid_q2_cubic.mjs <k>
'use strict';

function gcdBig(a, b) { while (b) { const t = a % b; a = b; b = t; } return a; }
function modInv(a, m) {
  let [old_r, r] = [m, a % m];
  let [old_s, s] = [0n, 1n];
  while (r !== 0n) {
    const q = old_r / r;
    const t1 = old_r - q * r; old_r = r; r = t1;
    const t2 = old_s - q * s; old_s = s; s = t2;
  }
  return ((old_s % m) + m) % m;
}
function isqrtBig(T) {
  if (T < 2n) return T;
  let x = BigInt(Math.floor(Math.sqrt(Number(T))));
  if (x < 1n) x = 1n;
  while (x * x > T) x--;
  let y = x + 1n;
  while (y * y <= T) { x = y; y = y + 1n; }
  return x;
}
const Cbig = (a, b) => {
  if (b < 0n || b > a) return 0n;
  let r = 1n;
  for (let i = 0n; i < b; i++) r = (r * (a - i)) / (i + 1n);
  return r;
};

function momentCandidates(k) {
  const K = BigInt(k);
  const C3 = (K * BigInt(k - 1) * BigInt(k - 2)) / 6n;
  if (((C3 + K - 1n) & 1n) === 0n) return null; // budget-0 (k=1 mod 4)
  const nb = (C3 + K - 2n) / 2n;
  const D = K * K - 5n * K + 8n;
  const A2 = (K * K * BigInt(k - 3) * BigInt(k - 3)) / 2n - 2n * BigInt(k - 2);
  const SmaxB = (6n * nb) / (K * BigInt(k - 3));
  const inv3 = (D % 3n === 1n) ? (2n * D + 1n) / 3n : (D + 1n) / 3n;
  const nD = nb % D;
  const n1D = (nD + 1n) % D;
  const tD = (2n * nD + 1n) % D;
  let NmodD = (2n * nD) % D;
  NmodD = (NmodD * n1D) % D;
  NmodD = (NmodD * tD) % D;
  NmodD = (NmodD * inv3) % D;
  const g = gcdBig(A2 % D, D);
  const out = [];
  if (NmodD % g !== 0n) return { nb, cands: out };
  const Dp = D / g;
  const Nfull = () => (2n * nb * (nb + 1n) * (2n * nb + 1n)) / 3n;
  if (Dp === 1n) {
    const N = Nfull();
    for (let S = 0n; S <= SmaxB; S++) {
      const sumsq = (N + A2 * S * S) / D;
      if ((sumsq & 1n) === (S & 1n)) out.push({ S: Number(S), sumsq });
      if (out.length > 4096) break;
    }
    return { nb, cands: out };
  }
  const ap = (A2 / g) % Dp;
  const inv = modInv(ap, Dp);
  const c = (((Dp - (NmodD / g) % Dp) % Dp) * inv) % Dp;
  const SmaxSq = SmaxB * SmaxB;
  if (c > SmaxSq) return { nb, cands: out };
  const J = (SmaxSq - c) / Dp;
  const N = Nfull();
  for (let j = 0n; j <= J; j++) {
    const T = c + j * Dp;
    const S = isqrtBig(T);
    if (S * S === T && S <= SmaxB) {
      const sumsq = (N + A2 * S * S) / D;
      if ((sumsq & 1n) === (S & 1n)) out.push({ S: Number(S), sumsq });
    }
  }
  return { nb, cands: out };
}

function q2FeasibleCubic(k, nB, S, sumsqBig) {
  const KB = BigInt(k);
  const B0 = (nB / 2n) * 2n + 1n;          // evens in [-n,n]
  const total = 2n * nB + 1n;
  const BOdd = total - B0;                 // odds in [-n,n]
  const su = (BigInt(S) * (KB * BigInt(k - 3) / 2n)) % 2n; // sum(u) mod 2 (BigInt!)
  const Smod = BigInt(((S % 2) + 2) % 2);
  const sqmod = ((sumsqBig % 2n) + 2n) % 2n;
  const delta = su === 0n ? 1n : 0n;       // [sum(u) even]
  // G(x) = 4x^3 - 6k x^2 + (3k^2-3k+8) x - 6(B0+delta)
  const b3 = 4n, b2 = -6n * KB, b1 = 3n * KB * KB - 3n * KB + 8n, b0 = -6n * (B0 + delta);
  const G = (x) => b3 * x * x * x + b2 * x * x + b1 * x + b0;
  // Critical points x± = k/2 ± sqrt(9k-24)/6 (G' roots). Exact integer
  // boundaries via the exact tests
  //   okLow(v)  ⟺ v <= x-  ⟺ 3k-6v >= 0 and (3k-6v)^2 >= 9k-24
  //   okHigh(v) ⟺ v >= x+  ⟺ 6v-3k >= 0 and (6v-3k)^2 >= 9k-24
  // (float estimate adjusted to an exact fixpoint by the while loops).
  // MONOTONE SEGMENTS (strictly, over the reals between integer endpoints):
  //   S1 = [0, xm]   with xm = floor(x-)   (G increasing)
  //   S2 = [xm2, xp2] with xm2 = ceil(x-), xp2 = floor(x+)  (G decreasing)
  //   S3 = [xp, k]   with xp = ceil(x+)     (G increasing)
  // Coverage of every integer in [0,k]: (xm,xm2) and (xp2,xp) contain no
  // integer (adjacent or equal by construction). A first version used
  // [floor(x-), ceil(x+)] as the middle segment — NOT monotone (found by
  // the k=4/k=8 cross-check vs the published O(k) scan: missed feasible
  // distributions at even S; fixed and re-validated on all 18 boards).
  const discI = BigInt(9 * k - 24);
  const okLow = (v) => { const t = 3n * KB - 6n * BigInt(v); return t >= 0n && t * t >= discI; };
  const okHigh = (v) => { const t = 6n * BigInt(v) - 3n * KB; return t >= 0n && t * t >= discI; };
  let xm = Math.min(k, Math.max(0, Math.floor(k / 2 - Math.sqrt(9 * k - 24) / 6)));
  while (xm > 0 && !okLow(xm)) xm--;          // estimate too large
  while (xm < k && okLow(xm + 1)) xm++;       // floor not yet reached
  let xp = Math.min(k, Math.max(0, Math.ceil(k / 2 + Math.sqrt(9 * k - 24) / 6)));
  while (xp < k && !okHigh(xp)) xp++;         // estimate too small
  while (xp > 0 && okHigh(xp - 1)) xp--;      // ceil not yet reached
  // okLow(xm) && !okLow(xm+1) => xm = floor(x-);  okHigh(xp) && !okHigh(xp-1) => xp = ceil(x+)
  const tLow = 3n * KB - 6n * BigInt(xm);
  const xmIsExact = tLow >= 0n && tLow * tLow === discI;   // xm = x- exactly
  const tHigh = 6n * BigInt(xp) - 3n * KB;
  const xpIsExact = tHigh >= 0n && tHigh * tHigh === discI; // xp = x+ exactly
  const xm2 = xmIsExact ? xm : xm + 1;   // ceil(x-)
  const xp2 = xpIsExact ? xp : xp - 1;   // floor(x+)
  if (xm2 > xp2) throw new Error(`middle segment empty: xm2=${xm2} xp2=${xp2} (impossible: x+ - x- > 1)`);
  const segs = [[0, xm], [xm2, xp2], [xp, k]];
  const roots = new Set();
  for (const [a0, b0i] of segs) {
    let a = a0, b = b0i;
    if (a > b) continue;
    let Ga = G(BigInt(a)), Gb = G(BigInt(b));
    if (Ga === 0n) roots.add(a);
    if (Gb === 0n && a !== b) roots.add(b);
    if (Ga === 0n || Gb === 0n || (Ga > 0n) === (Gb > 0n)) continue; // monotone: endpoint root is the only one
    while (b - a > 1) {
      const m = Math.floor((a + b) / 2);
      const Gm = G(BigInt(m));
      if (Gm === 0n) { roots.add(m); break; }
      if ((Gm > 0n) === (Ga > 0n)) { a = m; Ga = Gm; } else { b = m; Gb = Gm; }
    }
  }
  // verify every candidate root definitionally (full condition set)
  const feasible = [];
  for (const r of roots) {
    const c0b = BigInt(r), c1b = KB - c0b;
    if (c1b < 0n) continue;
    if (!(c1b % 2n === Smod && c1b % 2n === sqmod)) continue;
    if (!(c0b <= B0 && c1b <= BOdd)) continue;
    const tri0 = Cbig(c0b, 3n) + Cbig(c1b, 2n) * c0b;
    const want0 = (B0 - c0b) + delta;
    if (tri0 !== want0) continue;
    const tri1 = Cbig(c0b, 2n) * c1b + Cbig(c1b, 3n);
    const want1 = (BOdd - c1b) + (su === 1n ? 1n : 0n);
    if (tri1 === want1) feasible.push([r, Number(c1b)]);
  }
  return feasible;
}

const k = parseInt(process.argv[2], 10);
const mc = momentCandidates(k);
if (mc === null) { console.log(`RESULT: k=${k}: budget-0 board (k=1 mod 4) — not in scope`); process.exit(0); }
const { nb, cands } = mc;
const nB = nb;
console.log(`# hybrid_q2_cubic: k=${k} n=${nb} (budget-1)`);
console.log(`# moment S-candidates (S>=0): ${cands.map(c => `S=±${c.S} sumsq=${c.sumsq}`).join(', ') || 'NONE -> integrality kill'}`);
if (cands.length === 0) {
  console.log(`RESULT: k=${k}: KILLED by moment integrality`);
  process.exit(0);
}
let tot = 0;
for (const cand of cands) {
  const f = q2FeasibleCubic(k, nB, cand.S, BigInt(cand.sumsq));
  tot += f.length;
  console.log(`S=±${cand.S}: q=2 feasible distributions = ${f.length}${f.length ? ' e.g. c=' + JSON.stringify(f[0]) : ''}`);
}
console.log(tot === 0
  ? `RESULT: k=${k} n=${nb}: KILLED at q=2 (moment-constrained exact accounting, cubic root-finding)`
  : `RESULT: k=${k} n=${nb}: survives q=2 (${tot} feasible) — counting-feasible, NOT an existence claim`);
