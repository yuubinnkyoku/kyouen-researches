// k63icount.js - machine verification of the K63-I-COUNT theory (I-type goodness count)
// THEORY (hand-proved skeleton; verified here):
//   For M odd, 3∤M, all primes ≡ 1 (mod 4), at q0=6:
//   - Fix first-quadrant reps pi_i of each prime factor p_i^{e_i}. Norm-M elements
//     (one per tuple): w(a) = prod pi_i^{a_i} conj(pi_i)^{e_i - a_i},
//     tuples a = (a_i), 0 <= a_i <= e_i. Tuples <-> elements bijectively
//     (pi_i and conj(pi_i) are non-associate primes).
//   - FLAVOR: pi ≡ conj(pi) (mod 2), so w(a) mod 2 = prod pi_i^{e_i} mod 2 is
//     SPLIT-INDEPENDENT ("flavor" F). If F ≡ 1 (mod 2) (Re odd): good <=> w ≡ ±1 (mod 3).
//     If F ≡ i (mod 2) (Re even): good <=> w ≡ ±i (mod 3).
//   - CONJ-INVARIANCE: goodness is conj-invariant; conj acts on tuples by
//     a_i -> e_i - a_i, whose only fixed point is the middle tuple a_i = e_i/2
//     (all e_i even), i.e. the REAL element w = sqrt(M). Good tuples therefore
//     come in conj-pairs plus possibly one self-conjugate singleton.
//   - SQUARE CORRECTION: if M is a perfect square, the middle tuple w = sqrt(M)
//     is always good (sqrt(M) ≡ ±1 mod 3, and flavor F = sqrt(M) mod 2 = 1,
//     so the target set is {±1}), but it contributes NO point: all rotations
//     (±sqrt M, 0), (0, ±sqrt M) have A = 0 or S = 0, and A = 0 ≢ kx (mod 6)
//     while S = 0 fails S > 0. Hence
//       k(M) = ( #{good tuples} - [M square] ) / 2.          [K63-I-COUNT]
//   - R1-MULTIPLICITY: an R1 prime (pi ≡ ±1 mod 3) contributes the CONSTANT residue
//     (±1)^e to each of its (e+1) tuple choices, and ±1 preserves both target sets,
//     so it multiplies the good-tuple count by (e+1). Its flavor factor pi^e mod 2
//     flips the target iff pi ≡ i (mod 2) and e is odd. Hence
//       #{good tuples}(M) = prod_R1 (e_i+1) * #{good tuples of M_red vs M's target},
//     where M_red drops all R1 prime powers. If the flavor is unflipped,
//     k(M) = prod_R1 (e_i+1) * k(M_red). If flipped, the reduced count runs
//     against the opposite target set (k_flip), which need not equal k(M_red):
//     counterexample M=325 = 5^2*13 (k=2, but naive R1-drop gives k(25)*2 = 0),
//     smallest flip-matters case; 8,061 flipped M ≤ 2*10^7 have k_flip ≠ k_red.
//   - I-type primes are never R1 (p ≡ 2 mod 3 ⟹ pi ≢ ±1 mod 3, since
//     pi ≡ ±1 would give p = pi*conj(pi) ≡ 1 mod 3), so M_red keeps an I-type prime.
// Modes:
//   verify BOUND    compare countFormula(M) vs direct enumeration k for all I-type M <= BOUND,
//                   and check R1-MULTIPLICITY + flip statistics
//   check M         print formula details for one M
const fs = require('fs');
const path = require('path');
const OUT = path.join(__dirname, '..', 'outputs');

function isPrime(n) {
  if (n < 2) return false;
  for (const sp of [2, 3, 5, 7, 11, 13, 17, 19, 23, 29, 31, 37]) if (n % sp === 0) return n === sp;
  let d = n - 1, r = 0;
  while (d % 2 === 0) { d /= 2; r++; }
  for (const a of [2, 3, 5, 7, 11, 13, 17]) {
    let x = 1n, bn = BigInt(a), nn = BigInt(n); let e = BigInt(d);
    while (e > 0n) { if (e & 1n) x = x * bn % nn; bn = bn * bn % nn; e >>= 1n; }
    if (x === 1n || x === BigInt(n - 1)) continue;
    let ok = false;
    for (let i = 0; i < r - 1; i++) { x = x * x % BigInt(n); if (x === BigInt(n - 1)) { ok = true; break; } }
    if (!ok) return false;
  }
  return true;
}
function repOf(p) {
  for (let a = 1; a * a < p; a++) { const b2 = p - a * a, b = Math.sqrt(b2); if (Number.isInteger(b) && b > 0) return [a, b]; }
  throw new Error('no rep ' + p);
}
function factorize(M) {
  const out = []; let m = M;
  for (let p = 2; p * p <= m; p++) if (m % p === 0) { let e = 0; while (m % p === 0) { m /= p; e++; } out.push({ p, e }); }
  if (m > 1) out.push({ p: m, e: 1 });
  return out;
}

// Gaussian integer arithmetic mod 3 (residues 0..2 x 0..2) and mod 2
function gmulm(a, b, m) { return [(a[0] * b[0] - a[1] * b[1]) % m, (a[0] * b[1] + a[1] * b[0]) % m]; }
function gmod(a, m) { return [((a[0] % m) + m) % m, ((a[1] % m) + m) % m]; }

// direct enumeration k (ground truth, same as census)
const gmul = (a, b) => [a[0] * b[0] - a[1] * b[1], a[0] * b[1] + a[1] * b[0]];
const gconj = a => [a[0], -a[1]];
function allNormM(factors) {
  let ws = [[1, 0]];
  for (const { e, rep } of factors) {
    const next = [];
    let pow = [[1, 0]], powc = [[1, 0]];
    for (let i = 1; i <= e; i++) { pow[i] = gmul(pow[i - 1], rep); powc[i] = gmul(powc[i - 1], gconj(rep)); }
    for (const w of ws) for (let a = 0; a <= e; a++) next.push(gmul(w, gmul(pow[a], powc[e - a])));
    ws = next;
  }
  return ws;
}
function directK(M) {
  const fac = factorize(M);
  const factors = fac.map(({ p, e }) => ({ p, e, rep: repOf(p) }));
  const ws = allNormM(factors);
  // k is w0x-independent (verified in census); use w0x=1
  const kx = 5;
  const seen = new Set(); let k = 0;
  for (const w of ws) for (const base of [w, gconj(w)]) {
    let z = base;
    for (let u = 0; u < 4; u++) {
      const A = z[0], S = z[1];
      if (S > 0 && S % 6 === 0 && ((A % 6) + 6) % 6 === kx) { const key = A + ',' + S; if (!seen.has(key)) { seen.add(key); k++; } }
      z = [-z[1], z[0]];
    }
  }
  return k;
}

// ---- formula side ----
function residueSeq(e, rep) {
  const seq = [];
  let pow = [[1, 0]], powc = [[1, 0]];
  for (let i = 1; i <= e; i++) { pow[i] = gmul(pow[i - 1], rep); powc[i] = gmul(powc[i - 1], gconj(rep)); }
  for (let a = 0; a <= e; a++) seq.push(gmod(gmul(pow[a], powc[e - a]), 3));
  return seq;
}
function flavorOf(factors) {
  let F = [1, 0];
  for (const { e, rep } of factors) { let pw = gmod(rep, 2); for (let i = 1; i < e; i++) pw = gmulm(pw, gmod(rep, 2), 2); F = gmulm(F, pw, 2); }
  return gmod(F, 2); // [1,0] or [0,1]
}
// count tuples (product of one residue per seq) landing in the target set:
// wantU1 true -> {±1} mod 3 ; false -> {±i} mod 3
function countGood(seqs, wantU1) {
  let count = 0;
  const rec = (i, cur) => {
    if (i === seqs.length) {
      const ok = wantU1 ? (cur[1] === 0 && cur[0] !== 0) : (cur[0] === 0 && cur[1] !== 0);
      if (ok) count++;
      return;
    }
    for (const r of seqs[i]) rec(i + 1, gmod(gmulm(cur, r, 3), 3));
  };
  rec(0, [1, 0]);
  return count;
}
const isR1 = f => { const r = gmod(f.rep, 3); return r[1] === 0 && r[0] !== 0; };

function formulaK(M, detail) {
  const fac = factorize(M);
  const factors = fac.map(({ p, e }) => ({ p, e, rep: repOf(p) }));
  const F = flavorOf(factors);
  const targetU1 = (F[0] === 1); // good <=> w = ±1 mod 3
  const seqs = factors.map(({ e, rep }) => residueSeq(e, rep));
  const count = countGood(seqs, targetU1);
  const square = fac.every(({ e }) => e % 2 === 0);
  const sigma = square ? 1 : 0; // self-conjugate good tuple sqrt(M), contributes no point
  const k = (count - sigma) / 2;
  if (!detail) return k;
  // R1-MULTIPLICITY decomposition
  const r1s = factors.filter(isR1);
  const red = factors.filter(f => !isR1(f));
  const mult = r1s.reduce((s, f) => s * (f.e + 1), 1);
  const Fred = flavorOf(red);
  const redOwnTargetU1 = (Fred[0] === 1);
  const seqsRed = red.map(({ e, rep }) => residueSeq(e, rep));
  const countRedTarget = countGood(seqsRed, targetU1); // against M's target
  const countRedOwn = countGood(seqsRed, redOwnTargetU1);
  const flipped = (targetU1 !== redOwnTargetU1);
  return {
    M, k, count, square, sigma, targetU1,
    r1: r1s.map(f => ({ p: f.p, e: f.e, eps: gmod(f.rep, 3)[0] === 1 ? 1 : -1, flip: (gmod(f.rep, 2)[0] === 0 && f.e % 2 === 1) })),
    mult, flipped, countRedTarget, countRedOwn,
    multOk: count === mult * countRedTarget,
    flipIrrelevant: countRedTarget === countRedOwn,
  };
}

function main() {
  const mode = process.argv[2] || 'verify';
  const bound = parseInt(process.argv[3] || '200000', 10);
  const t0 = Date.now();
  if (mode === 'check') {
    const M = parseInt(process.argv[3], 10);
    console.log(JSON.stringify({ ...formulaK(M, true), directK: directK(M) }, null, 1));
    return;
  }
  // verify: all I-type-containing M <= bound
  let scanned = 0, squares = 0;
  const mismatches = [], multViol = [], flipMatters = [];
  let flippedCases = 0, allR1Cases = 0;
  for (let M = 5; M <= bound; M += 2) {
    if (M % 3 === 0) continue;
    const fac = factorize(M);
    let ok = true, hasI = false;
    for (const { p } of fac) { if (p % 4 !== 1) { ok = false; break; } if (p % 12 === 5) hasI = true; }
    if (!ok || !hasI) continue;
    scanned++;
    if (fac.every(({ e }) => e % 2 === 0)) squares++;
    const kf = formulaK(M, true);
    const kd = directK(M);
    if (kf.k !== kd) mismatches.push({ M, kFormula: kf.k, kDirect: kd });
    if (!kf.multOk) multViol.push({ M, count: kf.count, expect: kf.mult * kf.countRedTarget });
    if (kf.flipped) {
      flippedCases++;
      if (!kf.flipIrrelevant) flipMatters.push({ M, kRedTarget: kf.countRedTarget / 2, kRedOwn: kf.countRedOwn / 2, mult: kf.mult });
    }
    if (kf.r1.length === fac.length) allR1Cases++;
  }
  const res = {
    mode: 'verify', bound, scanned, squares,
    kFormulaVsDirect: { mismatches: mismatches.length, samples: mismatches.slice(0, 10) },
    r1Multiplicity: { violations: multViol.length, samples: multViol.slice(0, 10) },
    flip: { flippedCases, flipMatters: flipMatters.length, samples: flipMatters.slice(0, 10) },
    allR1Cases,
    elapsedSec: Math.round((Date.now() - t0) / 100) / 10,
  };
  fs.mkdirSync(OUT, { recursive: true });
  fs.writeFileSync(path.join(OUT, `k63icount-${mode}-${bound}.json`), JSON.stringify(res, null, 1) + '\n');
  console.log(JSON.stringify(res).slice(0, 1500));
}
main();
