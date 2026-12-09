// sweep_branches.js: COMPLETE orbit census per branch via the classical window bound.
//
// Theory: branch a w^2 - b r^2 = c  <=>  X^2 - D r^2 = N with X = a w, D = a b, N = a c.
// For any solution alpha = X + r sqrt(D): |alpha| * |conj(alpha)| = |N|, so max(|alpha|,|conj|)
// >= sqrt(|N|); multiplying by eps^k brings it into the window [sqrt|N|, sqrt|N| * eps).
// Hence EVERY orbit (up to r-flip pairing) has a member with |w| < sqrt|ac| * eps / a.
// Sweeping all integer solutions below that bound + grouping into orbits gives the
// COMPLETE orbit list of the branch. Reconstruction status per member: t = tau*(r+3w)
// (linear t-lemma, verified in branch_orbits.js) must be an integer and (r-w-t) even.
//
// Output per branch: #solutions in window, #orbits (up to sign), per-orbit reconstruct
// pattern, count of reconstructing orbits, comparison with census-known orbits.
'use strict';
const B = BigInt;
const zero = 0n, one = 1n, two = 2n;
function isqrtB(n) {
  if (n < two) return n;
  const bits = BigInt(n.toString(2).length);
  let x = one << (bits / two + one);
  let y = (x + n / x) >> one;
  while (y < x) { x = y; y = (x + n / x) >> one; }
  return x;
}
const isSquareB = n => { if (n < 0n) return null; const s = isqrtB(n); return s * s === n ? s : null; };
const absB = x => x < zero ? -x : x;
const gcdB = (x, y) => { x = absB(x); y = absB(y); while (y) { [x, y] = [y, x % y]; } return x; };
function frac(n, d) { if (d < zero) { n = -n; d = -d; } const g = gcdB(n, d) || one; return [n / g, d / g]; }
function fundamentalUnit(D) {
  if (isSquareB(D)) return null;
  const a0 = isqrtB(D);
  let m = zero, d = one, a = a0;
  let p2 = zero, p1 = one, q2 = one, q1 = zero;
  for (let i = 0; i < 20000000; i++) {
    const p = a * p1 + p2, q = a * q1 + q2;
    p2 = p1; p1 = p; q2 = q1; q1 = q;
    const m2 = d * a - m, d2 = (D - m2 * m2) / d, a2 = (a0 + m2) / d2;
    m = m2; d = d2; a = a2;
    if (d === one && p * p - D * q * q === one) return [p, q];
  }
  throw new Error('no unit');
}

const BRANCHES = [
  ['neg(52,29)', 225n, 754n, 6561n, 52n, 29n],
  ['neg(53,41)', 1885n, 2173n, 17672n, 53n, 41n],
  ['neg(277,145)', 5317n, 40165n, 356168n, 277n, 145n],
  ['pos(2,25)', 754n, 25n, -529n, 2n, 25n],
  ['pos(1,37)', 2925n, 37n, -2592n, 1n, 37n],
  ['neg(25,13)', 37n, 325n, 2888n, 25n, 13n],
  ['pos(13,409)', 361485n, 5317n, -313632n, 13n, 409n],
  ['pos(29,65)', 19557n, 1885n, -2592n, 29n, 65n],
  ['pos(17,89)', 23985n, 1513n, -10368n, 17n, 89n],
  ['neg(101,52)', 450n, 5252n, 46818n, 101n, 52n],
  ['neg(29,17)', 205n, 493n, 4232n, 29n, 17n],
  ['pos(17,53)', 10701n, 901n, -2592n, 17n, 53n],
  ['neg(100,89)', 8658n, 8900n, 71442n, 100n, 89n],
  ['neg(181,116)', 12546n, 20996n, 176418n, 181n, 116n],
  ['pos(5,257)', 138573n, 1285n, -127008n, 5n, 257n],
  ['pos(13,229)', 120105n, 2977n, -93312n, 13n, 229n],
  ['neg(260,181)', 34578n, 47060n, 388962n, 260n, 181n],
  ['pos(1,2)', 10n, 1n, -1n, 1n, 2n],
  ['neg(5,4)', 9n, 10n, 81n, 5n, 4n],
];

const out = [];
const log = s => { out.push(s); console.log(s); };
const MAXCAND = 6e8;

for (const [name, a, b, c, p, q] of BRANCHES) {
  log(`\n===== ${name}: ${a}w^2 - ${b}r^2 = ${c} =====`);
  const D = a * b;
  const unit = fundamentalUnit(D);
  if (!unit) { log('  D square -> no unit structure, skip'); continue; }
  const [u, v] = unit;
  const epsF = Number(u) + Number(v) * Math.sqrt(Number(D)); // may be Infinity for huge units
  const sqrtN = Math.sqrt(Math.abs(Number(a) * Number(c)));
  const boundF = isFinite(epsF) ? Math.floor(sqrtN * epsF / Number(a)) + 2 : Infinity;
  // residue classes: a w^2 = c (mod b)
  const classes = [];
  for (let w0 = 0; w0 < Number(b); w0++) {
    if ((a * B(w0) * B(w0) - c) % b === zero) classes.push(w0);
  }
  const cand = isFinite(boundF) ? 2 * boundF * classes.length / Number(b) : Infinity;
  log(`  unit u=${u} v=${v}`);
  log(`  window bound |w| < ${isFinite(boundF) ? boundF.toExponential(3) : 'INF'}; classes mod ${b}: [${classes.join(',')}] (${classes.length}); est. candidates ${isFinite(cand) ? cand.toExponential(2) : 'INF'}`);
  if (cand > MAXCAND) { log(`  -> INFEASIBLE (candidates > ${MAXCAND.toExponential(1)}); orbit count NOT determined by sweep; census-range orbits only.`); continue; }

  // tau = |sigma0|/mu, sigma0 = 2(p^2-q^2)/(pq), mu = (a-9b)/b  (signed exact)
  const sigma0 = frac(two * (p * p - q * q), p * q);
  const mu = frac(a - 9n * b, b);
  const tau = frac(absB(sigma0[0]), sigma0[1] * mu[0] / mu[1] === 0n ? one : one); // placeholder, recompute below
  // recompute tau = |sigma0| / mu properly:
  const tauN = frac(absB(sigma0[0]) * mu[1], sigma0[1] * mu[0]); // |sigma0| / mu
  const tnum = tauN[0], tden = tauN[1]; // t = (tnum/tden) * (r+3w)
  log(`  tau = ${tnum}/${tden}  (t = tau*(r+3w))`);

  // sweep
  const t0 = Date.now();
  const sols = new Map(); // key "w,r" -> {w,r,rec:[bool,bool]} rec status for +r and -r
  const aF = Number(a), bF = Number(b), cF = Number(c);
  let tested = 0;
  for (const w0 of classes) {
    for (const sign of [1, -1]) {
      if (w0 === 0 && sign === -1) continue;
      let k = 0;
      while (true) {
        const wAbs = w0 + k * Number(b);
        if (wAbs > boundF) break;
        k++;
        const w = sign * wAbs;
        tested++;
        const wf = w;
        const nf = (aF * wf * wf - cF) / bF;
        if (nf < 0) continue;
        const sf = Math.sqrt(nf);
        const ri = Math.round(sf);
        if (Math.abs(sf - ri) > 1e-5 * Math.max(1, ri)) continue;
        // BigInt confirm
        const W = B(w);
        const num = a * W * W - c;
        if (num % b !== zero) continue;
        const n = num / b;
        const r = isSquareB(n);
        if (r === null) continue;
        // record (W, r) and (W, -r)
        for (const rr of (r === zero ? [zero] : [r, -r])) {
          const key = `${W},${rr}`;
          if (sols.has(key)) continue;
          const Bv = rr + 3n * W;
          const tNumB = tnum * Bv;
          const tInt = tNumB % tden === zero;
          let rec = false;
          if (tInt) {
            const t = tNumB / tden;
            rec = (rr - W - t) % two === zero;
          }
          sols.set(key, { w: W, r: rr, rec });
        }
      }
    }
  }
  log(`  swept ${tested} candidates in ${(Date.now() - t0) / 1000}s -> ${sols.size} solutions (w,r) in window`);

  // orbit grouping via eps-reduction (sign-aware)
  const act = (w, r, sgn) => sgn > 0
    ? [u * w + b * v * r, a * v * w + u * r]
    : [u * w - b * v * r, u * r - a * v * w];
  const norm = (x, y) => (absB(x) << 64n) + absB(y);
  const canon = (w, r) => {
    let cur = [w, r];
    let g = 0;
    while (g++ < 200) {
      let best = cur, bn = norm(cur[0], cur[1]);
      for (const s of [one, -one]) {
        const base = [s * cur[0], s * cur[1]];
        for (const candd of [act(base[0], base[1], -1), act(base[0], base[1], +1), base]) {
          const n = norm(candd[0], candd[1]);
          if (n < bn) { bn = n; best = candd; }
        }
      }
      if (bn < norm(cur[0], cur[1])) cur = best; else break;
    }
    if (cur[0] < zero || (cur[0] === zero && cur[1] < zero)) cur = [-cur[0], -cur[1]];
    return `${cur[0]},${cur[1]}`;
  };
  const orbits = new Map();
  for (const [, s] of sols) {
    const oc = canon(s.w, s.r);
    if (!orbits.has(oc)) orbits.set(oc, []);
    orbits.get(oc).push(s);
  }
  let recOrbits = 0, altOrbits = 0;
  const recOrbitReps = [];
  for (const [oc, members] of orbits) {
    const recs = members.filter(m => m.rec).length;
    const uniformRec = recs === members.length;
    const uniformFail = recs === 0;
    if (recs > 0 && !uniformRec) altOrbits++;
    if (recs > 0) { recOrbits++; recOrbitReps.push(oc); }
    log(`  orbit (${oc}): ${members.length} window members, reconstructing ${recs}${uniformRec ? ' (UNIFORM)' : uniformFail ? ' (none)' : ' (MIXED!)'}`);
  }
  log(`  TOTAL: ${orbits.size} orbits (up to sign), reconstructing orbits = ${recOrbits}, mixed-status = ${altOrbits}`);
  log(`  reconstructing orbit reps: ${recOrbitReps.join(' | ')}`);
}
log(`\n===== SWEEP DONE =====`);
require('fs').writeFileSync(__dirname + '/../output/sweep_branches.log', out.join('\n') + '\n');
console.log('WROTE output/sweep_branches.log');
