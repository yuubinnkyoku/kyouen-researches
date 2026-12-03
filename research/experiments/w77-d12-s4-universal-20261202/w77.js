// w77.js - Universality verifier for D12 / S4 six-point orbits in PGL(2,q), q = p^n.
// Per body q, this checks by exhaustive machine computation:
//   (1) every 6-set whose stabilizer contains an order-6 element is a single free <g>-orbit
//       (split: coset c<lambda> of F_q^x, nonsplit: free orbit inside the norm-1 torus);
//   (2) every 6-set whose stabilizer contains an order-4 element (split, 4 | q-1) has the form
//       {0, inf} union x*mu4 (mu4 = fourth roots of unity);
//   (3) the exact stabilizer of every candidate is determined EXHAUSTIVELY by testing all
//       6*5*4 = 120 ordered image-triples of three points (a Moebius map is determined by the
//       images of 3 points, so this is a complete stabilizer computation);
//   (4) char 5: every candidate has stabilizer exactly 120 and is P1(F5)-type, i.e. the image
//       of {0,1,2,3,4,inf} under some element of PGL(2,q) (then Stab is a conjugate of PGL(2,5));
//   (5) char 3: no order-6 elements (D12 candidates empty); S4 candidates still checked;
//   (6) char 2 bodies (8, 16, 32) are NOT run: vacuous by Lemma 1 (PGL(2,2^m) has no element of
//       order 4 or 6; semisimple orders divide 2^m +- 1 which are odd, unipotents are 2-powers).
//       This is an arithmetic assertion, not a machine check.
// Lean mode (used for q = 3125 only): stab size + P1(F5)-mapping, no order histogram. Rigor:
// if h(S) = P1(F5) setwise then Stab(S) = h^-1 PGL(2,5) h has exactly 120 elements, so
// size 120 + mapping already pins the stabilizer as a conjugate of PGL(2,5) = S5.
// Bodies must be given as (p, n) pairs: q = 25 is (5,2), NOT (25,1). Z/25 is not a field; an
// earlier transcription bug passing (25,1) produced the mathematically impossible stab size 0,
// which is exactly why the stab routine asserts size >= 1 as a fail-fast.
// GF construction is self-tested (log/exp roundtrip for every element).
// Run: node w77.js   (prints a JSON array to stdout)
'use strict';

function digits(x, p, n) { var d = []; for (var i = 0; i < n; i++) { d.push(x % p); x = Math.floor(x / p); } return d; }
function fromDigits(d, p) { var v = 0; for (var i = d.length - 1; i >= 0; i--) v = v * p + d[i]; return v; }
function polyMulMod(a, b, f, p, n) {
  var c = new Array(2 * n - 1).fill(0);
  for (var i = 0; i < n; i++) if (a[i]) for (var j = 0; j < n; j++) if (b[j]) c[i + j] = (c[i + j] + a[i] * b[j]) % p;
  for (var i2 = 2 * n - 2; i2 >= n; i2--) { var ci = c[i2]; if (ci) for (var j2 = 0; j2 < n; j2++) c[i2 - n + j2] = ((c[i2 - n + j2] - ci * f[j2]) % p + p) % p; }
  return c.slice(0, n);
}
function polyMod(a, g, p) {
  var gl = g.length - 1, gi = modInv(g[gl], p), r = a.slice();
  for (var i = r.length - 1; i >= gl; i--) { var t = (r[i] * gi) % p; if (t === 0) continue; for (var j = 0; j <= gl; j++) r[i - gl + j] = ((r[i - gl + j] - t * g[j]) % p + p) % p; }
  while (r.length > 1 && r[r.length - 1] === 0) r.pop();
  return r;
}
function modInv(a, p) { a = ((a % p) + p) % p; if (a === 0) return -1; for (var x = 1; x < p; x++) if ((a * x) % p === 1) return x; return -1; }
function findIrreducible(p, n) {
  if (n === 1) return [0, 1];
  var half = Math.floor(n / 2);
  for (var v = 0; v < Math.pow(p, n); v++) {
    var f = digits(v, p, n).concat([1]);
    if (f[0] === 0) continue;
    var ok = true;
    for (var d = 1; d <= half && ok; d++) for (var gv = 0; gv < Math.pow(p, d); gv++) {
      var g = digits(gv, p, d).concat([1]);
      if (g[0] === 0) continue;
      var r = polyMod(f, g, p);
      if (r.length === 1 && r[0] === 0) { ok = false; break; }
    }
    if (ok) return f;
  }
  throw new Error('no irreducible p=' + p + ' n=' + n);
}
function factorize(m) { var fs = [], x = m; for (var r = 2; r * r <= x; r++) if (x % r === 0) { fs.push(r); while (x % r === 0) x /= r; } if (x > 1) fs.push(x); return fs; }

function makeGF(p, n) {
  var q = Math.pow(p, n);
  var f = findIrreducible(p, n);
  var add = function (a, b) { var da = digits(a, p, n), db = digits(b, p, n), v = 0; for (var i = n - 1; i >= 0; i--) v = v * p + ((da[i] + db[i]) % p); return v; };
  var mulRaw = function (a, b) { return fromDigits(polyMulMod(digits(a, p, n), digits(b, p, n), f, p, n), p); };
  var powRaw = function (a, k) { var r = 1, base = a, e = k; while (e > 0) { if (e & 1) r = mulRaw(r, base); base = mulRaw(base, base); e >>= 1; } return r; };
  var factors = factorize(q - 1);
  var gen = -1;
  for (var g = 2; g < q; g++) { var ok = true; for (var i = 0; i < factors.length; i++) if (powRaw(g, (q - 1) / factors[i]) === 1) { ok = false; break; } if (ok) { gen = g; break; } }
  if (gen < 0) throw new Error('no generator q=' + q);
  var exp = new Array(q - 1), log = new Array(q).fill(-1);
  var cur = 1;
  for (var k = 0; k < q - 1; k++) { exp[k] = cur; log[cur] = k; cur = mulRaw(cur, gen); }
  if (cur !== 1) throw new Error('log cycle broken q=' + q);
  for (var a = 0; a < q; a++) if (a !== 0 && exp[log[a]] !== a) throw new Error('table broken q=' + q);
  var mul = function (a, b) { return (a === 0 || b === 0) ? 0 : exp[(log[a] + log[b]) % (q - 1)]; };
  var inv = function (a) { return a === 0 ? -1 : exp[(q - 1 - log[a]) % (q - 1)]; };
  var neg = function (a) { if (a === 0) return 0; var d = digits(a, p, n), v = 0; for (var i = n - 1; i >= 0; i--) v = v * p + ((p - d[i]) % p); return v; };
  var pow = function (a, k) { if (a === 0) return k === 0 ? 1 : 0; var e = (log[a] * k) % (q - 1); if (e < 0) e += q - 1; return exp[e]; };
  return { p: p, n: n, q: q, gen: gen, mul: mul, add: add, inv: inv, neg: neg, pow: pow, irr: f };
}

function makePGL(gf) {
  var q = gf.q, mul = gf.mul, add = gf.add, inv = gf.inv, neg = gf.neg;
  var INF = q;
  function toHom(x) { return x === INF ? [1, 0] : [x, 1]; }
  function fromHom(h) { return h[1] === 0 ? INF : mul(h[0], inv(h[1])); }
  function act(M, x) { var t = toHom(x); return fromHom([add(mul(M[0], t[0]), mul(M[1], t[1])), add(mul(M[2], t[0]), mul(M[3], t[1]))]); }
  function matMul(A, B) { return [add(mul(A[0], B[0]), mul(A[1], B[2])), add(mul(A[0], B[1]), mul(A[1], B[3])), add(mul(A[2], B[0]), mul(A[3], B[2])), add(mul(A[2], B[1]), mul(A[3], B[3]))]; }
  function matInv(A) { return [A[3], neg(A[1]), neg(A[2]), A[0]]; }
  function isScalar(A) { return A[1] === 0 && A[2] === 0 && A[0] === A[3]; }
  function canonKey(A) { for (var i = 0; i < 4; i++) if (A[i] !== 0) { var iv = inv(A[i]); return [mul(A[0], iv), mul(A[1], iv), mul(A[2], iv), mul(A[3], iv)].join(','); } return 'zero'; }
  function order(A) { var M = [1, 0, 0, 1]; for (var k = 1; k <= 4000; k++) { M = matMul(M, A); if (isScalar(M)) return k; } return -1; }
  // unique Moebius taking (p1,p2,p3) to a fixed normal form; fully projective, handles inf.
  function canon3(p1, p2, p3) {
    var a = toHom(p1), b = toHom(p2), c = toHom(p3);
    var c1 = add(mul(c[1], b[0]), neg(mul(c[0], b[1])));
    var c3 = add(mul(a[1], b[0]), neg(mul(a[0], b[1])));
    return [mul(c1, a[1]), neg(mul(c1, a[0])), mul(c3, c[1]), neg(mul(c3, c[0]))];
  }
  // EXHAUSTIVE stabilizer: any stabilizer element maps (S[0],S[1],S[2]) to an ordered triple
  // of distinct points of S; all 6*5*4 = 120 image triples are tested; the induced Moebius is
  // unique per triple, so the returned collection is the complete stabilizer.
  function stab(S) {
    var T = canon3(S[0], S[1], S[2]);
    var setKey = S.slice().sort(function (a, b) { return a - b; }).join(',');
    var found = {};
    for (var i = 0; i < 6; i++) for (var j = 0; j < 6; j++) for (var k = 0; k < 6; k++) {
      if (i === j || j === k || i === k) continue;
      var h = matMul(matInv(canon3(S[i], S[j], S[k])), T);
      var imgs = S.map(function (x) { return act(h, x); }).sort(function (a, b) { return a - b; }).join(',');
      if (imgs === setKey) found[canonKey(h)] = h;
    }
    var n = 0; for (var key in found) n++;
    if (n === 0) throw new Error('empty stabilizer: impossible; input ring is not a field or set is degenerate');
    return { size: n, elements: found };
  }
  return { INF: INF, act: act, matMul: matMul, matInv: matInv, isScalar: isScalar, canonKey: canonKey, order: order, canon3: canon3, stab: stab };
}

function analyze(p, n) {
  var gf = makeGF(p, n);
  var G = makePGL(gf);
  var q = gf.q, mul = gf.mul, add = gf.add, inv = gf.inv, neg = gf.neg, pow = gf.pow, gen = gf.gen;
  var INF = G.INF, act = G.act, matMul = G.matMul, matInv = G.matInv, order = G.order, canon3 = G.canon3, stab = G.stab;
  var res = { q: q, char: p };
  var flavor12 = ((q - 1) % 6 === 0) ? 'split' : (((q + 1) % 6 === 0) ? 'nonsplit' : 'none');
  res.flavor12 = flavor12;
  var cands12 = [];
  if (flavor12 === 'split') {
    var lam = pow(gen, (q - 1) / 6);
    if (order([lam, 0, 0, 1]) !== 6) throw new Error('g6 order');
    var seen = new Array(q).fill(false); seen[0] = true;
    for (var x = 1; x < q; x++) { if (seen[x]) continue; var S = [], y = x; for (var i = 0; i < 6; i++) { S.push(y); seen[y] = true; y = mul(lam, y); } cands12.push(S.sort(function (a, b) { return a - b; })); }
  } else if (flavor12 === 'nonsplit') {
    var w = 2; while (w < q && pow(w, (q - 1) / 2) === 1) w++;
    function mul2(a, b) { return [add(mul(a[0], b[0]), mul(w, mul(a[1], b[1]))), add(mul(a[0], b[1]), mul(a[1], b[0]))]; }
    function pow2(a, k) { var r = [1, 0], b = a, e = k; while (e > 0) { if (e & 1) r = mul2(r, b); b = mul2(b, b); e >>= 1; } return r; }
    var factors2 = factorize(q * q - 1);
    var zeta = [0, 0];
    outer: for (var u = 0; u < q; u++) for (var v = 0; v < q; v++) {
      if (u === 0 && v === 0) continue;
      var cand = [u, v], ok = true;
      for (var i2 = 0; i2 < factors2.length; i2++) { var t = pow2(cand, (q * q - 1) / factors2[i2]); if (t[0] === 1 && t[1] === 0) { ok = false; break; } }
      if (ok) { zeta = cand; break outer; }
    }
    if (zeta[0] === 0 && zeta[1] === 0) throw new Error('no zeta q=' + q);
    var alpha = pow2(zeta, (q + 1) / 6);
    if (alpha[1] === 0) throw new Error('alpha in F_q');
    var a2 = mul2(alpha, alpha);
    var v0 = mul(a2[1], inv(alpha[1]));
    var u0 = add(a2[0], neg(mul(v0, alpha[0])));
    var M = [0, u0, 1, v0];
    if (order(M) !== 6) throw new Error('M order ' + order(M));
    for (var x2 = 0; x2 <= q; x2++) if (act(M, x2) === x2) throw new Error('fixed point in supposed free orbit');
    var seenN = new Array(q + 1).fill(false);
    for (var x3 = 0; x3 <= q; x3++) { if (seenN[x3]) continue; var S2 = [], y2 = x3; for (var i3 = 0; i3 < 6; i3++) { S2.push(y2); seenN[y2] = true; y2 = act(M, y2); } if (new Set(S2).size !== 6) throw new Error('short orbit'); cands12.push(S2.sort(function (a, b) { return a - b; })); }
  }
  res.numCand12 = cands12.length;
  var stabHist12 = {}, struct12 = {};
  for (var ci = 0; ci < cands12.length; ci++) {
    var st = stab(cands12[ci]);
    var h = {};
    for (var key in st.elements) { var o = order(st.elements[key]); h[o] = (h[o] || 0) + 1; }
    stabHist12[st.size] = (stabHist12[st.size] || 0) + 1;
    var s2 = 'other:' + st.size;
    if (st.size === 12 && h[6] === 2 && h[3] === 2 && h[2] === 7) s2 = 'D12';
    else if (st.size === 120 && h[2] === 25 && h[3] === 20 && h[4] === 30 && h[5] === 24 && h[6] === 20) s2 = 'S5';
    else if (st.size === 24 && h[2] === 9 && h[3] === 8 && h[4] === 6) s2 = 'S4';
    struct12[s2] = (struct12[s2] || 0) + 1;
  }
  res.stabHist12 = stabHist12; res.struct12 = struct12;
  res.c12 = struct12['D12'] || 0;
  res.orbits12 = flavor12 === 'none' ? 0 : (6 * res.c12) / (flavor12 === 'split' ? (q - 1) : (q + 1));
  if ((q - 1) % 4 === 0) {
    var i4 = pow(gen, (q - 1) / 4);
    var ni = neg(1);
    var seen4 = new Array(q).fill(false); seen4[0] = true;
    var cands24 = [];
    for (var x4 = 1; x4 < q; x4++) { if (seen4[x4]) continue; var pts = [x4, mul(i4, x4), neg(x4), mul(ni, mul(i4, x4))]; for (var j4 = 0; j4 < 4; j4++) seen4[pts[j4]] = true; cands24.push([0, INF].concat(pts).sort(function (a, b) { return a - b; })); }
    var stabHist24 = {}, struct24 = {};
    for (var ci2 = 0; ci2 < cands24.length; ci2++) {
      var st2 = stab(cands24[ci2]);
      var h2 = {};
      for (var key2 in st2.elements) { var o2 = order(st2.elements[key2]); h2[o2] = (h2[o2] || 0) + 1; }
      stabHist24[st2.size] = (stabHist24[st2.size] || 0) + 1;
      var s3 = 'other:' + st2.size;
      if (st2.size === 24 && h2[2] === 9 && h2[3] === 8 && h2[4] === 6) s3 = 'S4';
      else if (st2.size === 120 && h2[2] === 25 && h2[3] === 20 && h2[4] === 30 && h2[5] === 24 && h2[6] === 20) s3 = 'S5';
      struct24[s3] = (struct24[s3] || 0) + 1;
    }
    res.numCand24 = cands24.length; res.stabHist24 = stabHist24; res.struct24 = struct24;
    res.c24 = struct24['S4'] || 0;
    res.orbits24 = (4 * res.c24) / (q - 1);
    if (p === 5) {
      var T = [0, 1, 2, 3, 4, INF];
      var Tkey = T.slice().sort(function (a, b) { return a - b; }).join(',');
      var mapped = 0;
      for (var ci3 = 0; ci3 < cands24.length; ci3++) {
        var S3 = cands24[ci3];
        var Sc = canon3(S3[0], S3[1], S3[2]);
        var hit = false;
        for (var i5 = 0; i5 < 6 && !hit; i5++) for (var j5 = 0; j5 < 6 && !hit; j5++) for (var k5 = 0; k5 < 6 && !hit; k5++) {
          if (i5 === j5 || j5 === k5 || i5 === k5) continue;
          var hh = matMul(matInv(canon3(T[i5], T[j5], T[k5])), Sc);
          var imgs2 = S3.map(function (xx) { return act(hh, xx); }).sort(function (a, b) { return a - b; }).join(',');
          if (imgs2 === Tkey) hit = true;
        }
        if (hit) mapped++;
      }
      res.char5_p1f5 = { checked: cands24.length, mapped: mapped };
      res.char5_stabP1F5 = stab(T).size;
    }
  } else { res.orbits24 = 0; res.s4_vacuous = true; }
  return res;
}

// Lean mode: stab size + P1(F5)-mapping only (see header for the rigor note).
function analyzeLean(p, n) {
  var gf = makeGF(p, n);
  var G = makePGL(gf);
  var q = gf.q, mul = gf.mul, add = gf.add, inv = gf.inv, neg = gf.neg, pow = gf.pow, gen = gf.gen;
  var INF = G.INF, act = G.act, matMul = G.matMul, matInv = G.matInv, canon3 = G.canon3, stab = G.stab;
  var res = { q: q, char: p, mode: 'lean' };
  var perms = [];
  for (var i = 0; i < 6; i++) for (var j = 0; j < 6; j++) for (var k = 0; k < 6; k++) if (i !== j && j !== k && i !== k) perms.push([i, j, k]);
  function mapsTo(S, T, Tkey) {
    var Sc = canon3(S[0], S[1], S[2]);
    for (var a = 0; a < perms.length; a++) {
      var pr = perms[a];
      var h = matMul(matInv(canon3(T[pr[0]], T[pr[1]], T[pr[2]])), Sc);
      var imgs = S.map(function (xx) { return act(h, xx); }).sort(function (u, v) { return u - v; }).join(',');
      if (imgs === Tkey) return true;
    }
    return false;
  }
  var T5 = [0, 1, 2, 3, 4, INF];
  var Tkey = '0,1,2,3,4,' + INF;
  res.char5_stabP1F5 = stab(T5).size;
  if ((q - 1) % 4 === 0) {
    var i4 = pow(gen, (q - 1) / 4);
    var ni = neg(1);
    var seen4 = new Array(q).fill(false); seen4[0] = true;
    var c24 = 0, mapped24 = 0, hist24 = {};
    for (var x = 1; x < q; x++) {
      if (seen4[x]) continue;
      var pts = [x, mul(i4, x), neg(x), mul(ni, mul(i4, x))];
      for (var j = 0; j < 4; j++) seen4[pts[j]] = true;
      var S = [0, INF].concat(pts).sort(function (a, b) { return a - b; });
      c24++;
      var s = stab(S).size;
      hist24[s] = (hist24[s] || 0) + 1;
      if (s === 120 && mapsTo(S, T5, Tkey)) mapped24++;
    }
    res.numCand24 = c24; res.stabHist24 = hist24; res.mappedS5_24 = mapped24;
  }
  var flavor12 = ((q - 1) % 6 === 0) ? 'split' : (((q + 1) % 6 === 0) ? 'nonsplit' : 'none');
  res.flavor12 = flavor12;
  if (flavor12 !== 'none') {
    var c12 = 0, mapped12 = 0, hist12 = {};
    if (flavor12 === 'split') {
      var lam = pow(gen, (q - 1) / 6);
      var seen = new Array(q).fill(false); seen[0] = true;
      for (var x2 = 1; x2 < q; x2++) {
        if (seen[x2]) continue;
        var S2 = [], y = x2;
        for (var i2 = 0; i2 < 6; i2++) { S2.push(y); seen[y] = true; y = mul(lam, y); }
        S2.sort(function (a, b) { return a - b; });
        c12++;
        var s2 = stab(S2).size;
        hist12[s2] = (hist12[s2] || 0) + 1;
        if (s2 === 120 && mapsTo(S2, T5, Tkey)) mapped12++;
      }
    } else {
      var w = 2; while (w < q && pow(w, (q - 1) / 2) === 1) w++;
      var mul2 = function (a, b) { return [add(mul(a[0], b[0]), mul(w, mul(a[1], b[1]))), add(mul(a[0], b[1]), mul(a[1], b[0]))]; };
      var pow2 = function (a, k) { var r = [1, 0], b = a, e = k; while (e > 0) { if (e & 1) r = mul2(r, b); b = mul2(b, b); e >>= 1; } return r; };
      var factors2 = factorize(q * q - 1);
      var zeta = [0, 0];
      outer: for (var u = 0; u < q; u++) for (var v = 0; v < q; v++) {
        if (u === 0 && v === 0) continue;
        var cand = [u, v], ok = true;
        for (var i3 = 0; i3 < factors2.length; i3++) { var t = pow2(cand, (q * q - 1) / factors2[i3]); if (t[0] === 1 && t[1] === 0) { ok = false; break; } }
        if (ok) { zeta = cand; break outer; }
      }
      var alpha = pow2(zeta, (q + 1) / 6);
      var a2 = mul2(alpha, alpha);
      var v0 = mul(a2[1], inv(alpha[1]));
      var u0 = add(a2[0], neg(mul(v0, alpha[0])));
      var M = [0, u0, 1, v0];
      if (G.order(M) !== 6) throw new Error('M order');
      var seenN = new Array(q + 1).fill(false);
      for (var x3 = 0; x3 <= q; x3++) {
        if (seenN[x3]) continue;
        var S3 = [], y3 = x3;
        for (var i4 = 0; i4 < 6; i4++) { S3.push(y3); seenN[y3] = true; y3 = act(M, y3); }
        if (new Set(S3).size !== 6) throw new Error('short orbit');
        S3.sort(function (a, b) { return a - b; });
        c12++;
        var s3 = stab(S3).size;
        hist12[s3] = (hist12[s3] || 0) + 1;
        if (s3 === 120 && mapsTo(S3, T5, Tkey)) mapped12++;
      }
    }
    res.numCand12 = c12; res.stabHist12 = hist12; res.mappedS5_12 = mapped12;
  }
  return res;
}

var FULL_BODIES = [
  [7,1],[3,2],[11,1],[13,1],[17,1],[19,1],[23,1],[5,2],[3,3],
  [29,1],[31,1],[37,1],[41,1],[43,1],[47,1],[7,2],[3,4],[11,2],[13,2],[5,3],
  [53,1],[59,1],[61,1],[67,1],[71,1],[73,1],[79,1],[83,1],[89,1],[97,1],
  [101,1],[103,1],[107,1],[109,1],[113,1],
  [127,1],[131,1],[137,1],[139,1],[149,1],[151,1],[157,1],[163,1],[167,1],
  [173,1],[179,1],[181,1],[191,1],[193,1],[197,1],[199,1],[211,1],[223,1],
  [227,1],[229,1],[233,1],[239,1],[241,1],[251,1],[257,1],[263,1],[269,1],
  [271,1],[277,1],[281,1],[283,1],[293,1],[3,5],[17,2],[7,3],[19,2],[23,2],[5,4]
];
var LEAN_BODIES = [[5, 5]];

var out = [];
for (var i = 0; i < FULL_BODIES.length; i++) {
  try { out.push(analyze(FULL_BODIES[i][0], FULL_BODIES[i][1])); }
  catch (e) { out.push({ p: FULL_BODIES[i][0], n: FULL_BODIES[i][1], error: String(e && e.message || e) }); }
}
for (var j = 0; j < LEAN_BODIES.length; j++) {
  try { out.push(analyzeLean(LEAN_BODIES[j][0], LEAN_BODIES[j][1])); }
  catch (e) { out.push({ p: LEAN_BODIES[j][0], n: LEAN_BODIES[j][1], error: String(e && e.message || e) }); }
}
console.log(JSON.stringify(out, null, 1));
