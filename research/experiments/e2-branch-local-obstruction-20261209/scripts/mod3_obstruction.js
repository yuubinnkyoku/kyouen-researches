// mod3_obstruction.js: E2 branch mod-3 point obstruction + same-field pair D_lo==1 (mod 3) necessity.
// s11 fast lane session 2026-12-09 (K1950 candidate).
//
// NEW THEORY (this session; paper proofs in the K item, machine checks here):
//   L1 (obstruction lemma, universal): primitive branch (a,b,c), a+c=9b, equation a w^2 - b r^2 = c.
//       If 3|b and 3|!a then NO integer points: mod 3, a w^2 = c = 9b-a = -a (mod 3) => w^2 = -1 = 2 (mod 3), impossible.
//   L1' (mod-9 obstruction, universal): if v3(a) = 1 the branch is ALSO empty: 3|a => 3|r (mod 3);
//       then a(w^2+1) = b(r^2+9) = 9b(r^2/9+1) forces v3(a)+v3(w^2+1) >= 2 => 3|(w^2+1) => w^2 = -1 (mod 3), impossible.
//   L2 (corollary, universal): every non-empty branch has 3|!b and v3(a) in {0} u [2,+inf).
//       If additionally D=ab=0 (mod 3) then (gcd(a,b)=1) 3|a (v3>=2) and every point has 3|r.
//   T1 (point divisibility law, universal): from a w^2 - b r^2 = c = 9b - a follows the IDENTITY
//       a(w^2+1) = b(r^2+9); with gcd(a,b)=1 (primitivity): every point (w,r) satisfies
//       b | w^2+1  and  a | r^2+9.  [2-line proof; machine-checked on all census points + walks]
//   T2 (local obstruction, universal; generalizes L1/L1'/L2 to all primes): for a prime p:
//       p|b (=> p|!a): w^2 = -1 (mod p) => p = 2 or p = 1 (mod 4) required; p = 3 (mod 4) => EMPTY.
//       p|a (=> p|!b): r^2 = -9 (mod p) => p = 2, 3, or p = 1 (mod 4); p = 3 (mod 4), p != 3 => EMPTY.
//       p = 3: 3|b => EMPTY (L1); 3|a => 3|r and v3(a) in {0,2} EXACTLY for non-empty
//       (v3(a)=1 => EMPTY by L1'; v3(a)>=3 i.e. 27|a => EMPTY: 27 | r^2+9 with r=3r1 forces
//        3 | r1^2+1, impossible). So: non-empty => b = 2^e * prod(p = 1 mod 4) and
//       a = 2^e' * 3^f * prod(p = 1 mod 4) with f in {0,2}; D = 0 (mod 3) <=> 9 || a.
//   T3 ((p,q) translation, universal): pos/neg(p,q) with a prime q* = 3 (mod 4), q* != 3,
//       dividing exactly one of p,q => q* | b, q* |! a after reduction => EMPTY.
//       Together with L3 (the mod-3 exactly-one class) this is a branch-space pruning law.
//   T4' (necessity, universal): same-field pair (beta_neg, Phi(beta_neg)) with both sides non-empty
//       and D ratio exactly 9 => D_lo = 1 (mod 3). Proof: g'=gcd(a,9)=3^min(v3(a),2); by L1' (or the
//       (p,q) mini-lemma v3(a)>=2 in the p=-q class) g' in {1,9} for non-empty neg branches;
//       ratio = 9/g'^2 in {9, 1/9}: g'=1 (neg is lo) or g'=9 (Phi image is lo).
//         g'=1: 3|!a; 3|b => beta empty (L1) => 3|!b; K1949 T4 (D != 2 mod 3) => ab = 1 (mod 3).
//         g'=9: 9|a => 3|!b (gcd(a,b)=1); Phi=(b,a/9,a-b); 3|(a/9) => Phi empty (L1 on Phi:
//               its b-coeff is a/9 = 0, its a-coeff is b != 0) => 3|!(a/9); K1949 T4 applied to the
//               pos branch Phi => (a/9)b != 2 mod 3 => = 1 (mod 3).
//       This closes K1949 next-issue (2): the unit-law hypothesis D_lo=1 (mod 3) is FORCED by
//       non-emptiness, so the shared fundamental unit structure is now unconditional for pairs.
//   PSI (involution, universal): Psi(a,b,c) = (9b, a, 9(a-b)) satisfies Psi^2 = 9*id, preserves
//       a+c=9b, flips the sign of c, multiplies D by exactly 9. Phi = reduce o Psi on neg triples,
//       reduction factor g' = gcd(a,9) = 3^min(v3(a),2). v3(a) + v3(a_Phi) = 2 (3|!b).
//   PHIINV (explicit inverse, universal): for a pos triple (a',b',c'), g' is DETERMINED by v3(a'):
//       v3(a')=0 => g'=9: Phi^{-1} = (9b', a', 9(a'-b')); v3(a')=1 => g'=3: (3b', a'/3, 3(a'-b'));
//       v3(a')>=2 => g'=1: (b', a'/9, a'-b'). Exactly one of the three candidates is ever valid.
//
// Checks (all deterministic, no timing lines):
//   S1  110-branch table: recompute primitive triples from (type,p,q); a+c=9b; gcd=1; min point on-branch.
//   S2  mod-3 census: D mod 3 distribution (78/32/0); all: 3|!b; D=0 mod 3 => 3|a and 3|r(min pt).
//   S3  emptiness demos: sample exactly-one-divisible-by-3 branches: mod-3 obstruction + brute force.
//   S4  Psi involution on all 110 triples: Psi^2=9id, a+c=9b, D x9, sign flip of c.
//   S5  Phi on all neg branches: g' distribution, pos-form, census membership (14 pairs), pair checks
//       (ratio 9, D_lo=1 mod 3, v3 pattern {0,2}), g'=3 same-D images not in census, 27|a list.
//   S6  independent same-field scan over all 110x109/2 pairs (rational-square D ratio): exactly 14,
//       all ratio 9, all pos-neg, all equal to (Phi(beta), beta).
//   S7  35 non-appearing Phi images: classify EMPTY (27|a => 3|(a/9), L1) vs OPEN.
//   S8  Phi^{-1}: v3(a')-determined candidate; uniqueness; Phi^{-1}(Phi(beta))=beta for all 49;
//       for the 14 pos pair members the unique candidate equals the neg partner triple.
//   S9  orbit walks on D=0 (mod 3) branches with CF-computable small units: every walked member 3|r.
//   S11 T1 divisibility law b | w^2+1, a | r^2+9 on all census min points.
//   S12 T2 factorization structure of a and b over all 110 branches (deterministic factorizer).
//   S13 T3 emptiness demos for primes 7, 11, 19 (3 mod 4) and 27|a triples.
//   S14 pairs table: lo/hi, D_lo, D_lo mod 3, flavor, CF-exceeded pairs included.
'use strict';
const fs = require('fs');
const crypto = require('crypto');
const path = require('path');
const B = BigInt;
const zero = 0n, one = 1n, two = 2n, three = 3n, nine = 9n;

function isqrtB(n) { if (n < two) return n; const bits = B(n.toString(2).length); let x = one << (bits / two + one); let y = (x + n / x) >> one; while (y < x) { x = y; y = (x + n / x) >> one; } if (x * x > n) throw new Error('isqrt'); return x; }
const isSquareB = n => { if (n < zero) return null; const s = isqrtB(n); return s * s === n ? s : null; };
const absB = x => x < zero ? -x : x;
const gcdB = (x, y) => { x = absB(x); y = absB(y); while (y) { const t = x % y; x = y; y = t; } return x; };
const gcd3 = (x, y, z) => gcdB(gcdB(x, y), z);
const mod3 = x => ((x % three) + three) % three;
const v3 = x => { x = absB(x); if (x === zero) return 99; let k = 0; while (x % three === zero) { x /= three; k++; } return k; };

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
// CF fundamental unit of x^2 - D y^2 = 1 (caps as in e2-unit-law common.js).
function fundamentalUnit(D, capIters, bitCap) {
  if (isSquareB(D)) return null;
  const a0 = isqrtB(D);
  const cap = B(capIters || 6000), bcap = B(bitCap || 8000);
  let m = zero, d = one, a = a0;
  let p2 = zero, p1 = one, q2 = one, q1 = zero;
  for (let i = 0n; i < cap; i++) {
    const p = a * p1 + p2, q = a * q1 + q2;
    p2 = p1; p1 = p; q2 = q1; q1 = q;
    if (p1 >> bcap !== zero) return null;
    const m2 = d * a - m;
    if ((D - m2 * m2) % d !== zero) throw new Error('CF inexact');
    const d2 = (D - m2 * m2) / d;
    if (d2 <= zero) throw new Error('CF d2');
    const a2 = (a0 + m2) / d2;
    m = m2; d = d2; a = a2;
    if (d === one && p * p - D * q * q === one) return [p, q];
  }
  return null;
}
const Psi = (a, b, c) => [nine * b, a, nine * (a - b)];
const Dof = (a, b) => a * b;

const out = [];
const log = s => { out.push(s); };
let TOTAL_BAD = 0;
const bad = (msg) => { TOTAL_BAD++; log(`!!! BAD: ${msg}`); };
const ok = (n, s) => log(`OK ${n}${s ? ' ' + s : ''}`);

// ---------------- S1: parse + recompute ----------------
const inPath = path.join(__dirname, 'branches_110.txt');
const inTxt = fs.readFileSync(inPath, 'utf8');
const inSha = crypto.createHash('sha256').update(inTxt).digest('hex');
const branches = [];
for (const line of inTxt.split('\n')) {
  if (!line || line.startsWith('#')) continue;
  const parts = line.split('|').map(s => s.trim());
  const span = Number(parts[0]);
  const wr = parts[1].replace(/[() ]/g, '').split(',').map(B);
  const nm = parts[3].match(/^(pos|neg)\((\d+),(\d+)\)$/);
  if (!nm) throw new Error('name parse: ' + parts[3]);
  const type = nm[1], p = B(nm[2]), q = B(nm[3]);
  const [A, Bc, C] = rawBranch(type, p, q);
  const [a, b, c] = primitive(A, Bc, C);
  branches.push({ span, w: wr[0], r: wr[1], type, p, q, name: parts[3], npts: Number(parts[4]), a, b, c, D: Dof(a, b) });
}
log(`# mod3_obstruction.js - E2 branch mod-3 point obstruction + same-field pair necessity (s11 lane 2026-12-09)`);
log(`# input: branches_110.txt sha256=${inSha}`);
log(``);
log(`== S1: table parse + primitive triple recompute ==`);
log(`branches parsed: ${branches.length}`);
let s1bad = 0;
for (const br of branches) {
  if (br.a + br.c !== nine * br.b) { bad(`S1 ${br.name}: a+c != 9b`); s1bad++; }
  if (gcd3(br.a, br.b, br.c) !== one) { bad(`S1 ${br.name}: not primitive`); s1bad++; }
  if (br.a * br.w * br.w - br.b * br.r * br.r !== br.c) { bad(`S1 ${br.name}: min point off-branch`); s1bad++; }
}
ok(branches.length * 3, `checks (a+c=9b, gcd=1, min-point on-branch); S1_BAD=${s1bad}`);
const negB = branches.filter(x => x.type === 'neg');
const posB = branches.filter(x => x.type === 'pos');
log(`pos branches: ${posB.length}, neg branches: ${negB.length}`);

// ---------------- S2: mod-3 census ----------------
log(``);
log(`== S2: mod-3 census over 110 branches ==`);
let d0 = 0, d1c = 0, d2c = 0, bdiv = 0, d0_a_div = 0, d0_r_div = 0, d1_ab_nondiv = 0, v3a1 = 0;
for (const br of branches) {
  const m = mod3(br.D);
  if (m === 0n) d0++; else if (m === 1n) d1c++; else d2c++;
  if (mod3(br.b) === 0n) { bdiv++; bad(`S2 ${br.name}: 3|b on a census (non-empty) branch - contradicts L2`); }
  if (v3(br.a) === 1) { v3a1++; bad(`S2 ${br.name}: v3(a)=1 on a census branch - contradicts L1'`); }
  if (m === 0n) {
    if (mod3(br.a) === 0n) d0_a_div++; else bad(`S2 ${br.name}: D=0 mod 3 but 3|!a (would be empty by L1)`);
    if (v3(br.a) < 2) bad(`S2 ${br.name}: D=0 mod 3 but v3(a)=${v3(br.a)} < 2 (contradicts L1')`);
    if (br.r % three === 0n) d0_r_div++; else bad(`S2 ${br.name}: D=0 mod 3 but min-point r != 0 mod 3 (contradicts L2)`);
  }
  if (m === 1n) { if (mod3(br.a) !== 0n && mod3(br.b) !== 0n) d1_ab_nondiv++; else bad(`S2 ${br.name}: D=1 mod 3 but 3|a or 3|b`); }
}
log(`D mod 3 distribution: D=0: ${d0}, D=1: ${d1c}, D=2: ${d2c} (K1949 T4 says D=2 impossible; expect 78/32/0)`);
log(`branches with 3|b: ${bdiv} (L2 says every non-empty branch has 3|!b; expect 0)`);
log(`branches with v3(a)=1: ${v3a1} (L1' says impossible for non-empty; expect 0)`);
log(`D=0 mod 3 branches with 3|a: ${d0_a_div}/${d0} (L2)`);
log(`D=0 mod 3 branches with min-point r=0 mod 3: ${d0_r_div}/${d0} (L2)`);
log(`D=1 mod 3 branches with 3|!a and 3|!b: ${d1_ab_nondiv}/${d1c}`);
ok(6, `S2 aggregate checks`);

// ---------------- S3: emptiness demos (L3) ----------------
log(``);
log(`== S3: emptiness demos - branches with exactly one of p0,q0 divisible by 3 (L3) ==`);
const demos = [['neg', 4, 3], ['neg', 1, 3], ['neg', 2, 3], ['neg', 7, 3], ['neg', 5, 3], ['pos', 3, 1], ['pos', 3, 2], ['pos', 6, 1], ['pos', 5, 3], ['pos', 12, 5]];
let s3bad = 0;
for (const [type, P, Q] of demos) {
  const p = B(P), q = B(Q);
  const [A, Bc, C] = rawBranch(type, p, q);
  const [a, b, c] = primitive(A, Bc, C);
  const obstructed = (mod3(b) === 0n && mod3(a) !== 0n);
  // brute force |w|,|r| <= 400 with Number arithmetic (values < 2^53)
  const R = 400;
  let sols = 0;
  const an = Number(a), bn = Number(b), cn = Number(c);
  for (let w = -R; w <= R && sols === 0; w++) for (let r = -R; r <= R; r++) {
    if (an * w * w - bn * r * r === cn) { sols++; break; }
  }
  const p0 = Number(p), q0 = Number(q);
  const exactlyOne = ((p0 % 3 === 0) !== (q0 % 3 === 0));
  log(`${type}(${P},${Q}): triple (${a},${b},${c})  3|b:${mod3(b) === 0n ? 'Y' : 'N'} 3|a:${mod3(a) === 0n ? 'Y' : 'N'}  exactly-one-of-p,q=0 mod3:${exactlyOne ? 'Y' : 'N'}  obstructed_by_L1:${obstructed ? 'Y' : 'N'}  brute-force-sols(|w|,|r|<=${R}):${sols}`);
  if (!exactlyOne) { bad(`S3 ${type}(${P},${Q}): demo selection error (not exactly-one-divisible)`); s3bad++; continue; }
  if (!obstructed) { bad(`S3 ${type}(${P},${Q}): L3 prediction failed (triple not in L1-empty class)`); s3bad++; }
  if (sols !== 0) { bad(`S3 ${type}(${P},${Q}): brute force found a solution - L1/L3 FALSE`); s3bad++; }
}
ok(demos.length, `demo branches all L1-obstructed and brute-force empty; S3_BAD=${s3bad}`);

log(``);
log(`== S3b: L1' emptiness demos - constructed primitive triples with v3(a)=1 (not (p,q)-form) ==`);
const demos2 = [[3, 1, 6], [6, 1, 3], [3, 2, 15], [12, 5, 33], [3, 5, 42]];
let s3bbad = 0;
for (const [an, bn, cn] of demos2) {
  const a = B(an), b = B(bn), c = B(cn);
  if (a + c !== nine * b) { bad(`S3b (${an},${bn},${cn}): a+c != 9b`); s3bbad++; continue; }
  if (gcd3(a, b, c) !== one) { bad(`S3b (${an},${bn},${cn}): not primitive`); s3bbad++; continue; }
  if (v3(a) !== 1) { bad(`S3b (${an},${bn},${cn}): v3(a) != 1 (demo selection)`); s3bbad++; continue; }
  const R = 400;
  let sols = 0;
  for (let w = -R; w <= R && sols === 0; w++) for (let r = -R; r <= R; r++) {
    if (an * w * w - bn * r * r === cn) { sols++; break; }
  }
  log(`triple (${a},${b},${c}): v3(a)=1  brute-force-sols(|w|,|r|<=${R}):${sols}  (L1' says empty: 3|a => 3|r, then a(w^2+1)=9b(r^2/9+1) => w^2=-1 mod 3)`);
  if (sols !== 0) { bad(`S3b (${an},${bn},${cn}): brute force found a solution - L1' FALSE`); s3bbad++; }
}
ok(demos2.length, `L1' demo triples all brute-force empty; S3b_BAD=${s3bbad}`);

// ---------------- S4: Psi involution ----------------
log(``);
log(`== S4: Psi(a,b,c) = (9b, a, 9(a-b)) involution on all 110 triples ==`);
let s4bad = 0;
for (const br of branches) {
  const [a1, b1, c1] = Psi(br.a, br.b, br.c);
  const [a2, b2, c2] = Psi(a1, b1, c1);
  if (!(a2 === nine * br.a && b2 === nine * br.b && c2 === nine * br.c)) { bad(`S4 ${br.name}: Psi^2 != 9id`); s4bad++; }
  if (a1 + c1 !== nine * b1) { bad(`S4 ${br.name}: Psi breaks a+c=9b`); s4bad++; }
  if (Dof(a1, b1) !== nine * br.D) { bad(`S4 ${br.name}: Psi D not x9`); s4bad++; }
  if (br.c !== zero && c1 !== zero && ((br.c > zero) !== (c1 < zero))) { bad(`S4 ${br.name}: Psi does not flip sign of c`); s4bad++; }
}
ok(branches.length * 4, `Psi^2=9id, a+c=9b preserved, D x9, sign(c) flipped; S4_BAD=${s4bad}`);
log(`note: neg(1,1) (a,b,c)=(1,1,8) maps to (9,1,0): c'=0 is the degenerate pos(1,1) form (D=9 square, collinear locus, no census points)`);

// ---------------- S5: Phi = reduce o Psi on neg branches ----------------
log(``);
log(`== S5: Phi on all ${negB.length} neg branches: g'=gcd(a,9), ratio, census membership, pairs ==`);
const triplesSet = new Map(); // key "a,b,c" -> branch
for (const br of branches) triplesSet.set(`${br.a},${br.b},${br.c}`, br);
const phiInfo = [];
let g1 = 0, g3 = 0, g9 = 0, censusMatch = 0, posForm = 0, a27 = 0;
const pairList = [];
for (const br of negB) {
  const gp = gcdB(br.a, nine); // = 3^min(v3(a),2) since gcd(a,b)=1... careful: gcd(a,9) directly
  const [A1, B1, C1] = Psi(br.a, br.b, br.c);
  const [a1, b1, c1] = primitive(A1, B1, C1);
  if (gcdB(A1, B1) !== gp) { bad(`S5 ${br.name}: reduction factor ${gcdB(A1, B1)} != gcd(a,9)=${gp}`); }
  if (gp === one) g1++; else if (gp === three) g3++; else if (gp === nine) g9++;
  const ratioNum = nine / (gp * gp); // D_phi / D_beta = 9/g'^2 as exact rational (num, den)
  const ratioDen = (gp * gp) / nine;
  const Dphi = Dof(a1, b1);
  if (Dphi * gp * gp !== nine * br.D) { bad(`S5 ${br.name}: D_phi != 9ab/g'^2`); }
  const isPosForm = c1 < zero;
  const isDegenerate = c1 === zero;
  if (isPosForm) posForm++;
  if (v3(br.a) >= 3) a27++;
  const match = triplesSet.get(`${a1},${b1},${c1}`);
  if (match) {
    censusMatch++;
    if (match.type !== 'pos') { bad(`S5 ${br.name}: Phi image matched a non-pos census branch ${match.name}`); }
    pairList.push({ neg: br, pos: match, gp, Dphi });
  }
  phiInfo.push({ br, gp, a1, b1, c1, Dphi, isPosForm, isDegenerate, match: match || null, v3a: v3(br.a) });
}
log(`g' distribution over ${negB.length} neg branches: g'=1: ${g1}, g'=3: ${g3}, g'=9: ${g9}`);
if (g3 !== 0) bad(`S5: g'=3 occurs on ${g3} non-empty neg branches - contradicts L1'/(p,q) mini-lemma`);
log(`g'=3 count is 0 as predicted: non-empty neg branches have v3(a) in {0} u [2,+inf), so g'=3^min(v3(a),2) in {1,9} only`);
log(`Phi images in pos-form (c'<0): ${posForm}/${negB.length} (neg(1,1) gives the degenerate c'=0 pos(1,1) form)`);
log(`Phi images matching census branches (pairs): ${censusMatch} (K1948: expect 14)`);
log(`neg branches with 27|a (Phi image provably EMPTY by L1): ${a27}`);
let s5bad = 0;
for (const pr of pairList) {
  const { neg, pos, gp, Dphi } = pr;
  // ratio exactly 9
  if (gp === one) { if (Dphi !== nine * neg.D) { bad(`S5 pair ${neg.name}: ratio != 9`); s5bad++; } }
  else if (gp === nine) { if (nine * Dphi !== neg.D) { bad(`S5 pair ${neg.name}: ratio != 9`); s5bad++; } }
  else { bad(`S5 pair ${neg.name}: g'=3 pair (same D) - unexpected`); s5bad++; }
  // D_lo mod 3 = 1 (T4' conclusion)
  const Dlo = gp === one ? neg.D : Dphi;
  if (mod3(Dlo) !== 1n) { bad(`S5 pair ${neg.name} x ${pos.name}: D_lo=${Dlo} != 1 mod 3 - T4' FALSE`); s5bad++; }
  // v3 pattern {0,2}
  const vlo = gp === one ? v3(neg.a) : v3(pos.a);
  const vhi = gp === one ? v3(pos.a) : v3(neg.a);
  if (!(vlo === 0 && vhi === 2) && !(vlo === 2 && vhi === 0)) { bad(`S5 pair ${neg.name}: v3 pattern {${vlo},${vhi}} != {0,2}`); s5bad++; }
  // lo side 3|!b, both sides 3|!b
  if (mod3(neg.b) === 0n || mod3(pos.b) === 0n) { bad(`S5 pair ${neg.name}: 3|b on a pair side`); s5bad++; }
}
ok(pairList.length * 4, `pair checks (ratio 9, D_lo=1 mod 3, v3 pattern {0,2}, 3|!b both sides); S5_BAD=${s5bad}`);
// g'=3 same-D images must not be census branches
let sameD = 0;
for (const fi of phiInfo) {
  if (fi.gp === three) {
    if (fi.match) { bad(`S5 ${fi.br.name}: g'=3 same-D Phi image IS a census branch`); }
    if (fi.Dphi !== fi.br.D) { bad(`S5 ${fi.br.name}: g'=3 but D_phi != D_beta`); }
    sameD++;
  }
}
log(`g'=3 (same-D Phi image) branches: ${sameD}; none matches a census branch (no same-discriminant pair in census)`);

// ---------------- S6: independent same-field scan ----------------
log(``);
log(`== S6: independent same-field scan over all ${branches.length} x ${branches.length - 1} / 2 pairs ==`);
const sfPairs = [];
for (let i = 0; i < branches.length; i++) for (let j = i + 1; j < branches.length; j++) {
  const x = branches[i], y = branches[j];
  const g = gcdB(x.D, y.D);
  const rx = x.D / g, ry = y.D / g;
  if (isSquareB(rx) !== null && isSquareB(ry) !== null) {
    sfPairs.push([x, y, rx, ry]);
  }
}
log(`pairs with D ratio a rational square: ${sfPairs.length} (K1948: expect exactly 14, all ratio 9, all pos-neg)`);
let s6bad = 0;
const sfKeys = new Set();
for (const [x, y, rx, ry] of sfPairs) {
  const ratioIs9 = (rx === one && isSquareB(ry) === three) || (ry === one && isSquareB(rx) === three);
  if (!ratioIs9) { bad(`S6 ${x.name} x ${y.name}: square ratio but not exactly 9 (${rx}/${ry})`); s6bad++; }
  if (x.type === y.type) { bad(`S6 ${x.name} x ${y.name}: same-type pair`); s6bad++; }
  // must coincide with a (Phi(beta), beta) pair from S5
  const key = new Set([x.name, y.name]);
  let found = null;
  for (const pr of pairList) if (key.has(pr.neg.name) && key.has(pr.pos.name)) found = pr;
  if (!found) { bad(`S6 ${x.name} x ${y.name}: not of the form (Phi(beta), beta)`); s6bad++; }
  sfKeys.add(`${x.name}|${y.name}`);
}
ok(sfPairs.length * 3, `scan pairs all ratio-9, pos-neg, and (Phi(beta),beta); S6_BAD=${s6bad}`);

// ---------------- S7: non-appearing Phi images ----------------
log(``);
log(`== S7: ${negB.length - censusMatch} non-appearing Phi images: EMPTY (L1) vs OPEN ==`);
let emptyCnt = 0, openCnt = 0, degen = 0;
for (const fi of phiInfo) {
  if (fi.match) continue;
  if (fi.isDegenerate) { degen++; log(`  ${fi.br.name}: degenerate c'=0 (pos(1,1) form, D square)`); continue; }
  const emptyByL1 = (mod3(fi.b1) === 0n && mod3(fi.a1) !== 0n);
  if (emptyByL1) { emptyCnt++; if (v3(fi.br.a) < 3) { bad(`S7 ${fi.br.name}: L1-empty Phi image but v3(a)=${fi.v3a} < 3 (classification mismatch)`); } }
  else { openCnt++; if (v3(fi.br.a) >= 3) { bad(`S7 ${fi.br.name}: v3(a)>=3 but Phi image not L1-empty (classification mismatch)`); } }
}
log(`non-appearing Phi images: L1-EMPTY (will NEVER appear at any box size): ${emptyCnt}, OPEN (non-empty possible, span beyond box): ${openCnt}, degenerate: ${degen}`);
ok(emptyCnt + openCnt + degen + censusMatch, `classification sums to ${negB.length} neg branches`);

// ---------------- S8: Phi^{-1} explicit ----------------
log(``);
log(`== S8: Phi^{-1} via v3(a')-determined candidate ==`);
function phiInv(a1, b1, c1) {
  const v = v3(a1);
  const gp = v === 0 ? nine : (v === 1 ? three : one);
  if ((gp * a1) % nine !== zero) return null;
  const a = gp * b1, b = (gp * a1) / nine, c = gp * (a1 - b1);
  if (c <= zero) return null;
  if (gcdB(a, b) !== one) return null;
  if (gcdB(a, nine) !== gp) return null;
  return [a, b, c];
}
let s8bad = 0, invOk = 0;
for (const fi of phiInfo) {
  const inv = phiInv(fi.a1, fi.b1, fi.c1);
  if (!inv) { bad(`S8 ${fi.br.name}: Phi^{-1} candidate invalid`); s8bad++; continue; }
  if (!(inv[0] === fi.br.a && inv[1] === fi.br.b && inv[2] === fi.br.c)) { bad(`S8 ${fi.br.name}: Phi^{-1}(Phi) != beta`); s8bad++; continue; }
  // uniqueness: the other two g' candidates must fail
  let validCnt = 0;
  for (const gp of [one, three, nine]) {
    if ((gp * fi.a1) % nine !== zero) continue;
    const a = gp * fi.b1, b = (gp * fi.a1) / nine, c = gp * (fi.a1 - fi.b1);
    if (c > zero && gcdB(a, b) === one && gcdB(a, nine) === gp) validCnt++;
  }
  if (validCnt !== 1) { bad(`S8 ${fi.br.name}: ${validCnt} valid Phi^{-1} candidates (expect exactly 1)`); s8bad++; continue; }
  invOk++;
}
ok(invOk, `Phi^{-1}(Phi(beta))=beta with a UNIQUE valid candidate for all ${negB.length} neg branches; S8_BAD=${s8bad}`);
// for the 14 pos pair members: candidate = neg partner
let s8pair = 0;
for (const pr of pairList) {
  const inv = phiInv(pr.pos.a, pr.pos.b, pr.pos.c);
  if (!inv || !(inv[0] === pr.neg.a && inv[1] === pr.neg.b && inv[2] === pr.neg.c)) { bad(`S8 pair ${pr.neg.name}: Phi^{-1}(pos member) != neg partner`); }
  else s8pair++;
}
ok(s8pair, `Phi^{-1}(pos pair member) = neg partner triple for all ${pairList.length} pairs`);

// ---------------- S9: orbit walks on D=0 mod 3 branches ----------------
log(``);
log(`== S9: orbit walks on D=0 (mod 3) branches (L2: every member r=0 mod 3) ==`);
let walked = 0, skippedCap = 0, skippedBig = 0, s9bad = 0, membersChecked = 0;
for (const br of branches) {
  if (mod3(br.D) !== 0n) continue;
  const unit = fundamentalUnit(br.D, 6000, 8000);
  if (!unit) { skippedCap++; continue; }
  const [u, v] = unit;
  if (u >= B('10000000000000')) { skippedBig++; continue; }
  if (u * u - br.D * v * v !== one) { bad(`S9 ${br.name}: unit equation fails`); s9bad++; continue; }
  const act = (w, r, s) => s > 0 ? [u * w + br.b * v * r, br.a * v * w + u * r] : [u * w - br.b * v * r, u * r - br.a * v * w];
  walked++;
  let cnt = 0;
  for (const [w0, r0] of [[br.w, br.r], [br.w, -br.r]]) {
    let cur = [w0, r0];
    for (const s of [-1, -1, -1, 1, 1, 1]) {
      cur = act(cur[0], cur[1], s);
      if (br.a * cur[0] * cur[0] - br.b * cur[1] * cur[1] !== br.c) { bad(`S9 ${br.name}: walked member off-branch`); s9bad++; }
      if ((cur[0] * cur[0] + one) % br.b !== zero || (cur[1] * cur[1] + nine) % br.a !== zero) { bad(`S9 ${br.name}: walked member violates T1 divisibility`); s9bad++; }
      if (cur[1] % three !== 0n) { bad(`S9 ${br.name}: walked member r=${cur[1]} NOT divisible by 3 - L2 FALSE`); s9bad++; }
      cnt++;
    }
  }
  membersChecked += cnt;
  log(`  ${br.name}: D=${br.D}, u=${u}, walked ${cnt} members, all r=0 mod 3: OK`);
}
log(`walked branches: ${walked} (members checked: ${membersChecked}), skipped CF-cap: ${skippedCap}, skipped u>=10^13: ${skippedBig}`);
ok(membersChecked, `walked members all satisfy 3|r; S9_BAD=${s9bad}`);

// ---------------- S11: T1 point divisibility law ----------------
log(``);
log(`== S11: T1 divisibility law b | w^2+1 and a | r^2+9 on all census min points ==`);
let s11bad = 0, s11n = 0;
for (const br of branches) {
  if ((br.w * br.w + one) % br.b !== zero) { bad(`S11 ${br.name}: b !| w^2+1`); s11bad++; }
  if ((br.r * br.r + nine) % br.a !== zero) { bad(`S11 ${br.name}: a !| r^2+9`); s11bad++; }
  s11n += 2;
}
ok(s11n, `divisibility checks on ${branches.length} min points; S11_BAD=${s11bad}`);

// ---------------- S12: T2 factorization structure of a and b ----------------
log(``);
log(`== S12: T2 factorization structure: b = 2^e prod(p=1 mod 4); a = 2^e' 3^f prod(p=1 mod 4), f in {0,2} ==`);
// deterministic factorizer: trial division to 10^6, then Pollard rho (fixed seeds), Miller-Rabin (fixed bases)
function isPrimeN(n) { // deterministic MR for n < 3.3e24
  if (n < 2n) return false;
  const small = [2n, 3n, 5n, 7n, 11n, 13n, 17n, 19n, 23n, 29n, 31n, 37n];
  for (const p of small) { if (n === p) return true; if (n % p === zero) return false; }
  let d = n - one, s = 0n; while (d % two === zero) { d /= two; s++; }
  for (const ab of small) {
    let x = one, e = d, base = ab;
    while (e > zero) { if (e & one) x = x * base % n; base = base * base % n; e >>= one; }
    if (x === one || x === n - one) continue;
    let okp = false;
    for (let i = 1n; i < s; i++) { x = x * x % n; if (x === n - one) { okp = true; break; } }
    if (!okp) return false;
  }
  return true;
}
function pollardRho(n) {
  if (n % two === zero) return two;
  let c = one;
  while (true) {
    let x = two, y = two, d = one;
    const f = v => (v * v + c) % n;
    while (d === one) { x = f(x); y = f(f(y)); d = gcdB(absB(x - y), n); }
    if (d !== n) return d;
    c++;
  }
}
function factorize(n) {
  n = absB(n);
  const f = [];
  for (let p = 2n; p <= 1000000n && p * p <= n; p++) { while (n % p === zero) { f.push(p); n /= p; } }
  if (n === one) return f;
  const stack = [n];
  while (stack.length) {
    const m = stack.pop();
    if (m === one) continue;
    if (isPrimeN(m)) { f.push(m); continue; }
    const d = pollardRho(m);
    stack.push(d, m / d);
  }
  return f.sort((x, y) => (x < y ? -1 : 1));
}
let s12bad = 0, bBad = 0, aBad = 0, fCount = { 0: 0, 2: 0 };
const aFactorStats = new Map(), bFactorStats = new Map();
for (const br of branches) {
  const fa = factorize(br.a), fb = factorize(br.b);
  for (const p of fa) aFactorStats.set(p, (aFactorStats.get(p) || 0) + 1);
  for (const p of fb) bFactorStats.set(p, (bFactorStats.get(p) || 0) + 1);
  // b: only 2 and primes 1 mod 4
  for (const p of fb) if (p !== two && p % 4n !== one) { bBad++; bad(`S12 ${br.name}: b has prime ${p} (not 2, not 1 mod 4) - contradicts T2`); s12bad++; }
  // a: only 2, 3, primes 1 mod 4; v3(a) in {0,2}
  for (const p of fa) if (p !== two && p !== three && p % 4n !== one) { aBad++; bad(`S12 ${br.name}: a has prime ${p} (not 2, not 3, not 1 mod 4) - contradicts T2`); s12bad++; }
  const f3 = fa.filter(p => p === three).length;
  if (f3 !== 0 && f3 !== 2) { bad(`S12 ${br.name}: v3(a)=${f3} not in {0,2} - contradicts T2`); s12bad++; }
  fCount[f3 === 0 ? 0 : 2]++;
  // D mod 3 consistency: D=0 <=> 9||a
  const m = mod3(br.D);
  if (m === 0n && f3 !== 2) { bad(`S12 ${br.name}: D=0 mod 3 but v3(a)=${f3}`); s12bad++; }
  if (m === 1n && f3 !== 0) { bad(`S12 ${br.name}: D=1 mod 3 but v3(a)=${f3}`); s12bad++; }
}
log(`branches with a forbidden prime in b: ${bBad}/110 (T2 says 0)`);
log(`branches with a forbidden prime in a (p=3 mod 4, p!=3): ${aBad}/110 (T2 says 0)`);
log(`v3(a) distribution: v3=0: ${fCount[0]}, v3=2: ${fCount[2]} (T2 says exactly {0,2}; expect 32/78)`);
log(`distinct primes dividing some a: ${[...aFactorStats.keys()].join(', ')}`);
log(`distinct primes dividing some b: ${[...bFactorStats.keys()].join(', ')}`);
ok(branches.length * 3, `T2 structure checks; S12_BAD=${s12bad}`);

// ---------------- S13: T3 emptiness demos for p = 3 (mod 4), p != 3, and 27|a ----------------
log(``);
log(`== S13: T3 emptiness demos - primes 7, 11, 19 dividing exactly one of p,q; and 27|a triples ==`);
const demos3 = [['neg', 7, 1], ['neg', 7, 2], ['neg', 11, 1], ['neg', 11, 3], ['pos', 7, 1], ['pos', 7, 2], ['pos', 11, 2], ['neg', 19, 1], ['pos', 19, 3], ['neg', 7, 5]];
let s13bad = 0;
for (const [type, P, Q] of demos3) {
  const p = B(P), q = B(Q);
  const [A, Bc, C] = rawBranch(type, p, q);
  const [a, b, c] = primitive(A, Bc, C);
  const fa = factorize(a), fb = factorize(absB(b));
  // find the obstructing prime: q* = 3 mod 4, q* != 3, dividing exactly one of p,q
  const qs = [P, Q].map(x => B(x)).find(x => { const v = factorize(x); return v.some(pr => pr % 4n === three && pr !== three); });
  const obstructPrimes = [...new Set([...fb.filter(x => x % 4n === three), ...fa.filter(x => x % 4n === three && x !== three)])];
  const R = 400;
  let sols = 0;
  const an = Number(a), bn = Number(b), cn = Number(c);
  for (let w = -R; w <= R && sols === 0; w++) for (let r = -R; r <= R; r++) {
    if (an * w * w - bn * r * r === cn) { sols++; break; }
  }
  log(`${type}(${P},${Q}): triple (${a},${b},${c})  obstructing-primes(p=3 mod 4) in ab: ${obstructPrimes.join(',') || 'NONE'}  brute-force-sols:${sols}`);
  if (obstructPrimes.length === 0) { bad(`S13 ${type}(${P},${Q}): no obstructing prime found (demo selection error)`); s13bad++; }
  if (sols !== 0) { bad(`S13 ${type}(${P},${Q}): brute force found a solution - T3 FALSE`); s13bad++; }
}
// 27|a demos
const demos4 = [[27, 1, -18], [27, 2, -9], [27, 5, 18], [54, 1, -45]];
for (const [an, bn, cn] of demos4) {
  const a = B(an), b = B(bn), c = B(cn);
  if (a + c !== nine * b) { bad(`S13b (${an},${bn},${cn}): a+c != 9b`); s13bad++; continue; }
  if (gcd3(a, b, c) !== one || v3(a) < 3) { bad(`S13b (${an},${bn},${cn}): selection error`); s13bad++; continue; }
  const R = 400;
  let sols = 0;
  for (let w = -R; w <= R && sols === 0; w++) for (let r = -R; r <= R; r++) {
    if (an * w * w - bn * r * r === cn) { sols++; break; }
  }
  log(`triple (${a},${b},${c}): v3(a)=${v3(a)}>=3  brute-force-sols:${sols}  (T2 says empty: 27 | r^2+9 with 3|r forces 3 | r1^2+1)`);
  if (sols !== 0) { bad(`S13b (${an},${bn},${cn}): brute force found a solution - T2 v3-part FALSE`); s13bad++; }
}
ok(demos3.length + demos4.length, `T3/27|a demo branches all brute-force empty; S13_BAD=${s13bad}`);

log(``);
log(`== S14: same-field pairs table (T4' conclusion D_lo=1 mod 3) ==`);
pairList.sort((x, y) => (x.neg.D < y.neg.D ? -1 : 1));
for (const pr of pairList) {
  const lo = pr.gp === one ? pr.neg : pr.pos;
  const hi = pr.gp === one ? pr.pos : pr.neg;
  const Dlo = pr.gp === one ? pr.neg.D : pr.Dphi;
  log(`  pair: lo=${lo.name} hi=${hi.name}  D_lo=${Dlo}  D_lo mod 3=${mod3(Dlo)}  flavor=${pr.gp === one ? 'g=1 (neg is lo)' : 'g=9 (pos is lo)'}  v3(a_lo)=${v3(lo.a)} v3(a_hi)=${v3(hi.a)}`);
}
const cfExceeded = pairList.filter(pr => pr.neg.name === 'neg(36037,18721)' || pr.neg.name === 'neg(1368457,710905)');
log(`CF-exceeded pairs covered by T4' (no unit computation needed): ${cfExceeded.length}/2 (neg(36037,18721)xpos(53353,1405), neg(1368457,710905)xpos(2026009,53353))`);

// ---------------- S15: monomial map scale kappa = |tau(lo)| for BOTH flavors (K1948 next-issue 3) ----------------
log(``);
log(`== S15: kappa^2 = -b_lo c_hi / (a_hi c_lo) = lambda_lo/mu_lo = tau_lo^2 on all 14 pairs (both flavors) ==`);
// universal proof (K item): with Phi^{-1} explicit, lo=(b,a/9,a-b), hi=(a,b,9b-a) (g'=9 flavor, 9|a):
//   kappa^2 = -((a/9)(9b-a))/(a(a-b)) = (a-9b)/(9(a-b)); tau_lo^2 = lam_lo/mu_lo with
//   lam_lo=(9b-a)/a, mu_lo=9(b-a)/a => (9b-a)/(9(b-a)) = (a-9b)/(9(a-b)). EQUAL.
// g'=1 flavor: lo=(a,b,c), hi=(9b,a,9(a-b)): kappa^2 = -(b*9(a-b))/(9b*c) = (b-a)/c = (a-b)/(a-9b);
//   tau_lo^2 = ((a-b)/b)/((a-9b)/b) = (a-b)/(a-9b). EQUAL. (kappa^2 formula itself is K1948 S4.)
function fracB(n, d) { if (d < zero) { n = -n; d = -d; } const g = gcdB(absB(n), absB(d)) || one; return [n / g, d / g]; }
const fBmul = (f, g) => fracB(f[0] * g[0], f[1] * g[1]);
const fBdiv = (f, g) => fracB(f[0] * g[1], f[1] * g[0]);
const fBeq = (f, g) => f[0] === g[0] && f[1] === g[1];
let s15bad = 0, s15n = 0;
for (const pr of pairList) {
  const lo = pr.gp === one ? pr.neg : pr.pos;
  const hi = pr.gp === one ? pr.pos : pr.neg;
  const kappa2 = fracB(-lo.b * hi.c, hi.a * lo.c);
  const lamLo = fracB(lo.a - lo.b, lo.b);
  const muLo = fracB(lo.a - nine * lo.b, lo.b);
  const tau2 = fBdiv(lamLo, muLo);
  if (!fBeq(kappa2, tau2)) { bad(`S15 pair ${lo.name}x${hi.name}: kappa^2=${kappa2[0]}/${kappa2[1]} != tau_lo^2=${tau2[0]}/${tau2[1]}`); s15bad++; }
  // direct check: monomial map P(w,r)=(k r, 3k w) with k^2=kappa2 sends the lo min point to an on-branch hi point (exact rational)
  // w' = k*r, r' = 3k*w => w'^2 = kappa2 * r^2, r'^2 = 9*kappa2 * w^2 (k rational; use squared form to stay exact)
  const k2num = kappa2[0], k2den = kappa2[1];
  // a_hi w'^2 - b_hi r'^2 = c_hi  <=>  a_hi*k2*r^2 - b_hi*9*k2*w^2 = c_hi
  const lhs = hi.a * k2num * lo.r * lo.r * k2den - hi.b * nine * k2num * lo.w * lo.w * k2den;
  const rhs = hi.c * k2den * k2den;
  if (lhs !== rhs) { bad(`S15 pair ${lo.name}x${hi.name}: monomial image of min point off-branch (rational)`); s15bad++; }
  s15n += 2;
}
ok(s15n, `kappa^2 = tau_lo^2 + monomial-image-on-branch checks over ${pairList.length} pairs; S15_BAD=${s15bad}`);

log(``);
log(`== FINAL ==`);
log(`TOTAL_BAD=${TOTAL_BAD}`);
log(`MOD3_OBSTRUCTION_${TOTAL_BAD === 0 ? 'PASS' : 'FAIL'}`);

fs.writeFileSync(path.join(__dirname, '..', 'output', 'mod3_obstruction.log'), out.join('\n') + '\n');
console.log(out.join('\n'));
