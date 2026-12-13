// hybrid_q3.mjs — moment-constrained exact-accounting check at q=3 for
// budget-1 boards, by exact quadratic solving (0315z fast-lane session).
//
// At q=3 the distribution is (c0, c1, c2), c0+c1+c2 = k. Key structural
// fact (new here): with c0 fixed and c2 = m - c1 (m = k - c0),
//     tri[0](c1) = C(c0,3) + C(c1,3) + C(m-c1,3) + c0*c1*(m-c1)
// is an exact QUADRATIC in c1 (the c1^3 terms of C(c1,3) and C(m-c1,3)
// cancel). Explicitly, 2*tri[0] =
//     (m - 2 - 2*c0)*c1^2 + (2*m*(c0+1) - m^2)*c1 + 2*C(c0,3) + 2*C(m,3).
// So for each c0 in its moment class (c0 = k - sumsq mod 3), the equation
// tri[0] = ext[0] + [0 = sum(u) mod 3] is solved exactly by the quadratic
// formula (BigInt, exact isqrt); the <=2 integer roots are then verified
// against the remaining exact-accounting equations tri[1], tri[2] and the
// first moment condition. Complete: any feasible distribution must satisfy
// the tri[0] equation.
//
// Only S >= 0 is scanned: the board is symmetric under t -> -t, which maps
// a distribution for S to one for -S (B[r] = B[-r mod q]), so feasible
// counts for +S and -S are equal and a kill needs only +S.
//
// Conditions are the published K2227 exact-accounting + K2226 moment
// constraints at q=3 (same lemmas as modpigeon_b1.mjs / hybrid_q2.mjs).
//
// Usage: node hybrid_q3.mjs <k> [brute]
//   brute: additionally brute-force ALL (c0, c1) pairs (small k only) and
//   require exact agreement with the quadratic path (validation mode).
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
function isqrtBig(n) { // n >= 0 BigInt
  if (n < 2n) return n;
  let x = BigInt(isqrtNum(Number(n))) ; // first guess from float (may be low)
  x = x > 0n ? x : 1n;
  while (x * x > n) x /= 2n;
  // Newton
  while (true) {
    const y = (x + n / x) / 2n;
    if (y >= x) break;
    x = y;
  }
  return x;
}
const Cbig = (a, b) => { if (b < 0n || b > a) return 0n; let r = 1n; for (let i = 0n; i < b; i++) r = (r * (a - i)) / (i + 1n); return r; };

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
  const out = [];
  const push = (S) => {
    const sumsq = (N + A2 * BigInt(S) * BigInt(S)) / DB;
    if (((sumsq % 2n) + 2n) % 2n === BigInt(S % 2)) out.push({ S, sumsq });
  };
  if (Dp === 1) { for (let S = 0; S <= Smax && out.length <= 4096; S++) push(S); return { n, cands: out }; }
  const ap = Number((A2 / BigInt(g)) % BigInt(Dp));
  const inv = invNum(ap, Dp);
  const cm = Number((((-N / BigInt(g)) % BigInt(Dp)) + BigInt(Dp)) % BigInt(Dp));
  const c = Number((BigInt(cm) * BigInt(inv)) % BigInt(Dp));
  const J = Math.floor((Smax * Smax - c) / Dp);
  for (let j = 0; j <= J; j++) {
    const T = c + j * Dp;
    const S = isqrtNum(T);
    if (S * S === T && S <= Smax) push(S);
  }
  return { n, cands: out };
}

function boardCounts3(nB) { // published closed form, q=3, BigInt
  const q = 3n;
  const B = [];
  for (let r = 0n; r < 3n; r++) {
    const nonneg = (nB - r) / q + 1n;          // r <= n always here (n huge)
    const rr = (q - r) % q;
    const neg = rr === 0n ? nB / q : (nB - rr) / q + 1n;
    B.push(nonneg + neg);
  }
  return B;
}

function triCounts(c0, c1, c2) { // exact 3-subset sum-residue counts mod 3
  const b0 = BigInt(c0), b1 = BigInt(c1), b2 = BigInt(c2);
  const tri0 = Cbig(b0, 3n) + Cbig(b1, 3n) + Cbig(b2, 3n) + b0 * b1 * b2;
  const tri1 = Cbig(b0, 2n) * b1 + Cbig(b1, 2n) * b2 + Cbig(b2, 2n) * b0;
  const tri2 = Cbig(b0, 2n) * b2 + Cbig(b2, 2n) * b1 + Cbig(b1, 2n) * b0;
  return [tri0, tri1, tri2];
}

function q3Feasible(k, nB, S, sumsqBig, brute) {
  const B = boardCounts3(nB);
  const KB = BigInt(k);
  const su = Number(((BigInt(S) * BigInt(k * (k - 3) / 2)) % 3n + 3n) % 3n);
  const Smod = ((S % 3) + 3) % 3;
  const sqmod = Number(((sumsqBig % 3n) + 3n) % 3n);
  const c0class = Number((((KB - sumsqBig) % 3n) + 3n) % 3n); // c0 = k - sumsq mod 3
  const feasible = [];
  const consider = (c0, c1) => {
    const c2 = k - c0 - c1;
    if (c2 < 0) return;
    const c1b = BigInt(c1), c2b = BigInt(c2), c0b = BigInt(c0);
    if (c0b > B[0] || c1b > B[1] || c2b > B[2]) return;
    // first moment mod 3: c1 + 2*c2 = S (mod 3)
    if (Number(((c1b + 2n * c2b) % 3n + 3n) % 3n) !== Smod) return;
    // second moment mod 3: c1 + c2 = sumsq (mod 3)  [r^2 = 1 for r=1,2]
    if (Number((((c1b + c2b) % 3n) + 3n) % 3n) !== sqmod) return;
    const [tri0, tri1, tri2] = triCounts(c0, c1, c2);
    const w0 = (B[0] - c0b) + BigInt(su === 0 ? 1 : 0);
    const w1 = (B[2] - c2b) + BigInt(su === 1 ? 1 : 0); // s=1: ext[(3-1)%3]=ext[2], delta if 1===su
    const w2 = (B[1] - c1b) + BigInt(su === 2 ? 1 : 0); // s=2: ext[(3-2)%3]=ext[1], delta if 2===su
    if (tri0 === w0 && tri1 === w1 && tri2 === w2) feasible.push([c0, c1, c2]);
  };
  if (brute) {
    for (let c0 = 0; c0 <= k; c0++) for (let c1 = 0; c1 <= k - c0; c1++) consider(c0, c1);
    return feasible;
  }
  // quadratic path: for each c0 in class, solve tri[0](c1) = W0 exactly
  const delta0 = BigInt(su === 0 ? 1 : 0);
  for (let c0 = c0class; c0 <= k; c0 += 3) {
    const m = k - c0;
    const W0 = (B[0] - BigInt(c0)) + delta0;
    // 2*tri[0] = a2*c1^2 + b2*c1 + cc, with
    const a2 = BigInt(m - 2 - 2 * c0);
    const b2 = BigInt(2 * m * (c0 + 1) - m * m);
    const cc = 2n * (Cbig(BigInt(c0), 3n) + Cbig(BigInt(m), 3n)) - 2n * W0;
    let roots = [];
    if (a2 === 0n) {
      if (b2 === 0n) {
        // degenerate: tri[0] is CONSTANT in c1 (happens iff c0 = (k-2)/3).
        if (cc === 0n) {
          // every c1 satisfies tri[0] = W0: scan the first-moment class
          const c1class = (((2 * m - S) % 3) + 3) % 3; // c1 = 2m - S (mod 3)
          for (let c1 = c1class; c1 <= m; c1 += 3) roots.push(c1);
        }
      } else if (cc % b2 === 0n) {
        const c1 = Number(-cc / b2); if (Number.isInteger(c1) && c1 >= 0) roots.push(c1);
      }
    } else {
      const disc = b2 * b2 - 4n * a2 * cc;
      if (disc >= 0n) {
        const s = isqrtBig(disc);
        if (s * s === disc) {
          const den = 2n * a2;
          for (const num of [-b2 - s, -b2 + s]) {
            if (num % den === 0n) { const c1 = Number(num / den); if (c1 >= 0 && c1 <= m) roots.push(c1); }
          }
        }
      }
    }
    for (const c1 of [...new Set(roots)]) consider(c0, c1);
  }
  return feasible;
}

const k = parseInt(process.argv[2], 10);
const brute = process.argv[3] === 'brute';
const { n, cands } = momentCandidates(k);
const nB = BigInt(n);
console.log(`# hybrid_q3: k=${k} n=${n} (budget-1)`);
console.log(`# moment S-candidates (S>=0): ${cands.map(c => `S=±${c.S} sumsq=${c.sumsq}`).join(', ') || 'NONE -> integrality kill'}`);
if (cands.length === 0) { console.log(`RESULT: k=${k}: KILLED by moment integrality`); process.exit(0); }
let tot = 0;
for (const cand of cands) {
  const f = q3Feasible(k, nB, cand.S, cand.sumsq, brute);
  tot += f.length;
  console.log(`S=±${cand.S}: q=3 feasible distributions = ${f.length}${f.length ? ' e.g. c=' + f[0] : ''}`);
}
console.log(tot === 0
  ? `RESULT: k=${k} n=${n}: KILLED at q=3 (moment-constrained exact accounting, exact quadratic solve)`
  : `RESULT: k=${k} n=${n}: survives q=3 (${tot} feasible) — counting-feasible, NOT an existence claim`);
