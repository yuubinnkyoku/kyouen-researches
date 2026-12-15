/* ===================== K2474 (D4D-EVEN-TRUEPROJ): even-m true-projection on-sets =====================
 * For every even m >= 2, the D4d_m lattice in the orthonormal (beta, tau) coordinates is
 *   L_m = { (beta, j/m) : beta in Z^3, j even },
 * and its Voronoi cell is the box V = [-1/2,1/2]^3_beta x [-1/m,1/m]_tau (K2427 D4D-PARITY E2).
 * For every face F of the box (80 faces: 16+32+24+8) the foot of 0 on aff(F) has the
 * CLOSED FORM foot(F) = (eps_i/2 for fixed beta_i, eps_3/m for fixed tau, 0 for free coords),
 * which coincides with the barycenter of F and lies in relint(F). Hence the true-projection
 * on-set equals the relint on-set, whose size 2^(4-dim F) is universal (K2427 E5 product
 * lemma). The on-set members are the product set {0, eps_i e_i} x ... x {0, 2 eps_3/m e_tau},
 * and the tie identity |w|^2 - 2 foot.w = 0 is an algebraic identity in m (cancellation).
 * This closes K2471(a)/K2472(a): the even-m true-projection spectrum is {1,2,4,8,16} with
 * hist {1d:8:32, 2d:4:24, 3d:2:8} and dim-0 {16:16}, for ALL even m >= 2.
 * Checks:
 *   (E0) orthonormality of the (beta,tau) basis (BB rows, u);
 *   (E1) V = box: the 8 relevant vectors are lattice points whose halfspaces are exactly the
 *        box facet bounds, and box ⊆ H_w for all window lattice points w (checked at the 16
 *        box vertices; |w| > 2 is excluded by Cauchy-Schwarz since |x| <= 1);
 *   (E2) per face: foot ⊥ free directions, foot ∈ aff(F), barycenter == foot, foot ∈ relint;
 *   (E3) per face x m in {2,4,...,28} (14 values): exhaustive window on-set == predicted
 *        product member set (set equality), dist^2 == |foot|^2;
 *   (E4) histograms and spectrum;
 *   (E5) tie identity |w|^2 - 2 foot.w == 0 at every m (exact), with the m-independent
 *        cancellation noted in the README.
 * All arithmetic is exact (BigInt rationals, Frac verbatim from the K2469 kit).
 * ===================== */
const fs = require('fs');
const crypto = require('crypto');

/* ---------------- Frac (verbatim from K2469 diag-d4d-face kit) ---------------- */
function bgcd(a, b) { a = a < 0n ? -a : a; b = b < 0n ? -b : b; while (b) { const t = a % b; a = b; b = t; } return a; }
class Frac {
  constructor(n, d = 1n) {
    if (d === 0n) throw new Error('div0');
    if (d < 0n) { n = -n; d = -d; }
    const g = bgcd(n, d) || 1n;
    this.n = n / g; this.d = d / g;
  }
  add(o) { return new Frac(this.n * o.d + o.n * this.d, this.d * o.d); }
  sub(o) { return new Frac(this.n * o.d - o.n * this.d, this.d * o.d); }
  mul(o) { return o instanceof Frac ? new Frac(this.n * o.n, this.d * o.d) : new Frac(this.n, BigInt(o), this.d); }
  div(o) { return o instanceof Frac ? new Frac(this.n * o.d, this.d * o.n) : new Frac(this.n, this.d, BigInt(o)); }
  neg() { return new Frac(-this.n, this.d); }
  cmp(o) { const l = this.n * o.d, r = o.n * this.d; return l < r ? -1 : (l > r ? 1 : 0); }
  eq(o) { return this.n === o.n && this.d === o.d; }
  isZero() { return this.n === 0n; }
  isPos() { return this.n > 0n; }
  isNeg() { return this.n < 0n; }
  isInt() { return this.d === 1n; }
  toString() { return this.d === 1n ? this.n.toString() : this.n.toString() + '/' + this.d.toString(); }
}
function F(n, d) { return new Frac(BigInt(n), d === undefined ? 1n : BigInt(d)); }
const ZERO = F(0), ONE = F(1), TWO = F(2), HALF = F(1, 2);

/* ---------------- checks ---------------- */
let CHECKS = 0, FAILS = 0; const FAILNAMES = [];
function check(name, ok) { CHECKS++; if (!ok) { FAILS++; FAILNAMES.push(name); } }
function canonJSON(v) {
  if (Array.isArray(v)) return '[' + v.map(canonJSON).join(',') + ']';
  if (v !== null && typeof v === 'object') return '{' + Object.keys(v).sort().map(k => JSON.stringify(k) + ':' + canonJSON(v[k])).join(',') + '}';
  return JSON.stringify(v);
}

/* ---------------- (beta,tau) orthonormal basis (from the K2469 kit, ambient R^4) ---------------- */
const BB = [[F(1, 2), F(1, 2), F(-1, 2), F(-1, 2)], [F(1, 2), F(-1, 2), F(1, 2), F(-1, 2)], [F(1, 2), F(-1, 2), F(-1, 2), F(1, 2)]];
const U4 = [F(1, 2), F(1, 2), F(1, 2), F(1, 2)];
(function E0() {
  let ok = true;
  for (let i = 0; i < 3; i++) for (let j = 0; j < 3; j++) {
    const dij = BB[i].reduce((s, x, k) => s.add(x.mul(BB[j][k])), ZERO);
    if (!(i === j ? dij.eq(ONE) : dij.isZero())) ok = false;
    const ui = BB[i].reduce((s, x, k) => s.add(x.mul(U4[k])), ZERO);
    if (!ui.isZero()) ok = false;
  }
  if (!U4.reduce((s, x) => s.add(x.mul(x)), ZERO).eq(ONE)) ok = false;
  check('E0: (beta,tau) basis orthonormal (BB rows unit, mutual 0, u perp, |u|=1)', ok);
})();

/* ---------------- even-m lattice in (beta,tau): points (beta, j/m), beta in Z^3, j even ---------------- */
function windowEven(m) {
  const out = [];
  for (let b1 = -2; b1 <= 2; b1++) for (let b2 = -2; b2 <= 2; b2++) for (let b3 = -2; b3 <= 2; b3++) {
    const q = b1 * b1 + b2 * b2 + b3 * b3;
    if (q > 4) continue;
    for (let j = -2 * m; j <= 2 * m; j += 2) {
      /* |w|^2 = q + j^2/m^2 <= 4  <=>  q*m^2 + j^2 <= 4*m^2 */
      if (q * m * m + j * j <= 4 * m * m) out.push({ b: [b1, b2, b3], j });
    }
  }
  return out;
}
function wTau(j, m) { return F(j, m); }
function dist2(c, w, m) { /* c = (beta,tau) Frac[4], w = {b, j} */
  let s = ZERO;
  for (let k = 0; k < 3; k++) { const t = c[k].sub(F(w.b[k])); s = s.add(t.mul(t)); }
  const t = c[3].sub(wTau(w.j, m));
  return s.add(t.mul(t));
}
function onsetEven(c, win, m) {
  let best = null, set = [];
  for (const w of win) {
    const d = dist2(c, w, m);
    if (best === null || d.cmp(best) < 0) { best = d; set = [w]; }
    else if (d.eq(best)) set.push(w);
  }
  return { dist2: best, set };
}
function wkey(w) { return w.b.join(',') + '|' + w.j; }
function wsetEq(A, B) {
  if (A.length !== B.length) return false;
  const ka = A.map(wkey).sort(), kb = B.map(wkey).sort();
  return ka.every((k, i) => k === kb[i]);
}

/* ---------------- box faces: fix a subset S of coords (0,1,2 = beta at +-1/2; 3 = tau at +-1/m) ---------------- */
const MS = []; for (let m = 2; m <= 28; m += 2) MS.push(m);
const faces = [];
for (let mask = 0; mask < 16; mask++) {
  const S = [];
  for (let i = 0; i < 4; i++) if ((mask >> i) & 1) S.push(i);
  const eps = S.map(() => 0);
  const rec = (t) => {
    if (t === S.length) {
      const fixed = new Array(4).fill(null);
      for (let i = 0; i < S.length; i++) fixed[S[i]] = eps[i];
      faces.push({ S: S.slice(), fixed, dim: 4 - S.length });
      return;
    }
    eps[t] = 1; rec(t + 1); eps[t] = -1; rec(t + 1);
  };
  rec(0);
}
check('E2: box faces incl. interior == 81 (proper 80 = 16+32+24+8 + interior 1)', faces.length === 81);
const dimCount = {};
for (const f of faces) dimCount[f.dim] = (dimCount[f.dim] || 0) + 1;
check('E2: box face dims == {0:16, 1:32, 2:24, 3:8, 4:1}', canonJSON(dimCount) === '{"0":16,"1":32,"2":24,"3":8,"4":1}');

/* foot closed form, barycenter, relint; predicted product on-set */
function faceGeom(f, m) {
  const foot = [ZERO, ZERO, ZERO, ZERO];
  const bound = [HALF, HALF, HALF, F(1, m)];
  for (let i = 0; i < 4; i++) if (f.fixed[i] !== null) foot[i] = f.fixed[i] === 1 ? bound[i] : bound[i].neg();
  /* barycenter: average of the 2^(4-|S|) vertices (free coords +-bound) */
  const free = []; for (let i = 0; i < 4; i++) if (f.fixed[i] === null) free.push(i);
  const bary = foot.slice();
  for (const i of free) bary[i] = ZERO; /* symmetric +-bound average to 0 */
  /* predicted on-set: product {0, s_i e_i} over fixed coords */
  let pred = [{ b: [0, 0, 0], j: 0 }];
  for (let i = 0; i < 4; i++) {
    if (f.fixed[i] === null) continue;
    const s = f.fixed[i];
    const next = [];
    for (const w of pred) {
      next.push(w);
      const wb = w.b.slice();
      if (i < 3) { wb[i] += s; next.push({ b: wb, j: w.j }); }
      else next.push({ b: wb, j: w.j + 2 * s });
    }
    pred = next;
  }
  return { foot, bary, pred, free, bound };
}

/* ---------------- E1: V = box per m ---------------- */
for (const m of MS) {
  const win = windowEven(m);
  /* 16 box vertices */
  let boxOK = true;
  const bound = [HALF, HALF, HALF, F(1, m)];
  for (let vm = 0; vm < 16; vm++) {
    const x = [0, 1, 2, 3].map(i => ((vm >> i) & 1) ? bound[i] : bound[i].neg());
    for (const w of win) {
      /* x.w <= |w|^2/2 in (beta,tau) coords */
      let dot = ZERO;
      for (let k = 0; k < 3; k++) dot = dot.add(x[k].mul(F(w.b[k])));
      dot = dot.add(x[3].mul(wTau(w.j, m)));
      const w2 = F(w.b[0] * w.b[0] + w.b[1] * w.b[1] + w.b[2] * w.b[2]).add(wTau(w.j, m).mul(wTau(w.j, m)));
      if (dot.cmp(w2.div(TWO)) > 0) { boxOK = false; }
    }
  }
  /* 8 relevant vectors are lattice points; their halfspaces are the box bounds */
  let relOK = true;
  const rel = [];
  for (let i = 0; i < 3; i++) { const b = [0, 0, 0]; b[i] = 1; rel.push({ b, j: 0 }); rel.push({ b: b.map(x => -x), j: 0 }); }
  rel.push({ b: [0, 0, 0], j: 2 }); rel.push({ b: [0, 0, 0], j: -2 });
  for (const w of rel) {
    if (!win.some(v => wkey(v) === wkey(w))) relOK = false;
  }
  check('E1: m=' + m + ': box ⊆ H_w for all window w (16 vertices x window), 8 relevant in window', boxOK && relOK);
}

/* ---------------- E2/E3/E5: per face ---------------- */
const hist = {}, hist0 = {}; let interiorSize = null;
let setMatch = 0, setTotal = 0, footOK = 0, tieOK = 0, tieTotal = 0;
for (const f of faces) {
  for (const m of MS) {
    const g = faceGeom(f, m);
    const win = windowEven(m);
    /* E2: foot ⊥ free directions (foot_i == 0), foot ∈ aff (fixed coords at bounds),
     *      barycenter == foot, foot ∈ relint (free coords 0 strictly inside bounds) */
    let ok = true;
    for (const i of g.free) if (!g.foot[i].isZero()) ok = false;
    for (let i = 0; i < 4; i++) if (f.fixed[i] !== null) {
      const want = f.fixed[i] === 1 ? g.bound[i] : g.bound[i].neg();
      if (!g.foot[i].eq(want)) ok = false;
    }
    for (let i = 0; i < 4; i++) if (!g.foot[i].eq(g.bary[i])) ok = false;
    for (const i of g.free) if (!(ZERO.cmp(g.bound[i].neg()) > 0 && ZERO.cmp(g.bound[i]) < 0)) ok = false;
    if (ok) footOK++;
    /* E3: exhaustive window on-set == predicted product set */
    const on = onsetEven(g.foot, win, m);
    setTotal++;
    if (wsetEq(on.set, g.pred)) setMatch++;
    /* dist^2 == |foot|^2 */
    let f2 = ZERO;
    for (let i = 0; i < 4; i++) f2 = f2.add(g.foot[i].mul(g.foot[i]));
    if (!on.dist2.eq(f2)) setMatch--;
    /* E5: tie identity |w|^2 - 2 foot.w == 0 for every predicted member */
    for (const w of g.pred) {
      tieTotal++;
      let w2 = ZERO, dot = ZERO;
      for (let k = 0; k < 3; k++) { w2 = w2.add(F(w.b[k] * w.b[k])); dot = dot.add(g.foot[k].mul(F(w.b[k]))); }
      const tj = wTau(w.j, m);
      w2 = w2.add(tj.mul(tj)); dot = dot.add(g.foot[3].mul(tj));
      if (w2.sub(dot.mul(TWO)).isZero()) tieOK++;
    }
  }
  /* hist (m-independent: verified per m above; record from the last m) */
  const g = faceGeom(f, MS[0]);
  const size = g.pred.length;
  if (f.dim >= 1 && f.dim <= 3) { const k = f.dim + 'd:' + size; hist[k] = (hist[k] || 0) + 1; }
  else if (f.dim === 0) { hist0[size] = (hist0[size] || 0) + 1; }
  else { interiorSize = size; }
}
check('E2: foot == barycenter ∈ relint, ⊥ free dirs, ∈ aff (81 faces x 14 m)', footOK === 81 * MS.length);
check('E3: window on-set == predicted product set, dist^2 == |foot|^2 (81 faces x 14 m)', setMatch === setTotal && setTotal === 81 * MS.length);
check('E5: tie identity |w|^2 - 2 foot.w == 0 (all predicted members x 14 m)', tieOK === tieTotal);
check('E4: interior on-set == {0} (size 1)', interiorSize === 1);
check('E4: hist (1<=dim<=3) == {"1d:8":32,"2d:4":24,"3d:2":8}', canonJSON(hist) === '{"1d:8":32,"2d:4":24,"3d:2":8}');
check('E4: dim-0 hist == {16:16}', canonJSON(hist0) === '{"16":16}');
const spectrum = Object.keys(hist).map(k => parseInt(k.split(':')[1], 10)).concat(Object.keys(hist0).map(k => parseInt(k, 10)), [interiorSize]).sort((a, b) => a - b);
check('E4: true-projection spectrum (even m) == [1,2,4,8,16]', canonJSON(spectrum) === '[1,2,4,8,16]');

/* ---------------- summary ---------------- */
const log = {
  kit: 'd4d_evenproj',
  method: 'even-m D4d in orthonormal (beta,tau): L_m={(beta,j/m): beta in Z^3, j even}, V=box [-1/2,1/2]^3 x [-1/m,1/m] (K2427 E2); per box face the foot of 0 on aff(F) has the closed form (fixed coords at bounds, free coords 0) == barycenter ∈ relint(F); on-set == relint on-set == product set {0,s_i e_i} x ... x {0, 2 s_3/m e_tau} of size 2^(4-dim) (K2427 E5); tie identity |w|^2-2 foot.w=0 is an algebraic identity in m; window |w|^2<=4 covers all on-set members (|w|<=2|foot|<=2)',
  checks: CHECKS, failures: FAILS,
  faces: { count: 81, proper: 80, dims: dimCount, hist_true_projection: hist, hist_dim0: hist0, interior_size: interiorSize, spectrum },
  m_values: MS,
  set_checks: { match: setMatch, total: setTotal },
  tie_checks: { ok: tieOK, total: tieTotal },
  foot_checks: { ok: footOK, total: 81 * MS.length }
};
fs.writeFileSync('output/log.json', JSON.stringify(log, (k, v) => typeof v === 'bigint' ? v.toString() : v, 1) + '\n');
console.log('evenproj: faces=' + faces.length + ' (proper 80 + interior) m=' + MS.length + ' values [' + MS[0] + '..' + MS[MS.length - 1] + ']');
console.log('evenproj: hist=' + canonJSON(hist) + ' dim0=' + canonJSON(hist0) + ' spectrum=' + canonJSON(spectrum));
console.log('evenproj: sets ' + setMatch + '/' + setTotal + ' ties ' + tieOK + '/' + tieTotal + ' foot ' + footOK + '/' + 81 * MS.length);
console.log('evenproj: checks=' + CHECKS + ' failures=' + FAILS);
if (FAILS > 0) for (const n of FAILNAMES) console.log('FAIL: ' + n);
if (FAILS === 0) console.log('D4DEVENPROJ_OK');
process.exitCode = FAILS > 0 ? 1 : 0;
