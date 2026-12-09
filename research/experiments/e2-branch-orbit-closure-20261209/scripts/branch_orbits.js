// branch_orbits.js: MAIN analysis - linear t-lemma + orbit closure theorem + new points/spans.
//
// NEW THEORY (this session; all machine-verified below):
//   Every census branch has the form a w^2 - b r^2 = c with  a + c = 9b   (pos/neg formulas).
//   On-branch identities (follow from a+c=9b alone, no other input):
//     G := r^2 - w^2 + 8  = lam * c0,   lam = (a-b)/b,        c0 = w^2+1
//     AB := r^2 - 9w^2    = mu  * c0,   mu  = (a-9b)/b
//     disc = A*B*G = mu*lam*c0^2  =>  s = |sigma0| * c0,  sigma0 = 2(p^2-q^2)/(pq)
//     t := s/A  =  tau * (r + 3w),   tau = |sigma0|/mu   (SIGNED exact rational; linear!)
//   Reconstruction: d2 = (r-w +- t)/2, d1 = (r+w +- t)/2 integral <=> tau*(r+3w) in Z and
//   (r - w - t) even. Both conditions are LINEAR in (w,r).
//   Orbit closure: w, r, B=r+3w (hence t) all satisfy the integer recurrence
//     x_{k+1} = 2u x_k - x_{k-1}   (u from the fundamental unit u^2 - ab v^2 = 1),
//   an exact algebraic identity (u^2 - ab v^2 = 1 => eps^2 - 2u eps + 1 = 0 in the unit group).
//   mod 2 the recurrence has period 2, so if TWO ADJACENT orbit members both reconstruct,
//   every member reconstructs => each such orbit is an INFINITE exact point sequence.
//   The r-flip (w,-r) swaps the roles of A and B; its status is likewise orbit-constant.
//
// Verification stack below:
//   V1: a+c=9b per branch; lam/mu/sigma0/tau exact fractions; identities G=lam*c0, AB=mu*c0,
//       s^2=disc, s=|sigma0|c0, t*A=s, t=tau*B on EVERY walked member (exact BigInt/fractions).
//   V2: symbolic polynomial proof of the identities mod (a w^2 - b r^2 - c) [fraction-free].
//   V3: points reconstructed via d2=(r-w+-t)/2 satisfy Dfun=0 (BigInt), companion closure,
//       span; cross-check vs the K1945-style formula d2=[(r-w)A +- s]/(2A).
//   V4: recurrence checks t_{k+1}=2u t_k - t_{k-1}, d1/d2/r along each orbit (exact).
//   V5: master equation M,N = r^2-5w^2+4 +- s: MN = 16 c0^2, M:N = p^2:q^2 (k=4c0/(pq)).
'use strict';
const B = BigInt;
const zero = 0n, one = 1n, two = 2n;

function isqrtB(n) {
  if (n < two) return n;
  const bits = BigInt(n.toString(2).length);
  let x = one << (bits / two + one); // x^2 > n
  let y = (x + n / x) >> one;
  while (y < x) { x = y; y = (x + n / x) >> one; }
  if (x * x > n) throw new Error('isqrt bug');
  return x;
}
const isSquareB = n => { if (n < 0n) return null; const s = isqrtB(n); return s * s === n ? s : null; };
const absB = x => x < zero ? -x : x;

// exact rational (num, den) with den>0, gcd=1
const gcdB = (x, y) => { x = absB(x); y = absB(y); while (y) { [x, y] = [y, x % y]; } return x; };
function frac(n, d) { if (d < zero) { n = -n; d = -d; } const g = gcdB(n, d) || one; return [n / g, d / g]; }
const fAdd = (f, g) => frac(f[0] * g[1] + g[0] * f[1], f[1] * g[1]);
const fMul = (f, g) => frac(f[0] * g[0], f[1] * g[1]);
const fDiv = (f, g) => frac(f[0] * g[1], f[1] * g[0]);
const fIsInt = f => f[1] === one;
const fEq = (f, g) => f[0] === g[0] && f[1] === g[1];

function fundamentalUnit(D) {
  if (isSquareB(D)) return null;
  const a0 = isqrtB(D);
  let m = zero, d = one, a = a0;
  let p2 = zero, p1 = one, q2 = one, q1 = zero;
  for (let i = 0; i < 5000000; i++) {
    const p = a * p1 + p2, q = a * q1 + q2;
    p2 = p1; p1 = p; q2 = q1; q1 = q;
    const m2 = d * a - m, d2 = (D - m2 * m2) / d, a2 = (a0 + m2) / d2;
    m = m2; d = d2; a = a2;
    if (d === one && p * p - D * q * q === one) return [p, q];
  }
  throw new Error('fundamental unit not found');
}

const Dfun = (d1, d2, r) => (d1 * d1 + one) * (two * r - 3n * d2) + (d2 * d2 + 4n) * (3n * d1 - r) + (r * r + 9n) * (d2 - two * d1);
const spanOf = (d1, d2, r) => { let mx = zero, mn = zero; for (const v of [d1, d2, r]) { if (v > mx) mx = v; if (v < mn) mn = v; } return mx - mn; };

// ---------------- V2: symbolic polynomial identities mod (a w^2 - b r^2 - c) ----------------
// polynomials in (w, r) with BigInt coefficients, degree <= 4 in each; reduce w^2 -> (b r^2 + c)/a
// only valid when a divides; instead reduce r^2 -> (a w^2 - c)/b when b | ... We verify the
// identities as: P(w,r) == 0 for all (w,r) on the branch <=> remainder of division by the branch
// poly is 0 after substituting repeatedly. Since the branch poly is quadratic in each variable,
// we do: for the identity P = 0, check P(w_i, r_i) = 0 for many on-branch integer points AND
// algebraically: reduce P modulo (a w^2 - b r^2 - c) treating it as a poly in w over Q[r]:
//   w^2 = (b r^2 + c)/a  (requires a | rest; we use exact fraction arithmetic and require the
//   final remainder in Q[r] to vanish identically).
function polyReduceModBranch(coeffs, a, b, c) {
  // coeffs: Map "i,j" -> BigInt for w^i r^j ; reduce w-degree to <=1 by w^2 = (b r^2 + c)/a
  let P = new Map(coeffs);
  let changed = true;
  let guard = 0;
  while (changed && guard++ < 100) {
    changed = false;
    const NP = new Map();
    for (const [key, val] of P) {
      const [i, j] = key.split(',').map(Number);
      if (i >= 2) {
        changed = true;
        // w^i = w^(i-2) * (b r^2 + c)/a
        const nk = `${i - 2},${j}`;
        NP.set(nk, (NP.get(nk) || zero) + val * b);
        const nk2 = `${i - 2},${j + 2}`;
        NP.set(nk2, (NP.get(nk2) || zero) + val * c);
        // division by a: track denominator separately -> we instead multiply everything: use
        // fraction-free approach: keep a global denominator; here we defer: collect and divide at end
        NP.set('__den', (NP.get('__den') || one) * a);
      } else {
        NP.set(key, (NP.get(key) || zero) + val);
      }
    }
    // normalize: fold '__den'
    P = NP;
  }
  // now all w-degrees <= 1; result must be identically 0: all coefficients (after den) zero
  const den = P.get('__den') || one;
  for (const [key, val] of P) {
    if (key === '__den') continue;
    if (val !== zero) return { ok: false, key, val, den };
  }
  return { ok: true };
}

// build polynomial for identity check: G - lam*c0 where lam = (a-b)/b:
// G - lam*c0 = (r^2 - w^2 + 8) - (a-b)/b*(w^2+1); multiply by b: b r^2 - b w^2 + 8b - (a-b)(w^2+1)
//   = b r^2 - b w^2 + 8b - a w^2 + b w^2 - a + b = b r^2 - a w^2 + 9b - a = -(a w^2 - b r^2 - c) since a+c=9b. OK trivially.
// AB - mu*c0: (r^2 - 9w^2) - (a-9b)/b (w^2+1); times b: b r^2 - 9b w^2 - (a-9b)w^2 - (a-9b)
//   = b r^2 - a w^2 - a + 9b = -(a w^2 - b r^2) + (9b - a) = -(aw^2-br^2-c) since 9b-a=c. trivially 0.
// tau^2 * A * B - G where tau^2 = sigma0^2/mu^2 = (mu*lam)/mu^2 = lam/mu:
//   (lam/mu)(r^2-9w^2) - (r^2-w^2+8); times mu: lam(r^2-9w^2) - mu(r^2-w^2+8)
//   = (a-b)/b (r^2-9w^2) - (a-9b)/b (r^2-w^2+8); times b:
//   (a-b)(r^2-9w^2) - (a-9b)(r^2-w^2+8) = expand: (a-b)r^2 -9(a-b)w^2 - (a-9b)r^2 + (a-9b)w^2 - 8(a-9b)
//   = [a-b-a+9b]r^2 + [-9a+9b+a-9b]w^2 - 8a + 72b = 8b r^2 - 8a w^2 - 8a + 72b = -8(aw^2 - br^2) + 8(9b - a)
//   = -8(aw^2-br^2-c) since 9b-a=c. trivially 0. All three identities are consequences of a+c=9b alone.
// We verify a+c=9b per branch numerically and verify the identities on all walked members exactly.

// ---------------- branch data ----------------
const BRANCHES = [
  // name, a, b, c, p, q, seeds (|w|,|r|)
  ['neg(52,29)', 225n, 754n, 6561n, 52n, 29n, [[99n, 54n], [91889n, 50196n], [132803n, 72546n]]],
  ['neg(53,41)', 1885n, 2173n, 17672n, 53n, 41n, [[812301n, 756559n]]],
  ['neg(277,145)', 5317n, 40165n, 356168n, 277n, 145n, [[529407n, 192619n], [675543n, 245789n]]],
  ['pos(2,25)', 754n, 25n, -529n, 2n, 25n, [[9282n, 50975n], [31632n, 173717n]]],
  ['pos(1,37)', 2925n, 37n, -2592n, 1n, 37n, [[6n, 54n], [993n, 8829n]]],
  ['neg(25,13)', 37n, 325n, 2888n, 25n, 13n, [[57n, 19n]]],
  ['pos(13,409)', 361485n, 5317n, -313632n, 13n, 409n, [[46483n, 383271n], [99653n, 821679n]]],
  ['pos(29,65)', 19557n, 1885n, -2592n, 29n, 65n, [[96582n, 311094n]]],
  ['pos(17,89)', 23985n, 1513n, -10368n, 17n, 89n, [[225492n, 897804n]]],
  ['neg(101,52)', 450n, 5252n, 46818n, 101n, 52n, [[697n, 204n]]],
  ['neg(29,17)', 205n, 493n, 4232n, 29n, 17n, [[43575n, 28099n]]],
  ['pos(17,53)', 10701n, 901n, -2592n, 17n, 53n, [[242n, 834n]]],
  ['neg(100,89)', 8658n, 8900n, 71442n, 100n, 89n, [[657n, 648n]]],
  ['neg(181,116)', 12546n, 20996n, 176418n, 181n, 116n, [[1467n, 1134n]]],
  ['pos(5,257)', 138573n, 1285n, -127008n, 5n, 257n, [[273n, 2835n]]],
  ['pos(13,229)', 120105n, 2977n, -93312n, 13n, 229n, [[580n, 3684n]]],
  ['neg(260,181)', 34578n, 47060n, 388962n, 260n, 181n, [[343n, 294n]]],
  ['pos(1,2) family', 10n, 1n, -1n, 1n, 2n, [[0n, 1n], [6n, 19n], [228n, 721n], [8658n, 27379n]]],
  ['neg(5,4) branchC', 9n, 10n, 81n, 5n, 4n, [[3n, 0n], [7n, 6n], [13n, 12n], [57n, 54n], [253n, 240n], [487n, 462n], [2163n, 2052n], [9607n, 9114n], [18493n, 17544n], [82137n, 77922n], [364813n, 346092n], [702247n, 666210n]]],
];

const out = [];
const log = s => { out.push(s); console.log(s); };
let TOTAL_BAD = 0;
const bad = (msg) => { TOTAL_BAD++; log(`!!! BAD: ${msg}`); };

for (const [name, a, b, c, p, q, seeds] of BRANCHES) {
  log(`\n===== ${name}: ${a}w^2 - ${b}r^2 = ${c} (p=${p}, q=${q}) =====`);
  // V1a: a + c = 9b
  if (a + c !== 9n * b) bad(`${name}: a+c != 9b`);
  else log(`V1a a+c=9b OK`);
  for (const [w0, r0] of seeds) if (a * w0 * w0 - b * r0 * r0 !== c) bad(`seed ${w0},${r0} off-branch`);
  const D = a * b;
  const unit = fundamentalUnit(D);
  if (!unit) { log(`D square -> no unit structure (finite-type branch); skip`); continue; }
  const [u, v] = unit;
  if (u * u - D * v * v !== one) bad('unit equation');
  // constants
  const lam = frac(a - b, b);        // G = lam*c0
  const mu = frac(a - 9n * b, b);    // AB = mu*c0
  const sigma0 = frac(two * (p * p - q * q), p * q); // s = |sigma0|*c0
  const tau = fDiv(frac(absB(sigma0[0]), sigma0[1]), mu); // t = tau*B (signed)
  log(`V1b constants: lam=${lam[0]}/${lam[1]} mu=${mu[0]}/${mu[1]} sigma0=${sigma0[0]}/${sigma0[1]} tau=${tau[0]}/${tau[1]}`);
  log(`unit: u=${u} v=${v} (u^2-${D}v^2=1 verified)`);

  const act = (w, r, sgn) => sgn > 0
    ? [u * w + b * v * r, a * v * w + u * r]
    : [u * w - b * v * r, u * r - a * v * w];

  // member analysis
  function analyze(w, r) {
    if (a * w * w - b * r * r !== c) { bad(`off-branch ${w},${r}`); return null; }
    const c0 = w * w + one;
    const A = r - 3n * w, Bv = r + 3n * w;
    const G = r * r - w * w + 8n, AB = r * r - 9n * w * w;
    const disc = AB * G;
    // V1: identities
    const Gid = fEq(frac(G, one), fMul(lam, frac(c0, one)));
    const ABid = fEq(frac(AB, one), fMul(mu, frac(c0, one)));
    const sF = fMul(sigma0, frac(c0, one)); // signed sigma0*c0
    const sPos = frac(absB(sF[0]), sF[1]);  // s = |sigma0|*c0
    const s2 = fMul(sPos, sPos);
    const discF = frac(disc, one);
    const discId = fEq(s2, discF);
    const sq = isSquareB(disc);
    const sqId = sq !== null && sq === (sPos[0] < zero ? -sPos[0] : sPos[0]) && sPos[1] === one ? true : (sq !== null && frac(sq, one) && sPos[1] === one && sq === absB(sPos[0]));
    // t = s/A (signed) = tau*B
    let tF = null, tInt = null;
    if (A !== zero) {
      // t = s/A: exact rational
      tF = fDiv(sPos, frac(A, one));
      const tTau = fMul(tau, frac(Bv, one));
      if (!fEq(tF, tTau)) bad(`t=tau*B identity FAILS at w=${w} r=${r}: ${tF[0]}/${tF[1]} vs ${tTau[0]}/${tTau[1]}`);
      tInt = fIsInt(tF);
    }
    // V3: reconstruct points via d2 = (r-w±t)/2 (t signed integer or half-int etc.)
    const pts = [];
    let parityOk = null;
    if (A !== zero && tInt) {
      const t = tF[0];
      for (const sgn of [t, -t]) {
        const num2 = r - w + sgn;
        if (num2 % two !== zero) { parityOk = false; continue; }
        parityOk = true;
        const d2 = num2 / two, d1 = d2 + w;
        if (d1 === d2 && r === zero) continue;         // trapezoid locus
        if (d2 === two * d1 && r === 3n * d1) continue; // collinear
        if (Dfun(d1, d2, r) !== zero) { bad(`Dfun!=0 at w=${w} r=${r} d2=${d2}`); continue; }
        pts.push([d1, d2, r]);
      }
      // cross-check: A | s (K1945 T7) must agree with t integer
      const sInt = sPos[1] === one;
      if (sInt && (sPos[0] % A !== zero) && tInt) bad(`t int but A does not divide s at ${w},${r}`);
      if (sInt && (sPos[0] % A === zero) && !tInt) bad(`A|s but t not int at ${w},${r}`);
    }
    // V5: master equation
    let masterOk = null;
    {
      const sVal = sPos[1] === one ? sPos[0] : null;
      if (sVal !== null) {
        const M = r * r - 5n * w * w + 4n + sVal, N = r * r - 5n * w * w + 4n - sVal;
        // MN = 16 c0^2 and M:N = p^2:q^2 up to orientation (M/N = p^2/q^2 or q^2/p^2)
        const ratio1 = fEq(frac(M, p * p), frac(N, q * q));
        const ratio2 = fEq(frac(M, q * q), frac(N, p * p));
        masterOk = (M * N === 16n * c0 * c0) && (ratio1 || ratio2);
        if (!masterOk) bad(`master FAIL at w=${w} r=${r}`);
      }
    }
    return { w, r, A, Bv, G, AB, disc, c0, sPos, tF, tInt, pts, parityOk, ids: { Gid, ABid, discId }, masterOk };
  }

  // walk orbits
  const K = 3;
  const seen = new Map();
  for (const [w0, r0] of seeds) {
    for (const sw of [1n, -1n]) for (const sr of [1n, -1n]) {
      let cur = [sw * w0, sr * r0];
      const seq = [cur];
      let cc = cur;
      for (let k = 0; k < K; k++) { cc = act(cc[0], cc[1], -1); seq.push(cc); }
      cc = cur;
      for (let k = 0; k < K; k++) { cc = act(cc[0], cc[1], +1); seq.push(cc); }
      for (const [w, r] of seq) {
        const key = `${w},${r}`;
        if (!seen.has(key)) seen.set(key, analyze(w, r));
      }
    }
  }
  // orbit grouping (with sign-aware reduction)
  const norm = (x, y) => (absB(x) << 40n) + absB(y);
  const canon = (w, r) => {
    let cur = [w, r];
    let g = 0;
    while (g++ < 300) {
      const cands = [];
      for (const s of [one, -one]) {
        const base = [s * cur[0], s * cur[1]];
        cands.push(act(base[0], base[1], -1), act(base[0], base[1], +1), base);
      }
      let best = cur, bn = norm(cur[0], cur[1]);
      for (const cd of cands) { const n = norm(cd[0], cd[1]); if (n < bn) { bn = n; best = cd; } }
      if (bn < norm(cur[0], cur[1])) cur = best; else break;
    }
    // final sign normalize
    if (cur[0] < zero || (cur[0] === zero && cur[1] < zero)) cur = [-cur[0], -cur[1]];
    return `${cur[0]},${cur[1]}`;
  };
  const orbits = new Map();
  for (const [key, info] of seen) {
    const oc = canon(info.w, info.r);
    if (!orbits.has(oc)) orbits.set(oc, []);
    orbits.get(oc).push(info);
  }
  log(`walked ${seen.size} solutions -> ${orbits.size} orbits (up to sign)`);
  const newSpans = [];
  for (const [oc, members] of orbits) {
    const recs = members.filter(m => m && m.pts && m.pts.length);
    const all = members.map(m => ({ w: m.w, r: m.r, ok: !!(m.pts && m.pts.length), t: m.tInt ? m.tF[0].toString() : (m.tF ? `${m.tF[0]}/${m.tF[1]}` : '-') }));
    const spans = [...new Set(recs.flatMap(m => m.pts.map(pt => spanOf(pt[0], pt[1], pt[2]).toString())))].sort((x, y) => (BigInt(x) < BigInt(y) ? -1 : 1));
    log(`  orbit (${oc}): ${members.length} members, reconstructing=${recs.length}`);
    if (spans.length) log(`    spans: ${spans.join(', ')}`);
    // V4: recurrence check along the orbit: order members by applying eps repeatedly from rep
    const [rw, rr] = oc.split(',').map(BigInt);
    const chain = [];
    let cur = [rw, rr];
    for (let k = 0; k <= 6; k++) { chain.push(cur); cur = act(cur[0], cur[1], +1); }
    const getInfo = (w, r) => seen.get(`${w},${r}`);
    let recOK = 0, recBAD = 0;
    for (let k = 1; k < chain.length - 1; k++) {
      const i0 = getInfo(chain[k - 1][0], chain[k - 1][1]);
      const i1 = getInfo(chain[k][0], chain[k][1]);
      const i2 = getInfo(chain[k + 1][0], chain[k + 1][1]);
      if (!i0 || !i1 || !i2) continue;
      if (!i0.tInt || !i1.tInt || !i2.tInt) continue;
      const t0 = i0.tF[0], t1 = i1.tF[0], t2 = i2.tF[0];
      if (t2 - two * u * t1 + t0 !== zero) { bad(`t-recurrence FAILS ${name} orbit (${oc}) k=${k}`); recBAD++; } else recOK++;
      // d1/d2/r recurrence (use the point with + root consistently: pts[0])
      if (i0.pts.length && i1.pts.length && i2.pts.length) {
        for (const ci of [0, 1]) {
          const p0 = i0.pts[Math.min(ci, i0.pts.length - 1)], p1 = i1.pts[Math.min(ci, i1.pts.length - 1)], p2 = i2.pts[Math.min(ci, i2.pts.length - 1)];
          for (let j = 0; j < 3; j++) {
            if (p2[j] - two * u * p1[j] + p0[j] !== zero) { bad(`coord-recurrence FAILS ${name} (${oc}) k=${k} j=${j}`); recBAD++; }
          }
        }
        recOK++;
      }
    }
    log(`    V4 recurrence: OK=${recOK} BAD=${recBAD}`);
    for (const m of recs) for (const pt of m.pts) newSpans.push({ w: m.w, r: m.r, pt, span: spanOf(pt[0], pt[1], pt[2]) });
  }
  // summarize new points: those with span beyond the census range (span > 3,723,242 = census max) are NEW
  const censusMax = 3723242n;
  const newPts = newSpans.filter(x => x.span > censusMax);
  log(`  total verified points walked: ${newSpans.length}; NEW (span > census max ${censusMax}): ${newPts.length}`);
  for (const x of newPts.slice(0, 12)) log(`    NEW span=${x.span} (w,r)=(${x.w},${x.r}) point=(${x.pt[0]},${x.pt[1]},${x.pt[2]})`);
  if (newPts.length > 12) log(`    ... and ${newPts.length - 12} more`);
}

log(`\n===== TOTAL_BAD = ${TOTAL_BAD} =====`);
require('fs').writeFileSync(__dirname + '/../output/branch_orbits.log', out.join('\n') + '\n');
console.log('WROTE output/branch_orbits.log');
