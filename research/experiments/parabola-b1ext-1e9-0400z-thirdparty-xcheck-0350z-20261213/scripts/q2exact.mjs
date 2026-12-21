// q2exact.mjs — SECOND implementation of the q=2 exact-accounting test
// (0330z session): same complete enumeration as q2exact.py but in JS with
// BigInt arithmetic (structurally different arithmetic path; the published
// modpigeon_b1.mjs OOMs at k ~ 10^6 because of per-count Uint8Array DP
// allocations, so this direct O(k/2) BigInt scan replaces it).
//   tri[0] = C(c0,3) + c0*C(c1,2)   tri[1] = C(c1,3) + C(c0,2)*c1
//   tri[s] = ext[(2-s)%2] + [s == su mod 2]
// Usage: node q2exact.mjs <k> <n> <S> <sq>
'use strict';

function Cbig(a, b) {
  if (a < b) return 0n;
  let r = 1n;
  for (let i = 0n; i < b; i++) r = r * (a - i) / (i + 1n);
  return r;
}
function bcount(n, q, r) {   // BigInt version (n > 2^53)
  q = BigInt(q); r = BigInt(r);
  const nonneg = (n - r) / q + 1n;
  const rr = (q - r) % q;
  const neg = rr === 0n ? n / q : (n - rr) / q + 1n;
  return nonneg + neg;
}

const [kS, nS, SS, sqS] = process.argv.slice(2);
const k = parseInt(kS, 10), S = parseInt(SS, 10);
const n = BigInt(nS);   // n ~ 8e18 > 2^53: must be BigInt end-to-end
const B = [bcount(n, 2, 0n), bcount(n, 2, 1n)];
const C3k = Cbig(BigInt(k), 3n);
if (B[0] + B[1] - BigInt(k) !== C3k - 1n) { console.log('NOT budget-1'); process.exit(1); }
const Smod = ((S % 2) + 2) % 2;
const sqMod = Number(((BigInt(sqS) % 2n) + 2n) % 2n);
const su = Number(((BigInt(S) * BigInt(k * (k - 3) / 2)) % 2n + 2n) % 2n);
console.log(`# q2exact.mjs: k=${k} n=${n.toString()} S=${S} B=[${B[0].toString()},${B[1].toString()}] Smod=${Smod} sqMod=${sqMod} su=${su}`);
if (Smod !== sqMod) {
  console.log(`RESULT: k=${k}: KILLED at q=2 (moment congruences inconsistent)`);
  process.exit(0);
}
const d0 = su === 0 ? 1n : 0n, d1 = su === 1 ? 1n : 0n;
let found = 0;
const t0 = Date.now();
for (let c1 = Smod; c1 <= k; c1 += 2) {
  const c0 = k - c1;
  const C0 = BigInt(c0), C1 = BigInt(c1);
  const tri0 = Cbig(C0, 3n) + C0 * Cbig(C1, 2n);
  const tri1 = Cbig(C1, 3n) + Cbig(C0, 2n) * C1;
  if (tri0 === B[0] - C0 + d0 && tri1 === B[1] - C1 + d1) {
    found++;
    console.log(`FEASIBLE c=(${c0},${c1})`);
  }
}
console.log(`RESULT: k=${k} q=2 exact-accounting feasible distributions = ${found} `
  + (found === 0 ? '-> KILLED at q=2' : '-> survives q=2')
  + ` [${((Date.now() - t0) / 1000).toFixed(1)}s]`);
