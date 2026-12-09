// necessity_scan.js v3: resolve the K1949 open problem "Dsm = 1 (mod 3) necessity" for
// same-field E2 branch pairs (D ratio exactly 9). (v3: rebuilt twice after sandbox environment
// resets lost the sources; same checks, line formats documented in the kit README.)
//
// THEOREM (proved in K1950; this script machine-checks it):
//   Let beta=(a,b,c) be a primitive neg(p,q) E2 branch (a+c=9b), g' = gcd(9b, a, 9(a-b)).
//   For primitive neg branches g' is always in {1,9} (v3(a) in {0} or >=2, since
//   a = (9pq-2(p+q)^2)/g0, 3 | A iff 3 | (p+q) iff 9 | A, and 3 !| g0 for minimal (p,q)).
//   Then (beta, Phi(beta)) with Phi = reduce(9b, a, 9(a-b)) is a same-field pair with
//   D ratio 9/g'^2 = 9 (g'=1: neg side is LO, D_lo = ab; g'=9: Phi image is LO, D_lo = ab/9).
//   If additionally BOTH branch equations
//       beta:      a w^2 - b r^2 = c
//       Phi(beta): (9b/g')w^2 - (a/g')r^2 = 9(a-b)/g'
//   have integer solutions, then 3 does NOT divide D_lo:
//     g'=1, 3|b: Phi equation mod 3 forces 3|r, then r=3r1 gives r1^2 = 2 (mod 3);
//     g'=9 (a=9a1, gcd(a1,b)=1): 3|a1 => Phi eq mod 3: w^2 = 2 impossible;
//           3|b => v3(b)=1 forced (g'=9 needs 3|(p+q); v3(pq)>=2 would need 9|p or 9|q,
//                   contradicting 3|(p+q) for minimal (p,q)), Phi eq mod 9: w^2 = 2 (mod 3).
//   In EVERY case the Phi-image equation is the obstructed side (HI side for g'=1, LO for g'=9).
//   With K1949 T4 (solvable branch equation => D not= 2 mod 3; applies to beta directly and
//   to the Phi image, whose triple also satisfies a+c=9b) this gives D_lo = 1 (mod 3).
//   WITHOUT solvability the claim FAILS: e.g. neg(5,3) x pos(7,1), D_lo = 105 = 0 (mod 3),
//   a genuine Phi-pair, but the Phi-image equation 135w^2-7r^2=-72 has no integer solutions
//   (pointless) - this script emits an explicit modular death certificate (exhaustive check
//   of the Phi equation modulo 3, then 9, then 27).
//
// NEW THEOREM (Phi parameter action; proved by expansion, machine-verified here):
//   neg_raw(p,q) = (A,B,C)  =>  pos_raw(2p-q, 2q-p) = (9B, A, 9(A-B))   [componentwise]
//   pos_raw(p,q) = (A,B,C)  =>  neg_raw(2p+q, p+2q) = (9B, A, 9(A-B))   [componentwise]
//   Hence Phi(beta) is ALWAYS a parameter-solvable branch of the OPPOSITE type (K1948's census
//   observation "Phi image is a pos branch" becomes a theorem), and Phi^2 sends (p,q)->(3p,3q),
//   i.e. Phi is an involution on primitive triples.
//
// Checks over all neg(p,q), 1<=q<=p<=N (branches deduped by primitive triple):
//   S1  distinct-branch pair census: all cross/same-type pairs with D ratio 9,
//       plus the Phi-pair census via the explicit parameter maps (in-box images).
//   S2  for every Phi-pair (g' in {1,9}): D_lo mod 3; if 0, emit + verify the modular
//       death certificate of the Phi-image side (per-instance rigorous proof of
//       pointlessness). Count: dead-by-certificate must equal count of D_lo=0 pairs.
//   S3  g'=9 pairs with D_lo = 2 (mod 3) (would need image-side T4/pos-form): count.
//   S4  Phi parameter identity at every branch; in-box membership of Phi images;
//       D mod 3 census (T4 cross-check).
//   S5  the 14 census pairs (K1948) appear as Phi-pairs with D_lo = 1 (mod 3).
// Exact arithmetic: D <= 9p^2q^2; BigInt throughout for D and triples.
//
// Usage: node necessity_scan.js N > out.log 2> progress.log
'use strict';
const t0 = Date.now();
const N = Number(process.argv[2] || '1000');
const B = BigInt;
const gcd = (x, y) => { x = Math.abs(x); y = Math.abs(y); while (y) { const t = x % y; x = y; y = t; } return x; };
const gcdB = (x, y) => { x = x < 0n ? -x : x; y = y < 0n ? -y : y; while (y) { const t = x % y; x = y; y = t; } return x; };
function isqrtB(n) { if (n < 2n) return n; const bits = BigInt(n.toString(2).length); let x = 1n << (bits / 2n + 1n); let y = (x + n / x) >> 1n; while (y < x) { x = y; y = (x + n / x) >> 1n; } return x; }
const isSqB = n => { if (n < 0n) return false; const s = isqrtB(n); return s * s === n; };

function rawTriple(type, p, q) {
  const s = p + q, d = p - q, m = p * q;
  if (type === 'pos') return [9 * m + 2 * d * d, m, -2 * d * d];
  return [9 * m - 2 * s * s, m, 2 * s * s];
}
function primitiveOf(type, p, q) {
  const [A, Bc, C] = rawTriple(type, p, q);
  const g = gcd(gcd(Math.abs(A), Math.abs(Bc)), Math.abs(C));
  return [A / g, Bc / g, C / g];
}

// enumerate distinct branches (dedupe by primitive triple; skip invalid a<=0 and square D)
const posBranches = [], negBranches = [];
const seen = new Set();
let paramDupes = 0, squareD = 0, invalid = 0;
for (let typeI = 0; typeI < 2; typeI++) {
  const type = typeI === 0 ? 'pos' : 'neg';
  for (let p = 1; p <= N; p++) {
    for (let q = 1; q <= p; q++) {
      const [A, Bc, C] = rawTriple(type, p, q);
      if (A <= 0) { invalid++; continue; }
      const g = gcd(gcd(A, Bc), C);
      const a = A / g, b = Bc / g, c = C / g;
      const D = B(a) * B(b);
      if (D <= 0n || isSqB(D)) { squareD++; continue; }
      const key = `${a},${b},${c}`;
      if (seen.has(key)) { paramDupes++; continue; }
      seen.add(key);
      const br = { type, p, q, name: `${type}(${p},${q})`, a, b, c, D };
      (type === 'pos' ? posBranches : negBranches).push(br);
    }
  }
}
console.error(`branches: ${posBranches.length + negBranches.length} distinct (${negBranches.length} neg), ${paramDupes} param-dupes, ${squareD} square-D, ${invalid} invalid(a<=0), ${Date.now() - t0}ms`);

// S4: D mod 3 census over all distinct branches (T4 predicts D=2 count 0)
const m3 = [0, 0, 0];
for (const br of [...posBranches, ...negBranches]) m3[Number(br.D % 3n)]++;
console.log(`# S4 distinct-branch D mod 3 census (N=${N}): D=0: ${m3[0]}, D=1: ${m3[1]}, D=2: ${m3[2]} (T4 predicts 0 for D=2)`);

// Phi machinery
function phiOf(br) {
  const g = gcdB(gcdB(B(9) * B(br.b), B(br.a)), B(9) * B(B(br.a) - B(br.b)));
  return { a: (9n * B(br.b)) / g, b: B(br.a) / g, c: (9n * B(B(br.a) - B(br.b))) / g, g };
}
// modular solvability of a w^2 - b r^2 = c (mod m): exhaustive
function solvMod(a, b, c, m) {
  // a w^2 - b r^2 = c (mod m)  <=>  a w^2 = c + b r^2 (mod m): exhaustive
  const aM = ((a % B(m)) + B(m)) % B(m), bM = ((b % B(m)) + B(m)) % B(m), cM = ((c % B(m)) + B(m)) % B(m);
  const sw = new Set();
  for (let w = 0n; w < B(m); w++) sw.add((aM * w * w) % B(m));
  for (let r = 0n; r < B(m); r++) {
    const t = (cM + bM * r * r) % B(m);
    if (sw.has(t)) return true;
  }
  return false;
}
// death certificate of the Phi-image equation: first modulus in {3,9,27} with no solution
function deathCert(ph) {
  for (const m of [3, 9, 27]) if (!solvMod(ph.a, ph.b, ph.c, m)) return m;
  return 0;
}

// S2/S3: Phi-pairs over distinct neg branches
let phi9 = 0, dlo0 = 0, dlo0Dead = 0, dlo0DeadFail = 0, dlo2g9 = 0;
const gprimeCount = new Map();
const examples = [];
for (const br of negBranches) {
  const ph = phiOf(br);
  const gN = Number(ph.g);
  gprimeCount.set(gN, (gprimeCount.get(gN) || 0) + 1);
  if (gN !== 1 && gN !== 9) continue;
  phi9++;
  const Dlo = gN === 1 ? br.D : ph.a * ph.b;
  const lo3 = Number(Dlo % 3n);
  if (gN === 9 && lo3 === 2) dlo2g9++;
  if (lo3 === 0) {
    dlo0++;
    const m = deathCert(ph);
    if (m === 0) {
      dlo0DeadFail++;
      if (examples.length < 12) examples.push(`${br.name} g'=${gN} D_lo=${Dlo} NO-CERT-FAILURE (solvable mod 27!)`);
    } else {
      dlo0Dead++;
      if (examples.length < 12) {
        const side = gN === 1 ? 'HI' : 'LO'; // the Phi image is the obstructed side
        examples.push(`${br.name} g'=${gN} D_lo=${Dlo} ${side}-side-dead: no soln mod ${m}: ${ph.a}w^2-${ph.b}r^2=${ph.c}`);
      }
    }
  }
}
console.log(`# S2 Phi-pairs (g' in {1,9}) over ${negBranches.length} distinct neg branches: ${phi9}`);
console.log(`# S2 D_lo mod 3 = 0: ${dlo0}, of which point-dead by explicit modular certificate: ${dlo0Dead}, CERTIFICATE FAILURES: ${dlo0DeadFail}`);
console.log(`# S3 g'=9 pairs with D_lo = 2 (mod 3) (need image-side T4): ${dlo2g9}`);
// S4: Phi-image structure via the EXPLICIT parameter action (new theorem, proved by expansion):
//   neg_raw(p,q) = (A,B,C)  =>  pos_raw(2p-q, 2q-p) = (9B, A, 9(A-B))   [componentwise]
//   pos_raw(p,q) = (A,B,C)  =>  neg_raw(2p+q, p+2q) = (9B, A, 9(A-B))   [componentwise]
// Hence Phi(beta) is ALWAYS a parameter-solvable branch of the OPPOSITE type (K1948's census
// observation "Phi image is a pos branch" becomes a theorem), and Phi^2 sends (p,q) -> (3p,3q),
// i.e. Phi is an involution on primitive triples. Here we machine-verify the identities at
// every distinct branch, and count how many image triples land inside the N-box.
let identOk = 0, identBad = 0, posIn = 0, posOut = 0;
const posSet = new Set(posBranches.map(b => `${b.a},${b.b},${b.c}`));
const negSet = new Set(negBranches.map(b => `${b.a},${b.b},${b.c}`));
for (const br of negBranches) {
  const [A, Bc, C] = rawTriple('neg', br.p, br.q);
  const [A2, B2, C2] = rawTriple('pos', 2 * br.p - br.q, 2 * br.q - br.p);
  if (A2 === 9 * Bc && B2 === A && C2 === 9 * (A - Bc)) identOk++; else identBad++;
  const ph = phiOf(br);
  if (posSet.has(`${ph.a},${ph.b},${ph.c}`)) posIn++; else posOut++;
}
let identOkP = 0, identBadP = 0;
for (const br of posBranches) {
  const [A, Bc, C] = rawTriple('pos', br.p, br.q);
  const [A2, B2, C2] = rawTriple('neg', 2 * br.p + br.q, br.p + 2 * br.q);
  if (A2 === 9 * Bc && B2 === A && C2 === 9 * (A - Bc)) identOkP++; else identBadP++;
}
console.log(`# S4 Phi parameter identity (Thm): neg->pos ok ${identOk} FAIL ${identBad}, pos->neg ok ${identOkP} FAIL ${identBadP}; Phi-image triple in pos-box: ${posIn}, out-of-box: ${posOut}`);
console.log(`# S3 g' distribution (top): ${[...gprimeCount.entries()].sort((x, y) => y[1] - x[1]).slice(0, 10).map(([k, v]) => `g'=${k}:${v}`).join(' ')}`);
for (const e of examples) console.log(`#   DEAD-CERT ${e}`);

// S5: the 14 census pairs (K1948)
const PAIRS14 = [
  ['pos(2,1)', 'neg(5,4)'], ['neg(25,13)', 'pos(37,1)'], ['neg(949,493)', 'pos(1405,37)'],
  ['neg(53,41)', 'pos(65,29)'], ['pos(16690,593)', 'neg(33973,17876)'], ['neg(65,41)', 'pos(89,17)'],
  ['pos(21865,3074)', 'neg(46804,28013)'], ['pos(25,2)', 'neg(52,29)'], ['neg(29,17)', 'pos(41,5)'],
  ['neg(277,145)', 'pos(409,13)'], ['pos(1018,101)', 'neg(2137,1220)'], ['neg(3977,2105)', 'pos(5849,233)'],
  ['neg(36037,18721)', 'pos(53353,1405)'], ['neg(1368457,710905)', 'pos(2026009,53353)'],
];
function branchOf(name) {
  const m = name.match(/^(pos|neg)\((\d+),(\d+)\)$/);
  const [a, b, c] = primitiveOf(m[1], Number(m[2]), Number(m[3]));
  return { a: B(a), b: B(b), c: B(c), D: B(a) * B(b) };
}
function phiOfB(tri) {
  const g = gcdB(gcdB(9n * tri.b, tri.a), 9n * (tri.a - tri.b));
  return { a: (9n * tri.b) / g, b: tri.a / g, c: (9n * (tri.a - tri.b)) / g, g };
}
const triEq = (x, y) => x.a === y.a && x.b === y.b && x.c === y.c;
let s5ok = 0, s5bad = 0;
for (const [nA, nB] of PAIRS14) {
  const A = branchOf(nA), Bs = branchOf(nB);
  const lo = A.D < Bs.D ? A : Bs, hi = A.D < Bs.D ? Bs : A;
  const loS = A.D < Bs.D ? nA : nB, hiS = A.D < Bs.D ? nB : nA;
  const Dlo = lo.D, Dhi = hi.D;
  const isPhi = triEq(hi, phiOfB(lo)) || triEq(lo, phiOfB(hi));
  const gg = phiOfB(lo).g;
  const ok = isPhi && Dhi === 9n * Dlo && Dlo % 3n === 1n;
  if (ok) s5ok++; else { s5bad++; console.log(`#   S5 FAIL ${loS} x ${hiS}: D_lo=${Dlo} mod3=${Dlo % 3n} ratio=${(Dhi / Dlo).toString()} phi=${isPhi} g'=${gg}`); }
}
console.log(`# S5 census 14 pairs: Phi-form + D ratio 9 + D_lo mod 3 = 1: ${s5ok}/14 OK, ${s5bad} FAIL`);

// S1: distinct-branch ratio-9 pair census (D-value multiplicity maps)
const posByD = new Map(), negByD = new Map();
for (const br of posBranches) posByD.set(br.D, (posByD.get(br.D) || 0) + 1);
for (const br of negBranches) negByD.set(br.D, (negByD.get(br.D) || 0) + 1);
let poslo = 0, neglo = 0, pospos = 0, negneg = 0;
for (const [D, cnt] of posByD) {
  poslo += cnt * (negByD.get(9n * D) || 0);        // pos is lo, neg has 9D
  neglo += cnt * (D % 9n === 0n ? (negByD.get(D / 9n) || 0) : 0); // neg is lo, pos has 9D
  pospos += cnt * (posByD.get(9n * D) || 0);        // unordered pos-pos, counted from lo
}
for (const [D, cnt] of negByD) negneg += cnt * (negByD.get(9n * D) || 0);
const posneg = poslo + neglo;
console.log(`# S1 distinct-branch ratio-9 pairs (N=${N}): pos-neg ${posneg} (pos-lo ${poslo}, neg-lo ${neglo}), pos-pos ${pospos}, neg-neg ${negneg}`);
// S1b: Phi-pair census via the explicit parameter maps (Thm): count distinct branches whose
// Phi-image triple is itself a distinct branch of the box (opposite type, always solvable).
let phiPosLo = 0, phiNegLo = 0;
for (const br of posBranches) {
  const ph = phiOf(br);
  if (ph.g === 1n && negSet.has(`${ph.a},${ph.b},${ph.c}`)) phiPosLo++;
}
for (const br of negBranches) {
  const ph = phiOf(br);
  if (ph.g === 1n && posSet.has(`${ph.a},${ph.b},${ph.c}`)) phiNegLo++;
}
console.log(`# S1b Phi-pairs with image triple in box (lo side, g'=1): pos-lo ${phiPosLo}, neg-lo ${phiNegLo} (Phi always flips type: no same-type Phi pairs)`);
console.log(`# necessity_scan v3 N=${N} done in ${Date.now() - t0}ms`);
