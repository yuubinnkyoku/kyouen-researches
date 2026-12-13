// moment_scan.mjs — universal scan of the second-moment integrality condition at
// budget-0 boards of the parabola zero-sum board [-n, n].
//
// Lemma (moment method, paper proof): if T (|T| = k) is saturated on board
// [-n, n] with exterior count exactly C(k,3) (budget 0, i.e.
// 2n+1-k = C(k,3)), then saturation forces a bijection between exterior points
// and 3-subsets of T (each exterior p needs a triple with sum EXACTLY -p;
// distinct points need distinct triples; counts are equal). Hence the multiset
// of triple sums equals the multiset {-p : p exterior} = board \ (-T).
//   1st moment: C(k-1,2) * S = S  =>  S = sum(T) = 0   (k >= 4)
//   2nd moment: (k-2)(k-3)/2 * sum(t^2) = sum_{p in board} p^2 - sum(t^2)
//     => sum(t^2) = 2n(n+1)(2n+1) / (3((k-2)(k-3)+2)) = 4*(1^2+..+n^2)/D,
//        D = (k-2)(k-3)+2.
// If the RHS is not an integer, NO saturated k-set exists at that board
// (unconditional impossibility, paper proof).
//
// Budget-0 boards exist iff C(k,3)+k-1 is even, i.e. k = 1 (mod 4)
// (k >= 5). n0(k) = (C(k,3)+k-1)/2.
// This scan checks integrality for all k = 1 (mod 4), 5 <= k <= KMAX (BigInt,
// exact), and reports exceptions (where the paper argument does NOT kill).
//
// Usage: node moment_scan.mjs [KMAX]
import { readFileSync } from 'node:fs';

const KMAX = parseInt(process.argv[2] || '1000000', 10);

function big(x) { return BigInt(x); }
const C3 = (k) => k * (k - 1n) * (k - 2n) / 6n;

let checked = 0;
const exceptions = [];
let firstKill = null;
const gcd = (a, b) => { while (b) { [a, b] = [b, a % b]; } return a; };

for (let kj = 5; kj <= KMAX; kj += 4) {
  const k = big(kj);
  const num2n = C3(k) + k - 1n;
  if (num2n % 2n !== 0n) { console.error(`k=${kj}: C(k,3)+k-1 odd, no budget-0 board (unexpected)`); continue; }
  const n = num2n / 2n;
  const D = (k - 2n) * (k - 3n) + 2n;
  const denom = 3n * D;
  const numer = 2n * n * (n + 1n) * (2n * n + 1n);
  checked++;
  if (numer % denom === 0n) {
    exceptions.push({ k: kj, n: n.toString(), sumsq: (numer / denom).toString() });
  } else if (firstKill === null) {
    firstKill = kj;
  }
}
console.log(`# budget-0 integrality scan: k ≡ 1 (mod 4), 5 <= k <= ${KMAX}`);
console.log(`# boards checked: ${checked}`);
console.log(`# integer (paper argument does NOT kill): ${exceptions.length}`);
for (const e of exceptions.slice(0, 50)) console.log(`  k=${e.k} n=${e.n} sumsq=${e.sumsq} (feasible-by-this-argument-only)`);
if (exceptions.length > 50) console.log(`  ... and ${exceptions.length - 50} more`);
console.log(`# non-integer (killed by paper proof): ${checked - exceptions.length} (first at k=${firstKill})`);
