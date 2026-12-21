// quartet_master.js — K1948 next-issue 1 (quartet derivation) core reduction, machine verification.
// s11 lane 2026-12-09 (K1948 update kit).
//
// THEORY (paper derivations in the K1948 update; machine checks here):
//   TAU-PARAM (elementary, universal): tau(neg(p,q)) = -(p-q)/(p+q), tau(pos(p,q)) = (p+q)/(p-q)
//       (reduced), identical to the definition tau = sigma0/mu with sigma0 = 2(p^2-q^2)/(pq),
//       mu = (a-9b)/b, because mu(neg) = -2(p+q)^2/(pq), mu(pos) = 2(p-q)^2/(pq) (scale-invariant).
//   MASTER IDENTITY (quartet core): two neg branches N1=neg(p1,q1), N2=neg(p2,q2) with
//       s_i = p_i+q_i, t_i = p_i-q_i, G_i = gcd(s_i,t_i) satisfy
//           18*p1*q1*p2*q2 - s1^2*s2^2 = 9*G1^2        (variant k=1; pair-2 of g'=9 type: 3|s2)
//           2*p1*q1*(2*p2+q2)*(p2+2*q2) - s1^2*s2^2 = G1^2   (variant k=0; pair-2 of g'=1 type)
//       ⟺ (both directions, pure algebra, no side conditions beyond the definitions):
//           (A) a1*m2^2 - b1*n2^2 = c1/d1'^2  where m2 = s2/3^k, n2 = t2, d1' = s1/G1
//               i.e. the point (-d1'*m2, d1'*n2) lies ON branch N1;
//           (B) a2*d1'^2/9^k - b2*n1^2 = (2/g2)*G2^2*... [exact form: a2*d1'^2*m2^2 - b2*n1^2*d2'^2 = c2]
//               i.e. the point (-d1'*m2, n1*d2') lies ON branch N2  (d2' = s2/G2, n1 = t1/G1);
//       ⟹ common w = -d1'*m2 = -den(tau(N1))*num(tau(P2))  [P2 = pos partner of N2, since
//           num(tau(P2)) = s(P2) = m2, den(tau(P2)) = t(P2) = n2]
//       ⟹ r(N1) = d1'*n2 = den(tau(N1))*num(tau(N2)),  r(N2) = n1*d2' = num(tau(N1))*den(tau(N2))
//       ⟹ monomial image of N1's point under pair-1's map = (n1*n2, -n1*d2') = pos collision
//           point of P1; backward image of N2's point under pair-2's map = (n1*n2, -d1'*n2)
//           = pos collision point of P2; common pos w = n1*n2.
//   The observed quartets Q1, Q2 and the degenerate collision (neg(1,1), neg(5,4)) all satisfy
//   the k=1 master identity. The bilinear identities of K1948 section 8 are therefore DERIVED
//   (reduced to the single master identity); the master identity itself is the remaining core.
//
// Sections:
//   S1  tau parameter formula cross-check on ALL 110 census branches (both formulas, exact).
//   S2  master identity (k=1 and k=0 variants) for Q1, Q2, degenerate.
//   S3  full chain for Q1, Q2, degenerate: (A), (B), on-branch points, w/r bilinear identities
//       vs the published table min points (r sign convention: compare |r| and on-branchness).
//   S4  monomial images: pair-1 forward map, pair-2 backward map; pos points on-branch; common
//       pos w = n1*n2; crossed r identities.
//   S5  spans via the E2 master equation: d2 roots of Q_{w,r}(d2), d1 = d2+w, span =
//       max(0,d1,d2,r) - min(0,d1,d2,r); compare with the published table spans; verify
//       span(N1 pt) = span(N2 pt) (shared), span(P1 pt) = r(N2), span(P2 pt) = r(N1) (crossed).
//   S6  SEARCH: all 49*48/2 = 1176 neg-neg pairs of the census: which satisfy a master identity
//       (either variant, either orientation)? Hits beyond {Q1,Q2,degenerate} = predictions.
//       For every hit: predicted collision points, on-branch check, span computation.
'use strict';
const fs = require('fs');
const crypto = require('crypto');
const path = require('path');
const B = BigInt;
const zero = 0n, one = 1n, two = 2n, three = 3n, four = 4n, five = 5n, nine = 9n, ten = 10n, nineteen = 19n;

function gcdB(x, y) { while (y) { const t = x % y; x = y; y = t; } return x < zero ? -x : x; }
function gcd3(x, y, z) { return gcdB(gcdB(x < zero ? -x : x, y < zero ? -y : y), z < zero ? -z : z); }
function abs(x) { return x < zero ? -x : x; }
function isqrtB(n) { if (n < two) return n; let x = B(n.toString(2).length); x = one << (x / two + one); let y = (x + n / x) >> one; while (y < x) { x = y; y = (x + n / x) >> one; } if (x * x > n) throw new Error('isqrt'); return x; }
function rawBranch(type, p, q) {
  const pq = p * q;
  if (type === 'pos') { const d = p - q; return [nine * pq + two * d * d, pq, -two * d * d]; }
  if (type === 'neg') { const s = p + q; return [nine * pq - two * s * s, pq, two * s * s]; }
  throw new Error('type');
}
function primitive(A, Bc, C) {
  let a = A, b = Bc, c = C;
  if (a < zero) { a = -a; b = -b; c = -c; }
  const g = gcd3(a, b, c) || one;
  return [a / g, b / g, c / g];
}
function fracB(n, d) { if (d < zero) { n = -n; d = -d; } const g = gcdB(abs(n), abs(d)) || one; return [n / g, d / g]; }
const fBeq = (f, g) => f[0] === g[0] && f[1] === g[1];
const fBmul = (f, g) => fracB(f[0] * g[0], f[1] * g[1]);
const fBdiv = (f, g) => fracB(f[0] * g[1], f[1] * g[0]);

// ---- parse branches_110.txt ----
const inPath = path.join(__dirname, 'branches_110.txt');
const inTxt = fs.readFileSync(inPath, 'utf8');
const inSha = crypto.createHash('sha256').update(inTxt).digest('hex');
const branches = [];
for (const line of inTxt.split('\n')) {
  if (!line || line.startsWith('#')) continue;
  const parts = line.split('|').map(s => s.trim());
  if (parts.length < 5) continue;
  const nm = parts[3].match(/^(pos|neg)\((\d+),(\d+)\)$/);
  if (!nm) throw new Error('name parse: ' + parts[3]);
  const type = nm[1], p = B(nm[2]), q = B(nm[3]);
  const wr = parts[1].replace(/[() ]/g, '').split(',').map(B);
  const [a, b, c] = primitive(...rawBranch(type, p, q));
  branches.push({ type, p, q, a, b, c, name: parts[3], w: wr[0], r: wr[1], span: B(parts[0]) });
}
const byName = new Map(branches.map(br => [br.name, br]));

const out = [];
const log = s => { out.push(s); };
let TOTAL_BAD = 0;
const bad = s => { TOTAL_BAD++; log('BAD: ' + s); };
const ok = (n, s) => log(`OK ${n} ${s}`);
log(`# quartet_master.js - quartet bilinear identities reduce to the master identity (K1948 update kit, s11 2026-12-09)`);
log(`# input: branches_110.txt sha256=${inSha}`);
log(`# branches parsed: ${branches.length}`);

// ---- S1: tau parameter formula cross-check on all 110 branches ----
log(``);
log(`== S1: tau(neg)=-(p-q)/(p+q), tau(pos)=(p+q)/(p-q) vs sigma0/mu on all 110 branches ==`);
let s1bad = 0, s1n = 0;
for (const br of branches) {
  const pq = br.p * br.q;
  const s0 = fracB(two * (br.p * br.p - br.q * br.q), pq);
  const mu = fracB(br.a - nine * br.b, br.b);
  const tauDef = fBdiv(s0, mu);
  const tauParam = br.type === 'neg' ? fracB(-(br.p - br.q), br.p + br.q) : fracB(br.p + br.q, br.p - br.q);
  if (!fBeq(tauDef, tauParam)) { bad(`S1 ${br.name}: tauDef=${tauDef[0]}/${tauDef[1]} != tauParam=${tauParam[0]}/${tauParam[1]}`); s1bad++; }
  s1n++;
}
ok(s1n, `tau parameter formula checks; S1_BAD=${s1bad}`);

// ---- quartet data: branch names ----
const QUARTETS = [
  { tag: 'Q1', N1: 'neg(53,41)', P1: 'pos(65,29)', N2: 'neg(33973,17876)', P2: 'pos(16690,593)' },
  { tag: 'Q2', N1: 'neg(65,41)', P1: 'pos(89,17)', N2: 'neg(46804,28013)', P2: 'pos(21865,3074)' },
  { tag: 'DEG', N1: 'neg(1,1)', P1: null, N2: 'neg(5,4)', P2: 'pos(2,1)' } // P1 degenerate (Phi image c'=0)
];
function tauOf(br) { return br.type === 'neg' ? fracB(-(br.p - br.q), br.p + br.q) : fracB(br.p + br.q, br.p - br.q); }

// master identity value and side conditions
function masterInfo(n1, n2) {
  const s1 = n1.p + n1.q, t1 = n1.p - n1.q, G1 = gcdB(s1, t1) || one;
  const s2 = n2.p + n2.q, t2 = n2.p - n2.q, G2 = gcdB(s2, t2) || one;
  const lhs = (k) => k === one ? fracB(eighteen * n1.p * n1.q * n2.p * n2.q - s1 * s1 * s2 * s2, one)
                               : fracB(two * n1.p * n1.q * (two * n2.p + n2.q) * (n2.p + two * n2.q) - s1 * s1 * s2 * s2, one);
  return { s1, t1, G1, s2, t2, G2 };
}
const eighteen = 18n;

// ---- S2: master identity for the three collisions ----
log(``);
log(`== S2: master identity 18*p1q1*p2q2 - s1^2*s2^2 = 9*G1^2 (k=1) for Q1, Q2, DEG ==`);
let s2bad = 0;
for (const qt of QUARTETS) {
  const n1 = byName.get(qt.N1), n2 = byName.get(qt.N2);
  const { s1, G1, s2 } = masterInfo(n1, n2);
  const lhs = eighteen * n1.p * n1.q * n2.p * n2.q - s1 * s1 * s2 * s2;
  const rhs = nine * G1 * G1;
  const hold = lhs === rhs;
  if (!hold) { bad(`S2 ${qt.tag}: master identity lhs=${lhs} != rhs=${rhs}`); s2bad++; }
  log(`  ${qt.tag}: 18*${n1.p}*${n1.q}*${n2.p}*${n2.q} - ${s1}^2*${s2}^2 = ${lhs}; 9*G1^2 = ${rhs}; G1=${G1}  ${hold ? 'HOLDS' : 'FAILS'}`);
}
ok(QUARTETS.length, `master identity checks; S2_BAD=${s2bad}`);

// ---- S3: full chain: (A), (B), on-branch, bilinear identities vs table points ----
log(``);
log(`== S3: (A)/(B) on-branch chain + w/r bilinear identities vs published table min points ==`);
let s3bad = 0, s3n = 0;
const chainData = [];
for (const qt of QUARTETS) {
  const n1 = byName.get(qt.N1), n2 = byName.get(qt.N2);
  const { s1, t1, G1, s2, t2, G2 } = masterInfo(n1, n2);
  const d1p = s1 / G1, n1r = t1 / G1;      // den/num of tau(N1)
  const d2p = s2 / G2, n2r = t2 / G2;      // den/num of tau(N2)
  const m2 = s2 / three, nn2 = t2;         // sum/difference of P2's parameters (k=1)
  // (A): point (-d1p*m2, d1p*nn2) on N1
  const wA = -d1p * m2, rA = d1p * nn2;
  const onA = n1.a * wA * wA - n1.b * rA * rA === n1.c;
  // (B): point (-d1p*m2, n1r*d2p) on N2
  const rB = n1r * d2p;
  const onB = n2.a * wA * wA - n2.b * rB * rB === n2.c;
  if (!onA) { bad(`S3 ${qt.tag}: (A) point off-branch ${qt.N1}`); s3bad++; }
  if (!onB) { bad(`S3 ${qt.tag}: (B) point off-branch ${qt.N2}`); s3bad++; }
  s3n += 2;
  // bilinear identities vs table min points (w exact; r up to sign)
  const t1b = byName.get(qt.N1), t2b = byName.get(qt.N2);
  const wOk = t1b.w === wA && t2b.w === wA;
  const rOk = abs(t1b.r) === abs(rA) && abs(t2b.r) === abs(rB);
  if (!wOk) { bad(`S3 ${qt.tag}: table w mismatch (${t1b.w},${t2b.w}) vs predicted ${wA}`); s3bad++; }
  if (!rOk) { bad(`S3 ${qt.tag}: table |r| mismatch (${abs(t1b.r)},${abs(t2b.r)}) vs predicted (${abs(rA)},${abs(rB)})`); s3bad++; }
  s3n += 2;
  log(`  ${qt.tag}: common w=${wA}; r(${qt.N1})=${rA} = den(tau N1)*num(tau N2) = ${d1p}*${n2r}; r(${qt.N2})=${rB} = num(tau N1)*den(tau N2) = ${n1r}*${d2p}; table w match: ${wOk}, |r| match: ${rOk}`);
  chainData.push({ qt, n1, n2, d1p, n1r, d2p, n2r, m2, w: wA, rA, rB });
}
ok(s3n, `(A)/(B) on-branch + table identity checks; S3_BAD=${s3bad}`);

// ---- S4: monomial images: pos collision points ----
log(``);
log(`== S4: monomial map images = pos collision points; common pos w = n1*n2; crossed r ==`);
let s4bad = 0, s4n = 0;
for (const cd of chainData) {
  const { qt, n1, n2, d1p, n1r, d2p, n2r, w } = cd;
  if (qt.tag === 'DEG') { log(`  DEG: P1 degenerate (Phi(neg(1,1)) has c'=0); pos-side skipped (K1948: partial structure)`); continue; }
  const p1 = byName.get(qt.P1), p2 = byName.get(qt.P2);
  // pair-1 forward map: (w,r) -> (|tau(N1)|*r, 3|tau(N1)|*w) with |tau(N1)| = n1r/d1p
  const wP1 = n1r * n2r, rP1 = -n1r * d2p;    // = (n1r/d1p)*rA , 3*(n1r/d1p)*w  (rA = d1p*n2r, w = -d1p*m2, 3*m2 = s2 = d2p as G2=1)
  const onP1 = p1.a * wP1 * wP1 - p1.b * rP1 * rP1 === p1.c;
  // pair-2 backward map: N2 point -> P2 point: (w,r) -> (r/(3*kappa2), w/kappa2), kappa2 = |tau(P2)| = m2/n2r
  const wP2 = n1r * n2r, rP2 = -d1p * n2r;    // rB/(3*kappa2) = n1r*d2p*n2r/(3*m2) = n1r*n2r (d2p = 3*m2); w/kappa2 = -d1p*m2*n2r/m2 = -d1p*n2r
  const onP2 = p2.a * wP2 * wP2 - p2.b * rP2 * rP2 === p2.c;
  if (!onP1) { bad(`S4 ${qt.tag}: P1 image off-branch`); s4bad++; }
  if (!onP2) { bad(`S4 ${qt.tag}: P2 image off-branch`); s4bad++; }
  s4n += 2;
  const tp1 = byName.get(qt.P1), tp2 = byName.get(qt.P2);
  const wOk = tp1.w === wP1 && tp2.w === wP2;
  const rOk = abs(tp1.r) === abs(rP1) && abs(tp2.r) === abs(rP2);
  if (!wOk) { bad(`S4 ${qt.tag}: pos table w mismatch`); s4bad++; }
  if (!rOk) { bad(`S4 ${qt.tag}: pos table |r| mismatch (${abs(tp1.r)},${abs(tp2.r)}) vs (${abs(rP1)},${abs(rP2)})`); s4bad++; }
  s4n += 2;
  log(`  ${qt.tag}: pos common w=${wP1} (=n1*n2=${n1r}*${n2r}); r(${qt.P1})=${rP1}=-n1*den(tau N2); r(${qt.P2})=${rP2}=-den(tau N1)*n2; table w match: ${wOk}, |r| match: ${rOk}`);
}
ok(s4n, `monomial image + pos table identity checks; S4_BAD=${s4bad}`);

// ---- S5: spans via the E2 master equation ----
log(``);
log(`== S5: spans from master equation d2 roots; shared neg span; crossed pos spans ==`);
function spanCandidates(w, r) {
  // Q_{w,r}(d2) = (r-3w)d2^2 - (r-w)(r-3w)d2 - 2(rw(r-w)+3w+r) = 0; d1 = d2+w
  const four = 4n;
  const A = r - three * w, Bq = -(r - w) * (r - three * w), C = -two * (r * w * (r - w) + three * w + r);
  if (A === zero) return null; // linear degenerate
  const disc = Bq * Bq - four * A * C;
  if (disc < zero) return null;
  const s = isqrtB(disc);
  if (s * s !== disc) return null;
  const res = [];
  for (const sgn of [one, -one]) {
    const num = -Bq + sgn * s;
    if (num % (two * A) === zero) {
      const d2 = num / (two * A);
      const d1 = d2 + w;
      const mx = [zero, d1, d2, r].reduce((x, y) => y > x ? y : x);
      const mn = [zero, d1, d2, r].reduce((x, y) => y < x ? y : x);
      res.push({ d1, d2, span: mx - mn });
    }
  }
  return res.length ? res : null;
}
let s5bad = 0, s5n = 0;
for (const cd of chainData) {
  const { qt, n1, n2, w, rA, rB } = cd;
  // neg side: both points, all companion roots; find the root whose span matches the table
  const t1b = byName.get(qt.N1), t2b = byName.get(qt.N2);
  const sp1 = spanCandidates(t1b.w, t1b.r), sp2 = spanCandidates(t2b.w, t2b.r);
  const sp1ok = sp1 && sp1.some(x => x.span === t1b.span);
  const sp2ok = sp2 && sp2.some(x => x.span === t2b.span);
  if (!sp1ok) { bad(`S5 ${qt.tag}: ${qt.N1} span recompute mismatch (table ${t1b.span}, got ${sp1 ? sp1.map(x => x.span).join(',') : 'none'})`); s5bad++; }
  if (!sp2ok) { bad(`S5 ${qt.tag}: ${qt.N2} span recompute mismatch (table ${t2b.span}, got ${sp2 ? sp2.map(x => x.span).join(',') : 'none'})`); s5bad++; }
  s5n += 2;
  const sharedOk = t1b.span === t2b.span;
  if (!sharedOk) { bad(`S5 ${qt.tag}: neg spans differ`); s5bad++; }
  s5n++;
  log(`  ${qt.tag}: span(${qt.N1})=${t1b.span} span(${qt.N2})=${t2b.span} shared=${sharedOk}; d2 roots N1: ${sp1 ? sp1.map(x => `${x.d2}(span ${x.span})`).join(', ') : 'n/a'}`);
  // pos side (Q1/Q2): crossed spans
  if (qt.tag !== 'DEG') {
    const tp1 = byName.get(qt.P1), tp2 = byName.get(qt.P2);
    const spp1 = spanCandidates(tp1.w, tp1.r), spp2 = spanCandidates(tp2.w, tp2.r);
    const ok1 = spp1 && spp1.some(x => x.span === tp1.span), ok2 = spp2 && spp2.some(x => x.span === tp2.span);
    if (!ok1) { bad(`S5 ${qt.tag}: ${qt.P1} span recompute mismatch`); s5bad++; }
    if (!ok2) { bad(`S5 ${qt.tag}: ${qt.P2} span recompute mismatch`); s5bad++; }
    s5n += 2;
    const cross1 = tp1.span === abs(rB), cross2 = tp2.span === abs(rA);
    if (!cross1 || !cross2) { bad(`S5 ${qt.tag}: crossed span/r identity fails`); s5bad++; }
    s5n += 2;
    log(`  ${qt.tag}: span(${qt.P1})=${tp1.span} = |r(${qt.N2})|=${abs(rB)}: ${cross1}; span(${qt.P2})=${tp2.span} = |r(${qt.N1})|=${abs(rA)}: ${cross2}`);
  }
}
ok(s5n, `span checks (master equation recompute + shared/crossed); S5_BAD=${s5bad}`);

// ---- S6: search all neg-neg pairs for the master identity ----
log(``);
log(`== S6: search all neg-neg census pairs for master identity hits (both variants, both orientations) ==`);
const negs = branches.filter(br => br.type === 'neg');
let hits = [], tested = 0;
for (let i = 0; i < negs.length; i++) for (let j = 0; j < negs.length; j++) {
  if (i === j) continue;
  const n1 = negs[i], n2 = negs[j]; // ordered: n1 = "pair-1 side" (G1 side), n2 = "pair-2 side"
  const s1 = n1.p + n1.q, t1 = n1.p - n1.q, G1 = gcdB(s1, t1) || one;
  const s2 = n2.p + n2.q, t2 = n2.p - n2.q, G2 = gcdB(s2, t2) || one;
  tested++;
  // k=1 variant: pair-2 is g'=9 type (3|s2); identity: 18 p1q1 p2q2 - s1^2 s2^2 = 9 G1^2
  if (s2 % three === zero) {
    const lhs = eighteen * n1.p * n1.q * n2.p * n2.q - s1 * s1 * s2 * s2;
    if (lhs === nine * G1 * G1) hits.push({ n1, n2, k: one, G1, G2, s1, t1, s2, t2 });
  }
  // k=0 variant: pair-2 is g'=1 type (3 !| s2); identity: 2 p1q1 (2p2+q2)(p2+2q2) - s1^2 s2^2 = G1^2
  if (s2 % three !== zero) {
    const lhs = two * n1.p * n1.q * (two * n2.p + n2.q) * (n2.p + two * n2.q) - s1 * s1 * s2 * s2;
    if (lhs === G1 * G1) hits.push({ n1, n2, k: zero, G1, G2, s1, t1, s2, t2 });
  }
}
log(`ordered pairs tested: ${tested}; master identity hits: ${hits.length}`);
const known = new Set(['neg(53,41)|neg(33973,17876)', 'neg(65,41)|neg(46804,28013)', 'neg(1,1)|neg(5,4)', 'neg(1368457,710905)|neg(5,4)']);
let s6bad = 0, s6n = 0, newHits = 0;
for (const h of hits) {
  const key = `${h.n1.name}|${h.n2.name}`;
  const isKnown = known.has(key);
  // verify the chain for EVERY hit: predicted points on-branch
  const d1p = h.s1 / h.G1, n1r = h.t1 / h.G1;
  const d2p = h.s2 / h.G2, n2r = h.t2 / h.G2;
  const m2 = h.k === one ? h.s2 / three : h.s2;
  const wPred = -d1p * m2;
  const rA = d1p * h.t2, rB = n1r * d2p;
  const onA = h.n1.a * wPred * wPred - h.n1.b * rA * rA === h.n1.c;
  const onB = h.n2.a * wPred * wPred - h.n2.b * rB * rB === h.n2.c;
  if (!onA || !onB) { bad(`S6 hit ${key} k=${h.k}: predicted points off-branch (A:${onA} B:${onB})`); s6bad++; }
  s6n += 2;
  const tag = isKnown ? 'KNOWN' : 'NEW';
  if (!isKnown) newHits++;
  // span of the predicted points (informational; may be beyond census box)
  let spA = 'n/a', spB = 'n/a';
  const rAroots = spanCandidates(wPred, rA), rBroots = spanCandidates(wPred, rB);
  if (rAroots) spA = rAroots.map(x => x.span.toString()).join('/');
  if (rBroots) spB = rBroots.map(x => x.span.toString()).join('/');
  log(`  ${tag} ${key} k=${h.k}: w=${wPred} r(${h.n1.name})=${rA} r(${h.n2.name})=${rB} on-branch A/B: ${onA}/${onB} spans A:${spA} B:${spB}`);
}
ok(s6n, `hit chain on-branch checks; S6_BAD=${s6bad}; NEW hits beyond known collisions: ${newHits}`);
// S6b: Pell-type reformulation of the master identity for every hit:
//   A2*s1^2 - 9*p2q2*t1^2 = 18*G1^2   (A2 = raw a-coefficient of N2), and pair-2 side conditions
log(``);
log(`== S6b: Pell-type reformulation A2*s1^2 - 9*p2q2*t1^2 = 18*G1^2 + side conditions (3|s2, G2=1) ==`);
let s6bbad = 0, s6bn = 0;
for (const h of hits) {
  const A2 = nine * h.n2.p * h.n2.q - two * h.s2 * h.s2; // raw a of N2
  const lhs = A2 * h.s1 * h.s1 - nine * h.n2.p * h.n2.q * h.t1 * h.t1;
  const rhs = 18n * h.G1 * h.G1;
  const side = h.s2 % three === zero && h.G2 === one;
  if (lhs !== rhs) { bad(`S6b ${h.n1.name}|${h.n2.name}: Pell-type lhs=${lhs} != rhs=${rhs}`); s6bbad++; }
  if (!side) { bad(`S6b ${h.n1.name}|${h.n2.name}: side conditions fail (3|s2:${h.s2 % three === zero}, G2=${h.G2})`); s6bbad++; }
  s6bn += 2;
  log(`  ${h.n1.name}|${h.n2.name}: A2=${A2} Pell-type ${lhs === rhs ? 'HOLDS' : 'FAILS'}; 3|s2:${h.s2 % three === zero}; G2=${h.G2}`);
}
ok(s6bn, `Pell-type reformulation + side conditions; S6b_BAD=${s6bbad}`);

// ---- S7: Pell family theorem (s^2 - 10 t^2 = 4), n = 0..6, incl. two beyond-box predictions ----
log(``);
log(`== S7: Pell family s^2-10t^2=4 (recurrence (s,t)->(19s+60t, 6s+19t)): full quartet theorem ==`);
// family quartet: N1=neg((s+t)/2,(s-t)/2), P1=pos((s+3t)/2,(s-3t)/2), N2=neg(5,4), P2=pos(2,1)
// points: N1 (-3s/2, s/2); N2 (-3s/2, 9t/2); P1 (t/2, -9t/2); P2 (t/2, -s/2)
// closed-form d2 roots (proved): N1 {s+2t, s-2t}; N2 {s+2t, (s+5t)/2}; P1 {(s-5t)/2, -(s+5t)/2}; P2 {(s-5t)/2, 2t-s}
// spans (proved, n>=1): N1,N2 points s+2t; P1 point 9t/2; P2 point s/2. n=0: N1,N2 spans 3.
// crossed: span(P1)=r(N2)=9t/2, span(P2)=r(N1)=s/2. common neg w=-3s/2, common pos w=t/2.
let s7bad = 0, s7n = 0;
{
  const n2b = byName.get('neg(5,4)'), p2b = byName.get('pos(2,1)');
  let s = two, t = zero; // n=0: 2(19+6sqrt10)^0 = 2
  for (let n = 0; n <= 6; n++) {
    if (s * s - ten * t * t !== four) { bad(`S7 n=${n}: Pell fails`); s7bad++; }
    s7n++;
    const P1name = `pos(${((s + three * t) / two)},${((s - three * t) / two)})`;
    const N1name = `neg(${((s + t) / two)},${((s - t) / two)})`;
    // build N1, P1 triples directly (n=5,6 beyond census)
    function br(type, p, q) { const [A, Bc, C] = rawBranch(type, p, q); const [a, b, c] = primitive(A, Bc, C); return { type, p, q, a, b, c, name: `${type}(${p},${q})` }; }
    const N1 = br('neg', (s + t) / two, (s - t) / two);
    const P1 = t === zero ? null : br('pos', (s + three * t) / two, (s - three * t) / two);
    // four points on-branch
    const pts = {
      N1: [-three * s / two, s / two], N2: [-three * s / two, nine * t / two],
      P1: P1 ? [t / two, -nine * t / two] : null, P2: [t / two, -s / two]
    };
    const on = {};
    on.N1 = N1.a * pts.N1[0] ** two - N1.b * pts.N1[1] ** two === N1.c;
    on.N2 = n2b.a * pts.N2[0] ** two - n2b.b * pts.N2[1] ** two === n2b.c;
    if (P1) on.P1 = P1.a * pts.P1[0] ** two - P1.b * pts.P1[1] ** two === P1.c;
    on.P2 = p2b.a * pts.P2[0] ** two - p2b.b * pts.P2[1] ** two === p2b.c;
    for (const k of Object.keys(on)) { if (!on[k]) { bad(`S7 n=${n}: ${k} point off-branch`); s7bad++; } s7n++; }
    // same-field pair check D(P1)/D(N1) = 9
    if (P1) { const dr = (P1.a * P1.b) / (N1.a * N1.b); if (dr !== nine) { bad(`S7 n=${n}: D ratio ${dr} != 9`); s7bad++; } s7n++; }
    // closed-form roots + spans via master equation
    const rootsOf = (w, r) => spanCandidates(w, r).map(x => x.d2).sort((x, y) => (x < y ? -1 : 1));
    const cf = {
      N1: [s - two * t, s + two * t].sort((x, y) => (x < y ? -1 : 1)),
      N2: [s + two * t, (s + five * t) / two].sort((x, y) => (x < y ? -1 : 1)),
      P1: P1 ? [-(s + five * t) / two, (s - five * t) / two].sort((x, y) => (x < y ? -1 : 1)) : null,
      P2: [two * t - s, (s - five * t) / two].sort((x, y) => (x < y ? -1 : 1))
    };
    for (const k of ['N1', 'N2', 'P2']) {
      const got = rootsOf(pts[k][0], pts[k][1]);
      const exp = cf[k];
      const eq = got.length === exp.length && got.every((v, i) => v === exp[i]);
      if (!eq) { bad(`S7 n=${n} ${k}: d2 roots ${got.join(',')} != closed form ${exp.join(',')}`); s7bad++; }
      s7n++;
    }
    if (P1) {
      const got = rootsOf(pts.P1[0], pts.P1[1]);
      const eq = got.length === cf.P1.length && got.every((v, i) => v === cf.P1[i]);
      if (!eq) { bad(`S7 n=${n} P1: d2 roots ${got.join(',')} != closed form ${cf.P1.join(',')}`); s7bad++; }
      s7n++;
    }
    // span formulas
    const spanN = t === zero ? three : s + two * t; // n=0: 3; n>=1: s+2t
    const spanP2 = t === zero ? two : s / two;     // n=0: 2 (degenerate crossed identity fails); n>=1: s/2
    const spans = { N1: spanCandidates(...pts.N1).map(x => x.span), N2: spanCandidates(...pts.N2).map(x => x.span), P2: spanCandidates(...pts.P2).map(x => x.span) };
    if (P1) spans.P1 = spanCandidates(...pts.P1).map(x => x.span);
    const spOK = spans.N1.every(x => x === spanN) && spans.N2.every(x => x === spanN) && spans.P2.every(x => x === spanP2) && (!P1 || spans.P1.every(x => x === nine * t / two));
    if (!spOK) { bad(`S7 n=${n}: span formula fails: ${JSON.stringify(spans, (k, v) => typeof v === 'bigint' ? v.toString() : v)}`); s7bad++; }
    s7n++;
    // crossed identities: span(P1)=r(N2)=9t/2, span(P2)=r(N1)=s/2
    if (P1) { if (!(nine * t / two === pts.N2[1] && s / two === pts.N1[1])) { bad(`S7 n=${n}: crossed r identity`); s7bad++; } s7n++; }
    // census min-point match for n<=4 (N1 and P1 in census)
    if (n <= 4) {
      const t1b = byName.get(N1name);
      if (t1b) { const m = t1b.w === pts.N1[0] && abs(t1b.r) === abs(pts.N1[1]) && t1b.span === spanN; if (!m) { bad(`S7 n=${n}: N1 table min mismatch`); s7bad++; } s7n++; }
      if (P1) { const tp = byName.get(P1name); if (tp) { const m = tp.w === pts.P1[0] && abs(tp.r) === abs(pts.P1[1]) && tp.span === nine * t / two; if (!m) { bad(`S7 n=${n}: P1 table min mismatch`); s7bad++; } s7n++; } }
    }
    log(`  n=${n}: ${N1name}${P1 ? ' / ' + P1name : ' (P1 degenerate)'}; w_neg=${-three * s / two} w_pos=${t / two}; spans N1/N2=${spanN} P1=${P1 ? nine * t / two : '-'} P2=${spanP2}; on-branch ${Object.keys(on).map(k => k + ':' + on[k]).join(' ')}${n >= 5 ? '  [BEYOND-CENSUS PREDICTION]' : ''}`);
    // advance recurrence
    const s2 = nineteen * s + 60n * t, t2 = 6n * s + nineteen * t; s = s2; t = t2;
  }
}
ok(s7n, `Pell family theorem checks (n=0..6, closed-form roots, span formulas, census match n<=4); S7_BAD=${s7bad}`);


log(``);
log(`== FINAL ==`);
log(`TOTAL_BAD=${TOTAL_BAD}`);
log(`QUARTET_MASTER_${TOTAL_BAD === 0 ? 'PASS' : 'FAIL'}`);
fs.writeFileSync(path.join(__dirname, '..', 'output', 'quartet_master.log'), out.join('\n') + '\n');
console.log(out.join('\n'));
