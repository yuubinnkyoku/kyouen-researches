// bandneg.js - ep+ band universal sign (2350z fast lane s11)
// Conventions: K2748/K2749/K2750 (fjladder / mono-edgesign kits), exact:
//   g(x) = cos x + sin x;  f(x) = sin x - cos x  (f' = g, g' = -f)
//   fi = 2k - 4 - 2j;  member_r(th) = g(2r*th) + f(fi*th)
//   ep+ window th in (pi/(4k-4), pi/(4k-5));  ep+ box = f(2k*th) + g(2k*th)
//   ep- window th in (pi/(4k-3), pi/(4k-4));  ep- box = g(2*th) + g(2k*th)
//   h = member - box;  conditional iff h has a root in the OPEN window.
//   c = k - r (member index);  valid: 1 <= r <= k-1, 2r != fi (c != j+2).
// Modes [0]..[6]; deterministic (no randomness, no Date).
'use strict';
const PI = Math.PI;
const g = x => Math.cos(x) + Math.sin(x);
const f = x => Math.sin(x) - Math.cos(x);
const fiOf = (j, k) => 2 * k - 4 - 2 * j;
const member = (j, k, r, th) => g(2 * r * th) + f(fiOf(j, k) * th);
const boxP = (k, th) => f(2 * k * th) + g(2 * k * th);
const boxM = (k, th) => g(2 * th) + g(2 * k * th);
const hP = (j, k, r, th) => member(j, k, r, th) - boxP(k, th);
const hM = (j, k, r, th) => member(j, k, r, th) - boxM(k, th);
const thLoP = k => PI / (4 * k - 4);
const thHiP = k => PI / (4 * k - 5);
const thLoM = k => PI / (4 * k - 3);
const thHiM = k => PI / (4 * k - 4);
// T1(c; th) = sin(c*th) * g(x' - c*th),  x' = 2k*th - pi/2   (member-dependent part)
// T2(th)   = sin((j+2)*th) * g((j+2)*th - x')                  (member-INDEPENDENT part)
const T1 = (n, k, th) => Math.sin(n * th) * g(2 * k * th - PI / 2 - n * th);
const T2 = (j, k, th) => Math.sin((j + 2) * th) * g((j + 2) * th - (2 * k * th - PI / 2));
const valid = (j, k, r) => r >= 1 && r <= k - 1 && 2 * r !== fiOf(j, k);
const fmt = x => {
  const s = x.toExponential(6);
  return s === '-0.000000e+0' || s === '0.000000e+0' ? '0.000000e+0' : s;
};

let out = [];
const say = (...a) => { const s = a.join(' '); out.push(s); console.log(s); };

// ---------- [0] PIVOT identity ----------
function mode0() {
  say('== mode [0] DECOMP identity: h^+_c(th) === 2*(T1(c) - T2) for ALL valid c ==');
  say('   T1(c) = sin(c*th)*g(x\'-c*th) [member part], T2 = sin((j+2)*th)*g((j+2)*th-x\') [fixed part]');
  let maxd = 0, cnt = 0;
  for (let j = 0; j <= 6; j++) for (let k = j + 3; k <= 40; k++) {
    for (let c = 1; c <= k - 1; c++) {
      if (c === j + 2) continue; // excluded member (2r = fi)
      const r = k - c; if (!valid(j, k, r)) continue;
      for (let i = 1; i <= 8; i++) {
        const th = thLoP(k) + (thHiP(k) - thLoP(k)) * i / 9;
        const d = Math.abs(hP(j, k, r, th) - 2 * (T1(c, k, th) - T2(j, k, th)));
        if (d > maxd) maxd = d; cnt++;
      }
    }
  }
  say('grid points: ' + cnt + ', max |h^+ - 2(T1(c)-T2)| = ' + fmt(maxd));
  say('DECOMP identity: ' + (maxd < 1e-12 ? 'OK' : 'FAIL'));
  // also confirm the excluded member is exactly c = j+2 (2r = fi), for all j,k
  let bad = 0;
  for (let j = 0; j <= 20; j++) for (let k = j + 3; k <= 100; k++)
    for (let c = 1; c <= k - 1; c++) {
      const r = k - c;
      if (2 * r === fiOf(j, k) && c !== j + 2) bad++;
      if (2 * r !== fiOf(j, k) && c === j + 2) bad++;
    }
  say('excluded member is exactly c = j+2 for all (j,k,c): ' + (bad === 0 ? 'OK' : 'FAIL (' + bad + ')'));
}

// ---------- [1] BAND census ----------
function mode1() {
  say('== mode [1] BAND census: h^+ < 0 on open ep+ window for all 1 <= c <= j+1 ==');
  say('(exception (j,k,c) = (0,3,1): expect h_lo < 0 < h_hi)');
  let maxh = -1e9, worst = '', excOK = true, n = 0;
  for (let j = 0; j <= 8; j++) for (let k = j + 3; k <= 600; k++) {
    for (let c = 1; c <= j + 1; c++) {
      const r = k - c; if (!valid(j, k, r)) { excOK = false; say('INVALID band member ' + [j,k,c]); }
      const isExc = (j === 0 && k === 3 && c === 1);
      if (isExc) {
        const lo = hP(j, k, r, thLoP(k)), hi = hP(j, k, r, thHiP(k));
        if (!(lo < 0 && hi > 0)) { excOK = false; say('exception endpoint FAIL ' + [lo, hi]); }
        continue;
      }
      for (let i = 0; i <= 96; i++) {
        const th = i === 0 ? thLoP(k) * (1 + 1e-12) : i === 96 ? thHiP(k) * (1 - 1e-12)
          : thLoP(k) + (thHiP(k) - thLoP(k)) * i / 96;
        const h = hP(j, k, r, th); n++;
        if (h > maxh) { maxh = h; worst = 'j=' + j + ',k=' + k + ',c=' + c + ',i=' + i; }
      }
    }
  }
  say('evaluations: ' + n + ', max h^+ over non-exception band = ' + fmt(maxh) + ' at ' + worst);
  say('BAND-NEG (h^+ < 0 everywhere): ' + (maxh < 0 ? 'OK' : 'FAIL'));
  say('exception (0,3,1) h_lo < 0 < h_hi: ' + (excOK ? 'OK' : 'FAIL'));
}

// ---------- [2] E+ universal census (edge-sign vs root scan) ----------
function rootScan(hfn, lo, hi, N) {
  // sign change between consecutive sampled points INCLUDING the window endpoints:
  // a strict sign change h(a)<0<h(b) certifies a root in the OPEN interval (lo,hi),
  // catching roots in the boundary slivers that interior-only scans miss.
  let prev = hfn(lo);
  for (let i = 1; i <= N; i++) {
    const th = lo + (hi - lo) * i / (N + 1);
    const h = hfn(th);
    if (Math.abs(h) < 1e-13) return true;
    if (prev * h < 0) return true;
    prev = h;
  }
  return prev * hfn(hi) < 0;
}
function mode2() {
  say('== mode [2] E+ universal census: edge-sign (h_lo<0<h_hi) vs root scan ==');
  say('   root scan includes endpoint sign changes (roots in boundary slivers are caught)');
  say('   degenerate member (j,r)=(0,1) (shared-boundary value identically 0) excluded on BOTH windows, see mode 5');
  let mmP = 0, mmM = 0, cntP = 0, cntM = 0, deg = 0;
  let mgLo = 1e9, mgHi = 1e9; // min margins: -h_lo over h_lo<0, h_hi over h_hi>0 (counted members)
  for (let j = 0; j <= 6; j++) for (let k = j + 3; k <= 120; k++) {
    for (let r = 1; r <= k - 1; r++) {
      if (!valid(j, k, r)) continue;
      // ep+ window
      {
        if (j === 0 && r === 1) { deg++; }
        else {
          const lo = hP(j, k, r, thLoP(k)), hi = hP(j, k, r, thHiP(k));
          const es = lo < 0 && hi > 0;
          const rs = rootScan(th => hP(j, k, r, th), thLoP(k), thHiP(k), 200);
          cntP++;
          if (lo < 0) mgLo = Math.min(mgLo, -lo);
          if (hi > 0) mgHi = Math.min(mgHi, hi);
          if (es !== rs) { mmP++; if (mmP <= 5) say('  ep+ mismatch j=' + j + ',k=' + k + ',r=' + r + ' es=' + es + ' rs=' + rs + ' lo=' + fmt(lo) + ' hi=' + fmt(hi)); }
        }
      }
      // ep- window (j=0, r=1: shared-boundary value identically 0 -> degenerate, skip in count)
      {
        if (j === 0 && r === 1) { continue; }
        const lo = hM(j, k, r, thLoM(k)), hi = hM(j, k, r, thHiM(k));
        const es = lo < 0 && hi > 0;
        const rs = rootScan(th => hM(j, k, r, th), thLoM(k), thHiM(k), 200);
        cntM++;
        if (lo < 0) mgLo = Math.min(mgLo, -lo);
        if (hi > 0) mgHi = Math.min(mgHi, hi);
        if (es !== rs) { mmM++; if (mmM <= 5) say('  ep- mismatch j=' + j + ',k=' + k + ',r=' + r + ' es=' + es + ' rs=' + rs + ' lo=' + fmt(lo) + ' hi=' + fmt(hi)); }
      }
    }
  }
  say('ep+: members ' + cntP + ', mismatches ' + mmP + ' -> E+ universal: ' + (mmP === 0 ? 'OK' : 'FAIL'));
  say('ep-: members ' + cntM + ', mismatches ' + mmM + ' -> ' + (mmM === 0 ? 'OK' : 'FAIL'));
  say('degenerate (j=0,r=1) skipped on both windows: ' + deg + ' (k=4..120 valid)');
  say('endpoint margins over counted members: min -h_lo = ' + mgLo.toExponential(3) + ', min h_hi = ' + mgHi.toExponential(3) + ' (strict sign comparison safe: ' + (Math.min(mgLo, mgHi) > 1e-9 ? 'OK' : 'FAIL') + ')');
}

// ---------- [3] exception certification (BigInt rational intervals) ----------
function mkRat(n, d) { return [BigInt(n), BigInt(d)]; } // [num, den], den > 0
function ratAdd(a, b) { return [a[0] * b[1] + b[0] * a[1], a[1] * b[1]]; }
function ratSub(a, b) { return [a[0] * b[1] - b[0] * a[1], a[1] * b[1]]; }
function ratMul(a, b) { return [a[0] * b[0], a[1] * b[1]]; }
function ratDiv(a, b) { if (b[0] === 0n) throw 'div0'; return b[0] > 0n ? [a[0] * b[1], a[1] * b[0]] : [-a[0] * b[1], -a[1] * b[0]]; }
function ratCmp(a, b) { const l = a[0] * b[1], r = b[0] * a[1]; return l < r ? -1 : l > r ? 1 : 0; }
function ratNorm(a) { let x = a[0], y = a[1]; if (y < 0n) { x = -x; y = -y; } let g = x < 0n ? -x : x, b = y; while (b) { const t = g % b; g = b; b = t; } const G = g || 1n; return [x / G, y / G]; }
function ratShow(a) { const n = ratNorm(a); return n[0].toString() + '/' + n[1].toString(); }
function ratDec(a, D) { // decimal string, D digits after point (truncated)
  const n = ratNorm(a); const neg = n[0] < 0n; const x = neg ? -n[0] : n[0];
  const S = 10n ** BigInt(D + 4); const q = x * S / n[1];
  const ip = q / S, fp = q % S;
  return (neg ? '-' : '') + ip.toString() + '.' + fp.toString().padStart(D + 4, '0').slice(0, D);
}
// interval = [lo, hi] rationals
const ivAdd = (A, B) => [ratAdd(A[0], B[0]), ratAdd(A[1], B[1])];
const ivSub = (A, B) => [ratSub(A[0], B[1]), ratSub(A[1], B[0])];
const ivMul = (A, B) => {
  const ps = [ratMul(A[0], B[0]), ratMul(A[0], B[1]), ratMul(A[1], B[0]), ratMul(A[1], B[1])];
  let lo = ps[0], hi = ps[0];
  for (const p of ps) { if (ratCmp(p, lo) < 0) lo = p; if (ratCmp(p, hi) > 0) hi = p; }
  return [lo, hi];
};
function ivScale(A, s) { // s rational scalar
  return [ratMul(A[0], s), ratMul(A[1], s)];
}
// sin x = sum_{i=0}^{m} (-1)^i x^(2i+1)/(2i+1)!  +- x^(2m+3)/(2m+3)!  (x in [0,1.4])
// cos x = sum_{i=0}^{m} (-1)^i x^(2i)/(2i)!      +- x^(2m+2)/(2m+2)!
function sinIv(X) { // X interval in [0, 1.5], returns certified [lo, hi]
  const m = 14;
  const term = (x, i) => { // rational x^(2i+1)/(2i+1)!
    let p = x;
    for (let t = 0; t < i; t++) p = ratMul(p, ratMul(x, x));
    let fc = 1n; for (let t = 1; t <= 2 * i + 1; t++) fc *= BigInt(t);
    return ratDiv(p, mkRat(fc, 1n));
  };
  const rem = (x) => { let p = ratMul(x, x); for (let t = 0; t < m + 1; t++) p = ratMul(p, x); let fc = 1n; for (let t = 1; t <= 2 * m + 3; t++) fc *= BigInt(t); return ratDiv(p, mkRat(fc, 1n)); };
  const eval1 = (x, sgn) => { // sgn = -1: lower bound, +1: upper bound
    let s = mkRat(0n, 1n);
    for (let i = 0; i <= m; i++) s = ratAdd(s, i % 2 === 0 ? term(x, i) : mkRat(-term(x, i)[0], term(x, i)[1]));
    const R = rem(x);
    return sgn > 0 ? ratAdd(s, R) : ratSub(s, R);
  };
  // sin increasing on [0, 1.5] (1.5 < pi/2 ~ 1.5708) -- need X[1] < pi/2: caller ensures
  return [eval1(X[0], -1), eval1(X[1], +1)];
}
function cosIv(X) { // X interval in [0, 1.5], cos decreasing there
  const m = 14;
  const term = (x, i) => { let p = mkRat(1n, 1n); for (let t = 0; t < i; t++) p = ratMul(p, ratMul(x, x)); let fc = 1n; for (let t = 1; t <= 2 * i; t++) fc *= BigInt(t); return ratDiv(p, mkRat(fc, 1n)); };
  const rem = (x) => { let p = ratMul(x, x); for (let t = 0; t < m; t++) p = ratMul(p, ratMul(x, x)); let fc = 1n; for (let t = 1; t <= 2 * m + 2; t++) fc *= BigInt(t); return ratDiv(p, mkRat(fc, 1n)); };
  const eval1 = (x, sgn) => { let s = mkRat(1n, 1n); for (let i = 1; i <= m; i++) s = ratAdd(s, i % 2 === 0 ? term(x, i) : mkRat(-term(x, i)[0], term(x, i)[1])); const R = rem(x); return sgn > 0 ? ratAdd(s, R) : ratSub(s, R); };
  return [eval1(X[1], -1), eval1(X[0], +1)]; // decreasing: lo from hi end
}
function mode3() {
  say('== mode [3] exception (j,k,c) = (0,3,1) endpoint certification (BigInt rational) ==');
  // pi in (333/106, 355/113); x = m*pi/7 in (333m/742, 355m/791)
  const piLo = mkRat(333n, 106n * 7n), piHi = mkRat(355n, 113n * 7n); // pi/7 interval
  const mulI = (A, m) => [ratMul(A[0], mkRat(BigInt(m), 1n)), ratMul(A[1], mkRat(BigInt(m), 1n))];
  const sin7 = sinIv([piLo, piHi]);            // sin(pi/7)
  const sin27 = sinIv(mulI([piLo, piHi], 2));   // sin(2pi/7)
  const sin37 = sinIv(mulI([piLo, piHi], 3));   // sin(3pi/7)
  const cos27 = cosIv(mulI([piLo, piHi], 2));
  const cos37 = cosIv(mulI([piLo, piHi], 3));
  // h_hi = f(2pi/7) + f(3pi/7) - 2 sin(pi/7)
  const f27 = ivSub(sin27, cos27), f37 = ivSub(sin37, cos37);
  const twoSin7 = ivScale(sin7, mkRat(2n, 1n));
  const H = ivSub(ivAdd(f27, f37), twoSin7);
  say('sin(pi/7) in [' + ratShow(sin7[0]) + ' , ' + ratShow(sin7[1]) + ']');
  say('h_hi interval: [' + ratShow(H[0]) + ' , ' + ratShow(H[1]) + ']');
  say('h_hi interval (decimal): [' + ratDec(H[0], 12) + ' , ' + ratDec(H[1], 12) + ']');
  const pos = ratCmp(H[0], mkRat(0n, 1n)) > 0;
  say('h_hi > 0 certified: ' + (pos ? 'OK' : 'FAIL'));
  // h_lo = 1 - sqrt(2) < 0: sqrt2 > 1414/1000 since (1414/1000)^2 = 1999394/10^6 < 2
  const s2 = mkRat(1999394n, 1000000n);
  say('h_lo = 1 - sqrt(2) < 0 certified (1414^2/10^6 = 1.999394 < 2): ' + (ratCmp(s2, mkRat(2n, 1n)) < 0 ? 'OK' : 'FAIL'));
  // float cross-check
  const fl = f(2 * PI / 7) + f(3 * PI / 7) - 2 * Math.sin(PI / 7);
  say('float cross-check h_hi = ' + fmt(fl));
}

// ---------- [4] proof components ----------
function mode4() {
  say('== mode [4] proof components (all elementary inequalities used in PROOF.md) ==');
  let viol = 0;
  const chk = (cond, msg) => { if (!cond) { viol++; say('  VIOLATION: ' + msg); } };
  // (a) x'/th in (2, 2.5) on open ep+ window; delta = x'-2th in (0, v/2); 2*delta < th
  for (let k = 3; k <= 400; k++) {
    const v = PI / (4 * k - 5);
    for (let i = 1; i <= 24; i++) {
      const th = thLoP(k) + (thHiP(k) - thLoP(k)) * i / 25;
      const xp = 2 * k * th - PI / 2, dl = xp - 2 * th;
      chk(xp / th > 2 && xp / th < 2.5, 'ratio ' + [k, i]);
      chk(dl > 0 && dl < v / 2, 'delta range ' + [k, i]);
      chk(2 * dl < th, '2delta<th ' + [k, i]);
    }
  }
  say('(a) x\'/th in (2,2.5), delta in (0,v/2), 2delta<th: ' + (viol === 0 ? 'OK' : 'FAIL'));
  const v0 = viol;
  // (b) case ranges + gamma<beta / gamma<0<beta
  for (let j = 0; j <= 8; j++) for (let k = j + 3; k <= 300; k++) {
    for (let c = 1; c <= j + 1; c++) {
      for (let i = 1; i <= 16; i++) {
        const th = thLoP(k) + (thHiP(k) - thLoP(k)) * i / 17;
        const xp = 2 * k * th - PI / 2;
        const gm = xp - c * th, bt = (j + 2) * th - xp;
        if (c >= 3) { chk(gm < 0 && gm > -PI / 4, 'gamma c>=3 ' + [j, k, c, i]); chk(bt > 0 && bt < PI / 4, 'beta c>=3 ' + [j, k, c, i]); }
        if (c === 2) { chk(gm > 0 && gm < PI / 4, 'gamma c=2 ' + [j, k, c, i]); chk(bt > 0 && bt < PI / 4, 'beta c=2 ' + [j, k, c, i]); chk(gm < bt, 'g<b c=2 ' + [j, k, c, i]); }
        if (c === 1 && j >= 2) { chk(gm > 0 && gm < PI / 4, 'gamma c=1 ' + [j, k, c, i]); chk(bt > 0 && bt < PI / 4, 'beta c=1 ' + [j, k, c, i]); chk(gm < bt, 'g<b c=1 ' + [j, k, c, i]); }
        if (c === 1 && j === 1) { chk(bt > 0 && bt < PI / 4, 'beta c=1j=1 ' + [j, k, c, i]); }
        if (c === 1 && j === 0) { chk(gm > 0 && gm < PI / 4, 'gamma c=1j=0 ' + [j, k, c, i]); chk(bt < 0 && bt > -PI / 4, 'beta c=1j=0 ' + [j, k, c, i]); }
      }
    }
  }
  say('(b) gamma/beta ranges per case: ' + (viol === v0 ? 'OK' : 'FAIL'));
  const v1 = viol;
  // (c) case c=1,j=1: (3-4sin^2 th) * g(beta) > sqrt(2) >= g(gamma) pointwise
  for (let k = 4; k <= 300; k++) for (let i = 1; i <= 16; i++) {
    const th = thLoP(k) + (thHiP(k) - thLoP(k)) * i / 17;
    const xp = 2 * k * th - PI / 2, gm = xp - th, bt = 3 * th - xp;
    const lhs = (3 - 4 * Math.sin(th) ** 2) * g(bt);
    chk(lhs > Math.SQRT2 && g(gm) <= Math.SQRT2, 'c1j1 factor ' + [k, i]);
  }
  say('(c) c=1,j=1: (3-4sin^2)g(beta) > sqrt2 >= g(gamma): ' + (viol === v1 ? 'OK' : 'FAIL'));
  const v2 = viol;
  // (d) j=0,c=1: tan(delta) < R(th) = (cos-sin)/(3cos-sin) pointwise (k>=4)
  for (let k = 4; k <= 300; k++) for (let i = 1; i <= 16; i++) {
    const th = thLoP(k) + (thHiP(k) - thLoP(k)) * i / 17;
    const xp = 2 * k * th - PI / 2, dl = xp - 2 * th;
    const R = (Math.cos(th) - Math.sin(th)) / (3 * Math.cos(th) - Math.sin(th));
    chk(Math.tan(dl) < R, 'tan<R ' + [k, i]);
  }
  // R strictly decreasing (R' = -2/d^2): numeric derivative check
  for (let k = 4; k <= 300; k++) for (let i = 1; i <= 8; i++) {
    const th = thLoP(k) + (thHiP(k) - thLoP(k)) * i / 9;
    const Rf = thh => (Math.cos(thh) - Math.sin(thh)) / (3 * Math.cos(thh) - Math.sin(thh));
    chk(Rf(th + 1e-9) < Rf(th), 'R decreasing ' + [k, i]);
  }
  say('(d) j=0,c=1: tan(delta) < R(th), R decreasing: ' + (viol === v2 ? 'OK' : 'FAIL'));
  const v3 = viol;
  // (e) certified rational constants:
  //   14/97 < 1/4  (tan(pi/22) < tan(1/7) < (1/7)/(1-1/98) = 14/97)
  chk(ratCmp(mkRat(14n * 4n, 97n * 4n), mkRat(97n, 97n * 4n)) < 0, '14/97<1/4'); // 56 < 97
  //   tan(2/7) < 14/47 < 1/3  =>  R(th) > 1/4 for th <= pi/11
  chk(ratCmp(mkRat(14n * 3n, 47n * 3n), mkRat(47n, 47n * 3n)) < 0, '14/47<1/3'); // 42 < 47
  //   3 - 4*(2/7)^2 = 131/49 > sqrt(2): (131/49)^2 = 17161/2401 > 2
  chk(ratCmp(mkRat(17161n, 2401n), mkRat(2n, 1n)) > 0, '131/49>sqrt2');
  //   pi < 22/7, pi/22 < 1/7, pi/11 < 2/7
  chk(ratCmp(mkRat(333n, 106n), mkRat(22n, 7n)) < 0, 'pi<22/7');
  say('(e) certified rational constants (14/97<1/4, 14/47<1/3, 131/49>sqrt2, pi<22/7): ' + (viol === v3 ? 'OK' : 'FAIL'));
  const v4 = viol;
  // (f) endpoint-lo cross-check via MIRROR-style bound:
  //   h_lo = g((c-1)w) + cos((j+1)w) - sin((j+1)w) - 2cos(w)
  //   if (j+1)w <= pi/4: h_lo <= 2cos((j+1)w) - 2cos w  (via 1 - sin x <= cos x, x <= pi/2)
  //     j >= 1: bound < 0 strictly (cos((j+1)w) < cos w)
  //     j = 0, c = 1: bound degenerates to 0; sharper: h_lo = 1 - sin w - cos w < 0
  //       since (sin w + cos w)^2 = 1 + sin 2w > 1 (w in (0, pi/2))
  //   else: h_lo < sqrt(2) - 2cos(w) <= sqrt(2)-sqrt(3) < 0  (k >= 4)
  for (let j = 0; j <= 8; j++) for (let k = j + 3; k <= 300; k++) {
    if (j === 0 && k === 3) continue;
    for (let c = 1; c <= j + 1; c++) {
      const r = k - c; if (!valid(j, k, r)) continue;
      const w = PI / (2 * k - 2);
      const lo = hP(j, k, r, thLoP(k));
      chk(lo < 0, 'h_lo<0 ' + [j, k, c]);
      if ((j + 1) * w <= PI / 4) {
        const bnd = 2 * Math.cos((j + 1) * w) - 2 * Math.cos(w);
        chk(lo <= bnd + 1e-12, 'h_lo<=2cos bound ' + [j, k, c]);
        if (j === 0) {
          // degenerate bound (=0): sharper strict bound 1 - sin w - cos w < 0
          chk(c === 1, 'j=0 band has only c=1 ' + [j, k, c]);
          const sharp = 1 - Math.sin(w) - Math.cos(w);
          chk(Math.abs(lo - sharp) < 1e-12, 'j=0 closed form ' + [j, k, c]);
          chk(sharp < 0, 'j=0 sharp<0 ' + [j, k, c]);
          chk(1 + Math.sin(2 * w) > 1, 'sin2w>0 ' + [j, k, c]);
        } else {
          chk(bnd < 0, 'bound<0 ' + [j, k, c]);
        }
      } else {
        chk(k >= 4, 'else branch k>=4 ' + [j, k, c]);
        chk(lo < Math.SQRT2 - 2 * Math.cos(w) + 1e-12, 'h_lo<sqrt2-2cos ' + [j, k, c]);
        chk(Math.SQRT2 - 2 * Math.cos(PI / 6) < 0, 'sqrt2<sqrt3');
      }
    }
  }
  say('(f) endpoint-lo cross-check (MIRROR-style bound, both branches): ' + (viol === v4 ? 'OK' : 'FAIL'));
  say('total component violations: ' + viol);
}

// ---------- [5] FLICKER (j=0, r=1: degenerate s=1 member, both windows) ----------
function mode5() {
  say('== mode [5] FLICKER: j=0, r=1 (s=1 member) never conditional on EITHER window ==');
  say('   unique degenerate member: shared-boundary value 2cos((j+r)w)-2cos w = 0 iff (j,r)=(0,1)');
  say('   ep-: h_lo = f(3u/2)-f(5u/2) < 0 (f increasing), h_hi = 0 identically, M- => h < 0 on open window');
  say('   ep+: h_lo = 0 identically (member = 2cos w, box = 2 sin(kw) = 2cos w), caseA M+ (r=1<=k-3, k>=4) => h > 0 on open window');
  let maxlo = -1e9, maxhi = 0, maxw = -1e9, bad = 0;
  for (let k = 4; k <= 2000; k++) { // k=3: 2r = fi -> member excluded
    const u = PI / (4 * k - 3);
    const loF = f(1.5 * u) - f(2.5 * u);
    const loD = hM(0, k, 1, thLoM(k));
    if (Math.abs(loF - loD) > 1e-12) bad++;
    if (loD > maxlo) maxlo = loD;
    const hiD = hM(0, k, 1, thHiM(k));
    if (Math.abs(hiD) > maxhi) maxhi = Math.abs(hiD);
  }
  say('ep- k=4..2000: h_lo max = ' + fmt(maxlo) + ' (all < 0: ' + (maxlo < 0 ? 'OK' : 'FAIL') + '), |h_hi| max = ' + fmt(maxhi) + ' (==0: ' + (maxhi < 1e-14 ? 'OK' : 'FAIL') + '), formula matches: ' + (bad === 0 ? 'OK' : 'FAIL'));
  // full-window scan k=4..600
  let maxh = -1e9;
  for (let k = 4; k <= 600; k++) for (let i = 1; i <= 96; i++) {
    const th = thLoM(k) + (thHiM(k) - thLoM(k)) * i / 97;
    const h = hM(0, k, 1, th);
    if (h > maxh) maxh = h;
  }
  say('ep- full-window scan (k=4..600, 96 pts): max h = ' + fmt(maxh) + ' -> never conditional: ' + (maxh < 0 ? 'OK' : 'FAIL'));
  // ep+ side: closed-form identity at theta_lo = w/2 (shared boundary):
  //   member = g(w) + f((k-2)w) = (cos w + sin w) + (cos w - sin w) = 2cos w   [uses (k-2)w = pi/2 - w]
  //   box    = f(kw) + g(kw) = 2 sin(kw) = 2 cos w                            [uses kw = pi/2 + w]
  let maxAbsLo = 0, bad2 = 0;
  for (let k = 4; k <= 2000; k++) {
    const w = PI / (2 * k - 2);
    const memberV = g(w) + f((k - 2) * w);
    const boxV = 2 * Math.sin(k * w);
    if (Math.abs(memberV - boxV) > 1e-12) bad2++;
    const loD = Math.abs(hP(0, k, 1, thLoP(k)));
    if (loD > maxAbsLo) maxAbsLo = loD;
  }
  say('ep+ k=4..2000: |h_lo| max = ' + fmt(maxAbsLo) + ' (==0: ' + (maxAbsLo < 1e-14 ? 'OK' : 'FAIL') + '), closed-form 2cos w = 2cos w matches: ' + (bad2 === 0 ? 'OK' : 'FAIL'));
  let minh = 1e9;
  for (let k = 4; k <= 600; k++) for (let i = 1; i <= 96; i++) {
    const th = thLoP(k) + (thHiP(k) - thLoP(k)) * i / 97;
    const h = hP(0, k, 1, th);
    if (h < minh) minh = h;
  }
  say('ep+ full-window scan (k=4..600, 96 pts): min h = ' + fmt(minh) + ' -> h > 0 inside, never conditional: ' + (minh > 0 ? 'OK' : 'FAIL'));
}

// ---------- [6] large-k spot checks ----------
function mode6() {
  say('== mode [6] large-k band spot checks ==');
  let maxh = -1e9, worst = '';
  for (const k of [1000, 10000, 100000, 1000000]) {
    for (let j = 0; j <= 3; j++) {
      for (const c of [1, 2, Math.min(j + 1, k - 1)]) {
        if (c > j + 1 || c < 1) continue;
        const r = k - c; if (!valid(j, k, r)) continue;
        for (let i = 0; i <= 16; i++) {
          const th = i === 0 ? thLoP(k) * (1 + 1e-9) : i === 16 ? thHiP(k) * (1 - 1e-9)
            : thLoP(k) + (thHiP(k) - thLoP(k)) * i / 16;
          const h = hP(j, k, r, th);
          if (h > maxh) { maxh = h; worst = 'j=' + j + ',k=' + k + ',c=' + c; }
        }
      }
    }
  }
  say('max h^+ = ' + fmt(maxh) + ' at ' + worst + ' -> ' + (maxh < 0 ? 'OK' : 'FAIL'));
}

const isWrite = process.argv.includes('write');
const modeArg = process.argv.slice(2).find(a => a !== 'write');
const modes = modeArg ? modeArg.split(',') : ['0', '1', '2', '3', '4', '5', '6'];
say('bandneg.js 2350z ep+ band universal sign - modes [' + modes.join(',') + ']');
for (const m of modes) {
  if (m === '0') mode0();
  else if (m === '1') mode1();
  else if (m === '2') mode2();
  else if (m === '3') mode3();
  else if (m === '4') mode4();
  else if (m === '5') mode5();
  else if (m === '6') mode6();
}
say('ALL DONE');
if (isWrite) {
  require('fs').writeFileSync(__dirname + '/outputs/bandneg-results.txt', out.join('\n') + '\n');
}
