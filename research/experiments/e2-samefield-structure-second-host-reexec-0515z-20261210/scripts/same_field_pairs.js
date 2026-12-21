// same_field_pairs.js: systematic same-field (same quadratic field) scan over ALL census
// branches, the rational point-maps between same-field partner branches, and the Phi
// construction. Sections:
//   S1: parse the 65-branch table (from e2_branch_table_1m.log), reduce each branch
//       (a,b,c), verify a+c=9b on ALL of them (K1946 V1a covered 19).
//   S2: same-field pairs via "D1/D2 is a rational square" (gcd + isqrt only, no
//       factorization). Census observation: all pairs have D ratio exactly 9.
//   S3: monomial swap map (w,r)->(kap*r, lam*w) if it exists rationally.
//   S4: general field-element map gamma = zeta_hi^0 / zeta_lo^0 (provable bijection of
//       rational solution sets), verified exactly on all branch-table solutions.
//   S5: monomial map verification where it exists.
//   S6: Phi(neg(a,b,c)) = reduce(9b, a, 9(a-b)): a+c=9b is preserved; which neg branches
//       have a census pos partner via Phi?
'use strict';
const fs = require('fs');
const B = BigInt;
function isqrtB(n) { if (n < 2n) return n; const bits = BigInt(n.toString(2).length); let x = 1n << (bits/2n + 1n); let y = (x + n/x) >> 1n; while (y < x) { x = y; y = (x + n/x) >> 1n; } return x; }
const gcdB = (x, y) => { x = absB(x); y = absB(y); while (y) { [x, y] = [y, x % y]; } return x; };
const absB = x => x < 0n ? -x : x;
function branchFor(P, Q, sgn) {
  if (sgn > 0) return [9n*P*Q + 2n*(P-Q)*(P-Q), P*Q, -2n*(P-Q)*(P-Q)];
  return [9n*P*Q - 2n*(P+Q)*(P+Q), P*Q, 2n*(P+Q)*(P+Q)];
}
function reduceBranch(a, b, c) { const g = gcdB(gcdB(a, b), c) || 1n; return [a/g, b/g, c/g]; }
// exact rationals as [num, den] (den>0, reduced)
function frac(n, d) { if (d < 0n) { n = -n; d = -d; } const g = gcdB(n, d) || 1n; return [n/g, d/g]; }
const fmul = (f, g) => frac(f[0]*g[0], f[1]*g[1]);
const fdiv = (f, g) => frac(f[0]*g[1], f[1]*g[0]);
const fsub = (f, g) => frac(f[0]*g[1]-g[0]*f[1], f[1]*g[1]);
const fadd = (f, g) => frac(f[0]*g[1]+g[0]*f[1], f[1]*g[1]);
function ratSqrt(num, den) { const [n, d] = frac(num, den); if (n < 0n) return null; const sn = isqrtB(n), sd = isqrtB(d); if (sn*sn !== n || sd*sd !== d) return null; return [sn, sd]; }

// S1: parse branch table
const lines = fs.readFileSync(process.argv[2] || 'output/e2_branch_table_1m.log', 'utf8').split('\n');
const branches = new Map();
let nRows = 0;
for (const ln of lines) {
  const m = ln.match(/^\d+ \| \((-?\d+),(-?\d+)\) \| (-?\d+):(-?\d+) \| (pos|neg)\((\d+),(\d+)\) \|/);
  if (!m) continue;
  nRows++;
  const sgn = m[5] === 'pos' ? 1 : -1;
  const p = B(m[6]), q = B(m[7]);
  const key = `${m[5]}(${m[6]},${m[7]})`;
  if (!branches.has(key)) {
    const [a, b, c] = reduceBranch(...branchFor(p, q, sgn));
    branches.set(key, { sgn, p, q, a, b, c });
  }
}
console.log(`S1: parsed ${nRows} class rows -> ${branches.size} unique branches`);
let l1bad = 0;
for (const [k, br] of branches) if (br.a + br.c !== 9n*br.b) { l1bad++; console.log('L1 FAIL', k, [br.a, br.b, br.c]); }
console.log(`S1b: a+c=9b on ALL ${branches.size} branches: FAIL=${l1bad}`);

// S2: same-field pairs: D1/D2 rational square <=> with g=gcd, x=D1/g, y=D2/g both squares.
const brArr = [...branches.keys()].map(k => ({ key: k, D: branches.get(k).a * branches.get(k).b, br: branches.get(k) }));
let nPairs = 0;
const pairInfos = [];
for (let i = 0; i < brArr.length; i++) {
  for (let j = i+1; j < brArr.length; j++) {
    const e1 = brArr[i], e2 = brArr[j];
    const g = gcdB(e1.D, e2.D) || 1n;
    const x = e1.D/g, y = e2.D/g;
    const sx = isqrtB(x), sy = isqrtB(y);
    if (sx*sx !== x || sy*sy !== y) continue;
    const [lo, hi] = e1.D <= e2.D ? [e1, e2] : [e2, e1];
    const mixed = lo.br.sgn !== hi.br.sgn;
    console.log(`S2: same-field pair ${lo.key} (D=${lo.D}) <-> ${hi.key} (D=${hi.D}): ratio = 9 exactly: ${hi.D === 9n*lo.D}; pos-neg mixed: ${mixed}`);
    nPairs++;
    pairInfos.push({ lo, hi });
  }
}
console.log(`S2 total: ${nPairs} same-field pairs`);

// S3: monomial swap map: f2(kap*r, lam*w) = (c2/c1) f1(w,r) requires
// (kap/lam)^2 = b1b2/(a1a2) and kap^2 = -b1*c2/(a2*c1).
console.log(`\nS3: monomial swap maps:`);
for (const pi of pairInfos) {
  const { lo, hi } = pi;
  const a1 = lo.br.a, b1 = lo.br.b, c1 = lo.br.c;
  const a2 = hi.br.a, b2 = hi.br.b, c2 = hi.br.c;
  const kapM = ratSqrt(-b1*c2, a2*c1);
  let monomial = null;
  if (kapM) {
    const lamM = ratSqrt(kapM[0]*kapM[0]*a1*a2, b1*b2*kapM[1]*kapM[1]);
    if (lamM) monomial = { kap: kapM, lam: lamM };
  }
  pi.mono = monomial;
  console.log(`  ${lo.key} -> ${hi.key}: ${monomial ? `kap=${monomial.kap[0]}/${monomial.kap[1]} lam=${monomial.lam[0]}/${monomial.lam[1]}` : 'NONE'}`);
}

// S4: general field-element map. Branch element zeta = a*w + r*sqrt(D), N = a*c.
// sqrt(D_hi) = (sn/sd) sqrt(D_lo). gamma = zeta_hi^0 / zeta_lo^0 = u + v sqrt(D_lo):
//   gamma = zeta2 * conj(zeta1) / N(zeta1)
//   zeta2 = a2 w2 + r2 (sn/sd) sqrt(D1) = X2 + R2 sqrt(D1)
//   zeta2 conj(zeta1) = (X2 X1 - R2 r1 D1) + (R2 X1 - X2 r1) sqrt(D1)
// image of (w,r): zeta = a1 w + r sqrt(D1); gamma zeta = X' + V sqrt(D1) with
//   X' = u a1 w + v r D1,  V = u r + v a1 w
//   w' = X'/a2, r' = V sd/sn.
const sols = new Map();
for (const ln of lines) {
  const m = ln.match(/^\d+ \| \((-?\d+),(-?\d+)\) \| (-?\d+):(-?\d+) \| (pos|neg)\((\d+),(\d+)\) \|/);
  if (!m) continue;
  const key = `${m[5]}(${m[6]},${m[7]})`;
  if (!sols.has(key)) sols.set(key, []);
  sols.get(key).push([B(m[1]), B(m[2])]);
}
function sqrtRatio(hi, lo) { // sqrt(D_hi)/sqrt(D_lo) = sn/sd exact
  const g = gcdB(hi.D, lo.D) || 1n;
  const x = hi.D/g, y = lo.D/g;
  const sx = isqrtB(x), sy = isqrtB(y);
  if (sx*sx !== x || sy*sy !== y) return null;
  return [sx, sy];
}
console.log(`\nS4: general field-element map (gamma = zeta_hi^0/zeta_lo^0), exact verification:`);
for (const pi of pairInfos) {
  const { lo, hi } = pi;
  const a1 = lo.br.a, b1 = lo.br.b, c1 = lo.br.c;
  const a2 = hi.br.a, b2 = hi.br.b, c2 = hi.br.c;
  const D1 = a1*b1;
  const loSols = sols.get(lo.key) || [], hiSols = sols.get(hi.key) || [];
  if (!loSols.length || !hiSols.length) { console.log(`  ${lo.key} -> ${hi.key}: no table solutions`); continue; }
  const sr = sqrtRatio(hi, lo);
  const [sn, sd] = sr;
  const [w1, r1] = loSols[0], [w2, r2] = hiSols[0];
  const X1 = a1*w1, X2 = a2*w2;
  const N1 = a1*c1;
  // R2 = r2*sn/sd ; work with denominator sd:
  // u = (X2 X1 sd^2 - r2 sn r1 D1 sd) / (N1 sd^2)
  // v = (r2 sn X1 - X2 r1 sd) / (N1 sd) ... careful: (R2 X1 - X2 r1) with R2 = r2 sn/sd:
  //   = (r2 sn X1 - X2 r1 sd)/sd -> v = (r2 sn X1 - X2 r1 sd)/(N1 sd)
  const u = frac(X2*X1*sd*sd - r2*sn*r1*D1*sd, N1*sd*sd);
  const v = frac(r2*sn*X1 - X2*r1*sd, N1*sd);
  let n = 0, ok = 0, intImg = 0;
  for (const [w, r] of loSols) {
    n++;
    const Xp = fadd(fmul(u, [a1*w, 1n]), fmul(v, [r*D1, 1n]));
    const V = fadd(fmul(u, [r, 1n]), fmul(v, [a1*w, 1n]));
    const wp = fdiv(Xp, [a2, 1n]);
    const rp = fmul(V, [sd, sn]);
    const lhs = fsub(fmul([a2,1n], fmul(wp,wp)), fmul([b2,1n], fmul(rp,rp)));
    if (lhs[0] === c2*lhs[1]) ok++;
    if (wp[0] % wp[1] === 0n && rp[0] % rp[1] === 0n) intImg++;
  }
  console.log(`  ${lo.key} -> ${hi.key}: ${ok}/${n} exact, integer images ${intImg}/${n}`);
}

// S5: monomial map verification
console.log(`\nS5: monomial swap-map verification:`);
for (const pi of pairInfos) {
  if (!pi.mono) { console.log(`  ${pi.lo.key} -> ${pi.hi.key}: no monomial map`); continue; }
  const { lo, hi } = pi;
  const a2 = hi.br.a, b2 = hi.br.b, c2 = hi.br.c;
  const [kn, kd] = pi.mono.kap, [ln_, ld] = pi.mono.lam;
  let n = 0, ok = 0, intImg = 0;
  for (const [w, r] of (sols.get(lo.key) || [])) {
    n++;
    const lhs = a2*(kn*r*ld)*(kn*r*ld) - b2*(ln_*w*kd)*(ln_*w*kd);
    const rhs = c2*kd*kd*ld*ld;
    if (lhs === rhs) ok++;
    if (kn*r % kd === 0n && ln_*w % ld === 0n) intImg++;
  }
  console.log(`  ${lo.key} -> ${hi.key}: kap=${kn}/${kd} lam=${ln_}/${ld}: ${ok}/${n} exact, integer images ${intImg}/${n}`);
}

// S6: Phi construction on all neg branches
console.log(`\nS6: Phi(neg(a,b,c)) = reduce(9b, a, 9(a-b)) for all neg branches:`);
function isPosBranchOf(A, Bc, C) {
  if (C >= 0n) return null;
  for (let t = 1n; t <= 20000n; t++) {
    if ((-C*t) % 2n !== 0n) continue;
    const d2 = (-C*t)/2n;
    const s = isqrtB(d2);
    if (s*s !== d2) continue;
    const Bt = Bc*t;
    const disc = s*s + 4n*Bt;
    const sq = isqrtB(disc);
    if (sq*sq !== disc || (sq - s) % 2n !== 0n) continue;
    const q = (sq - s)/2n, p = q + s;
    if (p > 0n && q >= 0n && p*q === Bt) {
      const [a2, b2, c2] = reduceBranch(...branchFor(p, q, 1));
      if (a2 === A && b2 === Bc && c2 === C) return [p, q];
    }
  }
  return null;
}
let nNeg = 0, nPhiCensus = 0;
const censusKeys = new Set(branches.keys());
for (const [k, br] of branches) {
  if (br.sgn !== -1) continue;
  nNeg++;
  const [a, b, c] = [br.a, br.b, br.c];
  const img = reduceBranch(9n*b, a, 9n*(a-b));
  const l1 = img[0] + img[2] === 9n*img[1];
  const pq = isPosBranchOf(img[0], img[1], img[2]);
  const isCensus = pq ? censusKeys.has(`pos(${pq[0]},${pq[1]})`) : false;
  if (isCensus) nPhiCensus++;
  console.log(`  ${k} -> Phi=(${img.join(',')}) L1preserved=${l1} ${pq ? `= pos(${pq[0]},${pq[1]})` : '(no pq form)'} census=${isCensus}`);
}
console.log(`S6: ${nNeg} neg branches, ${nPhiCensus} with census pos partner via Phi`);

// S7: tau-product identity. tau = sigma0/mu with sigma0 = 2(p^2-q^2)/(pq),
// mu = (a-9b)/b (exact rational). Predictions (derived for neg lo: kappa=|p-q|/(p+q)=|tau|):
//   (i) kappa = |tau(lo)| and lam = 3|tau(lo)| for every same-field pair (monomial map);
//   (ii) tau(lo)*tau(hi) = -1/3 exactly.
function tauOf(br) {
  const { p, q, a, b } = br;
  const sig = frac(2n*(p*p - q*q), p*q);
  const mu = frac(a - 9n*b, b);
  return fdiv(sig, mu);
}
console.log(`\nS7: tau-product identity tau(lo)*tau(hi) and kappa=|tau(lo)|:`);
let prodOK = 0, kapOK = 0;
for (const pi of pairInfos) {
  const { lo, hi } = pi;
  const t1 = tauOf(lo.br), t2 = tauOf(hi.br);
  const prod = fmul(t1, t2);
  const isThird = prod[0]*3n === -prod[1];
  if (isThird) prodOK++;
  let kapMatch = false;
  if (pi.mono) {
    const [kn, kd] = pi.mono.kap;
    kapMatch = (kn === absB(t1[0]) && kd === t1[1]);
    if (kapMatch) kapOK++;
  }
  console.log(`  ${lo.key} tau=${t1[0]}/${t1[1]} | ${hi.key} tau=${t2[0]}/${t2[1]} | product=${prod[0]}/${prod[1]} (= -1/3: ${isThird}) | kappa=|tau(lo)|: ${kapMatch}`);
}
console.log(`S7: tau-product = -1/3 for ${prodOK}/${pairInfos.length} pairs; kappa=|tau(lo)| for ${kapOK}/${pairInfos.length}`);

// S8: d1-preservation and span-sharing on corresponding members.
// Claim (derived): with image (w',r') = (tau*r, 3*tau*w) (tau=|tau(lo)|, integer image),
//   r' + w' = tau(3w + r) = t1 (the lo member's t, up to sign convention) and
//   |t'| = |tau(hi)|*|r'+3w'| = (1/(3tau))*3tau*|w+r| = |w+r|,
//   so d1' = (r'+w'+|t'|)/2 = (t1 + w + r)/2 = d1 (one reconstruction choice each side).
// Hence corresponding reconstructing members share (at least) one span value.
// Verify exactly: compute s = sqrt(disc), t = s/(r-3w) per member, points, spans.
function memberSpans(w, r) {
  const disc = (r*r - 9n*w*w) * (r*r - w*w + 8n);
  if (disc < 0n) return null;
  const s = isqrtB(disc);
  if (s*s !== disc) return null;
  const A = r - 3n*w;
  if (A === 0n || s % A !== 0n) return null; // non-reconstructing side
  const t = s / A;
  const pts = [];
  for (const sg of [1n, -1n]) {
    const d1n = r + w + sg*t, d2n = r - w + sg*t;
    if (d1n % 2n !== 0n || d2n % 2n !== 0n) continue;
    const d1 = d1n/2n, d2 = d2n/2n;
    const sp = (x => { const mx = x > 0n ? x : 0n, mn = x < 0n ? x : 0n; let M = mx, m = mn; for (const v of [d1, d2, r]) { if (v > M) M = v; if (v < m) m = v; } return M - m; })(0n);
    pts.push([d1, d2, r, sp]);
  }
  return pts;
}
console.log(`\nS8: d1-preservation / span-sharing on corresponding members (integer images only):`);
for (const pi of pairInfos) {
  if (!pi.mono) continue;
  const { lo, hi } = pi;
  const [kn, kd] = pi.mono.kap, [ln_, ld] = pi.mono.lam;
  const tauAbs = [kn, kd];
  let n = 0, shared = 0, d1same = 0, reports = [];
  for (const [w, r] of (sols.get(lo.key) || [])) {
    if (kn*r % kd !== 0n || ln_*w % ld !== 0n) continue; // need integer image
    const w2 = kn*r/kd, r2 = ln_*w/ld;
    const loPts = memberSpans(w, r), hiPts = memberSpans(w2, r2);
    if (!loPts || !hiPts || !loPts.length || !hiPts.length) continue;
    n++;
    const loSpans = loPts.map(p => p[3]), hiSpans = hiPts.map(p => p[3]);
    const common = loSpans.filter(s => hiSpans.includes(s));
    if (common.length) shared++;
    // d1 preservation: some lo point's d1 equals some hi point's d1
    const loD1 = loPts.map(p => p[0]), hiD1 = hiPts.map(p => p[0]);
    if (loD1.some(d => hiD1.includes(d))) d1same++;
    if (reports.length < 3 && common.length) reports.push(`span ${common.join('=')} (lo spans ${loSpans.join(',')} | hi spans ${hiSpans.join(',')})`);
  }
  console.log(`  ${lo.key} -> ${hi.key}: ${n} corresponding reconstructing member pairs; shared span: ${shared}/${n}; shared d1: ${d1same}/${n}`);
  for (const rep of reports) console.log(`    e.g. ${rep}`);
}
console.log('\nDONE');
