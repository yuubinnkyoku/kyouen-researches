// permd.js — famD/famC permanence universal determination (K2745, session 2035z).
//
// Families (K2743 FAMDRIFT notation, s = 2k-2, window variable theta):
//   famD = { +f_s + 1 }   (val = f(s*theta) + 1, f(x) = sin x - cos x)
//   famC = { +g_s + 1 }   (val = g(s*theta) + 1, g(x) = cos x + sin x)
// box_q0: ep- window  g(2t) + g((s+2)t) ; ep+ window  2*sin((s+2)t)
// windows: ep-  theta in (pi/(2s+1), pi/(2s))   [u = s*theta in (pi/2-a, pi/2)]
//          ep+  theta in (pi/(2s),   pi/(2s-1))  [u = s*theta in (pi/2, pi/2+a)]
//
// All claims are certified with directed-rounding BigInt interval arithmetic
// (scale 2^160). Parametrization by eps = |pi/2 - s*theta| keeps every
// trig argument small (<= 5*pi/(2*(2s-1)) <= 0.35 for s >= 12), so Maclaurin
// series with Lagrange remainder give rigorous enclosures.
//
// Theorem being certified (PROOF.md carries the hand proof over ALL even
// s >= 12; this script independently re-verifies a large finite range and
// the razor-thin s=20 debut flip exactly):
//  (a) famD has exactly one root in the ep- window for every even s >= 12
//      (D strictly increasing, D(theta_lo) < 0 < D(theta_hi)), and no root in
//      the ep+ window (D+ strictly increasing from a positive left edge).
//  (b) famC has no root in the ep- window (D- > 0 on the whole window), and
//      exactly one root in the ep+ window iff s >= 20 (D+ strictly decreasing;
//      right-edge sign flips between s=18 and s=20).
//  (c) root asymptotics: famD eps* in (pi^2/(2s^2)(1-pi/s), pi^2/(2s^2));
//      famC eps* in (pi^2/s^2, pi^2/s^2(1+3pi/s)) for s >= 30.
//
// Usage: node permd.js certify|roots|enum|all
'use strict';

const SCALE = 2n ** 160n;

// ---------- directed rounding helpers ----------
function divFloor(a, b) { const q = a / b; return (a % b !== 0n && ((a < 0n) !== (b < 0n))) ? q - 1n : q; }
function divCeil(a, b) { const q = a / b; return (a % b !== 0n && ((a < 0n) === (b < 0n))) ? q + 1n : q; }

// ---------- interval core ----------
function rat(n, d) { // exact rational -> tightest interval [floor, ceil]
  n = BigInt(n); d = BigInt(d);
  if (d < 0n) { d = -d; n = -n; }
  if (n === 0n) return { lo: 0n, hi: 0n };
  if (n < 0n) { const r = rat(-n, d); return { lo: -r.hi, hi: -r.lo }; }
  return { lo: (n * SCALE) / d, hi: divCeil(n * SCALE, d) };
}
const ivNeg = a => ({ lo: -a.hi, hi: -a.lo });
const ivAdd = (a, b) => ({ lo: a.lo + b.lo, hi: a.hi + b.hi });
const ivSub = (a, b) => ({ lo: a.lo - b.hi, hi: a.hi - b.lo });
function ivMul(a, b) {
  const p = [a.lo * b.lo, a.lo * b.hi, a.hi * b.lo, a.hi * b.hi];
  return { lo: divFloor(p.reduce((x, y) => x < y ? x : y), SCALE),
           hi: divCeil(p.reduce((x, y) => x > y ? x : y), SCALE) };
}
function ivDivInt(a, n) { n = BigInt(n); return { lo: divFloor(a.lo, n), hi: divCeil(a.hi, n) }; }
function ivAbs(a) {
  if (a.lo >= 0n) return a;
  if (a.hi <= 0n) return { lo: -a.hi, hi: -a.lo };
  return { lo: 0n, hi: (-a.lo > a.hi) ? -a.lo : a.hi };
}
const isPos = a => a.lo > 0n;
const isNeg = a => a.hi < 0n;
const ivHull = (a, b) => ({ lo: a.lo < b.lo ? a.lo : b.lo, hi: a.hi > b.hi ? a.hi : b.hi });

// ---------- pi interval: 4*(atan(1/2)+atan(1/3)) ----------
function buildPi() {
  // atan(1/x) = sum (-1)^k / ((2k+1) x^(2k+1)); decreasing terms -> alternating.
  // Include k=0..K (K even): floored partial sum P satisfies P <= S_K;
  // true value in [S_{K+1}, S_K]; emit [P - ceil(next) - slack, P + slack].
  function atanInv(x) {
    x = BigInt(x);
    const x2 = x * x;
    const K = 40; // even
    let term = divFloor(SCALE, x); // 1/x floored
    let acc = term;
    for (let k = 1; k <= K; k++) {
      term = divFloor(term, x2);
      const t = divFloor(term, 2n * BigInt(k) + 1n);
      acc = (k % 2 === 1) ? acc - t : acc + t;
    }
    const nextRaw = divFloor(divFloor(term, x2), 2n * BigInt(K + 1) + 1n);
    const next = divCeil(nextRaw, 1n);
    const slack = BigInt(K + 2);
    return { lo: acc - next - slack, hi: acc + slack };
  }
  const q = ivAdd(atanInv(2n), atanInv(3n)); // encloses pi/4
  return { lo: 4n * q.lo, hi: 4n * q.hi };
}
const PI = buildPi();
const PI_HALF = ivDivInt(PI, 2);
const PI2 = ivMul(PI, PI);
const ONE = rat(1, 1);
const TWO = rat(2, 1);
const ZERO = rat(0, 1);

// ---------- sin/cos for small |x| <= 0.6 ----------
const FACT = [];
{ let f = 1n; FACT.push(1n); for (let i = 1n; i <= 42n; i++) { f *= i; FACT.push(f); } }
function sinPos(x) { // x positive interval, x.hi <= 0.6
  const N = 18;
  let acc = { lo: 0n, hi: 0n };
  let pw = x; // x^1
  for (let k = 0; k <= N; k++) {
    const t = { lo: divFloor(pw.lo, FACT[2 * k + 1]), hi: divCeil(pw.hi, FACT[2 * k + 1]) };
    acc = (k % 2 === 0) ? ivAdd(acc, t) : ivSub(acc, t);
    pw = ivMul(pw, ivMul(x, x)); // x^(2k+3)
    if (k === N) break;
  }
  const p = ivAbs(pw); // |x|^(2N+3)
  const rem = { lo: -divCeil(p.hi, FACT[2 * N + 3]), hi: divCeil(p.hi, FACT[2 * N + 3]) };
  return ivAdd(acc, rem);
}
function cosPos(x) { // x positive interval, x.hi <= 0.6
  const N = 18;
  let acc = { lo: 0n, hi: 0n };
  let pw = ONE; // x^0
  for (let k = 0; k <= N; k++) {
    const t = { lo: divFloor(pw.lo, FACT[2 * k]), hi: divCeil(pw.hi, FACT[2 * k]) };
    acc = (k % 2 === 0) ? ivAdd(acc, t) : ivSub(acc, t);
    pw = ivMul(pw, ivMul(x, x));
    if (k === N) break;
  }
  const p = ivAbs(pw); // |x|^(2N+2)
  const rem = { lo: -divCeil(p.hi, FACT[2 * N + 2]), hi: divCeil(p.hi, FACT[2 * N + 2]) };
  return ivAdd(acc, rem);
}
function sinIv(x) {
  if (x.lo >= 0n) return sinPos(x);
  if (x.hi <= 0n) return ivNeg(sinPos(ivNeg(x)));
  const a = ivNeg(sinPos(ivNeg({ lo: x.lo, hi: 0n }))); // covers [sin(lo), 0]
  const b = sinPos({ lo: 0n, hi: x.hi });             // covers [0, sin(hi)]
  return { lo: a.lo, hi: b.hi };
}
function cosIv(x) { return cosPos(ivAbs(x)); } // cos even; enclosure over [0, max|x|]

// ---------- family gap functions, parametrized by eps ----------
// famD ep-: D(eps) = 1 + cos e - sin e - g(2th) - sin(e-2th) - cos(e-2th),
//           th = (pi/2 - eps)/s            [D decreasing in eps]
function famDminus(s, e) {
  const th = ivDivInt(ivSub(PI_HALF, e), s);
  const t2 = ivAdd(th, th);
  const et2 = ivSub(e, t2);
  const g2t = ivAdd(cosIv(t2), sinIv(t2));
  const gsp = ivAdd(sinIv(et2), cosIv(et2)); // g((s+2)th)
  return ivSub(ivSub(ivSub(ivAdd(ONE, cosIv(e)), sinIv(e)), g2t), gsp);
}
// famD ep+: D+(eps) = 1 + cos e + sin e - 2*cos(e + 2th), th = (pi/2 + eps)/s
function famDplus(s, e) {
  const th = ivDivInt(ivAdd(PI_HALF, e), s);
  const e2t = ivAdd(e, ivAdd(th, th));
  const c = cosIv(e2t);
  return ivSub(ivAdd(ivAdd(ONE, cosIv(e)), sinIv(e)), ivAdd(c, c));
}
// famC ep-: D-(eps) = 1 + cos e + sin e - g(2th) - sin(e-2th) - cos(e-2th)
function famCminus(s, e) {
  const th = ivDivInt(ivSub(PI_HALF, e), s);
  const t2 = ivAdd(th, th);
  const et2 = ivSub(e, t2);
  const g2t = ivAdd(cosIv(t2), sinIv(t2));
  const gsp = ivAdd(sinIv(et2), cosIv(et2));
  return ivSub(ivSub(ivAdd(ivAdd(ONE, cosIv(e)), sinIv(e)), g2t), gsp);
}
// famC ep+: D+(eps) = 1 + cos e - sin e - 2*cos(e + 2th), th = (pi/2 + eps)/s
function famCplus(s, e) {
  const th = ivDivInt(ivAdd(PI_HALF, e), s);
  const e2t = ivAdd(e, ivAdd(th, th));
  const c = cosIv(e2t);
  return ivSub(ivSub(ivAdd(ONE, cosIv(e)), sinIv(e)), ivAdd(c, c));
}
const epsMaxMinus = s => ivDivInt(PI, 4 * s + 2); // pi/(2(2s+1))
const epsMaxPlus  = s => ivDivInt(PI, 4 * s - 2); // pi/(2(2s-1))
// famC ep- gap derivative w.r.t. eps (chain rule through th=(pi/2-eps)/s):
//   dD-/dE = (cos E - sin E) - (2/s) f(2th) + ((s+2)/s) f(E - 2th)
// (FD-verified in-session; strictly negative on the whole window with
//  margin ~ pi/s, see PROOF.md famC-epminus lemma.)
function famCminusDeriv(s, e) {
  const th = ivDivInt(ivSub(PI_HALF, e), s);
  const t2 = ivAdd(th, th);
  const et2 = ivSub(e, t2);
  const f2t = ivSub(sinIv(t2), cosIv(t2));
  const fet = ivSub(sinIv(et2), cosIv(et2));
  const c1 = ivAdd(ONE, ivDivInt(TWO, s));
  return ivAdd(ivSub(cosIv(e), sinIv(e)),
              ivAdd(ivNeg(ivDivInt(ivMul(TWO, f2t), s)), ivMul(c1, fet)));
}

function fmtIv(a) {
  const f = v => {
    const neg = v < 0n; const av = neg ? -v : v;
    const q = av / SCALE, r = av % SCALE;
    // fraction = floor(r * 10^48 / SCALE), 48 digits (r alone is NOT decimal)
    const fr = (r * (10n ** 48n)) / SCALE;
    return (neg ? '-' : '') + q.toString() + '.' + fr.toString().padStart(48, '0').replace(/0+$/, '');
  };
  return '[' + f(a.lo) + ',' + f(a.hi) + ']';
}

// ---------- mode: certify ----------
function certify() {
  const S_EDGES = 1000, S_MONO = 100, S_BRACKET = 400;
  const res = { mode: 'certify', sEdgeRange: [12, S_EDGES], sMonoRange: [12, S_MONO], sBracketRange: [12, S_BRACKET],
    checks: 0, failures: [], razor_s20_famC_epplus_right: null, edgeMargins: {} };
  const fail = (tag, s, info) => res.failures.push({ tag, s, info });
  const sub = (emax, i, n) => ivHull(ivMul(emax, rat(i, n)), ivMul(emax, rat(i + 1, n))); // eps subinterval
  for (let s = 12; s <= S_EDGES; s += 2) {
    // (a) famD ep-: left edge < 0, right edge (eps=0) > 0
    const dL = famDminus(s, epsMaxMinus(s));
    const dR = famDminus(s, ZERO);
    if (!isNeg(dL)) fail('famD-epminus-left<0', s, fmtIv(dL));
    if (!isPos(dR)) fail('famD-epminus-right>0', s, fmtIv(dR));
    res.checks += 2;
    // famD ep+: both edges > 0
    const dpL = famDplus(s, ZERO);
    const dpR = famDplus(s, epsMaxPlus(s));
    if (!isPos(dpL)) fail('famD-epplus-left>0', s, fmtIv(dpL));
    if (!isPos(dpR)) fail('famD-epplus-right>0', s, fmtIv(dpR));
    res.checks += 2;
    // famC ep-: whole window > 0. Machine verification via eps-monotonicity:
    // dD-/dE < 0 on 8 subintervals + right edge D-(E_max) > 0.
    // (Direct subdivision loses to interval correlation blowup at large s:
    //  spurious width ~3*E_w ~ 3*pi/(4sn) vs true margin ~3*th^2 ~ 3*pi^2/(4s^2),
    //  so it only works for n > s/pi. The derivative has margin ~pi/s vs
    //  spurious ~3*E_w, so n=8 suffices uniformly for all s. Hand proof in
    //  PROOF.md covers ALL s >= 12; this is the independent machine check.)
    const eC = epsMaxMinus(s);
    const cmR = famCminus(s, eC);
    if (!isPos(cmR)) fail('famC-epminus-right>0', s, fmtIv(cmR));
    res.checks++;
    for (let i = 0; i < 8; i++) {
      const dv = famCminusDeriv(s, sub(eC, i, 8));
      if (!isNeg(dv)) fail('famC-epminus-dDdE<0', s, 'sub ' + i + ' ' + fmtIv(dv));
      res.checks++;
    }
    if (s <= S_MONO) { // direct subdivision cross-check (belt and braces)
      for (let i = 0; i < 64; i++) {
        const d = famCminus(s, sub(eC, i, 64));
        if (!isPos(d)) fail('famC-epminus-window>0(xcheck)', s, 'sub ' + i + ' ' + fmtIv(d));
        res.checks++;
      }
    }
    // famC ep+: left edge > 0; right edge sign (>0 for s<=18, <0 for s>=20)
    const cpL = famCplus(s, ZERO);
    const cpR = famCplus(s, epsMaxPlus(s));
    if (!isPos(cpL)) fail('famC-epplus-left>0', s, fmtIv(cpL));
    if (s <= 18) { if (!isPos(cpR)) fail('famC-epplus-right>0(s<=18)', s, fmtIv(cpR)); }
    else { if (!isNeg(cpR)) fail('famC-epplus-right<0(s>=20)', s, fmtIv(cpR)); }
    res.checks += 2;
    if (s === 18 || s === 20) res.edgeMargins['famC_epplus_right_s' + s] = fmtIv(cpR);
    if (s === 20) res.razor_s20_famC_epplus_right = fmtIv(cpR);
    // (c) brackets
    if (s <= S_BRACKET) {
      const epsC = ivDivInt(PI2, 2 * s * s); // pi^2/(2s^2)
      const epsB = ivMul(epsC, ivSub(ONE, ivDivInt(PI, s)));
      const dC = famDminus(s, epsC);
      const dB = famDminus(s, epsB);
      if (!isNeg(dC)) fail('famD-bracket-upper(D(epsC)<0)', s, fmtIv(dC));
      if (!isPos(dB)) fail('famD-bracket-lower(D(epsB)>0)', s, fmtIv(dB));
      res.checks += 2;
      if (s >= 20) {
        const epsC2 = ivDivInt(PI2, s * s); // pi^2/s^2
        const epsU2 = ivMul(epsC2, ivAdd(ONE, ivDivInt(ivMul(rat(3, 1), PI), s)));
        const dC2 = famCplus(s, epsC2);
        const dU2 = famCplus(s, epsU2);
        if (!isPos(dC2)) fail('famC-bracket-lower(D+(pi^2/s^2)>0)', s, fmtIv(dC2));
        if (s >= 30) { if (!isNeg(dU2)) fail('famC-bracket-upper(D+(pi^2/s^2(1+3pi/s))<0)', s, fmtIv(dU2)); }
        res.checks += 2;
      }
    }
  }
  // monotonicity ingredient cross-checks (the inequalities themselves are
  // proven exactly in PROOF.md; these interval checks re-verify them on
  // subintervals for s in [12, S_MONO]).
  // g(s th) = cos E + sin E >= 1 on a window: pointwise true with equality
  // only at E=0 (h increasing, h(0)=1), but the naive interval sum
  // cosIv(e)+sinIv(e) loses the correlation at sub i=0 (cos(w) < 1), so we
  // verify h(0)=1 exactly + h'(E) = cos E - sin E > 0 per subinterval.
  const h0 = ivAdd(cosIv(ZERO), sinIv(ZERO)); // = [1, 1]
  if (!(h0.lo >= SCALE)) fail('h(0)=1', 0, fmtIv(h0));
  res.checks++;
  for (let s = 12; s <= S_MONO; s += 2) {
    for (let i = 0; i < 16; i++) {
      const e = sub(epsMaxMinus(s), i, 16);
      const th = ivDivInt(ivSub(PI_HALF, e), s);
      const t2 = ivAdd(th, th);
      const hp = ivSub(cosIv(e), sinIv(e));      // h' = cos E - sin E > 0
      const f2th = ivSub(sinIv(t2), cosIv(t2)); // f(2th)
      const fspt = ivAdd(cosIv(ivSub(t2, e)), sinIv(ivSub(t2, e))); // g(2th-e)
      if (!isPos(hp)) fail('famD-mono-g(sth)-increasing', s, 'sub ' + i + ' ' + fmtIv(hp));
      if (!(f2th.lo >= -SCALE)) fail('famD-mono-f(2th)>=-1', s, fmtIv(f2th));
      if (!(f2th.hi <= SCALE)) fail('famD-mono-f(2th)<=1', s, fmtIv(f2th));
      if (!isPos(fspt)) fail('famD-mono-g(2th-e)>0', s, fmtIv(fspt));
      res.checks += 4;
    }
    for (let i = 0; i < 16; i++) {
      const e = sub(epsMaxPlus(s), i, 16);
      const th = ivDivInt(ivAdd(PI_HALF, e), s);
      const t2 = ivAdd(th, th);
      const hp = ivSub(cosIv(e), sinIv(e));    // h' > 0 on ep+ window too
      const sinet = sinIv(ivAdd(e, t2));
      const lin = ivAdd(e, t2);
      if (!isPos(hp)) fail('famC-mono-f(sth)-increasing', s, 'sub ' + i + ' ' + fmtIv(hp));
      if (!(sinet.hi <= lin.hi)) fail('famC-mono-sin(e+2th)<=e+2th', s, fmtIv(sinet) + ' vs ' + fmtIv(lin));
      const gsth = ivSub(cosIv(e), sinIv(e));   // g(s th) on ep+ window
      if (!isPos(gsth)) fail('famD-epplus-mono-g(sth)>0', s, fmtIv(gsth));
      res.checks += 3;
    }
  }
  res.allOK = res.failures.length === 0;
  return res;
}

// ---------- mode: roots (rigorous bisection enclosures) ----------
function bisect(fn, s, lo, hi, increasing) {
  // fn(lo) > 0 > fn(hi) if decreasing in eps (famD ep-), or
  // fn(lo) > 0 > fn(hi) with fn decreasing -> keep [lo,mid] when f(mid)>0
  // unified: maintain fn(lo) > 0 > fn(hi)
  for (let i = 0; i < 96; i++) {
    const mid = ivDivInt(ivAdd(lo, hi), 2);
    const fm = fn(s, mid);
    if (isPos(fm)) lo = mid; else if (isNeg(fm)) hi = mid;
    else return { lo: mid.lo, hi: mid.hi, indeterminate: true };
    if (hi.lo - lo.hi <= 2n) break;
  }
  return { lo: lo.hi, hi: hi.lo };
}
function toF(v) { return Number(v) / Number(SCALE); }
function roots() {
  const res = { mode: 'roots', famD_epminus: [], famC_epplus: [] };
  for (let s = 12; s <= 120; s += 2) {
    const r = bisect(famDminus, s, ZERO, epsMaxMinus(s), false);
    res.famD_epminus.push({ s, epsStar: [toF(r.lo), toF(r.hi)], epsStar_s2: [toF(r.lo) * s * s, toF(r.hi) * s * s] });
    if (s >= 20) {
      const r2 = bisect(famCplus, s, ZERO, epsMaxPlus(s), false);
      res.famC_epplus.push({ s, epsStar: [toF(r2.lo), toF(r2.hi)], epsStar_s2: [toF(r2.lo) * s * s, toF(r2.hi) * s * s] });
    }
  }
  return res;
}

// ---------- mode: enum (float cross-check vs K2743 lifetime table) ----------
function enumMode() {
  const gf = x => Math.cos(x) + Math.sin(x);
  const ff = x => Math.sin(x) - Math.cos(x);
  const cot = x => 1 / Math.tan(x);
  function firstRoot(k, win, fam) {
    const s = 2 * k - 2;
    const thLo = win === 'epminus' ? Math.PI / (2 * s + 1) : Math.PI / (2 * s);
    const thHi = win === 'epminus' ? Math.PI / (2 * s) : Math.PI / (2 * s - 1);
    const D = fam === 'famD'
      ? (win === 'epminus' ? th => ff(s * th) + 1 - gf(2 * th) - gf((s + 2) * th)
                           : th => ff(s * th) + 1 - 2 * Math.sin((s + 2) * th))
      : (win === 'epminus' ? th => gf(s * th) + 1 - gf(2 * th) - gf((s + 2) * th)
                           : th => gf(s * th) + 1 - 2 * Math.sin((s + 2) * th));
    let prev = thLo, pH = D(thLo);
    for (let i = 1; i <= 4000; i++) {
      const x = thLo + (thHi - thLo) * i / 4000;
      const hx = D(x);
      if (isFinite(pH) && isFinite(hx) && pH * hx < 0) {
        let a = prev, b = x, pa = pH;
        for (let j = 0; j < 100; j++) { const m = (a + b) / 2, fm = D(m); if (pa * fm < 0) b = m; else { a = m; pa = fm; } }
        const th = (a + b) / 2, t = cot(th);
        const tLo = win === 'epminus' ? cot(Math.PI / (2 * s)) : cot(Math.PI / (2 * s - 1));
        const tHi = win === 'epminus' ? cot(Math.PI / (2 * s + 1)) : cot(Math.PI / (2 * s));
        return { np: (t - tLo) / (tHi - tLo) };
      }
      prev = x; pH = hx;
    }
    return null;
  }
  const res = { mode: 'enum', kRange: [7, 30], famD_epminus_ks: [], famC_epplus_ks: [], famD_epplus_ks: [], famC_epminus_ks: [],
    expected: { famD_epminus: '7..30 all', famC_epplus: '11..30', famD_epplus: 'none', famC_epminus: 'none' }, match: null,
    normPos: { famD: [], famC: [] } };
  for (let k = 7; k <= 30; k++) {
    if (firstRoot(k, 'epminus', 'famD')) res.famD_epminus_ks.push(k);
    if (firstRoot(k, 'epminus', 'famC')) res.famC_epminus_ks.push(k);
    if (firstRoot(k, 'epplus', 'famD')) res.famD_epplus_ks.push(k);
    if (firstRoot(k, 'epplus', 'famC')) res.famC_epplus_ks.push(k);
  }
  const rangeOK = (arr, a, b) => arr.length === b - a + 1 && arr.every((v, i) => v === a + i);
  res.match = rangeOK(res.famD_epminus_ks, 7, 30) && rangeOK(res.famC_epplus_ks, 11, 30) &&
    res.famD_epplus_ks.length === 0 && res.famC_epminus_ks.length === 0;
  for (let k = 7; k <= 200; k++) {
    const s = 2 * k - 2;
    const rD = firstRoot(k, 'epminus', 'famD');
    if (rD) res.normPos.famD.push({ s, np: rD.np, np_s: rD.np * s });
    const rC = firstRoot(k, 'epplus', 'famC');
    if (rC) res.normPos.famC.push({ s, np: rC.np, oneMinus_np_s: (1 - rC.np) * s });
  }
  const lastD = res.normPos.famD[res.normPos.famD.length - 1];
  const lastC = res.normPos.famC[res.normPos.famC.length - 1];
  res.limits = {
    famD_np_s_last: lastD.np_s, expected_famD_np_s: 2 * Math.PI,
    famC_oneMinus_np_s_last: lastC.oneMinus_np_s, expected_famC_oneMinus_np_s: 4 * Math.PI,
    famD_eps_s2_last: null, famC_eps_s2_last: null,
  };
  // eps* s^2 trends (float)
  {
    const s = 398, k = 200;
    const thHi = Math.PI / (2 * s);
    const Dd = th => ff(s * th) + 1 - gf(2 * th) - gf((s + 2) * th);
    let a = Math.PI / (2 * s + 1), b = thHi, pa = Dd(a);
    for (let j = 0; j < 200; j++) { const m = (a + b) / 2, fm = Dd(m); if (pa * fm < 0) b = m; else { a = m; pa = fm; } }
    const eps = Math.PI / 2 - s * ((a + b) / 2);
    res.limits.famD_eps_s2_last = eps * s * s;
    const Dc = th => gf(s * th) + 1 - 2 * Math.sin((s + 2) * th);
    let a2 = thHi, b2 = Math.PI / (2 * s - 1), pa2 = Dc(a2);
    for (let j = 0; j < 200; j++) { const m = (a2 + b2) / 2, fm = Dc(m); if (pa2 * fm < 0) b2 = m; else { a2 = m; pa2 = fm; } }
    const eps2 = s * ((a2 + b2) / 2) - Math.PI / 2;
    res.limits.famC_eps_s2_last = eps2 * s * s;
    res.limits.expected_famD_eps_s2 = Math.PI * Math.PI / 2;
    res.limits.expected_famC_eps_s2 = Math.PI * Math.PI;
  }
  return res;
}

// ---------- main ----------
const mode = process.argv[2] || 'all';
const fs = require('fs');
if (!fs.existsSync('outputs')) fs.mkdirSync('outputs');
function emit(name, obj) {
  fs.writeFileSync('outputs/' + name, JSON.stringify(obj));
  console.log('wrote outputs/' + name);
}
const t0 = Date.now();
if (mode === 'certify' || mode === 'all') emit('permd-certify.json', certify());
if (mode === 'roots' || mode === 'all') emit('permd-roots.json', roots());
if (mode === 'enum' || mode === 'all') emit('permd-enum.json', enumMode());
console.log('done in', Date.now() - t0, 'ms');
