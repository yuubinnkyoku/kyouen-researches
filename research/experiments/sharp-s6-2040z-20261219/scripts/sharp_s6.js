// sharp_s6.js — SHARP-core s>=18 -> s>=6 relaxation verifier (fast lane s11, 2040z session)
// Requires: model.js (verbatim from sharp-core-1930z kit, sha256 0819e248...)
// All spot computations exact BigInt. Trig endpoint checks exact BigInt rationals
// with pi in [333/106, 22/7] and alternating-series remainder bounds.
// Deterministic: no timestamps, no randomness, fixed key order.
//
// modes:
//   node sharp_s6.js trig
//   node sharp_s6.js family <tmax>            (integer t=4..tmax, even s>=6 spots)
//   node sharp_s6.js rational <Bmax> <Amax> <smin> <smax>   (rational t, even s in [smin,smax])
//   node sharp_s6.js s24probe <Bmax>          (s in {2,4} exploratory probe)
//   node sharp_s6.js c0orbits                 (s=6 C0 9-orbit grid verification, float)
//   node sharp_s6.js xcheck <published.json> <mine.json> <kind>

const { rung_coords, model_points, WD_core, mags, box5 } = require('./model.js');
const fs = require('fs');

// ---------------- exact rational arithmetic [n, d], d > 0 ----------------
function bgcd(a, b) { a = a < 0n ? -a : a; b = b < 0n ? -b : b; while (b) { const t = a % b; a = b; b = t; } return a; }
function fr(n, d) { if (d < 0n) { n = -n; d = -d; } const g = bgcd(n, d); if (g === 0n) return [0n, 1n]; return [n / g, d / g]; }
const F0 = () => [0n, 1n], F1 = () => [1n, 1n];
function fi(x) { return [BigInt(x), 1n]; }
function fadd(a, b) { return fr(a[0] * b[1] + b[0] * a[1], a[1] * b[1]); }
function fsub(a, b) { return fr(a[0] * b[1] - b[0] * a[1], a[1] * b[1]); }
function fmul(a, b) { return fr(a[0] * b[0], a[1] * b[1]); }
function fdiv(a, b) { return fr(a[0] * b[1], a[1] * b[0]); }
function fcmp(a, b) { const v = a[0] * b[1] - b[0] * a[1]; return v < 0n ? -1 : v > 0n ? 1 : 0; }
function fgt(a, b) { return fcmp(a, b) > 0; }
function flt(a, b) { return fcmp(a, b) < 0; }
function fmulN(arr) { let r = F1(); for (const x of arr) r = fmul(r, x); return r; }
function fsum(arr) { let r = F0(); for (const x of arr) r = fadd(r, x); return r; }
function fstr(a) { // decimal approx string (diagnostic only, not used in pass/fail)
  let n = a[0], d = a[1];
  const neg = n < 0n; if (neg) n = -n;
  let s = (n / d).toString(); n = n % d;
  s += '.';
  for (let i = 0; i < 24; i++) {
    const q = (n * 10n) / d; s += q.toString();
    n = (n * 10n) % d;
    if (n === 0n) break;
  }
  return (neg ? '-' : '') + s;
}

const PI_L = fr(333n, 106n); // 333/106 <= pi
const PI_U = fr(22n, 7n);   // pi <= 22/7

// ---------------- sin/cos rational bounds, x in [0, 1.35] ----------------
// alternating series with strictly decreasing terms from j=0 (x <= 1.35 < sqrt(2) etc.)
// partial sum ending with a positive (even j) term is an UPPER bound,
// ending with a negative (odd j) term is a LOWER bound; error < next term.
const TRIG_N = 34;
function sinBounds(x) { // x = [n,d] rational, 0 <= x <= 1.35 -> [lb, ub]
  const x2 = fmul(x, x);
  let term = x, sum = F0(), lb = null, ub = null;
  for (let j = 0; j <= TRIG_N; j++) {
    sum = fadd(sum, j % 2 === 0 ? term : fneg2(term));
    if (j % 2 === 0) ub = sum; else lb = sum;
    // next term: term * x^2 / ((2j+2)(2j+3))
    term = fdiv(fmul(term, x2), fi((2 * j + 2) * (2 * j + 3)));
  }
  return [lb, ub];
}
function cosBounds(x) {
  const x2 = fmul(x, x);
  let term = F1(), sum = F0(), lb = null, ub = null;
  for (let j = 0; j <= TRIG_N; j++) {
    sum = fadd(sum, j % 2 === 0 ? term : fneg2(term));
    if (j % 2 === 0) ub = sum; else lb = sum;
    term = fdiv(fmul(term, x2), fi((2 * j + 1) * (2 * j + 2)));
  }
  return [lb, ub];
}
function fneg2(a) { return [-a[0], a[1]]; }
// sin(c*pi/q) bounds: argument in [c*PI_L/q, c*PI_U/q]; sin increasing on our ranges
function sinPi(c, q) { return [sinBounds(fdiv(fmul(fi(c), PI_L), fi(q)))[0], sinBounds(fdiv(fmul(fi(c), PI_U), fi(q)))[1]]; }
// cos(c*pi/q) bounds: cos decreasing -> lb from upper arg, ub from lower arg
function cosPi(c, q) { return [cosBounds(fdiv(fmul(fi(c), PI_U), fi(q)))[0], cosBounds(fdiv(fmul(fi(c), PI_L), fi(q)))[1]]; }

// ---------------- trig mode ----------------
function modeTrig() {
  const checks = [];
  const chk = (name, ok, detail) => checks.push({ name, ok: !!ok, detail });
  const TWO = fi(2), ONE = F1();

  // Delta over s=6 domain: Delta = 2 sin2phi (cos e + sin e), phi <= pi/11, e <= phi/2 <= pi/22
  // Delta <= DeltaMax6 := 2 sin(2pi/11) (cos(pi/22)+sin(pi/22))  [sin2phi incr, cos+sin incr]
  const s2 = sinPi(2, 11), c22 = cosPi(1, 22), s22 = sinPi(1, 22);
  const deltaMax6_ub = fmul(fmul(TWO, s2[1]), fadd(c22[1], s22[1]));
  chk('T1a_DeltaMax6_lt_2', flt(deltaMax6_ub, TWO), 'DeltaMax6_ub=' + fstr(deltaMax6_ub));

  const c2p11 = cosPi(2, 11), c5p22 = cosPi(5, 22), c3p11 = cosPi(3, 11);
  chk('T1b_2cos_2pi11_gt_DeltaMax6', fgt(fmul(TWO, c2p11[0]), deltaMax6_ub), '2cos(2pi/11)_lb=' + fstr(fmul(TWO, c2p11[0])));
  chk('T1c_2cos_5pi22_gt_DeltaMax6', fgt(fmul(TWO, c5p22[0]), deltaMax6_ub), '2cos(5pi/22)_lb=' + fstr(fmul(TWO, c5p22[0])));
  chk('T1d_2cos_3pi11_gt_DeltaMax6', fgt(fmul(TWO, c3p11[0]), deltaMax6_ub), '2cos(3pi/11)_lb=' + fstr(fmul(TWO, c3p11[0])));

  // C5b case(i-a) (2,3): g~(2phi-eps e) >= g~(3pi/26) > DeltaMax6
  const c3p26 = cosPi(3, 26), s3p26 = sinPi(3, 26);
  chk('T1e_gt_3pi26_gt_DeltaMax6', fgt(fadd(c3p26[0], s3p26[0]), deltaMax6_ub), 'g(3pi/26)_lb=' + fstr(fadd(c3p26[0], s3p26[0])));
  // C5b case(i-b): 2 sin beta1 >= 2 sin(7pi/26) > DeltaMax6
  const s7p26 = sinPi(7, 26);
  chk('T1f_2sin_7pi26_gt_DeltaMax6', fgt(fmul(TWO, s7p26[0]), deltaMax6_ub), '2sin(7pi/26)_lb=' + fstr(fmul(TWO, s7p26[0])));
  // rung p1 exclusion from C0 window: f~(pi/22) > DeltaMax6 - 1
  chk('T1g_ftil_pi22_p1_gt_DeltaMax6', fgt(fadd(fsub(c22[0], s22[1]), ONE), deltaMax6_ub), 'f(pi/22)+1_lb=' + fstr(fadd(fsub(c22[0], s22[1]), ONE)));
  // Delta > sqrt(2)-1 (g~ <= 1+Delta auto v-window): Delta >= 2 sin(2pi/13) > 14143/10000 - 1
  const s2p13 = sinPi(2, 13);
  chk('T1h_2sin_2pi13_gt_sqrt2m1', fgt(fmul(TWO, s2p13[0]), fr(4143n, 10000n)), '2sin(2pi/13)_lb=' + fstr(fmul(TWO, s2p13[0])));
  // C5a s=6 rung-2 exclusion: f~(2phi-e) >= f~(2pi/11) > DeltaMax6 - 1 (A,B subset {1,4} counting)
  chk('T1i_ftil_2pi11_p1_gt_DeltaMax6', fgt(fadd(fsub(c2p11[0], s2[1]), ONE), deltaMax6_ub), 'f(2pi/11)+1_lb=' + fstr(fadd(fsub(c2p11[0], s2[1]), ONE)));

  // trivial fraction checks (pi cancels): implemented as exact integer comparisons a/b < c/d
  const fracCmp = (an, ad, bn, bd) => { const l = an * bd, r = bn * ad; return l < r ? -1 : l > r ? 1 : 0; };
  const t3 = [
    ['T3a_2pi11_lt_pi4', fracCmp(2, 11, 1, 4) < 0],          // 2phi < pi/4 (cot2phi > 1)
    ['T3b_5pi22_lt_pi4', fracCmp(5, 22, 1, 4) < 0],          // 2.5phi <= 2.5pi/11 < pi/4 (beta_p3 < pi/4, sigma2 < pi/4)
    ['T3c_5pi22_lt_pi2', fracCmp(5, 22, 1, 2) < 0],          // 2.5phi < pi/2 (sin(2phi+e) incr region)
    ['T3d_8pi11_lt_3pi4', fracCmp(8, 11, 3, 4) < 0],        // no high rung in R for s=6
    ['T3e_pi13_gt_pi16', fracCmp(1, 13, 1, 16) > 0],        // |R|=1 for s=6 (r=2 needs phi<pi/16)
    ['T3f_pi11_lt_pi8', fracCmp(1, 11, 1, 8) < 0],          // r=1 in R for s=6
    ['T3g_7pi26_lt_pi2', fracCmp(7, 26, 1, 2) < 0],         // beta1 < pi/2
    ['T3h_7pi26_gt_pi4', fracCmp(7, 26, 1, 4) > 0],         // beta1 >= 3.5pi/13 > pi/4
    ['T3i_9pi22_lt_pi2', fracCmp(9, 22, 1, 2) < 0],         // 4.5phi = 9pi/22 < pi/2 (sigma_4 < pi/2)
    ['T3j_pi11_lt_pi5', fracCmp(1, 11, 1, 5) < 0],          // window lemma s=6: 2.5phi < pi/2
    ['T3k_1p5pi13_lt_pi4', fracCmp(3, 26, 1, 4) < 0],       // g~ increasing region for T1e bound
    ['T3l_2p5pi13_lt_pi4', fracCmp(5, 26, 1, 4) < 0],       // 2phi-eps e <= 2.5phi < pi/4 (g~ monotone)
  ];
  for (const [name, ok] of t3) chk(name, ok, '');

  // ---- s >= 8 group (phi <= pi/15), all exact rational, no trig series needed ----
  const ph15 = fdiv(PI_U, fi(15));   // >= pi/15
  const ph27 = fdiv(PI_U, fi(27));
  const ph31 = fdiv(PI_U, fi(31));
  const third = fr(1n, 3n);
  // Delta+ = 4phi(1+phi/2) < 1 at phi = pi/15 upper
  const dplus15 = fmul(fi(4), fmul(ph15, fadd(ONE, fdiv(ph15, TWO))));
  chk('T2a_DeltaPlus15_lt_1', flt(dplus15, ONE), 'Delta+(pi/15)=' + fstr(dplus15));
  // Tj2 margin: 6 - (32/3)x - (32/3)x^2 > 0 at x = 22/105
  const marg = (x, c3) => fsub(fsub(fi(6), fmul(fr(BigInt(32), 1n), fmul(third, x))), fmul(fr(BigInt(32), 1n), fmul(third, fmul(x, x))));
  chk('T2b_Tj2_margin15', fgt(marg(ph15), F0()), 'margin=' + fstr(marg(ph15)));
  // T5a (3,2) margin: 6 - 2x - (140/3)x^2 > 0 at x = pi/27 upper (s=14) and pi/31 upper (s=16)
  const marg53 = (x) => fsub(fsub(fi(6), fmul(TWO, x)), fmul(fr(BigInt(140), 1n), fmul(third, fmul(x, x))));
  chk('T2c_T5a32_margin27', fgt(marg53(ph27), F0()), 'margin=' + fstr(marg53(ph27)));
  chk('T2d_T5a32_margin31', fgt(marg53(ph31), F0()), 'margin=' + fstr(marg53(ph31)));
  // T5a (4,1) margin: 6 - 2x - (260/3)x^2 > 0 at x = pi/31 upper (s=16)
  const marg51 = (x) => fsub(fsub(fi(6), fmul(TWO, x)), fmul(fr(BigInt(260), 1n), fmul(third, fmul(x, x))));
  chk('T2e_T5a41_margin31', fgt(marg51(ph31), F0()), 'margin=' + fstr(marg51(ph31)));
  // T2 margin (C1/C2 for s>=8): 2 sin(5phi/2) >= 5phi - (125/24)phi^3 vs Delta+ = 4phi+2phi^2
  //   => phi(1 - 2phi - (125/24)phi^2) > 0, decreasing in phi, check at x = pi/15 upper
  const ph23 = fdiv(PI_U, fi(23));
  const margT2 = (x) => fsub(fsub(ONE, fmul(TWO, x)), fmul(fdiv(fi(125), fi(24)), fmul(x, x)));
  chk('T2q_T2_margin15', fgt(margT2(ph15), F0()), 'margin=' + fstr(margT2(ph15)));
  // T5a (3,2) margin at pi/23 upper (s=12; |R|<=3 forces {m,n}={3,2})
  chk('T2s_T5a32_margin23', fgt(marg53(ph23), F0()), 'margin=' + fstr(marg53(ph23)));
  const t2t = [
    ['T2f_pi15_lt_pi8', fracCmp(1, 15, 1, 8) < 0],          // T2 identity: cos2phi > sin2phi
    ['T2g_2pi15_lt_pi4', fracCmp(2, 15, 1, 4) < 0],        // g~(2phi) > g~(e) monotone region
    ['T2h_pi6_lt_pi4', fracCmp(1, 6, 1, 4) < 0],           // beta_p3 = 2.5phi <= pi/6 < pi/4
    ['T2i_2pi3_lt_3pi4', fracCmp(2, 3, 3, 4) < 0],         // no high rung (2kphi <= pi/2+pi/6)
    ['T2j_pi17_gt_pi24', fracCmp(1, 17, 1, 24) > 0],       // |R| <= 2 for s=8
    ['T2k_pi21_gt_pi24', fracCmp(1, 21, 1, 24) > 0],       // |R| <= 2 for s=10
    ['T2l_pi29_gt_pi32', fracCmp(1, 29, 1, 32) > 0],       // |R| <= 3 for s=14
    ['T2m_pi33_gt_pi40', fracCmp(1, 33, 1, 40) > 0],       // |R| <= 4 for s=16
    ['T2r_pi25_gt_pi32', fracCmp(1, 25, 1, 32) > 0],       // |R| <= 3 for s=12
    ['T2n_8pi31_lt_pi2', fracCmp(8, 31, 1, 2) < 0],        // sin increasing on [0,8phi]
    ['T2o_pi30_lt_pi4', fracCmp(1, 30, 1, 4) < 0],         // phi/2 <= pi/30 < pi/4 (cos+sin incr)
    ['T2p_pi15_lt_pi5', fracCmp(1, 15, 1, 5) < 0],         // window lemma s>=8: 2.5phi < pi/2
  ];
  for (const [name, ok] of t2t) chk(name, ok, '');

  const allOK = checks.every(c => c.ok);
  return { mode: 'trig', allOK, n: checks.length, checks };
}

// ---------------- spot machinery (exact BigInt) ----------------
function spotInfo(A, B) { // A/B > 1 reduced; returns null if not even s >= 2
  const phi = Math.atan(B / A);
  const x = Math.PI / (2 * phi);
  const s = Math.round(x);
  if (Math.abs(x - Math.floor(x) - 0.5) < 1e-9) return null; // irrationality guard
  if (s % 2 !== 0) return null;
  const k = s / 2 + 1;
  const ep = s * phi - Math.PI / 2;
  const e = Math.abs(ep);
  return { A, B, t: A / B, phi, s, k, ep, e, eps: ep >= 0 ? 1 : -1 };
}

function idxOf(type, r) { // type: 0=Pa 1=Pb 2=Pc 3=Pd; r>=1
  return 2 + 4 * (r - 1) + type;
}

function verifySpot(A, B, opts) { // opts: {classify: bool}
  const info = spotInfo(A, B);
  const k = info.k, s = info.s;
  const rc = rung_coords(k, A, B);
  const pts = model_points(k, A, B);
  const [X, H, f, g] = mags(rc);
  const n = pts.length;
  const xs = pts.map(p => p[0]), ys = pts.map(p => p[1]);
  const [W, D] = WD_core(xs, ys);
  // beta per rung (float, for structure only)
  const betas = [];
  for (let r = 0; r <= k; r++) betas.push(Math.abs(2 * r * info.phi - Math.PI / 2) > Math.abs(2 * r * info.phi - 3 * Math.PI / 2)
    ? Math.abs(2 * r * info.phi - 3 * Math.PI / 2) : Math.abs(2 * r * info.phi - Math.PI / 2));
  const p1 = s / 2;
  // p2 = rung with beta = 2phi - e, p3 = beta = 2phi + e among {s/2-1, s/2+1}
  let ra = s / 2 - 1, rb = s / 2 + 1;
  if (ra < 0) { ra = 0; } // s=2 degenerate (probe only)
  const cands = [ra, rb].filter(r => r >= 0 && r <= k);
  let p2, p3;
  if (cands.length === 2) { p2 = betas[cands[0]] < betas[cands[1]] ? cands[0] : cands[1]; p3 = p2 === cands[0] ? cands[1] : cands[0]; }
  else { p2 = cands[0]; p3 = cands[0]; }
  // D(T) = max(g[p2]-f[p3], g[p3]-f[p2]) (TOP3); LAW says g[p2]-f[p3] branch
  const DT = (g[p2] - f[p3] > g[p3] - f[p2]) ? g[p2] - f[p3] : g[p3] - f[p2];
  const lawBranch = DT === g[p2] - f[p3];
  const DeqDT = D === DT;
  // minV := 2 h_{p3} (K2678 TOP3 / K2679 LAW: minV = 2M sin(2phi+e), p3 = 3rd-top positive).
  // V-EXCL consequence to verify exactly: minV > D. Float law check: minV/(2M) = sin(2phi+e).
  const minV = 2n * H[p3];
  const minV_gt_D = minV > D;
  const M0 = H[0]; // rung 0 height = M
  const minV_over_2M = Number(minV * 10n ** 18n / (2n * M0)) / 1e18; // BigInt-scaled ratio (M can exceed double range)
  const minV_law_float = Math.abs(minV_over_2M - Math.sin(2 * info.phi + info.e)) <= 1e-12;
  const P = betas.slice(1).filter(b => b < Math.PI / 4).length;
  const Nn = betas.slice(1).filter(b => b > Math.PI / 4).length;
  const out = {
    t: info.t, A, B, s, k, n, P, N: Nn, p1, p2, p3,
    phi: info.phi, e: info.e, eps: info.eps,
    e_le_phi_half: info.e <= info.phi / 2 + 1e-15,
    D_eq_DT: DeqDT, lawBranch, minV_gt_D, minV_law_float,
    margin: Number((minV - DT) * 10n ** 18n / DT) / 1e18,
    epsRatio: info.e / info.phi,
  };
  if (opts.classify) {
    const eq = classifyEq(pts, DT);
    // expected equality sets
    const mk = (tp, r) => r === 0 ? (tp === 0 || tp === 2 ? 0 : 1) : idxOf(tp, r);
    const Tm = [mk(0, p1), mk(1, p1), mk(0, p2), mk(1, p2), mk(0, p3)].sort((a, b) => a - b);
    const Tp = [mk(0, p1), mk(1, p1), mk(0, p2), mk(1, p2), mk(1, p3)].sort((a, b) => a - b);
    const nuTm = [mk(2, p1), mk(3, p1), mk(2, p2), mk(3, p2), mk(2, p3)].sort((a, b) => a - b);
    const nuTp = [mk(2, p1), mk(3, p1), mk(2, p2), mk(3, p2), mk(3, p3)].sort((a, b) => a - b);
    const expKeys = [Tm, Tp, nuTm, nuTp].map(x => x.join(',')).sort();
    const gotKeys = eq.sets.map(x => x.idx.join(',')).sort();
    out.eqCount = eq.sets.length;
    out.eqAllDT = eq.sets.every(x => x.box === DT);
    out.eqIs4signVariants = JSON.stringify(gotKeys) === JSON.stringify(expKeys);
    // second value (window 2*minV, cf. 1930z proof §4(b))
    const sec = classifyEq(pts, 2n * minV);
    let second = null, secondCount = 0;
    for (const x of sec.sets) { if (x.box > DT) { if (second === null || x.box < second) second = x.box; } }
    if (second !== null) secondCount = sec.sets.filter(x => x.box === second).length;
    out.secondBox = second === null ? null : Number(second * 10n ** 18n / DT) / 1e18; // in units of DT (float)
    out.secondCount = secondCount;
    // observation: second = min(minV, g[p1] - f[s/2-2]) when s/2-2 >= 1
    if (s / 2 - 2 >= 1) {
      const pred = g[p1] - f[s / 2 - 2];
      out.secondPredMatch = (second !== null && second === pred) || (second !== null && second === minV);
    }
  }
  return out;
}

// windowed exact enumeration of 5-subsets with box <= lim (u-min/u-max pair method)
function classifyEq(pts, lim) {
  const n = pts.length;
  const U = pts.map(p => p[0] - p[1]), V = pts.map(p => p[0] + p[1]);
  const ord = [...Array(n).keys()].sort((a, b) => U[a] < U[b] ? -1 : U[a] > U[b] ? 1 : a - b);
  const found = new Map();
  for (let ii = 0; ii < n - 1; ii++) {
    const i = ord[ii];
    for (let jj = ii + 1; jj < n; jj++) {
      const j = ord[jj];
      const uspan = U[j] - U[i];
      if (uspan > lim) break;
      if (uspan < 0n) continue;
      const band = [];
      for (const p of ord) { if (U[p] >= U[i] && U[p] <= U[j]) band.push(p); }
      if (band.length < 5) continue;
      const rest = band.filter(p => p !== i && p !== j);
      for (let a = 0; a < rest.length - 2; a++) for (let b = a + 1; b < rest.length - 1; b++) for (let c = b + 1; c < rest.length; c++) {
        const s5 = [i, rest[a], rest[b], rest[c], j].sort((x, y) => x - y);
        const key = s5.join(',');
        if (found.has(key)) continue;
        let ulo = null, uhi = null, vlo = null, vhi = null;
        for (const p of s5) { const u = U[p], v = V[p]; if (ulo === null || u < ulo) ulo = u; if (uhi === null || u > uhi) uhi = u; if (vlo === null || v < vlo) vlo = v; if (vhi === null || v > vhi) vhi = v; }
        const box = (uhi - ulo > vhi - vlo) ? uhi - ulo : vhi - vlo;
        if (box <= lim) found.set(key, { idx: s5, box });
      }
    }
  }
  return { sets: [...found.values()] };
}

// ---------------- modes ----------------
function modeFamily(tmax) {
  const rows = [];
  for (let t = 4; t <= tmax; t++) {
    const info = spotInfo(t, 1);
    if (!info || info.s % 2 !== 0 || info.s < 6) continue;
    const r = verifySpot(t, 1, { classify: true });
    r.t = t; // exact integer
    rows.push(r);
  }
  return {
    mode: 'family', tmax,
    n: rows.length,
    allD_eq_DT: rows.every(r => r.D_eq_DT),
    allEq4: rows.every(r => r.eqCount === 4 && r.eqAllDT && r.eqIs4signVariants),
    allMinV_gt_D: rows.every(r => r.minV_gt_D),
    allMinVlawFloat: rows.every(r => r.minV_law_float),
    
    allE_le_half: rows.every(r => r.e_le_phi_half),
    allLawBranch: rows.every(r => r.lawBranch),
    rows,
  };
}

function modeRational(Bmax, Amax, smin, smax) {
  const rows = [];
  for (let B = 1; B <= Bmax; B++) for (let A = B + 1; A <= Amax; A++) {
    if (bgcd(BigInt(A), BigInt(B)) !== 1n) continue;
    const info = spotInfo(A, B);
    if (!info || info.s % 2 !== 0 || info.s < smin || info.s > smax) continue;
    rows.push(verifySpot(A, B, { classify: true }));
  }
  return {
    mode: 'rational', Bmax, Amax, smin, smax,
    n: rows.length,
    allD_eq_DT: rows.every(r => r.D_eq_DT),
    allEq4: rows.every(r => r.eqCount === 4 && r.eqAllDT && r.eqIs4signVariants),
    allMinV_gt_D: rows.every(r => r.minV_gt_D),
    allMinVlawFloat: rows.every(r => r.minV_law_float),
    
    allE_le_half: rows.every(r => r.e_le_phi_half),
    rows,
  };
}

function modeS24probe(Bmax) {
  const rows = [];
  for (let B = 1; B <= Bmax; B++) for (let A = B + 1; A <= 4 * B; A++) {
    if (bgcd(BigInt(A), BigInt(B)) !== 1n) continue;
    const info = spotInfo(A, B);
    if (!info || (info.s !== 2 && info.s !== 4)) continue;
    const r = verifySpot(A, B, { classify: true });
    rows.push(r);
  }
  return {
    mode: 's24probe', Bmax,
    n: rows.length,
    nD_eq_DT: rows.filter(r => r.D_eq_DT).length,
    nD_lt_DT: rows.filter(r => !r.D_eq_DT).length,
    rows,
  };
}

// ---------------- c0orbits mode (s=6 domain, float cross-check of hand analysis) ----------------
function modeC0orbits() {
  const NP = 160, NE = 80;
  const orbits = [
    ['O1', [1, 1, 2, 2, 0, 0, 0, 0]], // subset spec below instead
  ];
  // subsets of {A1,D1,A2,D2,A4,D4}: encode as array of 8 flags [A1,D1,A2,D2,A4,D4] choose 4
  const base = ['A1', 'D1', 'A2', 'D2', 'A4', 'D4'];
  const subsets = [];
  for (let m = 0; m < (1 << 6); m++) {
    const sel = []; for (let i = 0; i < 6; i++) if (m & (1 << i)) sel.push(base[i]);
    if (sel.length === 4) subsets.push(sel);
  }
  let minMargin = Infinity, idErrMax = 0, worst = null, rung3InWindow = false, s4gtPi4 = true;
  const sig = (x) => Math.sin(x), cos = (x) => Math.cos(x);
  for (let ip = 0; ip <= NP; ip++) {
    const phi = Math.PI / 13 + (Math.PI / 11 - Math.PI / 13) * ip / NP;
    for (let ie = 0; ie <= NE; ie++) {
      const e = (phi / 2) * ie / NE;
      for (const eps of [1, -1]) {
        const ep = eps * e;
        const b1 = 4 * phi - ep, b2 = 2 * phi - ep, b4 = 2 * phi + ep, b3 = e;
        const f = (b) => cos(b) - sig(b), g = (b) => cos(b) + sig(b);
        const Delta = 2 * sig(2 * phi) * (cos(e) + sig(e));
        if (f(b3) <= Delta - 1) rung3InWindow = true;
        if (4 * phi - ep <= Math.PI / 4) s4gtPi4 = false;
        const pts = { q0: [-1, 1], A1: [f(b1), g(b1)], D1: [-g(b1), -f(b1)], A2: [f(b2), g(b2)], D2: [-g(b2), -f(b2)], A4: [f(b4), g(b4)], D4: [-g(b4), -f(b4)] };
        for (const sel of subsets) {
          const S = ['q0', ...sel];
          const us = S.map(p => pts[p][0]), vs = S.map(p => pts[p][1]);
          const uspan = Math.max(...us) - Math.min(...us), vspan = Math.max(...vs) - Math.min(...vs);
          const box = Math.max(uspan, vspan);
          const margin = (box - Delta) / Delta;
          if (margin < minMargin) { minMargin = margin; worst = { phi, e, eps, sel, box, Delta, uspan, vspan }; }
          // closed-form identity checks
          const f2pe = f(2 * phi - e), g2pe = g(2 * phi - e), f2pe2 = f(2 * phi + e), g2pe2 = g(2 * phi + e);
          const idA = Math.abs((f2pe + g(b1)) - 2 * cos((b1 + 2 * phi - e) / 2) * g((b1 - (2 * phi - e)) / 2));
          const idB = Math.abs((f2pe + g2pe2) - 2 * cos(2 * phi) * g(e));
          const idC = Math.abs((f(b2) + g(b2)) - 2 * cos(b2));
          const idD = Math.abs((f(b4) + g(b4)) - 2 * cos(b4));
          idErrMax = Math.max(idErrMax, idA, idB, idC, idD);
        }
        // C5b case(i) bound checks
        const q23 = g(2 * phi - ep); // (2,3)/(3,2) case(i-a) bound
        if (q23 - Delta < minMargin * Delta) { /* tracked via orbits only */ }
      }
    }
  }
  return {
    mode: 'c0orbits', subsets: subsets.length, grid: [NP, NE],
    minMarginOverDelta: minMargin, worst,
    identityErrMax: idErrMax, identityOK: idErrMax < 1e-12,
    rung3NeverInWindow: !rung3InWindow, sigma4gtPi4Always: s4gtPi4,
    allBoxGtDelta: minMargin > 0,
  };
}

// ---------------- xcheck mode ----------------
function modeXcheck(pubPath, minePath, kind) {
  const pub = JSON.parse(fs.readFileSync(pubPath, 'utf8'));
  const mine = JSON.parse(fs.readFileSync(minePath, 'utf8'));
  const pubRows = kind === 'family' ? pub.rows : pub.rows;
  const key = (r) => r.A !== undefined ? r.A + '/' + r.B : String(r.t);
  const pubMap = new Map(pubRows.map(r => [key(r), r]));
  let n = 0, mism = 0, skipped = 0;
  const diffs = [];
  for (const m of mine.rows) {
    const p = pubMap.get(key(m));
    if (!p) continue;
    n++;
    for (const fld of ['s', 'k', 'n', 'P', 'N', 'p1', 'p2', 'p3', 'D_eq_DT']) {
      if (p[fld] === undefined) continue; // pub rational rows lack 'n'
      if (p[fld] !== m[fld]) { mism++; diffs.push({ spot: key(m), field: fld, pub: p[fld], mine: m[fld] }); }
    }
    for (const fld of ['margin', 'eps']) {
      const mv = m[fld === 'eps' ? 'epsRatio' : fld];
      // 1930z margin is null/0 for k >= 79 (double overflow of M); not comparable, skip
      if (fld === 'margin' && (p[fld] === null || p[fld] === 0)) { skipped++; continue; }
      if (p[fld] !== undefined && Math.abs(p[fld] - mv) > 1e-9 * Math.max(1, Math.abs(p[fld]))) {
        mism++; diffs.push({ spot: key(m), field: fld, pub: p[fld], mine: mv });
      }
    }
  }
  return { mode: 'xcheck', kind, pubSpots: pubRows.length, mineSpots: mine.rows.length, matched: n, marginSkipped: skipped, mismatches: mism, diffs: diffs.slice(0, 20), allOK: mism === 0 && n === pubRows.length };
}

// ---------------- main ----------------
const [,, mode, ...args] = process.argv;
let out;
if (mode === 'trig') out = modeTrig();
else if (mode === 'family') out = modeFamily(parseInt(args[0]));
else if (mode === 'rational') out = modeRational(parseInt(args[0]), parseInt(args[1]), parseInt(args[2]), parseInt(args[3]));
else if (mode === 's24probe') out = modeS24probe(parseInt(args[0]));
else if (mode === 'c0orbits') out = modeC0orbits();
else if (mode === 'xcheck') out = modeXcheck(args[0], args[1], args[2]);
else { console.error('unknown mode'); process.exit(1); }
console.log(JSON.stringify(out, null, 1));
