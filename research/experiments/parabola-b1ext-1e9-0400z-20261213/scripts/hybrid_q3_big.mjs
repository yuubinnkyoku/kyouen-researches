// hybrid_q3_big.mjs — BigInt port of hybrid_q3.mjs (q=3 moment-constrained
// exact-accounting by exact quadratic solving) for LARGE k
// (0400z long-term lane session, 2026-12-13).
//
// The published hybrid_q3.mjs (0315z kit, sha256 0cc83a38...) computes
//   D = k*k - 5*k + 8,  k*(k-3)/2,  and b2 = 2*m*(c0+1) - m*m
// in JS Number, which lose exactness around k ~ 6e7-9.5e7. This port keeps
// the identical mathematical content and control flow but carries those in
// BigInt (moment candidates via the same BigInt congruence method as
// b1fast_scan_bigint.mjs / hybrid_q2_cubic.mjs). The c0 loop remains O(k/3)
// with early discriminant rejection; validated against the published
// implementation on all 18 known boards + fuzz + brute regression.
//
// Usage: node hybrid_q3_big.mjs <k> [brute]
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
function isqrtBig(n) { // n >= 0 BigInt, exact
  if (n < 2n) return n;
  let x = BigInt(Math.floor(Math.sqrt(Number(n)))); // float seed (may be off; fixed below)
  if (x < 1n) x = 1n;
  while (x * x > n) x /= 2n;
  while (true) { // Newton from below, monotone convergence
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

function boardCounts3(nB) { // q=3, BigInt
  const B = [];
  for (let r = 0n; r < 3n; r++) {
    const nonneg = (nB - r) / 3n + 1n;
    const rr = (3n - r) % 3n;
    const neg = rr === 0n ? nB / 3n : (nB - rr) / 3n + 1n;
    B.push(nonneg + neg);
  }
  return B;
}

function triCounts(c0, c1, c2) {
  const b0 = BigInt(c0), b1 = BigInt(c1), b2 = BigInt(c2);
  const tri0 = Cbig(b0, 3n) + Cbig(b1, 3n) + Cbig(b2, 3n) + b0 * b1 * b2;
  const tri1 = Cbig(b0, 2n) * b1 + Cbig(b1, 2n) * b2 + Cbig(b2, 2n) * b0;
  const tri2 = Cbig(b0, 2n) * b2 + Cbig(b2, 2n) * b1 + Cbig(b1, 2n) * b0;
  return [tri0, tri1, tri2];
}

function q3Feasible(k, nB, S, sumsqBig, brute) {
  const B = boardCounts3(nB);
  const KB = BigInt(k);
  const su = Number(((BigInt(S) * (KB * BigInt(k - 3) / 2n)) % 3n + 3n) % 3n); // BigInt (published: Number)
  const Smod = ((S % 3) + 3) % 3;
  const sqmod = Number(((sumsqBig % 3n) + 3n) % 3n);
  const c0class = Number((((KB - sumsqBig) % 3n) + 3n) % 3n);
  const feasible = [];
  const consider = (c0, c1) => {
    const c2 = k - c0 - c1;
    if (c2 < 0) return;
    const c1b = BigInt(c1), c2b = BigInt(c2), c0b = BigInt(c0);
    if (c0b > B[0] || c1b > B[1] || c2b > B[2]) return;
    if (Number(((c1b + 2n * c2b) % 3n + 3n) % 3n) !== Smod) return;
    if (Number((((c1b + c2b) % 3n) + 3n) % 3n) !== sqmod) return;
    const [tri0, tri1, tri2] = triCounts(c0, c1, c2);
    const w0 = (B[0] - c0b) + BigInt(su === 0 ? 1 : 0);
    const w1 = (B[2] - c2b) + BigInt(su === 1 ? 1 : 0);
    const w2 = (B[1] - c1b) + BigInt(su === 2 ? 1 : 0);
    if (tri0 === w0 && tri1 === w1 && tri2 === w2) feasible.push([c0, c1, c2]);
  };
  if (brute) {
    for (let c0 = 0; c0 <= k; c0++) for (let c1 = 0; c1 <= k - c0; c1++) consider(c0, c1);
    return feasible;
  }
  const delta0 = BigInt(su === 0 ? 1 : 0);
  for (let c0 = c0class; c0 <= k; c0 += 3) {
    const m = k - c0;
    const W0 = (B[0] - BigInt(c0)) + delta0;
    const a2 = BigInt(m - 2 - 2 * c0);
    // b2 = 2*m*(c0+1) - m^2 in BigInt (published computes it in Number:
    // loses exactness for k >~ 6e7)
    const b2 = 2n * BigInt(m) * BigInt(c0 + 1) - BigInt(m) * BigInt(m);
    const cc = 2n * (Cbig(BigInt(c0), 3n) + Cbig(BigInt(m), 3n)) - 2n * W0;
    let roots = [];
    if (a2 === 0n) {
      if (b2 === 0n) {
        if (cc === 0n) {
          const c1class = (((2 * m - S) % 3) + 3) % 3;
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
const mc = momentCandidates(k);
if (mc === null) { console.log(`RESULT: k=${k}: budget-0 board (k=1 mod 4) — not in scope`); process.exit(0); }
const { nb, cands } = mc;
const nB = nb;
console.log(`# hybrid_q3_big: k=${k} n=${nb} (budget-1)`);
console.log(`# moment S-candidates (S>=0): ${cands.map(c => `S=±${c.S} sumsq=${c.sumsq}`).join(', ') || 'NONE -> integrality kill'}`);
if (cands.length === 0) { console.log(`RESULT: k=${k}: KILLED by moment integrality`); process.exit(0); }
let tot = 0;
for (const cand of cands) {
  const f = q3Feasible(k, nB, cand.S, BigInt(cand.sumsq), brute);
  tot += f.length;
  console.log(`S=±${cand.S}: q=3 feasible distributions = ${f.length}${f.length ? ' e.g. c=' + JSON.stringify(f[0]) : ''}`);
}
console.log(tot === 0
  ? `RESULT: k=${k} n=${nb}: KILLED at q=3 (moment-constrained exact accounting, exact quadratic solve)`
  : `RESULT: k=${k} n=${nb}: survives q=3 (${tot} feasible) — counting-feasible, NOT an existence claim`);
