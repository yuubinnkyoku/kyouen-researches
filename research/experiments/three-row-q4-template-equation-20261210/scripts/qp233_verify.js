// qp233_verify.js: independent machine verification of theorem QP233.
//
// Theorem QP233 (paper proof, K2106 amend 2): for the (2,3,3) family the
// per-span count of active classes with taxonomy profile (kA,kB,kC)=(1,1,3)
// is, aggregated over the three row keys,
//   N(1,1,3)(s) = 3 * N_key(s),   N_key(s) =
//     s = 2k   : 8k^2 - 8k + 3        (= 2s^2 - 4s + 3)
//     s = 2k+1 : 8k^2 + 2k            (= 2s^2 - 3s + 1 = (s-1)(2s-1))
//
// Proof structure (see K2106 amend 2): by lemma L233 (kC=3 forces the two
// 3-rows to share the same column set X; pair-sum-set injectivity), a
// (1,1,3) class is a semi-diagonal configuration (2row {u,v}, X, X) with
// u+v in P(X), normalized so the union spans [0,s]. By the K2106 activity
// theorem (kA+kB>=1 and kC>=2 => active) every such configuration is active,
// and the per-key count is independent of which row hosts the 2-row (pure
// column-data relabeling). Four disjoint exhaustive cases on membership of
// the endpoints 0 and s:
//   (i)   0 in X and s in X:  X = {0,x,s}, x in [1,s-1];
//         2row {u,v} anywhere in [0,s] with u+v in {x, s, x+s}.
//         T1 = sum_x [floor((x+1)/2) + floor((s+1)/2)
//                     + (floor((x+s-1)/2) - x + 1)]
//   (ii)  0 in X, s not in X: X = {0,a,b}, 1<=a<b<=s-1, 2row = {a+b-s, s},
//         needs a+b >= s.                 T2 = #{(a,b): a+b >= s}
//   (iii) s in X, 0 not in X: X = {a,b,s}, 1<=a<b<=s-1, 2row = {0, a+b},
//         needs a+b <= s.                 T3 = #{(a,b): a+b <= s}
//   (iv)  neither endpoint in X: X a 3-subset of [1,s-1] containing a pair
//         with sum s, 2row = {0,s}.       T4 = floor((s-1)/2)*(s-3)
// Closed forms (sums of floor functions):
//   T1(2k) = 4k^2-k,  T1(2k+1) = 4k^2+4k;  T2+T3 = C(s-1,2)+floor((s-1)/2);
//   N_key(2k)   = T1 + (T2+T3) + T4 = 8k^2-8k+3
//   N_key(2k+1) = T1 + (T2+T3) + T4 = 8k^2+2k
//
// This script verifies, for s = 2..SMAX (default 40):
//   (a) DIRECT: brute-force count of normalized ({u,v}, X) with
//       u+v in P(X) and union = [0,s]  (the definition; independent of the
//       case analysis),
//   (b) CASES: T1+T2+T3+T4 implemented per the case analysis,
//   (c) CLOSED: the quasi-polynomial,
//   (d) PUB: the 13 published machine points s=2..14 from the m-based
//       full enumeration (b233_taxonomy_4_15.log).
// All four must agree for every s.

'use strict';

function directCount(s) {
  // enumerate 2-subsets and 3-subsets of [0,s]
  let n = 0;
  for (let u = 0; u <= s; u++) for (let v = u + 1; v <= s; v++) {
    for (let a = 0; a <= s; a++) for (let b = a + 1; b <= s; b++) for (let c = b + 1; c <= s; c++) {
      const X = [a, b, c];
      // union must span [0,s] exactly (min 0, max s)
      const mn = Math.min(u, v, a, c), mx = Math.max(v, c);
      if (mn !== 0 || mx !== s) continue;
      // pair-sum set of X
      const P = new Set([a + b, a + c, b + c]);
      if (P.has(u + v)) n++;
    }
  }
  return n;
}

function caseCount(s) {
  // (i)
  let T1 = 0;
  for (let x = 1; x <= s - 1; x++) {
    T1 += Math.floor((x + 1) / 2) + Math.floor((s + 1) / 2)
        + (Math.floor((x + s - 1) / 2) - x + 1);
  }
  // (ii)+(iii)
  let T2 = 0, T3 = 0;
  for (let a = 1; a <= s - 1; a++) for (let b = a + 1; b <= s - 1; b++) {
    if (a + b >= s) T2++;
    if (a + b <= s) T3++;
  }
  // (iv): pairs (a, s-a), a in [1, floor((s-1)/2)], third element free in [1,s-1]\{a,s-a}
  const T4 = Math.floor((s - 1) / 2) * (s - 3);
  return { T1, T2, T3, T4, tot: T1 + T2 + T3 + Math.max(0, T4) };
}

function closedForm(s) {
  if (s % 2 === 0) { const k = s / 2; return 8 * k * k - 8 * k + 3; }
  const k = (s - 1) / 2; return 8 * k * k + 2 * k;
}

function main() {
  const SMAX = parseInt(process.env.SMAX || '40', 10);
  const PUB = [9, 30, 57, 108, 153, 234, 297, 408, 489, 630, 729, 900, 1017]; // s=2..14, x3 keys
  let viol = 0;
  const rows = [];
  for (let s = 2; s <= SMAX; s++) {
    const d = directCount(s);
    const c = caseCount(s);
    const f = closedForm(s);
    const ok = d === c.tot && d === f;
    if (!ok) viol++;
    let pubOk = true;
    if (s <= 14) pubOk = 3 * d === PUB[s - 2];
    if (!pubOk) viol++;
    rows.push({ s, direct: d, cases: c.tot, closed: f, pub: s <= 14 ? 3 * d : null, ok, pubOk });
  }
  for (const r of rows) {
    console.log('s=' + r.s + ' direct=' + r.direct + ' cases=' + r.cases + ' closed=' + r.closed +
      (r.pub !== null ? ' pub3x=' + r.pub : '') + (r.ok && r.pubOk ? ' OK' : ' VIOL'));
  }
  // also print the case decomposition for the record
  console.log('# case decomposition s=2..14:');
  for (let s = 2; s <= 14; s++) {
    const c = caseCount(s);
    console.log('# s=' + s + ' T1=' + c.T1 + ' T2=' + c.T2 + ' T3=' + c.T3 + ' T4=' + c.T4 + ' sum=' + c.tot + ' closed=' + closedForm(s));
  }
  console.log(viol === 0 ? 'QP233 VERIFY ALL PASS (direct = cases = closed = 3x pub, s=2..' + SMAX + ')' : 'VIOL ' + viol);
}

main();
