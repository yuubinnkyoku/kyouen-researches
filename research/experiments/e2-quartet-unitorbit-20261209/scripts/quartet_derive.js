// quartet_derive.js — K1953 kit: constructive quartet structure theorem (reduced
// coordinates) + unit-orbit infinite families + pullback quartet, with an independent
// second-implementation cross-check of the K1952 quartet master kit (commit 346064e1).
// K1952 (parallel session) already published the master identity
// 18*p1q1*p2q2 - s1^2*s2^2 = 9*G1^2, the tau parameter formulas, the Pell(10) family
// theorem and the 7-hit census scan. NEW in this kit (not in K1952):
//   (i)   Theorem A constructive direction as a UNIVERSAL proof: Q => shared integer h1
//         (unconditional identity), equal spans, 5-point circle, crossed pos spans —
//         this closes K1952's open problem "span equality for non-family solutions
//         (Q1/Q2 machine-verified only)": span equality is now proved for EVERY
//         quartet, family or not.
//   (ii)  Integrality lemmas L1 (Q mod 3 => 3|d1d2) and L2 (Q mod 8 => at least one
//         OO-type branch; EO+EO / EO+OE / OE+OE pairs die mod 8).
//   (iii) Theorem C unit-orbit families for the non-family centers neg(53,41),
//         neg(65,41): infinite quartet partners with a mod-9 orbit proof that
//         gcd(d3,n3)=1 for ALL k — proves the K1952 conjecture "each pair-2 branch
//         carries an infinite solution family" for both non-family centers.
//   (iv)  Pullback quartet: the pos-pos same-w collision w=8953896 (unexplained by
//         K1952) is the Phi-image of quartet neg(548,325) x neg(221425,141121);
//         ALL SIX observed same-w min-row collisions are now quartets.
// CROSS-CHECK of K1952 (independent second implementation): the 7-hit scan, the
// Pell(10) family closed forms, and the K1952 beyond-box predictions n=5, n=6
// (neg(1973314045,1025124517), span 4894817618) are re-derived and confirmed.
//
// MAIN THEOREM (hand-derived; every instance machine-verified below):
//   For two neg branches A_i = neg(p_i,q_i) with reduced tau-fractions
//   tau(A_i) = -n_i/d_i  (n_i = |p_i-q_i|/g, d_i = (p_i+q_i)/g, g = gcd),
//   define the branch Pell constants  a_i = d_i^2 - 9 n_i^2,  b_i = d_i^2 - n_i^2.
//   QUARTET CONDITION:   Q(A1,A2):  a1*d2^2 - 9*b1*n2^2 = 72
//   (equivalently a2*d1^2 - 9*b2*n1^2 = 72; equivalently the symmetric form).
//   Q is the exact algebraic condition for a same-w, shared-height circle collision:
//     P1 = (-d1*d2/3, d1*n2) on A1,  P2 = (-d1*d2/3, n1*d2) on A2,
//   both reconstruct to the SAME integer heights (h1,h2) [shared-h1 identity],
//   hence the same span; the circle (0,0),(1,h1),(2,h2),(3,r1),(3,r2) has FIVE
//   integer points. The monomial images (K1948 S3/S5)
//     R1 = (n1*n2, -n1*d2) on B1 = Phi(A1),  R2 = (n1*n2, -d1*n2) on B2 = Phi(A2)
//   collide at the same w' = n1*n2 with crossed spans |r(R1)| = r(P2), |r(R2)| = r(P1).
//   Integrality corollaries: Q mod 3 forces 3 | d1*d2 (w integral); Q mod 8 forces
//   at least one branch of OO type (n,d both odd <=> p,q of opposite parity), which
//   forces h1 integral; t_i = n_i*(d_j - n_j) are automatic positive integers.
//
// SECTIONS vs K1952 (parallel-published master kit, commit 346064e1):
//   D1. Exhaustive a-priori scan over all C(49,2)=1176 census neg pairs: Q holds for
//       exactly 7 pairs — independently REPRODUCES the K1952 S6 complete scan
//       (their 2352 ordered pairs = our 1176 unordered pairs, same 7 hits).
//   D2. neg(5,4) x Pell(10) INFINITE FAMILY: Q(neg(5,4), A) <=> the reduced (n,d) of A
//       solves d^2 - 10 n^2 = 1 — the K1952 S7 Pell family theorem in reduced
//       coordinates (their s^2-10t^2=4 with s=2d, t=2n). Family branches
//       neg(d+n, d-n) for every Pell(10) solution (d odd, n even always): in-census
//       members neg(25,13), neg(949,493), neg(36037,18721), neg(1368457,710905)
//       (+ trivial neg(1,1)). Closed forms: w = -3(p+q)/2, r1 = 9(p-q)/2,
//       r2 = (p+q)/2, h1 = (3p-5q)/2, h2 = 3p-q, span = 3p-q = 2(d+2n).
//       Census-confirmed: the min-span rows of all 4 family branches AND of their
//       Phi-images pos(37,1), pos(1405,37), pos(53353,1405), pos(2026009,53353) are
//       EXACTLY the quartet points (8 rows). k=5,6 members verified out-of-census
//       and matched against the K1952 published predictions: k=5
//       neg(51965329,26995669) span 128900318, k=6 neg(1973314045,1025124517)
//       span 4894817618 (both CONFIRMED).
//   D3. NEW: the unexplained pos-pos same-w collision w=8953896 (pos(257,34) vs
//       pos(301729,60817)) is the Phi-image of the quartet
//       neg(548,325) x neg(221425,141121) (neither neg branch is in the census; their
//       collision w = -52750443 is outside the box). Hence ALL SIX observed same-w
//       min-row collisions of the K1947 census are quartets (K1952 explained 5).
//   D4. NEW: unit-orbit infinitude for Q1/Q2: the fundamental unit of
//       x^2 - D(A1) y^2 = 1 (D = a1*b1) generates new quartet partners of A1, with a
//       mod-9 orbit proof that gcd(d3,n3)=1 for ALL k. k=1 partners constructed
//       and fully verified (shared spans ~10^72 for Q1, ~10^126 for Q2); k=2,3 checked.
//
// Sections: S0 parse + provenance | S1 tau re-derivation | S2 observed quartets
// S2b Pell(10) family (k=1..4 in-census, k=5,6 out-of-census vs K1952 predictions)
// S3 exhaustive scan (= K1952 S6 cross-check) | S4 unit orbits + S4c mod-9 proofs
// S5 pullback quartet D3 | S6 same-w census groups all explained.
//
// Run: node scripts/quartet_derive.js   (deterministic; no timestamps, no randomness)

'use strict';
const fs = require('fs');

// ---------------- helpers ----------------
function gcd(a, b) { a = a < 0n ? -a : a; b = b < 0n ? -b : b; while (b) { const t = a % b; a = b; b = t; } return a; }
function red(n, d) { const g = gcd(n, d); return [n / g, d / g]; }
let BAD = 0, OK = 0;
function check(name, cond) { if (cond) { OK++; } else { BAD++; console.log('  BAD ' + name); } }
function divExact(a, b, name) {
  if (a % b !== 0n) { BAD++; console.log('  BAD ' + name + ' divisibility'); return null; }
  return a / b;
}
// K1943 master determinant: concyclicity of (0,0),(1,h1),(2,h2),(3,r)
function Dcirc(h1, h2, r) {
  return (h1 * h1 + 1n) * (2n * r - 3n * h2) + (h2 * h2 + 4n) * (3n * h1 - r) + (r * r + 9n) * (h2 - 2n * h1);
}
function spanOf(h1, h2, r) {
  let mx = 0n, mn = 0n;
  for (const v of [h1, h2, r]) { if (v > mx) mx = v; if (v < mn) mn = v; }
  return mx - mn;
}
// branch residuals (reduced (n,d)): neg: (d^2-9n^2)w^2-(d^2-n^2)r^2-8d^2 ; pos: (9d^2-n^2)w^2-(d^2-n^2)r^2+8n^2
function negRes(n, d, w, r) { return (d * d - 9n * n * n) * w * w - (d * d - n * n) * r * r - 8n * d * d; }
function posRes(n, d, w, r) { return (9n * d * d - n * n) * w * w - (d * d - n * n) * r * r + 8n * n * n; }
// FNV-1a 64-bit for provenance
function fnv1a64(buf) {
  let h = 0xcbf29ce484222325n;
  for (const c of buf) { h ^= BigInt(c); h = (h * 0x100000001b3n) & 0xffffffffffffffffn; }
  return h.toString(16).padStart(16, '0');
}

// ---------------- S0: parse + provenance ----------------
const SRC = fs.readFileSync(__dirname + '/branches_110.txt');
console.log('# S0 provenance: branches_110.txt FNV-1a64 = ' + fnv1a64(SRC));
check('S0 FNV-1a64 = aec548e3ef2e41a9 (K1950 kit value)', fnv1a64(SRC) === 'aec548e3ef2e41a9');
const branches = [];
for (const line of SRC.toString('utf8').split('\n')) {
  if (!line || line.startsWith('#')) continue;
  const m = line.match(/^(\d+) \| \((-?\d+),(-?\d+)\) \| (\d+):(\d+) \| (pos|neg)\((\d+),(\d+)\) \| (\d+)$/);
  if (!m) { BAD++; console.log('BAD parse: ' + line); continue; }
  branches.push({ span: BigInt(m[1]), w: BigInt(m[2]), r: BigInt(m[3]), M: BigInt(m[4]), N: BigInt(m[5]),
    kind: m[6], p: BigInt(m[7]), q: BigInt(m[8]), npts: +m[9] });
}
console.log('# S0 parsed branches = ' + branches.length + ' (expect 110)');
check('S0 count=110', branches.length === 110);
const byLabel = {};
for (const b of branches) byLabel[b.kind + '(' + b.p + ',' + b.q + ')'] = b;
const negs = branches.filter(b => b.kind === 'neg');
console.log('# S0 neg branches = ' + negs.length + ' (expect 49)');
check('S0 neg count=49', negs.length === 49);

// ---------------- branch math ----------------
function ndOf(p, q) { return red(p - q >= 0n ? p - q : q - p, p + q); }
function tauOf(b) { const [n, d] = ndOf(b.p, b.q); return b.kind === 'neg' ? [-n, d] : [d, n]; }
function bname(b) { return b.kind + '(' + b.p + ',' + b.q + ')'; }
// Phi: neg(p,q) -> pos((2p-q)/g, (2q-p)/g)  [K1950 parameter action]
function phiNeg(p, q) { const a = 2n * p - q, c = 2n * q - p, g = gcd(a, c); return [a / g, c / g]; }
function qval(n1, d1, n2, d2) { return (d1 * d1 - 9n * n1 * n1) * d2 * d2 - 9n * (d1 * d1 - n1 * n1) * n2 * n2; }

// ---------------- S1: tau recomputation vs published ----------------
console.log('\n# S1 tau recomputation (tau(neg)=-(p-q)/(p+q), tau(pos)=(p+q)/(p-q)), vs K1948 quartet_products.js TAU');
const TAUPUB = {
  'neg(53,41)': [-6n, 47n], 'pos(65,29)': [47n, 18n], 'neg(33973,17876)': [-16097n, 51849n],
  'pos(16690,593)': [17283n, 16097n], 'neg(65,41)': [-12n, 53n], 'pos(89,17)': [53n, 36n],
  'neg(46804,28013)': [-18791n, 74817n], 'pos(21865,3074)': [24939n, 18791n],
  'neg(5,4)': [-1n, 9n], 'pos(2,1)': [3n, 1n],
};
for (const [lab, want] of Object.entries(TAUPUB)) {
  const b = byLabel[lab];
  check('S1 exists ' + lab, !!b);
  if (!b) continue;
  const t = tauOf(b);
  check('S1 tau ' + lab, t[0] === want[0] && t[1] === want[1]);
}
console.log('# S1 done (10 published tau values re-derived from (p,q))');

// ---------------- S2: quartet verification ----------------
// flags: which published min-span rows must coincide with the constructed points
function quartet(tag, A1, A2, rows) {
  rows = rows || {};
  console.log('\n# ' + tag + ': A1=' + bname(A1) + '  A2=' + bname(A2));
  const [n1, d1] = ndOf(A1.p, A1.q);
  const [n2, d2] = ndOf(A2.p, A2.q);
  const a1 = d1 * d1 - 9n * n1 * n1, b1 = d1 * d1 - n1 * n1;
  const a2 = d2 * d2 - 9n * n2 * n2, b2 = d2 * d2 - n2 * n2;
  // Q condition, three forms
  check(tag + ' Q form1 (a1*d2^2-9*b1*n2^2=72)', a1 * d2 * d2 - 9n * b1 * n2 * n2 === 72n);
  check(tag + ' Q form2 (a2*d1^2-9*b2*n1^2=72)', a2 * d1 * d1 - 9n * b2 * n1 * n1 === 72n);
  check(tag + ' Q symmetric', d1 * d1 * d2 * d2 - 9n * (n1 * n1 * d2 * d2 + d1 * d1 * n2 * n2) + 9n * n1 * n1 * n2 * n2 === 72n);
  check(tag + ' 3|d1*d2', (d1 * d2) % 3n === 0n);
  const oo1 = (n1 % 2n === 1n && d1 % 2n === 1n), oo2 = (n2 % 2n === 1n && d2 % 2n === 1n);
  check(tag + ' mod8 typing (>=1 OO branch)', oo1 || oo2);
  // neg points
  const w = divExact(-(d1 * d2), 3n, tag + ' w');
  if (w === null) return null;
  const r1 = d1 * n2, r2 = n1 * d2;
  check(tag + ' P1 on A1', negRes(n1, d1, w, r1) === 0n);
  check(tag + ' P2 on A2', negRes(n2, d2, w, r2) === 0n);
  const t1 = n1 * (d2 - n2), t2 = n2 * (d1 - n1);
  check(tag + ' t1 = tau1*(r1+3w)', t1 * d1 === -n1 * (r1 + 3n * w));
  check(tag + ' t2 = tau2*(r2+3w)', t2 * d2 === -n2 * (r2 + 3n * w));
  check(tag + ' t1,t2 >= 0 (=0 only in degenerate n=0 case)', t1 >= 0n && t2 >= 0n);
  if (n1 > 0n && n2 > 0n) check(tag + ' t1,t2 > 0 (non-degenerate)', t1 > 0n && t2 > 0n);
  const s1 = t1 * (r1 - 3n * w), s2 = t2 * (r2 - 3n * w);
  check(tag + ' disc1=s1^2', (r1 * r1 - 9n * w * w) * (r1 * r1 - w * w + 8n) === s1 * s1);
  check(tag + ' disc2=s2^2', (r2 * r2 - 9n * w * w) * (r2 * r2 - w * w + 8n) === s2 * s2);
  const h1a = divExact(r1 + w + t1, 2n, tag + ' h1a');
  const h1b = divExact(r2 + w + t2, 2n, tag + ' h1b');
  if (h1a === null || h1b === null) return null;
  const h2 = h1a - w;
  check(tag + ' shared h1 (h1a==h1b)', h1a === h1b);
  const h1c = divExact(r1 + w - t1, 2n, tag + ' h1 companion');
  if (h1c !== null) check(tag + ' companion Dcirc=0', Dcirc(h1c, h1c - w, r1) === 0n);
  check(tag + ' Dcirc(P1)=0', Dcirc(h1a, h2, r1) === 0n);
  check(tag + ' Dcirc(P2)=0', Dcirc(h1b, h2, r2) === 0n);
  check(tag + ' h2 = max', h2 > h1a && h2 > r1 && h2 > r2);
  const sp1 = spanOf(h1a, h2, r1), sp2 = spanOf(h1b, h2, r2);
  check(tag + ' equal spans', sp1 === sp2);
  console.log('#   neg collision: w=' + w + '  shared (h1,h2)=(' + h1a + ',' + h2 + ')  r1=' + r1 + ' r2=' + r2 + '  span=' + sp1 + '  [5-point circle]');
  if (rows.a1) { check(tag + ' A1 min-row w', A1.w === w); check(tag + ' A1 min-row r', A1.r === r1); check(tag + ' A1 span', A1.span === sp1); }
  if (rows.a2) { check(tag + ' A2 min-row w', A2.w === w); check(tag + ' A2 min-row r', A2.r === r2); check(tag + ' A2 span', A2.span === sp1); }
  // pos side (skip degenerate: n=0 branch has no Phi partner)
  if (n1 === 0n || n2 === 0n) {
    console.log('#   degenerate branch (n=0): no pos partner (Phi degenerate), pos side skipped');
    return { n1, d1, n2, d2, w, r1, r2, h1: h1a, h2, span: sp1 };
  }
  const [bp1, bq1] = phiNeg(A1.p, A1.q);
  const [bp2, bq2] = phiNeg(A2.p, A2.q);
  const [N1, D1] = ndOf(bp1, bq1), [N2, D2] = ndOf(bp2, bq2);
  console.log('#   B1=pos(' + bp1 + ',' + bq1 + ') B2=pos(' + bp2 + ',' + bq2 + ')');
  check(tag + ' tau(B1)=-1/(3tau(A1))', 3n * n1 * D1 === d1 * N1);
  check(tag + ' tau(B2)=-1/(3tau(A2))', 3n * n2 * D2 === d2 * N2);
  const wp = n1 * n2, rp1 = -(n1 * d2), rp2 = -(d1 * n2);
  check(tag + ' R1=monomial(P1) w', n1 * r1 === wp * d1);
  check(tag + ' R1=monomial(P1) r', 3n * n1 * w === rp1 * d1);
  check(tag + ' R2=monomial(P2) w', n2 * r2 === wp * d2);
  check(tag + ' R2=monomial(P2) r', 3n * n2 * w === rp2 * d2);
  check(tag + ' R1 on B1', posRes(N1, D1, wp, rp1) === 0n);
  check(tag + ' R2 on B2', posRes(N2, D2, wp, rp2) === 0n);
  const tp1 = divExact(-(d1 * (d2 - 3n * n2)), 3n, tag + ' tp1');
  const tp2 = divExact(-(d2 * (d1 - 3n * n1)), 3n, tag + ' tp2');
  if (tp1 !== null) check(tag + ' tp1=tau(B1)*(rp1+3wp)', tp1 * N1 === D1 * (rp1 + 3n * wp));
  if (tp2 !== null) check(tag + ' tp2=tau(B2)*(rp2+3wp)', tp2 * N2 === D2 * (rp2 + 3n * wp));
  let posOK = true;
  for (const [who, rp, tp] of [['B1', rp1, tp1], ['B2', rp2, tp2]]) {
    if (tp === null) { posOK = false; continue; }
    const Ap = rp - 3n * wp;
    const hm = divExact(Ap - tp, 2n, tag + ' posAm' + who);
    const hp = divExact(Ap + tp, 2n, tag + ' posAp' + who);
    if (hm === null || hp === null) { posOK = false; continue; }
    for (const h2c of [wp + hm, wp + hp]) {
      if (Dcirc(h2c + wp, h2c, rp) !== 0n) { posOK = false; console.log('  BAD ' + tag + ' pos Dcirc ' + who); }
    }
    if (spanOf(wp + hm + wp, wp + hm, rp) !== -rp && spanOf(wp + hp + wp, wp + hp, rp) !== -rp) {
      posOK = false; console.log('  BAD ' + tag + ' pos span ' + who);
    }
  }
  check(tag + ' pos reconstructions D=0 and span=|r|', posOK);
  check(tag + ' crossed |r(R1)|=r(P2)', -rp1 === r2);
  check(tag + ' crossed |r(R2)|=r(P1)', -rp2 === r1);
  const B1c = byLabel['pos(' + bp1 + ',' + bq1 + ')'], B2c = byLabel['pos(' + bp2 + ',' + bq2 + ')'];
  if (rows.b1 && B1c) { check(tag + ' B1 min-row w', B1c.w === wp); check(tag + ' B1 min-row r', B1c.r === rp1); check(tag + ' B1 span', B1c.span === -rp1); }
  if (rows.b2 && B2c) { check(tag + ' B2 min-row w', B2c.w === wp); check(tag + ' B2 min-row r', B2c.r === rp2); check(tag + ' B2 span', B2c.span === -rp2); }
  if ((d2 % 3n) === 0n) {
    check(tag + ' K1948 w_neg=-den(tauA1)*num(tauB2)', w === -(d1 * (d2 / 3n)));
    check(tag + ' K1948 w_pos=num(tauA1)*den(tauB2)', wp === n1 * n2);
  }
  console.log('#   pos collision: w=' + wp + '  r(R1)=' + rp1 + ' r(R2)=' + rp2 + '  spans=' + (-rp1) + ',' + (-rp2) + ' (crossed)');
  return { n1, d1, n2, d2, w, r1, r2, h1: h1a, h2, span: sp1, wp, rp1, rp2 };
}

console.log('\n# S2 observed quartets + degenerate collision');
const q1 = quartet('Q1', byLabel['neg(53,41)'], byLabel['neg(33973,17876)'], { a1: 1, a2: 1, b1: 1, b2: 1 });
const q2 = quartet('Q2', byLabel['neg(65,41)'], byLabel['neg(46804,28013)'], { a1: 1, a2: 1, b1: 1, b2: 1 });
const qd = quartet('QD', byLabel['neg(1,1)'], byLabel['neg(5,4)'], { a2: 1 });
check('QD neg(1,1) published row is r-flip of P1', byLabel['neg(1,1)'].w === qd.w && byLabel['neg(1,1)'].r === -qd.r1 && byLabel['neg(1,1)'].span === qd.span);

// ---------------- S2b: the neg(5,4) x Pell(10) family ----------------
console.log('\n# S2b family: partners of neg(5,4) <=> reduced (n,d) solves d^2-10n^2=1 (Pell(10)) [K1952 S7 cross-check, extended to k=6]');
// build the Pell(10) orbit: (d,n) -> (19d+60n, 6d+19n)  [multiplication by 19+6*sqrt(10)]
const fam = [];
{ let d = 1n, n = 0n; // trivial solution -> neg(1,1)
  for (let k = 0; k <= 6; k++) {
    fam.push({ k, d, n, p: d + n, q: d - n });
    const nd = 19n * d + 60n * n, nn = 6n * d + 19n * n; d = nd; n = nn;
  }
}
for (const f of fam) {
  check('FAM k=' + f.k + ' Pell d^2-10n^2=1', f.d * f.d - 10n * f.n * f.n === 1n);
  check('FAM k=' + f.k + ' d odd, n even', f.d % 2n === 1n && f.n % 2n === 0n);
  check('FAM k=' + f.k + ' gcd(p,q)=1', gcd(f.p, f.q) === 1n);
}
// closed-form quartet between neg(5,4) and neg(p,q), verified for k=0..6
const famRes = [];
for (const f of fam) {
  const A2 = (f.k === 0) ? byLabel['neg(1,1)'] : (byLabel['neg(' + f.p + ',' + f.q + ')'] ||
    { kind: 'neg', p: f.p, q: f.q, w: null, r: null, span: null });
  const inCensus = !!byLabel['neg(' + f.p + ',' + f.q + ')'];
  const rows = f.k === 0 ? { a1: 1 } : (inCensus ? { a2: 1, b2: 1 } : {});
  const res = quartet('FAM k=' + f.k + (inCensus || f.k === 0 ? ' [census]' : ' [out-of-census]'), byLabel['neg(5,4)'], A2, rows);
  if (f.k === 0 && res) {
    // neg(1,1) published min row (-3,-1) is the r-flip of P2=(-3,1)
    check('FAM k=0 neg(1,1) row is r-flip of P2', A2.w === res.w && A2.r === -res.r2 && A2.span === res.span);
  }
  famRes.push({ f, res, inCensus });
  if (res) {
    // closed forms in (p,q) of the partner
    check('FAM k=' + f.k + ' closed w=-3(p+q)/2', res.w === -(3n * (f.p + f.q)) / 2n);
    check('FAM k=' + f.k + ' closed r1=9(p-q)/2', res.r1 === (9n * (f.p - f.q)) / 2n);
    check('FAM k=' + f.k + ' closed r2=(p+q)/2', res.r2 === (f.p + f.q) / 2n);
    check('FAM k=' + f.k + ' closed h1=(3p-5q)/2', res.h1 === (3n * f.p - 5n * f.q) / 2n);
    check('FAM k=' + f.k + ' closed h2=3p-q', res.h2 === 3n * f.p - f.q);
    check('FAM k=' + f.k + ' closed span (3p-q if h1>=0 else h2-h1)',
      res.span === (res.h1 >= 0n ? 3n * f.p - f.q : res.h2 - res.h1));
    check('FAM k=' + f.k + ' closed span=2(d+2n) for k>=1', f.n === 0n || res.span === 2n * (f.d + 2n * f.n));
    if (f.n > 0n) {
      check('FAM k=' + f.k + ' pos w=n', res.wp === f.n);
      check('FAM k=' + f.k + ' pos |r(R1)|=d', -res.rp1 === f.d);
      check('FAM k=' + f.k + ' pos |r(R2)|=9n', -res.rp2 === 9n * f.n);
    }
  }
}
// sequence recurrences (38 = 19+6sqrt10 + 19-6sqrt10)
for (let i = 2; i < fam.length; i++) {
  check('FAM p-recurrence p_' + i + '=38p-1', fam[i].p === 38n * fam[i - 1].p - fam[i - 2].p);
  check('FAM q-recurrence q_' + i + '=38q-1', fam[i].q === 38n * fam[i - 1].q - fam[i - 2].q);
}
// Phi-image chain c: 1, 37, 1405, 53353, 2026009, 76934989, 2921503573 (c_{k+1}=38c_k-c_{k-1})
const chain = [];
{ let a = 1n, b = 37n; chain.push(a, b);
  for (let i = 0; i < 5; i++) { const c = 38n * b - a; chain.push(c); a = b; b = c; } }
for (let i = 2; i < chain.length; i++) check('FAM pos-chain c_' + i + '=38c-1', chain[i] === 38n * chain[i - 1] - chain[i - 2]);
for (let i = 1; i < chain.length; i++) {
  const f = fam[i]; // partner k=i -> Phi image pos(c_{i+1}, c_i)? verify against phiNeg
  const [pp, qq] = phiNeg(f.p, f.q);
  check('FAM Phi(neg(p_' + i + ',q)) = pos(c_' + (i + 1) + ',c_' + i + ')', pp === chain[i] && qq === chain[i - 1]);
}
console.log('# FAM k=5 prediction (out-of-census): neg(' + fam[5].p + ',' + fam[5].q + ') min row (' + famRes[5].res.w + ',' + famRes[5].res.r2 + ') span ' + famRes[5].res.span + '; Phi-image pos(' + chain[5] + ',' + chain[4] + ') min row (' + famRes[5].res.wp + ',' + famRes[5].res.rp2 + ') span ' + (-famRes[5].res.rp2));
console.log('# FAM k=6 prediction (out-of-census): neg(' + fam[6].p + ',' + fam[6].q + ') min row (' + famRes[6].res.w + ',' + famRes[6].res.r2 + ') span ' + famRes[6].res.span + '; Phi-image pos(' + chain[6] + ',' + chain[5] + ') min row (' + famRes[6].res.wp + ',' + famRes[6].res.rp2 + ') span ' + (-famRes[6].res.rp2));
// cross-check against the K1952 published beyond-box predictions (commit 346064e1)
check('FAM k=5 span = K1952 published 128900318', famRes[5].res.span === 128900318n);
check('FAM k=6 branch = K1952 published neg(1973314045,1025124517)', fam[6].p === 1973314045n && fam[6].q === 1025124517n);
check('FAM k=6 span = K1952 published 4894817618', famRes[6].res.span === 4894817618n);

// ---------------- S3: exhaustive a-priori scan over all census neg pairs ----------------
console.log('\n# S3 a-priori scan: Q over all C(49,2)=1176 census neg pairs [independent second implementation of the K1952 S6 complete scan]');
const hits = [];
for (let i = 0; i < negs.length; i++) {
  for (let j = i + 1; j < negs.length; j++) {
    const A = negs[i], B = negs[j];
    const [na, da] = ndOf(A.p, A.q), [nb, db] = ndOf(B.p, B.q);
    const v1 = qval(na, da, nb, db), v2 = qval(nb, db, na, da);
    if (v1 === 72n) {
      if (v2 !== 72n) { BAD++; console.log('  BAD asymmetry ' + bname(A) + ' ' + bname(B)); }
      hits.push([A, B]);
    }
  }
}
console.log('# S3 Q-satisfying census pairs: ' + hits.length + ' (expect 7 = 3 known + 4 family)');
for (const [A, B] of hits) console.log('#   ' + bname(A) + '  x  ' + bname(B));
check('S3 hit count == 7', hits.length === 7);
const hitSet = hits.map(([A, B]) => { const s = [bname(A), bname(B)].sort(); return s[0] + '|' + s[1]; }).sort().join(';');
check('S3 hit set = Q1+Q2+QD+4 family',
  hitSet === 'neg(1,1)|neg(5,4);neg(1368457,710905)|neg(5,4);neg(25,13)|neg(5,4);neg(33973,17876)|neg(53,41);neg(36037,18721)|neg(5,4);neg(46804,28013)|neg(65,41);neg(5,4)|neg(949,493)');
// every hit is a fully verified quartet (family hits already verified in S2b; re-verify all)
for (const [A, B] of hits) {
  const hasDegenerate = bname(A) === 'neg(1,1)' || bname(B) === 'neg(1,1)';
  const isFam = bname(A) === 'neg(5,4)' || bname(B) === 'neg(5,4)';
  const rows = hasDegenerate ? {} : (isFam ? { a2: 1, b2: 1 } : { a1: 1, a2: 1, b1: 1, b2: 1 });
  const [X, Y] = (bname(A) === 'neg(5,4)') ? [A, B] : (bname(B) === 'neg(5,4)' ? [B, A] : [A, B]);
  quartet('S3hit ' + bname(A) + 'x' + bname(B), X, Y, rows);
}
// mod-8 typing lemma, empirical over all pairs: Q=72 never for two non-OO branches
let nonOOPairsWithQ = 0;
for (let i = 0; i < negs.length; i++) {
  for (let j = i + 1; j < negs.length; j++) {
    const [na, da] = ndOf(negs[i].p, negs[i].q), [nb, db] = ndOf(negs[j].p, negs[j].q);
    const ooA = na % 2n === 1n && da % 2n === 1n, ooB = nb % 2n === 1n && db % 2n === 1n;
    if (!ooA && !ooB && qval(na, da, nb, db) === 72n) nonOOPairsWithQ++;
  }
}
check('S3 mod8 lemma (0 non-OO pairs with Q)', nonOOPairsWithQ === 0);

// ---------------- S4: unit-orbit partners for Q1/Q2 ----------------
console.log('\n# S4 unit orbits: NEW: partners of neg(53,41) (D=4096105) and neg(65,41) (D=4032145); proves the K1952 infinite-family conjecture for both non-family centers');
const U1 = { D: 4096105n,
  u: 2623690785907841834392601869396094258501902861264863636874872064001n,
  v: 1296364440273750313833394026099398390407297776771462878763466560n };
const U2 = { D: 4032145n,
  u: 1046298365604412154954383455306912990245438579624850613017702246098160998961311628145829151536383300705204098455245644289n,
  v: 3n * 173686563120213649777026197030106474510540805585972336314023611314144042565977136643531471186900280817800941139535008n };

function unitOrbit(tag, A1, A2seed, U, kmax) {
  console.log('\n# ' + tag + ': center A1=' + bname(A1) + '  seed partner A2=' + bname(A2seed) + '  D=' + U.D);
  const [n1, d1] = ndOf(A1.p, A1.q);
  const [n2, d2] = ndOf(A2seed.p, A2seed.q);
  const a1 = d1 * d1 - 9n * n1 * n1;
  check(tag + ' unit u^2-D*v^2=1', U.u * U.u - U.D * U.v * U.v === 1n);
  let X = a1 * d2, Y = 3n * n2;
  check(tag + ' seed X^2-D*Y^2=72*a1', X * X - U.D * Y * Y === 72n * a1);
  for (let k = 1; k <= kmax; k++) {
    const Xk = X * U.u + Y * U.v * U.D;
    const Yk = X * U.v + Y * U.u;
    X = Xk; Y = Yk;
    const d3 = divExact(X, a1, tag + ' k=' + k + ' a1|X');
    const n3 = divExact(Y, 3n, tag + ' k=' + k + ' 3|Y');
    if (d3 === null || n3 === null) { console.log('# ' + tag + ' k=' + k + ': integrality FAILED'); continue; }
    const g = gcd(d3, n3);
    const p3 = (d3 + n3) / 2n, q3 = (d3 - n3) / 2n;
    console.log('# ' + tag + ' k=' + k + ': A3=neg(' + p3 + ',' + q3 + ')  gcd(d3,n3)=' + g + '  parity ok=' + (d3 % 2n === 1n && n3 % 2n === 1n && p3 > q3 && q3 > 0n));
    if (g === 1n && d3 % 2n === 1n && n3 % 2n === 1n && p3 > q3 && q3 > 0n) {
      const A3 = { kind: 'neg', p: p3, q: q3, w: null, r: null, span: null };
      const res = quartet(tag + 'NEW k=' + k, A1, A3, {});
      if (res) console.log('# ' + tag + ' k=' + k + ' new shared span = ' + res.span + ' (' + res.span.toString().length + ' digits)');
    } else {
      check(tag + ' k=' + k + ' partner candidate unusable (gcd/parity) - recorded', false);
    }
  }
}
unitOrbit('S4a', byLabel['neg(53,41)'], byLabel['neg(33973,17876)'], U1, 3);
unitOrbit('S4b', byLabel['neg(65,41)'], byLabel['neg(46804,28013)'], U2, 3);

// S4c: rigorous infinitude of the unit-orbit partner families.
// For every k: X_k^2 - D*Y_k^2 = 72*a1 with X_k = a1*d3, Y_k = 3*n3 (a1|X_k, 3|Y_k by
// induction), so a1*d3^2 - 9*b1*n3^2 = 72, i.e. Q holds. gcd(d3,n3): g^2 | 72 and d3
// odd (u odd, v even) force g in {1,3}; Q mod 3 (a1 = 1 mod 3) forces 3|d3, so
// g = 3 <=> 3|n3 <=> 9|Y_k. The orbit (X_k,Y_k) mod 9 is purely periodic (step matrix
// has det u^2 - D*v^2 = 1, invertible mod 9); if Y_k is never 0 mod 9 over a full
// period then gcd(d3,n3) = 1 for ALL k, giving a rigorous infinite quartet family.
function mod9OrbitProof(tag, A1, A2seed, U) {
  const [n1, d1] = ndOf(A1.p, A1.q);
  const [n2, d2] = ndOf(A2seed.p, A2seed.q);
  const a1 = d1 * d1 - 9n * n1 * n1;
  check(tag + ' a1 = 1 mod 3', a1 % 3n === 1n);
  const u9 = ((U.u % 9n) + 9n) % 9n, v9 = ((U.v % 9n) + 9n) % 9n, D9 = ((U.D % 9n) + 9n) % 9n;
  const x0 = ((a1 * d2) % 9n + 9n) % 9n, y0 = ((3n * n2) % 9n + 9n) % 9n;
  let x = x0, y = y0, k = 0, bad = false;
  while (k < 100000) {
    const nx = (x * u9 + y * v9 * D9) % 9n;
    const ny = (x * v9 + y * u9) % 9n;
    x = nx; y = ny; k++;
    if (y === 0n) { bad = true; console.log('# ' + tag + ' mod9: Y_' + k + ' = 0 mod 9 (gcd=3 possible at k=' + k + ')'); break; }
    if (x === x0 && y === y0) break;
  }
  console.log('# ' + tag + ' mod9 orbit: period ' + k + ', Y_k == 0 mod 9 anywhere: ' + bad);
  check(tag + ' mod9: Y_k never 0 mod 9 over full period => gcd(d3,n3)=1 for ALL k', !bad);
}
console.log('\n# S4c mod-9 orbit proofs (rigorous infinitude of partner families)');
mod9OrbitProof('S4a', byLabel['neg(53,41)'], byLabel['neg(33973,17876)'], U1);
mod9OrbitProof('S4b', byLabel['neg(65,41)'], byLabel['neg(46804,28013)'], U2);

// ---------------- S5: pullback quartet behind the pos-pos collision ----------------
console.log('\n# S5 NEW: pos-pos same-w collision w=8953896 (unexplained by K1952): Phi^{-1} pullback');
function phiInvPos(p, q) { const a = 2n * p + q, c = p + 2n * q, g = gcd(a, c); return [a / g, c / g]; }
const [pa, qa] = phiInvPos(257n, 34n);
const [pb, qb] = phiInvPos(301729n, 60817n);
console.log('#   Phi^-1(pos(257,34))     = neg(' + pa + ',' + qa + ')');
console.log('#   Phi^-1(pos(301729,60817)) = neg(' + pb + ',' + qb + ')');
check('S5 pullback branches not in census', !byLabel['neg(' + pa + ',' + qa + ')'] && !byLabel['neg(' + pb + ',' + qb + ')']);
{
  const [na, da] = red(pa - qa, pa + qa), [nb, db] = red(pb - qb, pb + qb);
  const v = qval(na, da, nb, db);
  console.log('#   Q(pullback pair) = ' + v);
  check('S5 Q(pullback) = 72 (the pos-pos collision IS a quartet image)', v === 72n);
  const A1 = { kind: 'neg', p: pa, q: qa, w: null, r: null, span: null };
  const A2 = { kind: 'neg', p: pb, q: qb, w: null, r: null, span: null };
  const res = quartet('QP (pullback)', A1, A2, { b1: 1, b2: 1 }); // pos rows must match census min rows
  if (res) console.log('#   pullback neg collision: w=' + res.w + ' span=' + res.span + ' (out of census box) - explains why neg branches are absent');
}

// ---------------- S6: all same-w census min-row groups are quartets ----------------
console.log('\n# S6 same-w groups among the 110 census min-span rows');
const wGroups = {};
for (const b of branches) { (wGroups[b.w] = wGroups[b.w] || []).push(b); }
const dups = Object.entries(wGroups).filter(([w, g]) => g.length > 1);
console.log('#   found ' + dups.length + ' same-w groups (expect 6)');
check('S6 group count == 6', dups.length === 6);
const dupWs = dups.map(([w]) => w).map(Number).sort((a, b) => a - b);
check('S6 group w-set = the 6 known collisions',
  JSON.stringify(dupWs) === JSON.stringify([-1321767, -812301, -3, 96582, 225492, 8953896]));
for (const [w, g] of dups) console.log('#   w=' + w + ': ' + g.map(bname).join(' , '));

// ---------------- S6b: min rows that are quartet construction points ----------------
console.log('\n# S6b census min rows equal to quartet construction points (all 8 quartet pairs: 7 census + pullback)');
const qPairs = [
  [byLabel['neg(53,41)'], byLabel['neg(33973,17876)']],
  [byLabel['neg(65,41)'], byLabel['neg(46804,28013)']],
  [byLabel['neg(1,1)'], byLabel['neg(5,4)']],
  [byLabel['neg(5,4)'], byLabel['neg(25,13)']],
  [byLabel['neg(5,4)'], byLabel['neg(949,493)']],
  [byLabel['neg(5,4)'], byLabel['neg(36037,18721)']],
  [byLabel['neg(5,4)'], byLabel['neg(1368457,710905)']],
  [{ kind: 'neg', p: 548n, q: 325n }, { kind: 'neg', p: 221425n, q: 141121n }], // pullback pair (S5), not in census
];
const qpts = [];
for (const [A1, A2] of qPairs) {
  const [n1, d1] = ndOf(A1.p, A1.q), [n2, d2] = ndOf(A2.p, A2.q);
  const w = -(d1 * d2) / 3n; // exact: 3|d1*d2 verified by quartet() in S2/S2b/S3/S5
  qpts.push([w, d1 * n2], [w, n1 * d2]);
  if (n1 > 0n && n2 > 0n) qpts.push([n1 * n2, -n1 * d2], [n1 * n2, -d1 * n2]);
}
let rowHits = 0;
for (const b of branches) {
  for (const [w, r] of qpts) {
    if (b.w === w && (b.r === r || b.r === -r)) { rowHits++; break; }
  }
}
console.log('#   min rows equal to a quartet point (up to r-flip): ' + rowHits + ' of 110 (Q1:4 Q2:4 degenerate:2 family:8 pullback-pos:2)');
check('S6b quartet-point min rows == 20', rowHits === 20);

// ---------------- summary ----------------
console.log('\n# SUMMARY: OK=' + OK + ' BAD=' + BAD);
console.log('TOTAL_BAD=' + BAD);
if (BAD > 0) process.exit(1);
