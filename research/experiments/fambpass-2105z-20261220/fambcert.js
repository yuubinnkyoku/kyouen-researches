// fambcert.js — famB passage universal determination (K2747, session 2105z).
//
// famB = { -f4 + g_m }, m even in [6, 2k], s = 2k-2 even >= 12.
// f(x) = sin x - cos x, g(x) = cos x + sin x  (K2743 FAMDRIFT conventions).
// Gap  h_m(theta) = -f(4 theta) + g(m theta) - box_q0(theta):
//   ep- window theta in (pi/(2s+1), pi/(2s)):  box = g(2t) + g((s+2)t)
//   ep+ window theta in (pi/(2s),   pi/(2s-1)): box = 2 sin((s+2)t)
// Parametrize eps = |pi/2 - s*theta| (EDGE-LEMMA, K2746):
//   ep-: theta = (pi/2 - eps)/s, eps in [0, pi/(2(2s+1))]
//   ep+: theta = (pi/2 + eps)/s, eps in [0, pi/(2(2s-1))]
// Window edges: eps=0 is the SHARED edge theta=pi/(2s); eps=epsmax the far edge.
//
// THEOREM (K2747). For every even s >= 12 and every even m in [6, s+2]:
//   (a) ep- window: h_m has a root iff (s,m) in {(18,8),(20,6),(20,14),(22,6),(24,6)};
//   (b) ep+ window: G_m has a root iff (s,m) in {(16,8),(18,6)};
// in which case the root is unique.  (k = (s+2)/2 member view: ep- k=10:m8,
// k=11:m6,m14, k=12:m6, k=13:m6; ep+ k=9:m8, k=10:m6 — exactly the K2719
// member-level famB rows, universalized beyond the K2743 atlas range.)
//
// All assertions use directed-rounding BigInt interval arithmetic (scale 2^160),
// architecture reused verbatim from permd.js (K2746). Maclaurin sin/cos with
// Lagrange remainder are sound for |x| <= 2 (alternating terms decrease);
// all trig arguments here are <= (s+2)*theta <= pi/2 + 5*pi/46 < 2.
//
// Usage: node fambcert.js certify|roots|enum|all
'use strict';

const SCALE = 2n ** 160n;

// ---------- directed rounding helpers ----------
function divFloor(a, b) { const q = a / b; return (a % b !== 0n && ((a < 0n) !== (b < 0n))) ? q - 1n : q; }
function divCeil(a, b) { const q = a / b; return (a % b !== 0n && ((a < 0n) === (b < 0n))) ? q + 1n : q; }

// ---------- interval core (permd.js verbatim) ----------
function rat(n, d) {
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

// ---------- pi interval (permd.js verbatim) ----------
function buildPi() {
  function atanInv(x) {
    x = BigInt(x);
    const x2 = x * x;
    const K = 40;
    let term = divFloor(SCALE, x);
    let acc = term;
    for (let k = 1; k <= K; k++) {
      term = divFloor(term, x2);
      const t = divFloor(term, 2n * BigInt(k) + 1n);
      acc = (k % 2 === 1) ? acc - t : acc + t;
    }
    const nextRaw = divFloor(divFloor(term, x2), 2n * BigInt(K + 1) + 1n);
    const slack = BigInt(K + 2);
    return { lo: acc - nextRaw - slack, hi: acc + slack };
  }
  const q = ivAdd(atanInv(2n), atanInv(3n));
  return { lo: 4n * q.lo, hi: 4n * q.hi };
}
const PI = buildPi();
const PI_HALF = ivDivInt(PI, 2);
const ONE = rat(1, 1);
const TWO = rat(2, 1);
const ZERO = rat(0, 1);

// ---------- sin/cos, sound for |x| <= 2 ----------
const FACT = [];
{ let f = 1n; FACT.push(1n); for (let i = 1n; i <= 46n; i++) { f *= i; FACT.push(f); } }
function sinPos(x) { // positive interval, x.hi <= 2
  const N = 18;
  let acc = { lo: 0n, hi: 0n };
  let pw = x;
  for (let k = 0; k <= N; k++) {
    const t = { lo: divFloor(pw.lo, FACT[2 * k + 1]), hi: divCeil(pw.hi, FACT[2 * k + 1]) };
    acc = (k % 2 === 0) ? ivAdd(acc, t) : ivSub(acc, t);
    pw = ivMul(pw, ivMul(x, x));
  }
  const p = ivAbs(pw);
  const rem = { lo: -divCeil(p.hi, FACT[2 * N + 3]), hi: divCeil(p.hi, FACT[2 * N + 3]) };
  return ivAdd(acc, rem);
}
function cosPos(x) { // positive interval, x.hi <= 2
  const N = 18;
  let acc = { lo: 0n, hi: 0n };
  let pw = ONE;
  for (let k = 0; k <= N; k++) {
    const t = { lo: divFloor(pw.lo, FACT[2 * k]), hi: divCeil(pw.hi, FACT[2 * k]) };
    acc = (k % 2 === 0) ? ivAdd(acc, t) : ivSub(acc, t);
    pw = ivMul(pw, ivMul(x, x));
  }
  const p = ivAbs(pw);
  const rem = { lo: -divCeil(p.hi, FACT[2 * N + 2]), hi: divCeil(p.hi, FACT[2 * N + 2]) };
  return ivAdd(acc, rem);
}
function sinIv(x) {
  if (x.lo >= 0n) return sinPos(x);
  if (x.hi <= 0n) return ivNeg(sinPos(ivNeg(x)));
  const a = ivNeg(sinPos(ivNeg({ lo: x.lo, hi: 0n })));
  const b = sinPos({ lo: 0n, hi: x.hi });
  return { lo: a.lo, hi: b.hi };
}
function cosIv(x) { return cosPos(ivAbs(x)); }
const gIv = x => ivAdd(cosIv(x), sinIv(x));   // g = cos + sin
const wIv = x => ivSub(cosIv(x), sinIv(x));   // w = cos - sin

// ---------- famB gap functions (eps parametrization) ----------
// ep-: h(eps) = cos4th - sin4th + g(m th) - g(2th) - g((s+2)th), th=(pi/2-eps)/s
function famBminus(s, m, e) {
  const th = ivDivInt(ivSub(PI_HALF, e), s);
  const t2 = ivAdd(th, th);
  const sp = ivAdd(ivMul(rat(s, 1), th), ivAdd(th, th)); // (s+2)th = s*th + 2th
  return ivSub(ivAdd(ivSub(cosIv(ivAdd(t2, t2)), sinIv(ivAdd(t2, t2))), gIv(ivMul(rat(m, 1), th))),
              ivAdd(gIv(t2), gIv(sp)));
}
// ep+: G(eps) = cos4th - sin4th + g(m th) - 2 sin((s+2)th), th=(pi/2+eps)/s
function famBplus(s, m, e) {
  const th = ivDivInt(ivAdd(PI_HALF, e), s);
  const t2 = ivAdd(th, th);
  const sp = ivAdd(ivMul(rat(s, 1), th), t2);
  const box = ivAdd(sinIv(sp), sinIv(sp));
  return ivSub(ivAdd(ivSub(cosIv(ivAdd(t2, t2)), sinIv(ivAdd(t2, t2))), gIv(ivMul(rat(m, 1), th))), box);
}
const epsMaxMinus = s => ivDivInt(PI, 4 * s + 2); // pi/(2(2s+1))
const epsMaxPlus  = s => ivDivInt(PI, 4 * s - 2); // pi/(2(2s-1))

// derivatives (chain rule; FD-verified in-session, see PROOF.md):
// ep-: dh/deps = (4/s) g(4th) - (m/s) w(m th) + (2/s) w(2th) - (1+2/s) w(u), u = eps - 2th
function dhMinus(s, m, e) {
  const th = ivDivInt(ivSub(PI_HALF, e), s);
  const t2 = ivAdd(th, th);
  const t4 = ivAdd(t2, t2);
  const u = ivSub(e, t2);
  const c1 = ivAdd(ONE, ivDivInt(TWO, s));
  return ivAdd(ivAdd(ivSub(ivDivInt(ivMul(rat(4, 1), gIv(t4)), s), ivMul(rat(m, s), wIv(ivMul(rat(m, 1), th)))),
                     ivDivInt(ivMul(TWO, wIv(t2)), s)),
              ivMul(c1, ivNeg(wIv(u))));
}
// ep+: dG/deps = -(4/s) g(4th) + (m/s) w(m th) + 2(1+2/s) sin(eps+2th)
function dGPlus(s, m, e) {
  const th = ivDivInt(ivAdd(PI_HALF, e), s);
  const t2 = ivAdd(th, th);
  const t4 = ivAdd(t2, t2);
  const c1 = ivAdd(ONE, ivDivInt(TWO, s));
  return ivAdd(ivSub(ivMul(rat(m, s), wIv(ivMul(rat(m, 1), th)), ), ivDivInt(ivMul(rat(4, 1), gIv(t4)), s)),
              ivMul(ivMul(TWO, c1), sinIv(ivAdd(e, t2))));
}
// ep+: d2G/deps2 = -(16/s^2) w(4th) - (m^2/s^2) g(m th) + 2(1+2/s)^2 cos(eps+2th)
function d2GPlus(s, m, e) {
  const th = ivDivInt(ivAdd(PI_HALF, e), s);
  const t2 = ivAdd(th, th);
  const t4 = ivAdd(t2, t2);
  const c1 = ivAdd(ONE, ivDivInt(TWO, s));
  const c1sq = ivMul(c1, c1);
  return ivAdd(ivSub(ivMul(TWO, ivMul(c1sq, cosIv(ivAdd(e, t2)))),
                    ivDivInt(ivMul(rat(16, 1), wIv(t4)), s * s)),
              ivMul(rat(-(m * m), s * s), gIv(ivMul(rat(m, 1), th))));
}

// ---------- window-edge closed forms ----------
// shared edge eps=0 (theta = pi/(2s) = c):
//   E0 = cos4c - sin4c + g(m c) - 2 cos(2c)   [ep+ box: 2 sin((s+2)c) = 2 cos(2c);
//    ep- box at c: g(2c)+g((s+2)c), g((s+2)c)=g(pi/2+2c)=w(2c) -> E0m = cos4c-sin4c+g(mc)-g(2c)-w(2c)]
function E0plus(m, s) { // ep+ left edge value
  const c = ivDivInt(PI, 2 * s);
  const t2 = ivAdd(c, c);
  const t4 = ivAdd(t2, t2);
  return ivSub(ivAdd(ivSub(cosIv(t4), sinIv(t4)), gIv(ivMul(rat(m, 1), c))), ivAdd(cosIv(t2), cosIv(t2)));
}
function E0minus(m, s) { // ep- right edge (eps=0) value
  const c = ivDivInt(PI, 2 * s);
  const t2 = ivAdd(c, c);
  const t4 = ivAdd(t2, t2);
  // g((s+2)c) = g(pi/2 + 2c) = cos2c - sin2c = w(2c)
  return ivSub(ivAdd(ivSub(cosIv(t4), sinIv(t4)), gIv(ivMul(rat(m, 1), c))), ivAdd(gIv(t2), wIv(t2)));
}
// ep- far edge (eps = epsmax-, theta = a = pi/(2s+1)):
//   Em = cos4a - sin4a + g(m a) - g(2a) - g((s+2)a),  (s+2)a = pi/2 + 3a/2
function Emminus(m, s) {
  const a = ivDivInt(PI, 2 * s + 1);
  const t2 = ivAdd(a, a);
  const t4 = ivAdd(t2, t2);
  const sp = ivAdd(ivMul(rat(s, 1), a), t2); // (s+2)a
  return ivSub(ivAdd(ivSub(cosIv(t4), sinIv(t4)), gIv(ivMul(rat(m, 1), a))), ivAdd(gIv(t2), gIv(sp)));
}
// ep+ far edge (eps = epsmax+, theta = b = pi/(2s-1)):
//   Ep = cos4b - sin4b + g(m b) - 2 cos(5b/2),  (s+2)b = pi/2 + 5b/2
function Epplus(m, s) {
  const b = ivDivInt(PI, 2 * s - 1);
  const t2 = ivAdd(b, b);
  const t4 = ivAdd(t2, t2);
  const f5b2 = ivDivInt(ivMul(rat(5, 1), b), 2); // 5b/2
  return ivSub(ivAdd(ivSub(cosIv(t4), sinIv(t4)), gIv(ivMul(rat(m, 1), b))), ivAdd(cosIv(f5b2), cosIv(f5b2)));
}

function fmtIv(a) {
  const f = v => {
    const neg = v < 0n; const av = neg ? -v : v;
    const q = av / SCALE, r = av % SCALE;
    const fr = (r * (10n ** 48n)) / SCALE;
    return (neg ? '-' : '') + q.toString() + '.' + fr.toString().padStart(48, '0').replace(/0+$/, '');
  };
  return '[' + f(a.lo) + ',' + f(a.hi) + ']';
}

// ---------- mode: certify ----------
function certify() {
  const S_MONO = 100, S_EDGE = 1000;
  const res = { mode: 'certify', sMonoRange: [12, S_MONO], sEdgeRange: [12, S_EDGE],
    checks: 0, failures: [], conditional: { epminus: [], epplus: [] }, razors: {} };
  const fail = (tag, s, m, info) => res.failures.push({ tag, s, m, info });
  const sub = (emax, i, n) => ivHull(ivMul(emax, rat(i, n)), ivMul(emax, rat(i + 1, n)));
  const members = s => { const a = []; for (let m = 6; m <= s + 2; m += 2) a.push(m); return a; };
  // smallest even m >= s/2+2: the unique mixed-derivative member (dG/deps
  // decreasing in m, positive at m<=s/2+1, negative from mmix+2 on)
  const mmix = s => (s / 2 + 2) % 2 === 0 ? s / 2 + 2 : s / 2 + 3;

  // (A) ep- monotonicity: dh/deps < 0 for m <= s-2, > 0 for m in {s, s+2}
  for (let s = 12; s <= S_MONO; s += 2) {
    const eM = epsMaxMinus(s);
    for (const m of members(s)) {
      const wantNeg = m <= s - 2;
      for (let i = 0; i < 8; i++) {
        const d = dhMinus(s, m, sub(eM, i, 8));
        if (wantNeg ? !isNeg(d) : !isPos(d)) fail('epminus-mono', s, m, 'sub' + i + ' ' + fmtIv(d));
        res.checks++;
      }
    }
  }
  // (B) ep+ monotonicity (increasing) for m in [6, s/2]
  for (let s = 12; s <= S_MONO; s += 2) {
    const eP = epsMaxPlus(s);
    for (const m of members(s)) {
      if (m > s / 2 + 1) break; // s=0 mod 4: s/2+1 odd -> m<=s/2; s=2 mod 4: includes s/2+1
      for (let i = 0; i < 8; i++) {
        const d = dGPlus(s, m, sub(eP, i, 8));
        if (!isPos(d)) fail('epplus-mono-inc', s, m, 'sub' + i + ' ' + fmtIv(d));
        res.checks++;
      }
    }
  }
  // (C) ep+ monotonicity (decreasing) for even m in [mmix+2, s-6]
  for (let s = 20; s <= S_MONO; s += 2) {
    const eP = epsMaxPlus(s);
    for (const m of members(s)) {
      if (m < mmix(s) + 2) continue;
      if (m > s - 6) break;
      for (let i = 0; i < 8; i++) {
        const d = dGPlus(s, m, sub(eP, i, 8));
        if (!isNeg(d)) fail('epplus-mono-dec', s, m, 'sub' + i + ' ' + fmtIv(d));
        res.checks++;
      }
    }
  }
  // (D) ep+ convexity for high members m in {s-4, s-2, s, s+2} (all s) and
  //     mixed members m = s/2+2 at s in {12, 16} (finite-sweep no-root input)
  for (let s = 12; s <= S_MONO; s += 2) {
    const eP = epsMaxPlus(s);
    const mm = [s - 4, s - 2, s, s + 2];
    if (mmix(s) <= s - 6) mm.push(mmix(s)); // mixed member (convex; no-root input)
    for (const m of mm) {
      for (let i = 0; i < 8; i++) {
        const d2 = d2GPlus(s, m, sub(eP, i, 8));
        if (!isPos(d2)) fail('epplus-convex', s, m, 'sub' + i + ' ' + fmtIv(d2));
        res.checks++;
      }
    }
  }
  // (E) ep+ mixed member m = mmix(s) (mid-band, s in [12..S_EDGE], mmix <= s-6):
  //     if E0 > 0: variation bound G(eps) >= E0 - L*epsmax > 0, L = sup|dG/deps|;
  //     if E0 < 0: both edges negative + convexity (D) => G < 0 on the window.
  for (let s = 12; s <= S_EDGE; s += 2) {
    const m = mmix(s);
    if (m > s - 6) continue; // coincides with high member (s=12: s-4, s=14: s-4)
    const eP = epsMaxPlus(s);
    const e0 = E0plus(m, s);
    if (isPos(e0)) {
      let L = { lo: 0n, hi: 0n };
      for (let i = 0; i < 8; i++) L = ivHull(L, ivAbs(dGPlus(s, m, sub(eP, i, 8))));
      const lower = ivSub(e0, ivMul(L, eP));
      if (!isPos(lower)) fail('epplus-varbound', s, m, fmtIv(lower));
    } else {
      if (!isNeg(e0)) fail('epplus-mixed-e0sign', s, m, fmtIv(e0));
      if (!isNeg(Epplus(m, s))) fail('epplus-mixed-ep<0', s, m, fmtIv(Epplus(m, s)));
    }
    res.checks++;
  }
  // (F) endpoint sign tables, s in [12, S_EDGE] even
  for (let s = 12; s <= S_EDGE; s += 2) {
    // shared-edge / far-edge identities and razor flips
    if (s >= 20 && !isPos(E0plus(6, s))) fail('E0(6,s)>0', s, 6, fmtIv(E0plus(6, s)));
    if (s >= 26 && !isPos(Emminus(6, s))) fail('Em(6,s)>0', s, 6, fmtIv(Emminus(6, s)));
    if (s >= 18 && !isPos(E0plus(8, s))) fail('E0(8,s)>0', s, 8, fmtIv(E0plus(8, s)));
    if (!isNeg(E0minus(s - 4, s))) fail('E0m(s-4,s)<0', s, s - 4, fmtIv(E0minus(s - 4, s)));
    if (!isNeg(E0minus(s - 2, s))) fail('E0m(s-2,s)<0', s, s - 2, fmtIv(E0minus(s - 2, s)));
    if (!isNeg(Emminus(s, s))) fail('Em(s,s)<0', s, s, fmtIv(Emminus(s, s)));
    if (!isNeg(Emminus(s + 2, s))) fail('Em(s+2,s)<0', s, s + 2, fmtIv(Emminus(s + 2, s)));
    if (!isNeg(E0plus(s - 4, s))) fail('E0p(s-4,s)<0', s, s - 4, fmtIv(E0plus(s - 4, s)));
    if (!isNeg(E0plus(s - 2, s))) fail('E0p(s-2,s)<0', s, s - 2, fmtIv(E0plus(s - 2, s)));
    if (!isNeg(E0plus(s, s))) fail('E0p(s,s)<0', s, s, fmtIv(E0plus(s, s)));
    if (!isNeg(E0plus(s + 2, s))) fail('E0p(s+2,s)<0', s, s + 2, fmtIv(E0plus(s + 2, s)));
    if (!isNeg(Epplus(s - 4, s))) fail('Ep(s-4,s)<0', s, s - 4, fmtIv(Epplus(s - 4, s)));
    if (!isNeg(Epplus(s - 2, s))) fail('Ep(s-2,s)<0', s, s - 2, fmtIv(Epplus(s - 2, s)));
    if (!isNeg(Epplus(s, s))) fail('Ep(s,s)<0', s, s, fmtIv(Epplus(s, s)));
    if (!isNeg(Epplus(s + 2, s))) fail('Ep(s+2,s)<0', s, s + 2, fmtIv(Epplus(s + 2, s)));
    if (s >= 20 && !isPos(Epplus(s - 6, s))) fail('Ep(s-6,s)>0', s, s - 6, fmtIv(Epplus(s - 6, s)));
    res.checks += 15;
    if (s === 18 || s === 20 || s === 24 || s === 26) {
      res.razors['E0p(6,' + s + ')'] = fmtIv(E0plus(6, s));
      res.razors['E0p(8,' + s + ')'] = fmtIv(E0plus(8, s));
      res.razors['Em(6,' + s + ')'] = fmtIv(Emminus(6, s));
      res.razors['Ep(6,' + s + ')'] = fmtIv(Epplus(6, s));
      res.razors['Ep(8,' + s + ')'] = fmtIv(Epplus(8, s));
      res.razors['Ep(10,' + s + ')'] = fmtIv(Epplus(10, s));
    }
  }
  // (F2) ep- mid-band far-edge positivity: Em(m,s) > 0 for even m in [8, s-6],
  //      s in [26, S_EDGE]. With (A) h decreasing for m <= s-2, a root needs
  //      E0m > 0 > Em; Em > 0 excludes it. (m=6 is in (F); m in {s-4,s-2,s,s+2}
  //      are excluded in (F) via E0m<0 / Em<0.) Hand proof covers all s >= 26;
  //      this machine check makes the s <= 1000 part self-contained.
  for (let s = 26; s <= S_EDGE; s += 2) {
    for (let m = 8; m <= s - 6; m += 2) {
      if (!isPos(Emminus(m, s))) fail('Em-midband>0', s, m, fmtIv(Emminus(m, s)));
      res.checks++;
    }
  }
  // (G) finite sweeps: exact conditional sets
  // ep-: s in {12..24}: root iff E0m > 0 > Em (h decreasing for m<=s-2) or
  //      Em < 0 < E0m impossible; m in {s,s+2}: h increasing, root iff Em<0<E0m.
  {
    const expect = ['18:8', '20:6', '20:14', '22:6', '24:6'];
    const got = [];
    for (let s = 12; s <= 24; s += 2) {
      for (const m of members(s)) {
        const e0 = E0minus(m, s), em = Emminus(m, s);
        let root = false;
        if (m <= s - 2) root = isPos(e0) && isNeg(em); // decreasing
        else root = isNeg(e0) && isPos(em); // increasing: root iff E0m<0<Em
        if (m <= s - 2 && isNeg(e0) && isPos(em)) fail('epminus-impossible-flip', s, m, fmtIv(e0) + ' ' + fmtIv(em));
        if (root) got.push(s + ':' + m);
        res.checks++;
      }
    }
    res.conditional.epminus = got;
    if (JSON.stringify(got) !== JSON.stringify(expect)) fail('epminus-conditional-set', 0, 0, got.join(','));
  }
  // ep+: s in {12..18}: root iff endpoint flip; else no-root by mono/convex machinery
  {
    const expect = ['16:8', '18:6'];
    const got = [];
    for (let s = 12; s <= 18; s += 2) {
      for (const m of members(s)) {
        const e0 = E0plus(m, s), ep = Epplus(m, s);
        const flip = (isPos(e0) && isNeg(ep)) || (isNeg(e0) && isPos(ep));
        if (flip) got.push(s + ':' + m);
        else {
          // no-root justification must exist:
          if (m <= s / 2 + 1) { if (!isPos(e0) && !isNeg(ep)) fail('epplus-sweep-inc-noroot', s, m, fmtIv(e0) + ' ' + fmtIv(ep)); }
          else if (m === mmix(s) && m <= s - 6) { if (isPos(e0)) fail('epplus-sweep-mixed-E0sign', s, m, fmtIv(e0)); if (!isNeg(e0) || !isNeg(ep)) fail('epplus-sweep-mixed-noroot', s, m, fmtIv(e0) + ' ' + fmtIv(ep)); }
          else if (m >= mmix(s) + 2 && m <= s - 6) { if (!isPos(ep) && !isNeg(e0)) fail('epplus-sweep-dec-noroot', s, m, fmtIv(e0) + ' ' + fmtIv(ep)); }
          else { if (!isNeg(e0) || !isNeg(ep)) fail('epplus-sweep-high-noroot', s, m, fmtIv(e0) + ' ' + fmtIv(ep)); }
        }
        res.checks++;
      }
    }
    res.conditional.epplus = got;
    if (JSON.stringify(got) !== JSON.stringify(expect)) fail('epplus-conditional-set', 0, 0, got.join(','));
  }
  // (H) conditional-pair certificates: endpoint flips + monotonicity => unique root
  for (const [s, m] of [[18, 8], [20, 6], [20, 14], [22, 6], [24, 6]]) {
    const e0 = E0minus(m, s), em = Emminus(m, s);
    if (!(isPos(e0) && isNeg(em))) fail('epminus-pair-flip', s, m, fmtIv(e0) + ' ' + fmtIv(em));
    res.checks++;
  }
  for (const [s, m] of [[16, 8], [18, 6]]) {
    const e0 = E0plus(m, s), ep = Epplus(m, s);
    if (!(isNeg(e0) && isPos(ep))) fail('epplus-pair-flip', s, m, fmtIv(e0) + ' ' + fmtIv(ep));
    res.checks++;
  }
  res.allOK = res.failures.length === 0;
  return res;
}

// ---------- mode: roots ----------
function bisect(fn, s, m, lo, hi) {
  // maintain fn(lo) > 0 > fn(hi) (works for decreasing ep- h and increasing ep+ G
  // when called with lo=ZERO (positive end) and hi=epsmax (negative end))
  for (let i = 0; i < 96; i++) {
    const mid = ivDivInt(ivAdd(lo, hi), 2);
    const fm = fn(s, m, mid);
    if (isPos(fm)) lo = mid; else if (isNeg(fm)) hi = mid;
    else return { lo: mid.lo, hi: mid.hi, indeterminate: true };
    if (hi.lo - lo.hi <= 2n) break;
  }
  return { lo: lo.hi, hi: hi.lo };
}
function toF(v) { return Number(v) / Number(SCALE); }
function roots() {
  const res = { mode: 'roots', epminus: [], epplus: [] };
  for (const [s, m] of [[18, 8], [20, 6], [20, 14], [22, 6], [24, 6]]) {
    // h decreasing: h(0)=E0m>0, h(epsmax)=Em<0
    const r = bisect(famBminus, s, m, ZERO, epsMaxMinus(s));
    res.epminus.push({ s, m, epsStar: [toF(r.lo), toF(r.hi)] });
  }
  for (const [s, m] of [[16, 8], [18, 6]]) {
    // G increasing: G(0)=E0p<0, G(epsmax)=Ep>0 -> call with swapped roles
    // bisect maintains fn(lo)>0>fn(hi); use negated wrapper
    const neg = (ss, mm, e) => ivNeg(famBplus(ss, mm, e));
    const r0 = bisect(neg, s, m, epsMaxPlus(s), ZERO);
    res.epplus.push({ s, m, epsStar: [toF(r0.hi), toF(r0.lo)] });
  }
  return res;
}

// ---------- mode: enum (float cross-check vs atlas / K2743 / 2035z handoff) ----------
function enumMode() {
  const gf = x => Math.cos(x) + Math.sin(x);
  const ff = x => Math.sin(x) - Math.cos(x);
  function rootIn(k, win, m) {
    const s = 2 * k - 2;
    const thLo = win === 'epminus' ? Math.PI / (2 * s + 1) : Math.PI / (2 * s);
    const thHi = win === 'epminus' ? Math.PI / (2 * s) : Math.PI / (2 * s - 1);
    const D = win === 'epminus'
      ? th => -ff(4 * th) + gf(m * th) - gf(2 * th) - gf((s + 2) * th)
      : th => -ff(4 * th) + gf(m * th) - 2 * Math.sin((s + 2) * th);
    let prev = thLo, pH = D(thLo);
    for (let i = 1; i <= 8000; i++) {
      const x = thLo + (thHi - thLo) * i / 8000;
      const hx = D(x);
      if (isFinite(pH) && isFinite(hx) && pH * hx < 0) return true;
      prev = x; pH = hx;
    }
    return false;
  }
  const res = { mode: 'enum', kRange: [7, 40], epminus: [], epplus: [], handoffExtra: {} };
  for (let k = 7; k <= 40; k++) {
    const s = 2 * k - 2;
    for (let m = 6; m <= s + 2; m += 2) {
      if (rootIn(k, 'epminus', m)) res.epminus.push(k + ':' + m);
      if (rootIn(k, 'epplus', m)) res.epplus.push(k + ':' + m);
    }
  }
  // 2035z handoff reconciliation: their ep+ extras (k,m) = (9,6),(9,10),(10,12)
  // were found with the ep- box function inside the ep+ window; with the
  // piecewise box_q0 (K2746 permd.js convention) they must have NO root.
  for (const [k, m] of [[9, 6], [9, 10], [10, 12]]) {
    res.handoffExtra[k + ':' + m] = rootIn(k, 'epplus', m); // expect false
  }
  res.expected = { epminus: ['10:8', '11:6', '11:14', '12:6', '13:6'], epplus: ['9:8', '10:6'] };
  res.match = JSON.stringify(res.epminus) === JSON.stringify(res.expected.epminus) &&
              JSON.stringify(res.epplus) === JSON.stringify(res.expected.epplus) &&
              Object.values(res.handoffExtra).every(v => v === false);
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
if (mode === 'certify' || mode === 'all') {
  const r1 = certify();
  emit('fambcert-certify.json', r1);
  if (mode === 'all') {
    const r2 = certify();
    const det = JSON.stringify(r1) === JSON.stringify(r2);
    fs.writeFileSync('outputs/fambcert-determinism.json', JSON.stringify({ deterministic: det }));
    console.log('determinism:', det);
  }
  console.log('certify allOK:', r1.allOK, 'checks:', r1.checks, 'failures:', r1.failures.length);
  if (r1.failures.length) console.log(JSON.stringify(r1.failures.slice(0, 20)));
}
if (mode === 'roots' || mode === 'all') emit('fambcert-roots.json', roots());
if (mode === 'enum' || mode === 'all') emit('fambcert-enum.json', enumMode());
console.log('done in', Date.now() - t0, 'ms');
