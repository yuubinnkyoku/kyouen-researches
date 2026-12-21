// q3exact.mjs — exact-accounting system at q=3 solved by full enumeration of
// the residue-count triple (c0,c1,c2), 0330z session.
//
// For a budget-1 board (k, n) and a moment candidate (S, sq) (S >= 0; +-S
// give the same sq), any saturated k-set T must have a residue distribution
// c = (c0,c1,c2) mod 3 (c0+c1+c2 = k) satisfying:
//   moment:  c1 + 2*c2 = S   (mod 3)
//            c1 +   c2 = sq  (mod 3)
//   exact accounting (integer equations, all values < 2^53 so JS Numbers
//   are exact for k up to ~10^6 here):
//     tri[s] = ext[(3-s)%3] + [s === su mod 3]   for s = 0,1,2
//       tri[0] = C(c0,3) + c0*c1*c2 + C(c1,3) + C(c2,3)
//       tri[1] = C(c0,2)*c1 + c0*C(c2,2) + C(c1,2)*c2
//       tri[2] = C(c0,2)*c2 + c0*C(c1,2) + c1*C(c2,2)
//       ext[r] = B[r] - c[r],  B[r] = #{p in [-n,n] : p = r mod 3}
//       su = S*k(k-3)/2 mod 3
// The two moment congruences pin (c1 mod 3, c2 mod 3), cutting the
// triangular domain to ~1/9. If NO (c0,c1,c2) satisfies everything,
// the board is KILLED at q=3 (paper lemma K2227 + complete enumeration).
//
// Usage: node q3exact.mjs <k> <n> <S> <sq>
'use strict';

function C(a, b) {
  if (b < 0 || b > a) return 0;
  let r = 1;
  for (let i = 0; i < b; i++) r = r * (a - i) / (i + 1);
  return Math.round(r);
}
function boardCounts(n, q, r) {
  // #{p in [-n,n] : p = r mod q}
  const nonneg = Math.floor((n - r) / q) + 1;
  const rr = (q - r) % q;
  const neg = rr === 0 ? Math.floor(n / q) : Math.floor((n - rr) / q) + 1;
  return nonneg + neg;
}

const [kS, nS, SS, sqS] = process.argv.slice(2);
const k = parseInt(kS, 10), n = parseInt(nS, 10), S = parseInt(SS, 10), sq = BigInt(sqS);
const B = [boardCounts(n, 3, 0), boardCounts(n, 3, 1), boardCounts(n, 3, 2)];
const total = B[0] + B[1] + B[2];
if (total - k !== C(k, 3) - 1) { console.log('NOT budget-1'); process.exit(1); }
const Smod = ((S % 3) + 3) % 3;
const sqMod = Number(((sq % 3n) + 3n) % 3n);
const suMod = Number(((BigInt(S) * BigInt(k * (k - 3) / 2)) % 3n + 3n) % 3n);
console.log(`# q3exact: k=${k} n=${n} S=${S} sq=${sq} B=[${B}] Smod=${Smod} sqMod=${sqMod} suMod=${suMod}`);
// moment congruences: c1 + 2c2 = Smod, c1 + c2 = sqMod (mod 3)
// -> c2 = Smod - sqMod, c1 = sqMod - c2 (mod 3)
const r2 = (((Smod - sqMod) % 3) + 3) % 3;
const r1 = (((sqMod - r2) % 3) + 3) % 3;
console.log(`# c1 = ${r1} (mod 3), c2 = ${r2} (mod 3)`);
let found = 0;
const t0 = Date.now();
for (let c2 = r2; c2 <= k; c2 += 3) {
  const maxc1 = k - c2;
  for (let c1 = r1; c1 <= maxc1; c1 += 3) {
    const c0 = k - c1 - c2;
    // tri[1] and tri[2] (tri[0] follows from the sum identity)
    const tri1 = C(c0, 2) * c1 + c0 * C(c2, 2) + C(c1, 2) * c2;
    const want1 = B[2] - c2 + (1 === suMod ? 1 : 0);
    if (tri1 !== want1) continue;
    const tri2 = C(c0, 2) * c2 + c0 * C(c1, 2) + c1 * C(c2, 2);
    const want2 = B[1] - c1 + (2 === suMod ? 1 : 0);
    if (tri2 !== want2) continue;
    // verify tri[0] too (sum identity should make it automatic; check anyway)
    const tri0 = C(c0, 3) + c0 * c1 * c2 + C(c1, 3) + C(c2, 3);
    const want0 = B[0] - c0 + (0 === suMod ? 1 : 0);
    if (tri0 !== want0) { console.log(`INCONSISTENT c=(${c0},${c1},${c2})`); process.exit(1); }
    found++;
    console.log(`FEASIBLE c=(${c0},${c1},${c2})`);
  }
}
console.log(`RESULT: k=${k} q=3 exact-accounting feasible distributions = ${found} ` +
  (found === 0 ? '-> KILLED at q=3' : '-> survives q=3') + ` [${((Date.now() - t0) / 1000).toFixed(1)}s]`);
