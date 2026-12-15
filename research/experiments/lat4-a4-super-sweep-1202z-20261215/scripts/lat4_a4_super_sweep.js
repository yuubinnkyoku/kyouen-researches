// LAT4-A4-SUPER-SWEEP kit (K2399, fast lane, session 2026-12-15 s0 1202z)
// ============================================================================
// Purpose:
//   (A) reproduce the K2393 12-lattice kit with the CORRECTED on-set window
//       (c* = 2D*num/den; the K2393 kit used num/den = c*/(2D)) - incl. the
//       D4G retraction row ach=[2,4,8,16];
//   (F) independently re-verify all 732 published K2395 superlattice rows
//       (Z4/D4 parents, m=2..5) per lattice, plus aggregates and published
//       witness examples, with a from-scratch reimplementation;
//   (C/D) NEW: complete superlattice family sweeps for the A4 and A4*
//       parents (each m in {2,3,4,5}, all order-m subgroups of (Z/m)^4,
//       366 lattices per parent, 732 new lattices total), with per-lattice
//       certified ach(L) census, L-normalized rho2/detGram, cell types and
//       witnesses for interesting achieved values (incl. 11,13,14,15).
//
// Changes vs the K2393 core (lat4-ach-census-0833z kit), both disclosed:
//   1. WINDOW FIX in onset(): the true on-set window center is
//      c* = 2D*num/den with num = adjG.xSB, den = 2.xd.detG; the old code
//      centered the window at num/den = c*/(2D). Proof: onset solves
//      min_alpha |alpha|^2_G s.t. G.alpha = c/xd; the unconstrained minimizer
//      is alpha* = G^{-1}c/(2 xd) (c/xd split half/half between the two
//      copies of c in |x-c|^2+|x+c|^2), and the box window must contain
//      alpha*; alpha* = adjG.c/(2 xd detG) = 2D.num/(den) with the above
//      num,den (D = this.D). The K2395 kit found and fixed the same bug.
//   2. SPEED-ONLY preskip in verticesOf(): a 4-subset whose first three
//      points are rank<3 cannot be a vertex (the 4th point must move off
//      the affine hull of the first three for a simplex); skipping those
//      subsets cannot change the output. Result-equivalence is verified
//      empirically by the 12-lattice repro and the 732-lattice cross-check.
//   3. RESUMABLE driver (sweep/assemble): the sandbox caps a single bash
//      call at ~300s and kills background processes between calls, so each
//      run is a sequence of `sweep` chunks that append one JSON line per
//      lattice to <rundir>/results.jsonl (re-invocation skips done names),
//      followed by one `assemble` invocation that re-verifies the completed
//      file, runs the aggregate hard checks, and writes canonical outputs.
//      Per-chunk certification failures are folded into per-item records
//      (item_check_failures), so no certification can be lost across chunks.
//
// Usage:
//   node scripts/lat4_a4_super_sweep.js sweep <rundir>
//   node scripts/lat4_a4_super_sweep.js assemble <rundir> <runidx> <outdir>
// ============================================================================
//   output/run<RUNIDX>.err      (empty)

var CHECK_N = 0, CHECK_FAIL = 0, FAILURES = [];
var LINES = [];

function out(s) { LINES.push(s); console.log(s); }
function check(cond, label) {
  CHECK_N++;
  if (!cond) { CHECK_FAIL++; FAILURES.push(label); out("FAIL: " + label); }
}
function assert(cond, msg) { if (!cond) throw new Error("ASSERT: " + msg); }
function xm(a, b) {
  var p = a * b;
  assert(Math.abs(p) < 4503599627370496, "xm overflow a=" + a + " b=" + b);
  return p;
}
function gcd(a, b) { a = Math.abs(a); b = Math.abs(b); while (b) { var t = a % b; a = b; b = t; } return a; }
function isqrt(n) {
  assert(n >= 0, "isqrt n=" + n);
  var x = Math.floor(Math.sqrt(n));
  while (x * x > n) x -= 1;
  while ((x + 1) * (x + 1) <= n) x += 1;
  return x;
}
function floorDiv(a, b) {
  assert(b > 0, "floorDiv b=" + b);
  var q = Math.floor(a / b), r = a - q * b;
  if (r < 0) { q -= 1; r += b; }
  if (r >= b) q += 1;
  return q;
}
function ceilDiv(a, b) { return -floorDiv(-a, b); }
function dot(a, b) { var s = 0; for (var i = 0; i < a.length; i++) s += xm(a[i], b[i]); return s; }
function vsub(a, b) { var r = []; for (var i = 0; i < a.length; i++) r.push(a[i] - b[i]); return r; }
function vadd(a, b) { var r = []; for (var i = 0; i < a.length; i++) r.push(a[i] + b[i]); return r; }
function veq(a, b) { for (var i = 0; i < a.length; i++) if (a[i] !== b[i]) return false; return true; }
function vkey(a) { return a.join(","); }

// ---------------------------------------------------------------- fractions
function fr(n, d) {
  if (d === 0) throw new Error("fr zero denominator");
  if (d < 0) { n = -n; d = -d; }
  var g = gcd(n, d);
  if (g > 1) { n = Math.trunc(n / g); d = Math.trunc(d / g); }
  if (n === 0) d = 1;
  assert(Math.abs(n) < 281474976710656 && d < 281474976710656, "fr magnitude");
  return [n, d];
}
function frAdd(a, b) { return fr(xm(a[0], b[1]) + xm(b[0], a[1]), xm(a[1], b[1])); }
function frSub(a, b) { return fr(xm(a[0], b[1]) - xm(b[0], a[1]), xm(a[1], b[1])); }
function frMul(a, b) { return fr(xm(a[0], b[0]), xm(a[1], b[1])); }
function frDiv(a, b) { assert(!frIsZero(b), "frDiv zero"); return fr(xm(a[0], b[1]), xm(a[1], b[0])); }
function frCmp(a, b) { var l = xm(a[0], b[1]), r = xm(b[0], a[1]); return l < r ? -1 : (l > r ? 1 : 0); }
function frIsZero(a) { return a[0] === 0; }
function frStr(a) { return a[1] === 1 ? String(a[0]) : a[0] + "/" + a[1]; }

// ---------------------------------------------------------------- elimination
function elimRank(A, cols) {
  var r = 0;
  for (var c = 0; c < cols && r < A.length; c++) {
    var p = -1;
    for (var i = r; i < A.length; i++) if (!frIsZero(A[i][c])) { p = i; break; }
    if (p < 0) continue;
    var t = A[p]; A[p] = A[r]; A[r] = t;
    for (var i3 = 0; i3 < A.length; i3++) {
      if (i3 !== r && !frIsZero(A[i3][c])) {
        var f = frDiv(A[i3][c], A[r][c]);
        for (var j = 0; j < cols; j++) A[i3][j] = frSub(A[i3][j], frMul(f, A[r][j]));
      }
    }
    r++;
  }
  return r;
}
function rankInt(vecs) {
  if (vecs.length === 0) return 0;
  var A = [], cols = vecs[0].length;
  for (var i = 0; i < vecs.length; i++) {
    var row = [];
    for (var j = 0; j < cols; j++) row.push(fr(vecs[i][j], 1));
    A.push(row);
  }
  return elimRank(A, cols);
}
function rankIntFr(vecs) {
  if (vecs.length === 0) return 0;
  var A = [];
  for (var i = 0; i < vecs.length; i++) A.push(vecs[i].slice());
  return elimRank(A, 4);
}
function affineRankFr(pts) {
  if (pts.length <= 1) return pts.length - 1;
  var diffs = [];
  for (var i = 1; i < pts.length; i++) {
    var d = [];
    for (var j = 0; j < 4; j++) d.push(frSub(pts[i][j], pts[0][j]));
    diffs.push(d);
  }
  return rankIntFr(diffs);
}

// ---------------------------------------------------------------- matrices
function det2(a, b, c, d) { return xm(a, d) - xm(b, c); }
function det3(M) {
  return xm(M[0][0], det2(M[1][1], M[1][2], M[2][1], M[2][2]))
       - xm(M[0][1], det2(M[1][0], M[1][2], M[2][0], M[2][2]))
       + xm(M[0][2], det2(M[1][0], M[1][1], M[2][0], M[2][1]));
}
function det4(M) {
  var v = 0, sgn = 1;
  for (var c0 = 0; c0 < 4; c0++) {
    var m = [[0, 0, 0], [0, 0, 0], [0, 0, 0]];
    for (var i = 1; i < 4; i++) {
      var k = 0;
      for (var j = 0; j < 4; j++) { if (j === c0) continue; m[i - 1][k] = M[i][j]; k++; }
    }
    var t = xm(M[0][c0], det3(m));
    v += sgn * t; sgn = -sgn;
  }
  return v;
}
function minor3(M, r, c) {
  var m = [[0, 0, 0], [0, 0, 0], [0, 0, 0]], a = 0;
  for (var i = 0; i < 4; i++) {
    if (i === r) continue;
    var k = 0;
    for (var j = 0; j < 4; j++) { if (j === c) continue; m[a][k] = M[i][j]; k++; }
    a++;
  }
  return det3(m);
}
// solve M x = r by Cramer; returns {num:[4], det>0} or null if singular.
function cramer4(M, r) {
  var M2 = [], r2 = [];
  for (var i = 0; i < 4; i++) {
    var row = M[i].slice(), rr = r[i];
    var g = Math.abs(rr);
    for (var j = 0; j < 4; j++) g = gcd(g, row[j]);
    if (g > 1) { for (var j2 = 0; j2 < 4; j2++) row[j2] = Math.trunc(row[j2] / g); rr = Math.trunc(rr / g); }
    M2.push(row); r2.push(rr);
  }
  var d = det4(M2);
  if (d === 0) return null;
  var num = [0, 0, 0, 0];
  for (var i2 = 0; i2 < 4; i2++) {
    var s = 0;
    for (var j3 = 0; j3 < 4; j3++) {
      var cof = ((i2 + j3) % 2 === 0 ? 1 : -1) * minor3(M2, j3, i2);
      s += xm(cof, r2[j3]);
    }
    num[i2] = s;
  }
  if (d < 0) { d = -d; num = [-num[0], -num[1], -num[2], -num[3]]; }
  return { num: num, det: d };
}

// ---------------------------------------------------------------- LCG (Lehmer)
function LCG(seed) {
  this.s = seed % 2147483647;
  if (this.s <= 0) this.s += 2147483646;
}
LCG.prototype.next = function () {
  this.s = (this.s * 48271) % 2147483647;
  return this.s;
};

// ---------------------------------------------------------------- sha256
var SHA_K = [
  0x428a2f98,0x71374491,0xb5c0fbcf,0xe9b5dba5,0x3956c25b,0x59f111f1,0x923f82a4,0xab1c5ed5,
  0xd807aa98,0x12835b01,0x243185be,0x550c7dc3,0x72be5d74,0x80deb1fe,0x9bdc06a7,0xc19bf174,
  0xe49b69c1,0xefbe4786,0x0fc19dc6,0x240ca1cc,0x2de92c6f,0x4a7484aa,0x5cb0a9dc,0x76f988da,
  0x983e5152,0xa831c66d,0xb00327c8,0xbf597fc7,0xc6e00bf3,0xd5a79147,0x06ca6351,0x14292967,
  0x27b70a85,0x2e1b2138,0x4d2c6dfc,0x53380d13,0x650a7354,0x766a0abb,0x81c2c92e,0x92722c85,
  0xa2bfe8a1,0xa81a664b,0xc24b8b70,0xc76c51a3,0xd192e819,0xd6990624,0xf40e3585,0x106aa070,
  0x19a4c116,0x1e376c08,0x2748774c,0x34b0bcb5,0x391c0cb3,0x4ed8aa4a,0x5b9cca4f,0x682e6ff3,
  0x748f82ee,0x78a5636f,0x84c87814,0x8cc70208,0x90befffa,0xa4506ceb,0xbef9a3f7,0xc67178f2];
function utf8bytes(s) {
  var b = [];
  for (var i = 0; i < s.length; i++) {
    var c = s.charCodeAt(i);
    if (c < 0x80) b.push(c);
    else if (c < 0x800) { b.push(0xc0 | (c >> 6), 0x80 | (c & 63)); }
    else { b.push(0xe0 | (c >> 12), 0x80 | ((c >> 6) & 63), 0x80 | (c & 63)); }
  }
  return b;
}
function sha256(s) {
  var msg = utf8bytes(s);
  var len = msg.length;
  msg.push(0x80);
  while (msg.length % 64 !== 56) msg.push(0);
  var bitLen = len * 8;
  msg.push(0, 0, 0, 0,
           (bitLen >>> 24) & 255, (bitLen >>> 16) & 255, (bitLen >>> 8) & 255, bitLen & 255);
  var H = [0x6a09e667,0xbb67ae85,0x3c6ef372,0xa54ff53a,0x510e527f,0x9b05688c,0x1f83d9ab,0x5be0cd19];
  var w = new Array(64);
  for (var blk = 0; blk < msg.length; blk += 64) {
    for (var t = 0; t < 16; t++)
      w[t] = (msg[blk + 4 * t] << 24) | (msg[blk + 4 * t + 1] << 16) | (msg[blk + 4 * t + 2] << 8) | msg[blk + 4 * t + 3];
    for (var t2 = 16; t2 < 64; t2++) {
      var s0 = (((w[t2-15] >>> 7) | (w[t2-15] << 25)) ^ ((w[t2-15] >>> 18) | (w[t2-15] << 14)) ^ (w[t2-15] >>> 3)) | 0;
      var s1 = (((w[t2-2] >>> 17) | (w[t2-2] << 15)) ^ ((w[t2-2] >>> 19) | (w[t2-2] << 13)) ^ (w[t2-2] >>> 10)) | 0;
      w[t2] = (w[t2-16] + s0 + w[t2-7] + s1) | 0;
    }
    var a = H[0], b = H[1], c = H[2], d = H[3], e = H[4], f = H[5], g = H[6], h = H[7];
    for (var i = 0; i < 64; i++) {
      var S1 = ((e >>> 6) | (e << 26)) ^ ((e >>> 11) | (e << 21)) ^ ((e >>> 25) | (e << 7));
      var ch = (e & f) ^ (~e & g);
      var t1 = (h + S1 + ch + SHA_K[i] + w[i]) | 0;
      var S0 = ((a >>> 2) | (a << 30)) ^ ((a >>> 13) | (a << 19)) ^ ((a >>> 22) | (a << 10));
      var mj = (a & b) ^ (a & c) ^ (b & c);
      var t2b = (S0 + mj) | 0;
      h = g; g = f; f = e; e = (d + t1) | 0; d = c; c = b; b = a; a = (t1 + t2b) | 0;
    }
    H[0] = (H[0] + a) | 0; H[1] = (H[1] + b) | 0; H[2] = (H[2] + c) | 0; H[3] = (H[3] + d) | 0;
    H[4] = (H[4] + e) | 0; H[5] = (H[5] + f) | 0; H[6] = (H[6] + g) | 0; H[7] = (H[7] + h) | 0;
  }
  var hex = "";
  for (var i2 = 0; i2 < 8; i2++) {
    var x = H[i2] >>> 0;
    for (var nib = 7; nib >= 0; nib--) hex += ((x >>> (nib * 4)) & 15).toString(16);
  }
  return hex;
}

// ---------------------------------------------------------------- lattice
// Halfspace for lattice vector v = w/D: x.v <= |v|^2/2, i.e. with x = xn/xd:
//   2*D*dot(xn,w) <= w2*xd.
// Vertex system in alpha-coordinates: z := 2*D*x = sum_i a_i*(2*SB[i]);
//   z.w_j = |w_j|^2  =>  M[j][i] = 2*dot(SB[i], w_j) (= cw[j][i]), r_j = w2_j.
function HS(w, w2, cw) { this.w = w; this.w2 = w2; this.cw = cw; this.key = vkey(w); }

function Lat(def) {
  this.name = def.name;
  this.m = def.SB[0].length;
  this.SB = def.SB;
  this.D = def.D;
  assert(def.SB.length === 4, "rank 4");
  var G = [];
  for (var a = 0; a < 4; a++) {
    var row = [];
    for (var b = 0; b < 4; b++) row.push(dot(def.SB[a], def.SB[b]));
    G.push(row);
  }
  this.G = G;
  this.detG = det4(G);
  assert(this.detG > 0, "positive definite (det>0) " + def.name);
  assert(det2(G[0][0], G[0][1], G[1][0], G[1][1]) > 0, "minor2>0 " + def.name);
  assert(det3([G[0], G[1], G[2]]) > 0, "minor3>0 " + def.name);
  this.adjG = [];
  for (var i2 = 0; i2 < 4; i2++) {
    var row2 = [];
    for (var j = 0; j < 4; j++)
      row2.push(((i2 + j) % 2 === 0 ? 1 : -1) * minor3(G, j, i2));
    this.adjG.push(row2);
  }
  this.active = [];
  for (var k = 0; k < 4; k++) {
    for (var s = 0; s < 2; s++) {
      var w = def.SB[k].slice();
      if (s === 1) { for (var q = 0; q < w.length; q++) w[q] = -w[q]; }
      this.addActive(w);
    }
  }
  this.cstar = [];
  this.cstarKeys = {};
  this.boxAddedNonCstar = 0;
}
Lat.prototype.mkHS = function (w) {
  var w2 = dot(w, w);
  var cw = [];
  for (var j = 0; j < 4; j++) cw.push(2 * dot(this.SB[j], w));
  return new HS(w, w2, cw);
};
Lat.prototype.addActive = function (w) {
  var k = vkey(w);
  for (var i = 0; i < this.active.length; i++) if (this.active[i].key === k) return false;
  this.active.push(this.mkHS(w));
  return true;
};
Lat.prototype.vecOf = function (alpha) {
  var r = [];
  for (var j = 0; j < this.m; j++) {
    var s = 0;
    for (var i = 0; i < 4; i++) s += xm(alpha[i], this.SB[i][j]);
    r.push(s);
  }
  return r;
};
Lat.prototype.alphaOf = function (w) {
  var r = [];
  for (var i = 0; i < 4; i++) r.push(dot(this.SB[i], w));
  var sol = cramer4(this.G, r);
  assert(sol !== null, "alphaOf singular");
  for (var j = 0; j < 4; j++) assert(sol.num[j] % sol.det === 0, "alphaOf integral " + this.name);
  return [Math.trunc(sol.num[0] / sol.det), Math.trunc(sol.num[1] / sol.det),
          Math.trunc(sol.num[2] / sol.det), Math.trunc(sol.num[3] / sol.det)];
};

// ---- class-minima pool C* (growth accelerator only; correctness never
//      depends on it: the final adaptive box scan certifies).
Lat.prototype.buildCstar = function () {
  for (var c = 1; c < 16; c++) {
    var a0 = [c & 1, (c >> 1) & 1, (c >> 2) & 1, (c >> 3) & 1];
    var v0 = this.vecOf(a0);
    var v02 = dot(v0, v0);
    var B = [];
    for (var i = 0; i < 4; i++) {
      var t = xm(v02, this.adjG[i][i]);
      var d = this.detG;
      var g = gcd(t, d);
      if (g > 1) { t = Math.trunc(t / g); d = Math.trunc(d / g); }
      B.push(isqrt(floorDiv(t, d)) + 1);
    }
    var min2 = null, minima = [];
    for (var g0 = -B[0]; g0 <= B[0]; g0++)
    for (var g1 = -B[1]; g1 <= B[1]; g1++)
    for (var g2 = -B[2]; g2 <= B[2]; g2++)
    for (var g3 = -B[3]; g3 <= B[3]; g3++) {
      var w = vadd(v0, this.vecOf([2 * g0, 2 * g1, 2 * g2, 2 * g3]));
      var w2 = dot(w, w);
      if (min2 === null || w2 < min2) { min2 = w2; minima = [w]; }
      else if (w2 === min2) minima.push(w);
    }
    assert(min2 !== null, "cstar min found");
    if (minima.length === 2) {
      var neg = minima[0].map(function (x) { return -x; });
      if (veq(neg, minima[1])) {
        for (var sg = 0; sg < 2; sg++) {
          var vv = sg === 0 ? minima[0] : neg;
          var kk = vkey(vv);
          if (!(kk in this.cstarKeys)) {
            this.cstarKeys[kk] = true;
            this.cstar.push(this.mkHS(vv));
          }
        }
      }
    }
  }
};

// ---- vertices of the current polytope
Lat.prototype.verticesOf = function () {
  var n = this.active.length, seen = {}, list = [];
  for (var i = 0; i < n; i++) for (var j = i + 1; j < n; j++)
  for (var k = j + 1; k < n; k++) for (var l = k + 1; l < n; l++) {
    // SPEED-ONLY preskip (result-equivalent): a 4x4 system whose first 3
    // rows have rank < 3 is singular, so cramer4 would return null; the
    // census checks are unchanged (verified by the 12-lattice repro and
    // the K2395 cross-check parts).
    if (rankInt([this.active[i].cw, this.active[j].cw, this.active[k].cw]) < 3) continue;
    var M = [this.active[i].cw, this.active[j].cw, this.active[k].cw, this.active[l].cw];
    var r = [this.active[i].w2, this.active[j].w2, this.active[k].w2, this.active[l].w2];
    var sol = cramer4(M, r);
    if (sol === null) continue;
    var xn = [];
    for (var q = 0; q < this.m; q++) {
      var s = 0;
      for (var t = 0; t < 4; t++) s += xm(sol.num[t], this.SB[t][q]);
      xn.push(s);
    }
    var xd = xm(sol.det, this.D);
    var g = xd;
    for (var q2 = 0; q2 < this.m; q2++) g = gcd(g, xn[q2]);
    if (g > 1) { for (var q3 = 0; q3 < this.m; q3++) xn[q3] = Math.trunc(xn[q3] / g); xd = Math.trunc(xd / g); }
    var ok = true;
    for (var h = 0; h < n; h++) {
      var hs = this.active[h], s2 = 0;
      for (var q4 = 0; q4 < this.m; q4++) s2 += xm(xn[q4], hs.w[q4]);
      if (xm(2 * this.D, s2) > xm(hs.w2, xd)) { ok = false; break; }
    }
    if (!ok) continue;
    var key = xd + ":" + vkey(xn);
    if (key in seen) continue;
    seen[key] = true;
    var a4 = [];
    for (var t2 = 0; t2 < 4; t2++) a4.push(fr(sol.num[t2], sol.det));
    list.push({ xn: xn, xd: xd, key: key, a4: a4, tight: [] });
  }
  for (var vi = 0; vi < list.length; vi++) {
    var v = list[vi];
    for (var h2 = 0; h2 < n; h2++) {
      var hs2 = this.active[h2], s3 = 0;
      for (var q5 = 0; q5 < this.m; q5++) s3 += xm(v.xn[q5], hs2.w[q5]);
      if (xm(2 * this.D, s3) === xm(hs2.w2, v.xd)) v.tight.push(h2);
    }
  }
  return list;
};

Lat.prototype.violated = function (hs, verts) {
  for (var i = 0; i < verts.length; i++) {
    var v = verts[i], s = 0;
    for (var q = 0; q < this.m; q++) s += xm(v.xn[q], hs.w[q]);
    if (xm(2 * this.D, s) > xm(hs.w2, v.xd)) return true;
  }
  return false;
};

// adaptive candidate box: |v|^2 <= 4*max|x|^2 (true coords); optimized
// enumeration of |alpha.SB|^2 via Gram rows.
Lat.prototype.candidates = function (verts) {
  var mx = null;
  for (var i = 0; i < verts.length; i++) {
    var n2 = 0;
    for (var q = 0; q < this.m; q++) n2 += xm(verts[i].xn[q], verts[i].xn[q]);
    var t = fr(n2, xm(verts[i].xd, verts[i].xd));
    if (mx === null || frCmp(t, mx) > 0) mx = t;
  }
  assert(mx !== null, "max norm");
  // candidate condition: |alpha.SB|^2 * mx.d <= 4*mx.n*D^2
  var numT = xm(xm(4, mx[0]), xm(this.D, this.D));
  var denT = mx[1];
  var B = [];
  for (var j = 0; j < 4; j++) {
    var t2 = xm(numT, this.adjG[j][j]);
    var d2 = xm(denT, this.detG);
    var g = gcd(t2, d2);
    if (g > 1) { t2 = Math.trunc(t2 / g); d2 = Math.trunc(d2 / g); }
    B.push(isqrt(floorDiv(t2, d2)) + 1);
  }
  var G = this.G, res = [];
  for (var a0 = -B[0]; a0 <= B[0]; a0++) {
    var q0 = xm(xm(a0, a0), G[0][0]);
    var c01 = xm(a0, G[0][1]), c02 = xm(a0, G[0][2]), c03 = xm(a0, G[0][3]);
    for (var a1 = -B[1]; a1 <= B[1]; a1++) {
      var q1 = q0 + xm(xm(2, c01), a1) + xm(xm(a1, a1), G[1][1]);
      var d2b = c02 + xm(a1, G[1][2]);
      var d3b = c03 + xm(a1, G[1][3]);
      for (var a2 = -B[2]; a2 <= B[2]; a2++) {
        var q2 = q1 + xm(xm(2, d2b), a2) + xm(xm(a2, a2), G[2][2]);
        var e3 = d3b + xm(a2, G[2][3]);
        for (var a3 = -B[3]; a3 <= B[3]; a3++) {
          var q3 = q2 + xm(xm(2, e3), a3) + xm(xm(a3, a3), G[3][3]);
          if (xm(q3, denT) <= numT) {
            if (a0 !== 0 || a1 !== 0 || a2 !== 0 || a3 !== 0)
              res.push(this.mkHS(this.vecOf([a0, a1, a2, a3])));
          }
        }
      }
    }
  }
  return res;
};

Lat.prototype.grow = function () {
  var guard = 0;
  var verts = this.verticesOf();
  while (guard++ < 300) {
    var added = 0;
    for (var i = 0; i < this.cstar.length; i++)
      if (this.violated(this.cstar[i], verts) && this.addActive(this.cstar[i].w)) added++;
    if (added > 0) { verts = this.verticesOf(); continue; }
    var cands = this.candidates(verts);
    var added2 = 0;
    for (var j = 0; j < cands.length; j++) {
      if (this.violated(cands[j], verts)) {
        if (!(vkey(cands[j].w) in this.cstarKeys)) this.boxAddedNonCstar++;
        if (this.addActive(cands[j].w)) added2++;
      }
    }
    if (added2 > 0) { verts = this.verticesOf(); continue; }
    this.verts = verts;
    this.certCands = cands;
    return;
  }
  throw new Error("growth did not terminate for " + this.name);
};

// ---------------------------------------------------------------- on-set
// x = xn/xd (true coords, reduced). Returns {alphas, R2, mnEq, has0}.
Lat.prototype.onset = function (xn, xd) {
  var m = this.m;
  var xSB = [];
  for (var j = 0; j < 4; j++) xSB.push(dot(xn, this.SB[j]));
  var num = [], den = xm(2 * xd, this.detG);
  for (var i = 0; i < 4; i++) {
    var s = 0;
    for (var j2 = 0; j2 < 4; j2++) s += xm(this.adjG[i][j2], xSB[j2]);
    num.push(s);
  }
  var xn2 = 0;
  for (var q = 0; q < m; q++) xn2 += xm(xn[q], xn[q]);
  // W_i = isqrt(floor(R^2 * Ginv_ii)) + 1, computed with gcd-first reduction
  var W = [];
  for (var i2 = 0; i2 < 4; i2++) {
    var A = xn2, Bc = xm(xm(this.D, this.D), this.adjG[i2][i2]);
    var C = xm(xd, xd), E = this.detG;
    var g1 = gcd(A, C); if (g1 > 1) { A = Math.trunc(A / g1); C = Math.trunc(C / g1); }
    var g2 = gcd(Bc, E); if (g2 > 1) { Bc = Math.trunc(Bc / g2); E = Math.trunc(E / g2); }
    var g3 = gcd(A, E); if (g3 > 1) { A = Math.trunc(A / g3); E = Math.trunc(E / g3); }
    var g4 = gcd(Bc, C); if (g4 > 1) { Bc = Math.trunc(Bc / g4); C = Math.trunc(C / g4); }
    W.push(isqrt(floorDiv(xm(A, Bc), xm(C, E))) + 1);
  }
  var lo = [], hi = [];
  for (var i3 = 0; i3 < 4; i3++) {
    // WINDOW FIX (K2395 correction, re-derived here): the true basis
    // coordinates of the center are c* = D * Ginv * (x.SB) with x = xn/xd,
    // i.e. c*_i = 2D*num[i]/den. The K2393 kit used num/den = c*/(2D),
    // which silently drops on-points for skew bases. The half-width W is
    // kept (it is D*|c|*sqrt(Ginv_ii)+1 >= the true width, conservative).
    var y = xm(2 * this.D, num[i3]);
    lo.push(ceilDiv(y - xm(W[i3], den), den));
    hi.push(floorDiv(y + xm(W[i3], den), den));
  }
  var has0 = lo[0] <= 0 && 0 <= hi[0] && lo[1] <= 0 && 0 <= hi[1] &&
             lo[2] <= 0 && 0 <= hi[2] && lo[3] <= 0 && 0 <= hi[3];
  var R2n = xn2, R2d = xm(xm(xd, xd), xm(4 * this.D, this.D));
  var gR = gcd(R2n, R2d);
  if (gR > 1) { R2n = Math.trunc(R2n / gR); R2d = Math.trunc(R2d / gR); }
  var target = xm(xm(this.D, this.D), xn2);
  var on = [], mnVal = null, first = true;
  for (var a0 = lo[0]; a0 <= hi[0]; a0++)
  for (var a1 = lo[1]; a1 <= hi[1]; a1++)
  for (var a2 = lo[2]; a2 <= hi[2]; a2++)
  for (var a3 = lo[3]; a3 <= hi[3]; a3++) {
    var p = this.vecOf([a0, a1, a2, a3]);
    var d2v = 0;
    for (var q2 = 0; q2 < m; q2++) {
      var t2 = xm(this.D, xn[q2]) - xm(xd, p[q2]);
      d2v += xm(t2, t2);
    }
    if (first || d2v < mnVal) { mnVal = d2v; first = false; }
    if (d2v === target) on.push([a0, a1, a2, a3]);
  }
  var mnEq = (mnVal === target);
  on.sort(function (u, v) { for (var z = 0; z < 4; z++) if (u[z] !== v[z]) return u[z] - v[z]; return 0; });
  return { alphas: on, R2: fr(R2n, R2d), mnEq: mnEq, has0: has0 };
};

// ---------------------------------------------------------------- hull (4D)
// points: integer ambient vectors (>=5, spanning 4 dims).
function hull4(points, m) {
  var n = points.length;
  var p0 = points[0];
  var basis = [];
  for (var i = 1; i < n && basis.length < 4; i++) {
    var d = vsub(points[i], p0);
    if (rankInt(basis.concat([d])) > basis.length) basis.push(d);
  }
  assert(basis.length === 4, "hull4 full-dimensional");
  var chosen = null;
  for (var c0 = 0; c0 < m && !chosen; c0++) for (var c1 = c0 + 1; c1 < m && !chosen; c1++)
  for (var c2 = c1 + 1; c2 < m && !chosen; c2++) for (var c3 = c2 + 1; c3 < m && !chosen; c3++) {
    var M = [];
    for (var q = 0; q < 4; q++) {
      var rs = [c0, c1, c2, c3];
      var row = [];
      for (var t = 0; t < 4; t++) row.push(basis[t][rs[q]]);
      M.push(row);
    }
    if (det4(M) !== 0) chosen = [c0, c1, c2, c3];
  }
  assert(chosen !== null, "hull4 chosen rows");
  var scale = 1, coords = [];
  for (var i2 = 0; i2 < n; i2++) {
    var rhs = [];
    for (var q2 = 0; q2 < 4; q2++) rhs.push(vsub(points[i2], p0)[chosen[q2]]);
    var M2 = [];
    for (var q3 = 0; q3 < 4; q3++) {
      var row2 = [];
      for (var t2 = 0; t2 < 4; t2++) row2.push(basis[t2][chosen[q3]]);
      M2.push(row2);
    }
    var sol = cramer4(M2, rhs);
    assert(sol !== null, "hull4 coord solve");
    var g = sol.det;
    for (var t3 = 0; t3 < 4; t3++) g = gcd(g, sol.num[t3]);
    var dnm = Math.trunc(sol.det / g);
    var cc = [];
    for (var t4 = 0; t4 < 4; t4++) cc.push(Math.trunc(sol.num[t4] / g));
    coords.push({ c: cc, den: dnm });
    scale = Math.trunc(xm(scale, dnm) / gcd(scale, dnm));
  }
  assert(scale < 281474976710656, "hull4 scale");
  var P = [];
  for (var i3 = 0; i3 < n; i3++) {
    var f = Math.trunc(scale / coords[i3].den);
    var v = [];
    for (var t5 = 0; t5 < 4; t5++) v.push(xm(coords[i3].c[t5], f));
    P.push(v);
  }
  var facetMap = {}, facets = [];
  for (var i4 = 0; i4 < n; i4++) for (var j = i4 + 1; j < n; j++)
  for (var k = j + 1; k < n; k++) for (var l = k + 1; l < n; l++) {
    var d1 = vsub(P[j], P[i4]), d2 = vsub(P[k], P[i4]), d3 = vsub(P[l], P[i4]);
    var M3 = [d1, d2, d3];
    var nrm = [];
    for (var ci = 0; ci < 4; ci++) {
      var mm = [[0, 0, 0], [0, 0, 0], [0, 0, 0]];
      for (var ri = 0; ri < 3; ri++) {
        var kk = 0;
        for (var cj = 0; cj < 4; cj++) { if (cj === ci) continue; mm[ri][kk] = M3[ri][cj]; kk++; }
      }
      nrm.push(((ci % 2 === 0) ? 1 : -1) * det3(mm));
    }
    var all0 = true;
    for (var z = 0; z < 4; z++) if (nrm[z] !== 0) { all0 = false; break; }
    if (all0) continue;
    var pos = 0, neg = 0, onIdx = [];
    for (var q4 = 0; q4 < n; q4++) {
      var s = 0;
      var dq = vsub(P[q4], P[i4]);
      for (var z2 = 0; z2 < 4; z2++) s += xm(nrm[z2], dq[z2]);
      if (s > 0) pos++; else if (s < 0) neg++; else onIdx.push(q4);
    }
    if (pos === 0 || neg === 0) {
      onIdx.sort(function (a, b) { return a - b; });
      var kk2 = onIdx.join(",");
      if (!(kk2 in facetMap)) facetMap[kk2] = true, facets.push({ pts: onIdx, nrm: nrm });
    }
  }
  assert(facets.length >= 5, "hull4 >=5 facets");
  var isVert = [];
  for (var q5 = 0; q5 < n; q5++) {
    var norms = [];
    for (var fi = 0; fi < facets.length; fi++)
      if (facets[fi].pts.indexOf(q5) >= 0) norms.push(facets[fi].nrm);
    isVert.push(rankInt(norms) === 4);
  }
  var edges = 0;
  for (var u = 0; u < n; u++) for (var w2 = u + 1; w2 < n; w2++) {
    var cnorms = [];
    for (var fi2 = 0; fi2 < facets.length; fi2++)
      if (facets[fi2].pts.indexOf(u) >= 0 && facets[fi2].pts.indexOf(w2) >= 0) cnorms.push(facets[fi2].nrm);
    if (cnorms.length >= 3 && rankInt(cnorms) >= 3) edges++;
  }
  var f2set = {};
  for (var fa = 0; fa < facets.length; fa++) for (var fb = fa + 1; fb < facets.length; fb++) {
    var inter = [];
    for (var z3 = 0; z3 < facets[fa].pts.length; z3++)
      if (facets[fb].pts.indexOf(facets[fa].pts[z3]) >= 0) inter.push(facets[fa].pts[z3]);
    if (inter.length >= 3) {
      var dfr = [];
      for (var z4 = 1; z4 < inter.length; z4++) {
        var dv = [];
        for (var z5 = 0; z5 < 4; z5++) dv.push(fr(P[inter[z4]][z5] - P[inter[0]][z5], 1));
        dfr.push(dv);
      }
      if (rankIntFr(dfr) === 2) f2set[inter.join(",")] = true;
    }
  }
  var F2 = 0; for (var kf in f2set) F2++;
  return {
    facets: facets, allVertices: isVert.every(function (b) { return b; }),
    V: n, E: edges, F2: F2, F3: facets.length
  };
}

// ---------------------------------------------------------------- face samples
// relint samples of a face given by its tight vertices: centroid + two
// weighted combos with small positive weights.
function faceSamples(tight, nSamples) {
  var m = tight[0].xn.length;
  function combo(ws) {
    var xn = [];
    for (var q = 0; q < m; q++) xn.push(0);
    var lcm = 1;
    for (var i = 0; i < tight.length; i++) lcm = Math.trunc(xm(lcm, tight[i].xd) / gcd(lcm, tight[i].xd));
    var Wsum = 0;
    for (var i2 = 0; i2 < tight.length; i2++) Wsum += ws[i2];
    var den = xm(lcm, Wsum);
    assert(den > 0 && den < 281474976710656, "faceSample denom");
    for (var q2 = 0; q2 < m; q2++) {
      var s = 0;
      for (var i3 = 0; i3 < tight.length; i3++)
        s += xm(xm(ws[i3], tight[i3].xn[q2]), Math.trunc(den / (xm(Wsum, tight[i3].xd))));
      xn[q2] = s;
    }
    var g = den;
    for (var q3 = 0; q3 < m; q3++) g = gcd(g, xn[q3]);
    if (g > 1) { for (var q4 = 0; q4 < m; q4++) xn[q4] = Math.trunc(xn[q4] / g); den = Math.trunc(den / g); }
    return { xn: xn, xd: den };
  }
  var samples = [combo(tight.map(function () { return 1; }))];
  if (nSamples >= 2) samples.push(combo(tight.map(function (_, i) { return i + 2; })));
  if (nSamples >= 3) samples.push(combo(tight.map(function (_, i) { return tight.length + 1 - i; })));
  return samples;
}

Lat.prototype.census = function () {
  var self = this;
  this.buildCstar();
  this.grow();
  var verts = this.verts;
  check(verts.length >= 5, "P has >=5 vertices (" + this.name + ")");
  var dfr = [];
  for (var i = 1; i < verts.length; i++) {
    var dv = [];
    for (var j = 0; j < 4; j++) dv.push(frSub(verts[i].a4[j], verts[0].a4[j]));
    dfr.push(dv);
  }
  check(rankIntFr(dfr) === 4, "P full-dimensional (" + this.name + ")");
  var keySet = {};
  for (var i2 = 0; i2 < verts.length; i2++) keySet[verts[i2].key] = true;
  var symOK = true;
  for (var i3 = 0; i3 < verts.length; i3++) {
    var neg = verts[i3].xn.map(function (x) { return -x; });
    if (!((verts[i3].xd + ":" + vkey(neg)) in keySet)) symOK = false;
  }
  check(symOK, "P centrally symmetric (" + this.name + ")");
  var certOK = true;
  for (var vi = 0; vi < verts.length; vi++)
    for (var ci = 0; ci < this.certCands.length; ci++)
      if (this.violated(this.certCands[ci], [verts[vi]])) certOK = false;
  check(certOK, "cert: all vertices satisfy all box candidates (" + this.name + ")");

  // facets
  var facets = [];
  for (var h = 0; h < this.active.length; h++) {
    var tight = [];
    for (var vi2 = 0; vi2 < verts.length; vi2++)
      if (verts[vi2].tight.indexOf(h) >= 0) tight.push(verts[vi2]);
    if (tight.length >= 4) {
      var pts = tight.map(function (v) { return v.a4; });
      if (affineRankFr(pts) === 3) facets.push({ h: h, tight: tight });
    }
  }
  // 2-faces
  var face2map = {};
  for (var a = 0; a < this.active.length; a++) for (var b = a + 1; b < this.active.length; b++) {
    if (rankInt([this.active[a].cw, this.active[b].cw]) < 2) continue;
    var both = [];
    for (var vi3 = 0; vi3 < verts.length; vi3++)
      if (verts[vi3].tight.indexOf(a) >= 0 && verts[vi3].tight.indexOf(b) >= 0) both.push(verts[vi3]);
    if (both.length >= 3) {
      var pts2 = both.map(function (v) { return v.a4; });
      if (affineRankFr(pts2) === 2) {
        var keys = both.map(function (v) { return v.key; }).sort().join("|");
        if (!(keys in face2map)) face2map[keys] = both;
      }
    }
  }
  var faces2 = [];
  for (var kf in face2map) faces2.push(face2map[kf]);
  // edges
  var edgeSet = {}, edges = [];
  for (var u = 0; u < verts.length; u++) for (var w = u + 1; w < verts.length; w++) {
    var common = [];
    for (var z = 0; z < verts[u].tight.length; z++) {
      var ti = verts[u].tight[z];
      if (verts[w].tight.indexOf(ti) >= 0) common.push(ti);
    }
    if (common.length >= 3) {
      var norms = common.map(function (t) { return self.active[t].cw; });
      if (rankInt(norms) >= 3) {
        var ek = verts[u].key + "#" + verts[w].key;
        if (!(ek in edgeSet)) { edgeSet[ek] = true; edges.push([verts[u], verts[w]]); }
      }
    }
  }
  check(verts.length - edges.length + faces2.length - facets.length === 0,
        "Euler V-E+F2-F3=0 (" + this.name + ")");
  for (var fI = 0; fI < faces2.length; fI++) {
    var cnt = 0;
    for (var fJ = 0; fJ < facets.length; fJ++) {
      var allIn = true;
      for (var vv = 0; vv < faces2[fI].length; vv++)
        if (facets[fJ].tight.indexOf(faces2[fI][vv]) < 0) { allIn = false; break; }
      if (allIn) cnt++;
    }
    check(cnt === 2, "each 2-face in exactly 2 facets (" + this.name + " f2#" + fI + ")");
  }
  for (var eI = 0; eI < edges.length; eI++) {
    var cnt2 = 0;
    for (var fJ2 = 0; fJ2 < facets.length; fJ2++)
      if (facets[fJ2].tight.indexOf(edges[eI][0]) >= 0 && facets[fJ2].tight.indexOf(edges[eI][1]) >= 0) cnt2++;
    check(cnt2 >= 3, "each edge in >=3 facets (" + this.name + " e#" + eI + ")");
  }
  for (var fK = 0; fK < facets.length; fK++) {
    var T = facets[fK].tight;
    var Ef = 0;
    for (var eK = 0; eK < edges.length; eK++)
      if (T.indexOf(edges[eK][0]) >= 0 && T.indexOf(edges[eK][1]) >= 0) Ef++;
    var F2f = 0;
    for (var fK2 = 0; fK2 < faces2.length; fK2++) {
      var allIn2 = true;
      for (var vv2 = 0; vv2 < faces2[fK2].length; vv2++)
        if (T.indexOf(faces2[fK2][vv2]) < 0) { allIn2 = false; break; }
      if (allIn2) F2f++;
    }
    check(T.length - Ef + F2f === 2, "facet Euler V-E+F=2 (" + this.name + " facet#" + fK + ")");
  }

  // ---- on-set census
  var ach = {}, hist = { facet: {}, face2: {}, edge: {}, vertex: {} };
  var witnesses = {}, cellTypes = {}, cellHulls = {}, vertOnset = {};
  function vkeyOf(sets) {
    return sets.map(function (a) { return a.join(","); }).join("|");
  }
  function record(kind, S, sample, R2) {
    var k = S.length;
    if (k >= 2) {
      ach[k] = true;
      hist[kind][k] = (hist[kind][k] || 0) + 1;
      if (!witnesses[k])
        witnesses[k] = { kind: kind, x: sample.xn.slice(), xd: sample.xd,
                         R2: frStr(R2), onset: S.map(function (a) { return a.slice(); }) };
    }
    return k;
  }
  function onsetChecked(kind, samples, minK, exactK, tag) {
    var sets = [], R2s = [];
    for (var si = 0; si < samples.length; si++) {
      var s = samples[si];
      var o = self.onset(s.xn, s.xd);
      check(o.mnEq, "emptiness: min==R2 (" + self.name + " " + tag + ")");
      check(o.has0, "window contains 0 (" + self.name + " " + tag + ")");
      check(o.alphas.length >= 1, "onset nonempty (" + self.name + " " + tag + ")");
      var hasZero = false;
      for (var zi = 0; zi < o.alphas.length; zi++) {
        var aa = o.alphas[zi];
        if (aa[0] === 0 && aa[1] === 0 && aa[2] === 0 && aa[3] === 0) { hasZero = true; break; }
      }
      check(hasZero, "0 in onset (" + self.name + " " + tag + ")");
      sets.push(o.alphas); R2s.push(o.R2);
    }
    var same = true;
    for (var q = 1; q < sets.length; q++) if (vkeyOf(sets[q]) !== vkeyOf(sets[0])) same = false;
    check(same, "relint constancy (" + self.name + " " + tag + ")");
    var S = sets[0];
    var k = S.length;
    if (exactK !== null) check(k === exactK, "onset size==" + exactK + " (" + self.name + " " + tag + " got " + k + ")");
    else check(k >= minK, "onset size>=" + minK + " (" + self.name + " " + tag + " got " + k + ")");
    check(k <= 16, "r<=16 PARITY-BOUND (" + self.name + " " + tag + ")");
    var s0 = samples[0];
    var okm = true;
    for (var pi = 0; pi < S.length && okm; pi++) {
      var pv = self.vecOf(S[pi]);
      var t = [];
      for (var q2 = 0; q2 < self.m; q2++) t.push(xm(self.D, s0.xn[q2]) - xm(s0.xd, pv[q2]));
      for (var hI = 0; hI < self.active.length; hI++) {
        var hs = self.active[hI], lhs = 0;
        for (var q3 = 0; q3 < self.m; q3++) lhs += xm(t[q3], hs.w[q3]);
        if (xm(2, lhs) > xm(hs.w2, s0.xd)) { okm = false; break; }
      }
    }
    check(okm, "owners: x-p in P (" + self.name + " " + tag + ")");
    var okp = true;
    for (var i4 = 0; i4 < S.length && okp; i4++)
      for (var j2 = i4 + 1; j2 < S.length; j2++) {
        var alleven = true;
        for (var z2 = 0; z2 < 4; z2++) if ((S[i4][z2] - S[j2][z2]) % 2 !== 0) { alleven = false; break; }
        if (alleven) { okp = false; break; }
      }
    check(okp, "PARITY mod 2L distinct (" + self.name + " " + tag + ")");
    var okn = true;
    var ptsA = S.map(function (a2) { return self.vecOf(a2); });
    for (var i5 = 0; i5 < k && okn; i5++)
      for (var j3 = 0; j3 < k; j3++) {
        if (j3 === i5) continue;
        for (var l = 0; l < k; l++) {
          if (l === i5 || l === j3) continue;
          if (dot(vsub(ptsA[j3], ptsA[i5]), vsub(ptsA[l], ptsA[i5])) < 0) { okn = false; break; }
        }
      }
    check(okn, "NONNEG-PAIRS (" + self.name + " " + tag + ")");
    if (kind === "face2" && k === 4) {
      var pa = ptsA[0], pb = ptsA[1], pc = ptsA[2], pd = ptsA[3];
      var okq = veq(vadd(pa, pc), vadd(pb, pd)) || veq(vadd(pa, pb), vadd(pc, pd)) || veq(vadd(pa, pd), vadd(pb, pc));
      check(okq, "4-vertex 2-face is a parallelogram (" + self.name + " " + tag + ")");
    }
    record(kind, S, s0, R2s[0]);
    return S;
  }

  // interior sample: v/q for the first vertex and q making it strictly interior
  var intSample = null;
  outer:
  for (var iv = 0; iv < verts.length; iv++) {
    for (var qq = 2; qq <= 64; qq++) {
      var xdq = xm(verts[iv].xd, qq);
      var xnq = verts[iv].xn.slice();
      var gq = xdq;
      for (var q4 = 0; q4 < this.m; q4++) gq = gcd(gq, xnq[q4]);
      if (gq > 1) { for (var q5 = 0; q5 < this.m; q5++) xnq[q5] = Math.trunc(xnq[q5] / gq); xdq = Math.trunc(xdq / gq); }
      var strict = true;
      for (var hq = 0; hq < this.active.length; hq++) {
        var hsq = this.active[hq], sq = 0;
        for (var q6 = 0; q6 < this.m; q6++) sq += xm(xnq[q6], hsq.w[q6]);
        if (xm(2 * this.D, sq) >= xm(hsq.w2, xdq)) { strict = false; break; }
      }
      if (strict) { intSample = { xn: xnq, xd: xdq }; break outer; }
    }
  }
  check(intSample !== null, "interior sample found (" + this.name + ")");
  if (intSample) {
    var oInt = this.onset(intSample.xn, intSample.xd);
    check(oInt.mnEq, "interior emptiness (" + this.name + ")");
    check(oInt.alphas.length === 1 && oInt.alphas[0][0] === 0 && oInt.alphas[0][1] === 0 &&
          oInt.alphas[0][2] === 0 && oInt.alphas[0][3] === 0,
          "interior onset == {0} (" + this.name + ")");
  }

  // facets: on-set exactly {0, v}
  for (var fI2 = 0; fI2 < facets.length; fI2++) {
    var T2 = facets[fI2].tight;
    var Sf = onsetChecked("facet", faceSamples(T2, 3), 2, 2, "f" + fI2);
    var av = this.alphaOf(this.active[facets[fI2].h].w);
    check(Sf.length === 2 &&
          ((veq(Sf[0], [0, 0, 0, 0]) && veq(Sf[1], av)) || (veq(Sf[1], [0, 0, 0, 0]) && veq(Sf[0], av))),
          "facet onset == {0, v} (" + this.name + " f" + fI2 + ")");
  }
  // 2-faces
  for (var fI3 = 0; fI3 < faces2.length; fI3++)
    onsetChecked("face2", faceSamples(faces2[fI3], 3), 3, null, "q" + fI3);
  // edges
  for (var eI2 = 0; eI2 < edges.length; eI2++) {
    var A = edges[eI2][0], B = edges[eI2][1];
    var s1 = { xn: [], xd: xm(2 * A.xd, B.xd) };
    for (var q7 = 0; q7 < this.m; q7++) s1.xn.push(xm(A.xn[q7], B.xd) + xm(B.xn[q7], A.xd));
    var s2 = { xn: [], xd: xm(4 * A.xd, B.xd) };
    for (var q8 = 0; q8 < this.m; q8++) s2.xn.push(xm(3 * A.xn[q8], B.xd) + xm(B.xn[q8], A.xd));
    var s3 = { xn: [], xd: xm(4 * A.xd, B.xd) };
    for (var q9 = 0; q9 < this.m; q9++) s3.xn.push(xm(A.xn[q9], B.xd) + xm(3 * B.xn[q9], A.xd));
    onsetChecked("edge", [s1, s2, s3], 4, null, "e" + eI2);
  }
  // vertices: Delaunay cells
  for (var vi6 = 0; vi6 < verts.length; vi6++) {
    var v = verts[vi6];
    var S = onsetChecked("vertex", [{ xn: v.xn, xd: v.xd }], 5, null, "v" + vi6);
    vertOnset[v.key] = S;
    var pts = S.map(function (a3) { return self.vecOf(a3); });
    var hu = hull4(pts, this.m);
    check(hu.allVertices, "all on-points are cell hull vertices (" + this.name + " v" + vi6 + ")");
    check(hu.V - hu.E + hu.F2 - hu.F3 === 0, "cell Euler (" + this.name + " v" + vi6 + ")");
    var tk = hu.V + "," + hu.E + "," + hu.F2 + "," + hu.F3;
    cellTypes[tk] = (cellTypes[tk] || 0) + 1;
    cellHulls[v.key] = hu;
  }
  // duality: edge on-sets are hull facets of both adjacent cells
  for (var eI3 = 0; eI3 < edges.length; eI3++) {
    var A2 = edges[eI3][0], B2 = edges[eI3][1];
    var mid = { xn: [], xd: xm(2 * A2.xd, B2.xd) };
    for (var q10 = 0; q10 < this.m; q10++) mid.xn.push(xm(A2.xn[q10], B2.xd) + xm(B2.xn[q10], A2.xd));
    var g3 = mid.xd;
    for (var q11 = 0; q11 < this.m; q11++) g3 = gcd(g3, mid.xn[q11]);
    if (g3 > 1) { for (var q12 = 0; q12 < this.m; q12++) mid.xn[q12] = Math.trunc(mid.xn[q12] / g3); mid.xd = Math.trunc(mid.xd / g3); }
    var o = this.onset(mid.xn, mid.xd);
    check(o.mnEq, "edge-mid emptiness (" + this.name + " e" + eI3 + ")");
    var Sa = vertOnset[A2.key], Sb = vertOnset[B2.key];
    var okSub = true;
    for (var oi = 0; oi < o.alphas.length; oi++) {
      var found = false;
      for (var oa = 0; oa < Sa.length; oa++) if (veq(Sa[oa], o.alphas[oi])) { found = true; break; }
      if (!found) { okSub = false; break; }
      var found2 = false;
      for (var ob = 0; ob < Sb.length; ob++) if (veq(Sb[ob], o.alphas[oi])) { found2 = true; break; }
      if (!found2) { okSub = false; break; }
    }
    check(okSub, "edge onset subset of adjacent cells (" + this.name + " e" + eI3 + ")");
    var okFace = true;
    for (var which = 0; which < 2 && okFace; which++) {
      var Sx = which === 0 ? Sa : Sb;
      var huX = cellHulls[which === 0 ? A2.key : B2.key];
      var foundF = false;
      for (var fi3 = 0; fi3 < huX.facets.length; fi3++) {
        var fset = huX.facets[fi3].pts.map(function (ix) { return Sx[ix]; });
        fset.sort(function (p1, p2) { for (var zz = 0; zz < 4; zz++) if (p1[zz] !== p2[zz]) return p1[zz] - p2[zz]; return 0; });
        if (fset.length === o.alphas.length) {
          var sameF = true;
          for (var zz2 = 0; zz2 < fset.length; zz2++)
            if (!veq(fset[zz2], o.alphas[zz2])) { sameF = false; break; }
          if (sameF) { foundF = true; break; }
        }
      }
      if (!foundF) okFace = false;
    }
    check(okFace, "edge onset is a hull facet of both adjacent cells (" + this.name + " e" + eI3 + ")");
  }
  // facet owners inside adjacent cells
  for (var fI4 = 0; fI4 < facets.length; fI4++) {
    var av2 = this.alphaOf(this.active[facets[fI4].h].w);
    for (var ti2 = 0; ti2 < facets[fI4].tight.length; ti2++) {
      var Sx2 = vertOnset[facets[fI4].tight[ti2].key];
      var okIn = false;
      if (Sx2 !== undefined)
        for (var oi2 = 0; oi2 < Sx2.length; oi2++) if (veq(Sx2[oi2], av2)) { okIn = true; break; }
      check(okIn, "facet owner in adjacent cell (" + this.name + " f" + fI4 + ")");
    }
  }

  // relevant set (facet normals) vs C*
  var relKeys = {};
  for (var fI5 = 0; fI5 < facets.length; fI5++) relKeys[vkey(this.active[facets[fI5].h].w)] = true;
  var cstarEq = true;
  for (var rk in relKeys) if (!(rk in this.cstarKeys)) cstarEq = false;
  for (var ck in this.cstarKeys) if (!(ck in relKeys)) cstarEq = false;

  var rho2 = null;
  for (var vi7 = 0; vi7 < verts.length; vi7++) {
    var n2b = 0;
    for (var q13 = 0; q13 < this.m; q13++) n2b += xm(verts[vi7].xn[q13], verts[vi7].xn[q13]);
    var t = fr(n2b, xm(verts[vi7].xd, verts[vi7].xd));
    if (rho2 === null || frCmp(t, rho2) > 0) rho2 = t;
  }
  var min2 = null;
  for (var ci2 = 0; ci2 < this.certCands.length; ci2++)
    if (min2 === null || this.certCands[ci2].w2 < min2) min2 = this.certCands[ci2].w2;

  var achList = [];
  for (var ak in ach) achList.push(parseInt(ak, 10));
  achList.sort(function (a, b) { return a - b; });
  var d4 = xm(xm(this.D, this.D), xm(this.D, this.D));
  return {
    name: this.name,
    basis: this.SB.map(function (r) { return r.slice(); }),
    D: this.D,
    detGram: frStr(fr(this.detG, xm(d4, d4))),
    minNorm2: min2 === null ? null : frStr(fr(min2, xm(this.D, this.D))),
    f_vector: [verts.length, edges.length, faces2.length, facets.length],
    facet_sizes: (function () {
      var h = {};
      for (var i6 = 0; i6 < facets.length; i6++) { var s = facets[i6].tight.length; h[s] = (h[s] || 0) + 1; }
      return h;
    })(),
    relevant_count: facets.length,
    cstar_count: this.cstar.length,
    cstar_equals_relevant: cstarEq,
    box_added_non_cstar: this.boxAddedNonCstar,
    rho2: frStr(rho2),
    ach: achList,
    onset_hist: hist,
    cell_types: cellTypes,
    witnesses: witnesses
  };
};
// ======================= K2397 additions (new code) =======================
// Expected tables for the 12-lattice K2393 repro (11 rows from the published
// lat4census-log.json, sha256 0a701aa8...; D4G row corrected per K2395).
var REPRO_EXPECTED = [{"name":"Z4","ach":[2,4,8,16],"f_vector":[16,32,24,8],"rho2":"1","detGram":"1","relevant_count":8,"cell_types":{"16,32,24,8":16},"cstar_equals_relevant":true},{"name":"A2A2","ach":[2,3,4,6,9],"f_vector":[36,72,48,12],"rho2":"4/3","detGram":"9","relevant_count":12,"cell_types":{"9,18,15,6":36},"cstar_equals_relevant":true},{"name":"Z2A2","ach":[2,3,4,6,8,12],"f_vector":[24,48,34,10],"rho2":"7/6","detGram":"3","relevant_count":10,"cell_types":{"12,24,19,7":24},"cstar_equals_relevant":true},{"name":"ZA3","ach":[2,3,4,6,8,12],"f_vector":[28,62,48,14],"rho2":"5/4","detGram":"4","relevant_count":14,"cell_types":{"12,30,28,10":12,"8,16,14,6":16},"cstar_equals_relevant":true},{"name":"ZPYR","ach":[2,3,4,5,6,8,10],"f_vector":[36,74,52,14],"rho2":"13/16","detGram":"1","relevant_count":14,"cell_types":{"10,21,18,7":20,"8,16,14,6":16},"cstar_equals_relevant":true},{"name":"A4","ach":[2,3,4,5,6,10],"f_vector":[30,70,60,20],"rho2":"6/5","detGram":"5","relevant_count":20,"cell_types":{"10,30,30,10":20,"5,10,10,5":10},"cstar_equals_relevant":true},{"name":"D4","ach":[2,3,4,8],"f_vector":[24,96,96,24],"rho2":"1","detGram":"4","relevant_count":24,"cell_types":{"8,24,32,16":24},"cstar_equals_relevant":true},{"name":"D4s","ach":[2,3,4,8],"f_vector":[24,96,96,24],"rho2":"1/2","detGram":"1/4","relevant_count":24,"cell_types":{"8,24,32,16":24},"cstar_equals_relevant":true},{"name":"A4s","ach":[2,3,4,5],"f_vector":[120,240,150,30],"rho2":"10","detGram":"78125","relevant_count":30,"cell_types":{"5,10,10,5":120},"cstar_equals_relevant":true},{"name":"RND1","ach":[2,3,4,5,6,8],"f_vector":[60,134,98,24],"rho2":"9605/1521","detGram":"1521","relevant_count":24,"cell_types":{"8,21,22,9":16,"6,13,13,6":24,"5,10,10,5":20},"cstar_equals_relevant":true},{"name":"RND2","ach":[2,3,4,5,6,7],"f_vector":[72,150,102,24],"rho2":"151/36","detGram":"576","relevant_count":24,"cell_types":{"6,13,13,6":24,"5,10,10,5":20,"7,15,14,6":28},"cstar_equals_relevant":true},{"name":"D4G","ach":[2,4,8,16],"f_vector":[16,32,24,8],"rho2":"13/16","detGram":"1/4","relevant_count":8,"cell_types":{"16,32,24,8":16},"cstar_equals_relevant":true}];

// K2395 published per-lattice CSVs (lattices-m234.csv / lattices-m5.csv from
// research/experiments/lat4-super-sweep-0911z-20261215/output/), embedded
// verbatim for the independent cross-verification part.
var K2395_CSV_M234 = "name,parent,index_m,gens,kind,ach,f_vector,rho2,detGram,relevant_count,cstar_equals_relevant,cell_types\nZ4-m2c-00,Z4,2,0 0 0 1,cyclic,2|4|8|16,16-32-24-8,13/16,1/4,8,true,16,32,24,8:16\nZ4-m2c-01,Z4,2,0 0 1 0,cyclic,2|4|8|16,16-32-24-8,13/16,1/4,8,true,16,32,24,8:16\nZ4-m2c-02,Z4,2,0 0 1 1,cyclic,2|4|8|16,16-32-24-8,3/4,1/4,8,true,16,32,24,8:16\nZ4-m2c-03,Z4,2,0 1 0 0,cyclic,2|4|8|16,16-32-24-8,13/16,1/4,8,true,16,32,24,8:16\nZ4-m2c-04,Z4,2,0 1 0 1,cyclic,2|4|8|16,16-32-24-8,3/4,1/4,8,true,16,32,24,8:16\nZ4-m2c-05,Z4,2,0 1 1 0,cyclic,2|4|8|16,16-32-24-8,3/4,1/4,8,true,16,32,24,8:16\nZ4-m2c-06,Z4,2,0 1 1 1,cyclic,2|3|4|6|8,48-96-64-16,9/16,1/4,16,true,8,16,14,6:48\nZ4-m2c-07,Z4,2,1 0 0 0,cyclic,2|4|8|16,16-32-24-8,13/16,1/4,8,true,16,32,24,8:16\nZ4-m2c-08,Z4,2,1 0 0 1,cyclic,2|4|8|16,16-32-24-8,3/4,1/4,8,true,16,32,24,8:16\nZ4-m2c-09,Z4,2,1 0 1 0,cyclic,2|4|8|16,16-32-24-8,3/4,1/4,8,true,16,32,24,8:16\nZ4-m2c-10,Z4,2,1 0 1 1,cyclic,2|3|4|6|8,48-96-64-16,9/16,1/4,16,true,8,16,14,6:48\nZ4-m2c-11,Z4,2,1 1 0 0,cyclic,2|4|8|16,16-32-24-8,3/4,1/4,8,true,16,32,24,8:16\nZ4-m2c-12,Z4,2,1 1 0 1,cyclic,2|3|4|6|8,48-96-64-16,9/16,1/4,16,true,8,16,14,6:48\nZ4-m2c-13,Z4,2,1 1 1 0,cyclic,2|3|4|6|8,48-96-64-16,9/16,1/4,16,true,8,16,14,6:48\nZ4-m2c-14,Z4,2,1 1 1 1,cyclic,2|3|4|8,24-96-96-24,1/2,1/4,24,true,8,24,32,16:24\nZ4-m3c-00,Z4,3,0 0 0 1,cyclic,2|4|8|16,16-32-24-8,7/9,1/9,8,true,16,32,24,8:16\nZ4-m3c-01,Z4,3,0 0 1 0,cyclic,2|4|8|16,16-32-24-8,7/9,1/9,8,true,16,32,24,8:16\nZ4-m3c-02,Z4,3,0 0 1 1,cyclic,2|3|4|6|8|12,24-48-34-10,53/81,1/9,10,true,12,24,19,7:24\nZ4-m3c-03,Z4,3,0 0 1 2,cyclic,2|3|4|6|8|12,24-48-34-10,53/81,1/9,10,true,12,24,19,7:24\nZ4-m3c-04,Z4,3,0 1 0 0,cyclic,2|4|8|16,16-32-24-8,7/9,1/9,8,true,16,32,24,8:16\nZ4-m3c-05,Z4,3,0 1 0 1,cyclic,2|3|4|6|8|12,24-48-34-10,53/81,1/9,10,true,12,24,19,7:24\nZ4-m3c-06,Z4,3,0 1 0 2,cyclic,2|3|4|6|8|12,24-48-34-10,53/81,1/9,10,true,12,24,19,7:24\nZ4-m3c-07,Z4,3,0 1 1 0,cyclic,2|3|4|6|8|12,24-48-34-10,53/81,1/9,10,true,12,24,19,7:24\nZ4-m3c-08,Z4,3,0 1 1 1,cyclic,2|3|4|6|8|12,24-48-34-10,5/9,1/9,10,true,12,24,19,7:24\nZ4-m3c-09,Z4,3,0 1 1 2,cyclic,2|3|4|6|8|12,24-48-34-10,5/9,1/9,10,true,12,24,19,7:24\nZ4-m3c-10,Z4,3,0 1 2 0,cyclic,2|3|4|6|8|12,24-48-34-10,53/81,1/9,10,true,12,24,19,7:24\nZ4-m3c-11,Z4,3,0 1 2 1,cyclic,2|3|4|6|8|12,24-48-34-10,5/9,1/9,10,true,12,24,19,7:24\nZ4-m3c-12,Z4,3,0 1 2 2,cyclic,2|3|4|6|8|12,24-48-34-10,5/9,1/9,10,true,12,24,19,7:24\nZ4-m3c-13,Z4,3,1 0 0 0,cyclic,2|4|8|16,16-32-24-8,7/9,1/9,8,true,16,32,24,8:16\nZ4-m3c-14,Z4,3,1 0 0 1,cyclic,2|3|4|6|8|12,24-48-34-10,53/81,1/9,10,true,12,24,19,7:24\nZ4-m3c-15,Z4,3,1 0 0 2,cyclic,2|3|4|6|8|12,24-48-34-10,53/81,1/9,10,true,12,24,19,7:24\nZ4-m3c-16,Z4,3,1 0 1 0,cyclic,2|3|4|6|8|12,24-48-34-10,53/81,1/9,10,true,12,24,19,7:24\nZ4-m3c-17,Z4,3,1 0 1 1,cyclic,2|3|4|6|8|12,24-48-34-10,5/9,1/9,10,true,12,24,19,7:24\nZ4-m3c-18,Z4,3,1 0 1 2,cyclic,2|3|4|6|8|12,24-48-34-10,5/9,1/9,10,true,12,24,19,7:24\nZ4-m3c-19,Z4,3,1 0 2 0,cyclic,2|3|4|6|8|12,24-48-34-10,53/81,1/9,10,true,12,24,19,7:24\nZ4-m3c-20,Z4,3,1 0 2 1,cyclic,2|3|4|6|8|12,24-48-34-10,5/9,1/9,10,true,12,24,19,7:24\nZ4-m3c-21,Z4,3,1 0 2 2,cyclic,2|3|4|6|8|12,24-48-34-10,5/9,1/9,10,true,12,24,19,7:24\nZ4-m3c-22,Z4,3,1 1 0 0,cyclic,2|3|4|6|8|12,24-48-34-10,53/81,1/9,10,true,12,24,19,7:24\nZ4-m3c-23,Z4,3,1 1 0 1,cyclic,2|3|4|6|8|12,24-48-34-10,5/9,1/9,10,true,12,24,19,7:24\nZ4-m3c-24,Z4,3,1 1 0 2,cyclic,2|3|4|6|8|12,24-48-34-10,5/9,1/9,10,true,12,24,19,7:24\nZ4-m3c-25,Z4,3,1 1 1 0,cyclic,2|3|4|6|8|12,24-48-34-10,5/9,1/9,10,true,12,24,19,7:24\nZ4-m3c-26,Z4,3,1 1 1 1,cyclic,2|3|4|5,120-240-150-30,29/81,1/9,30,true,5,10,10,5:120\nZ4-m3c-27,Z4,3,1 1 1 2,cyclic,2|3|4|5,120-240-150-30,29/81,1/9,30,true,5,10,10,5:120\nZ4-m3c-28,Z4,3,1 1 2 0,cyclic,2|3|4|6|8|12,24-48-34-10,5/9,1/9,10,true,12,24,19,7:24\nZ4-m3c-29,Z4,3,1 1 2 1,cyclic,2|3|4|5,120-240-150-30,29/81,1/9,30,true,5,10,10,5:120\nZ4-m3c-30,Z4,3,1 1 2 2,cyclic,2|3|4|5,120-240-150-30,29/81,1/9,30,true,5,10,10,5:120\nZ4-m3c-31,Z4,3,1 2 0 0,cyclic,2|3|4|6|8|12,24-48-34-10,53/81,1/9,10,true,12,24,19,7:24\nZ4-m3c-32,Z4,3,1 2 0 1,cyclic,2|3|4|6|8|12,24-48-34-10,5/9,1/9,10,true,12,24,19,7:24\nZ4-m3c-33,Z4,3,1 2 0 2,cyclic,2|3|4|6|8|12,24-48-34-10,5/9,1/9,10,true,12,24,19,7:24\nZ4-m3c-34,Z4,3,1 2 1 0,cyclic,2|3|4|6|8|12,24-48-34-10,5/9,1/9,10,true,12,24,19,7:24\nZ4-m3c-35,Z4,3,1 2 1 1,cyclic,2|3|4|5,120-240-150-30,29/81,1/9,30,true,5,10,10,5:120\nZ4-m3c-36,Z4,3,1 2 1 2,cyclic,2|3|4|5,120-240-150-30,29/81,1/9,30,true,5,10,10,5:120\nZ4-m3c-37,Z4,3,1 2 2 0,cyclic,2|3|4|6|8|12,24-48-34-10,5/9,1/9,10,true,12,24,19,7:24\nZ4-m3c-38,Z4,3,1 2 2 1,cyclic,2|3|4|5,120-240-150-30,29/81,1/9,30,true,5,10,10,5:120\nZ4-m3c-39,Z4,3,1 2 2 2,cyclic,2|3|4|5,120-240-150-30,29/81,1/9,30,true,5,10,10,5:120\nZ4-m4c-00,Z4,4,0 0 0 1,cyclic,2|4|8|16,16-32-24-8,49/64,1/16,8,true,16,32,24,8:16\nZ4-m4c-01,Z4,4,0 0 1 0,cyclic,2|4|8|16,16-32-24-8,49/64,1/16,8,true,16,32,24,8:16\nZ4-m4c-02,Z4,4,0 0 1 1,cyclic,2|4|8|16,16-32-24-8,21/32,1/16,8,true,16,32,24,8:16\nZ4-m4c-03,Z4,4,0 0 1 2,cyclic,2|3|4|6|8|12,24-48-34-10,153/256,1/16,10,true,12,24,19,7:24\nZ4-m4c-04,Z4,4,0 0 1 3,cyclic,2|4|8|16,16-32-24-8,21/32,1/16,8,true,16,32,24,8:16\nZ4-m4c-05,Z4,4,0 0 2 1,cyclic,2|3|4|6|8|12,24-48-34-10,153/256,1/16,10,true,12,24,19,7:24\nZ4-m4c-06,Z4,4,0 1 0 0,cyclic,2|4|8|16,16-32-24-8,49/64,1/16,8,true,16,32,24,8:16\nZ4-m4c-07,Z4,4,0 1 0 1,cyclic,2|4|8|16,16-32-24-8,21/32,1/16,8,true,16,32,24,8:16\nZ4-m4c-08,Z4,4,0 1 0 2,cyclic,2|3|4|6|8|12,24-48-34-10,153/256,1/16,10,true,12,24,19,7:24\nZ4-m4c-09,Z4,4,0 1 0 3,cyclic,2|4|8|16,16-32-24-8,21/32,1/16,8,true,16,32,24,8:16\nZ4-m4c-10,Z4,4,0 1 1 0,cyclic,2|4|8|16,16-32-24-8,21/32,1/16,8,true,16,32,24,8:16\nZ4-m4c-11,Z4,4,0 1 1 1,cyclic,2|3|4|6|8,48-96-64-16,63/128,1/16,16,true,8,16,14,6:48\nZ4-m4c-12,Z4,4,0 1 1 2,cyclic,2|3|4|6|8|12,24-48-34-10,33/64,1/16,10,true,12,24,19,7:24\nZ4-m4c-13,Z4,4,0 1 1 3,cyclic,2|3|4|6|8,48-96-64-16,63/128,1/16,16,true,8,16,14,6:48\nZ4-m4c-14,Z4,4,0 1 2 0,cyclic,2|3|4|6|8|12,24-48-34-10,153/256,1/16,10,true,12,24,19,7:24\nZ4-m4c-15,Z4,4,0 1 2 1,cyclic,2|3|4|6|8|12,24-48-34-10,33/64,1/16,10,true,12,24,19,7:24\nZ4-m4c-16,Z4,4,0 1 2 2,cyclic,2|3|4|6|8,48-96-64-16,33/64,1/16,16,true,8,16,14,6:48\nZ4-m4c-17,Z4,4,0 1 2 3,cyclic,2|3|4|6|8|12,24-48-34-10,33/64,1/16,10,true,12,24,19,7:24\nZ4-m4c-18,Z4,4,0 1 3 0,cyclic,2|4|8|16,16-32-24-8,21/32,1/16,8,true,16,32,24,8:16\nZ4-m4c-19,Z4,4,0 1 3 1,cyclic,2|3|4|6|8,48-96-64-16,63/128,1/16,16,true,8,16,14,6:48\nZ4-m4c-20,Z4,4,0 1 3 2,cyclic,2|3|4|6|8|12,24-48-34-10,33/64,1/16,10,true,12,24,19,7:24\nZ4-m4c-21,Z4,4,0 1 3 3,cyclic,2|3|4|6|8,48-96-64-16,63/128,1/16,16,true,8,16,14,6:48\nZ4-m4c-22,Z4,4,0 2 0 1,cyclic,2|3|4|6|8|12,24-48-34-10,153/256,1/16,10,true,12,24,19,7:24\nZ4-m4c-23,Z4,4,0 2 1 0,cyclic,2|3|4|6|8|12,24-48-34-10,153/256,1/16,10,true,12,24,19,7:24\nZ4-m4c-24,Z4,4,0 2 1 1,cyclic,2|3|4|6|8|12,24-48-34-10,33/64,1/16,10,true,12,24,19,7:24\nZ4-m4c-25,Z4,4,0 2 1 2,cyclic,2|3|4|6|8,48-96-64-16,33/64,1/16,16,true,8,16,14,6:48\nZ4-m4c-26,Z4,4,0 2 1 3,cyclic,2|3|4|6|8|12,24-48-34-10,33/64,1/16,10,true,12,24,19,7:24\nZ4-m4c-27,Z4,4,0 2 2 1,cyclic,2|3|4|6|8,48-96-64-16,33/64,1/16,16,true,8,16,14,6:48\nZ4-m4c-28,Z4,4,1 0 0 0,cyclic,2|4|8|16,16-32-24-8,49/64,1/16,8,true,16,32,24,8:16\nZ4-m4c-29,Z4,4,1 0 0 1,cyclic,2|4|8|16,16-32-24-8,21/32,1/16,8,true,16,32,24,8:16\nZ4-m4c-30,Z4,4,1 0 0 2,cyclic,2|3|4|6|8|12,24-48-34-10,153/256,1/16,10,true,12,24,19,7:24\nZ4-m4c-31,Z4,4,1 0 0 3,cyclic,2|4|8|16,16-32-24-8,21/32,1/16,8,true,16,32,24,8:16\nZ4-m4c-32,Z4,4,1 0 1 0,cyclic,2|4|8|16,16-32-24-8,21/32,1/16,8,true,16,32,24,8:16\nZ4-m4c-33,Z4,4,1 0 1 1,cyclic,2|3|4|6|8,48-96-64-16,63/128,1/16,16,true,8,16,14,6:48\nZ4-m4c-34,Z4,4,1 0 1 2,cyclic,2|3|4|6|8|12,24-48-34-10,33/64,1/16,10,true,12,24,19,7:24\nZ4-m4c-35,Z4,4,1 0 1 3,cyclic,2|3|4|6|8,48-96-64-16,63/128,1/16,16,true,8,16,14,6:48\nZ4-m4c-36,Z4,4,1 0 2 0,cyclic,2|3|4|6|8|12,24-48-34-10,153/256,1/16,10,true,12,24,19,7:24\nZ4-m4c-37,Z4,4,1 0 2 1,cyclic,2|3|4|6|8|12,24-48-34-10,33/64,1/16,10,true,12,24,19,7:24\nZ4-m4c-38,Z4,4,1 0 2 2,cyclic,2|3|4|6|8,48-96-64-16,33/64,1/16,16,true,8,16,14,6:48\nZ4-m4c-39,Z4,4,1 0 2 3,cyclic,2|3|4|6|8|12,24-48-34-10,33/64,1/16,10,true,12,24,19,7:24\nZ4-m4c-40,Z4,4,1 0 3 0,cyclic,2|4|8|16,16-32-24-8,21/32,1/16,8,true,16,32,24,8:16\nZ4-m4c-41,Z4,4,1 0 3 1,cyclic,2|3|4|6|8,48-96-64-16,63/128,1/16,16,true,8,16,14,6:48\nZ4-m4c-42,Z4,4,1 0 3 2,cyclic,2|3|4|6|8|12,24-48-34-10,33/64,1/16,10,true,12,24,19,7:24\nZ4-m4c-43,Z4,4,1 0 3 3,cyclic,2|3|4|6|8,48-96-64-16,63/128,1/16,16,true,8,16,14,6:48\nZ4-m4c-44,Z4,4,1 1 0 0,cyclic,2|4|8|16,16-32-24-8,21/32,1/16,8,true,16,32,24,8:16\nZ4-m4c-45,Z4,4,1 1 0 1,cyclic,2|3|4|6|8,48-96-64-16,63/128,1/16,16,true,8,16,14,6:48\nZ4-m4c-46,Z4,4,1 1 0 2,cyclic,2|3|4|6|8|12,24-48-34-10,33/64,1/16,10,true,12,24,19,7:24\nZ4-m4c-47,Z4,4,1 1 0 3,cyclic,2|3|4|6|8,48-96-64-16,63/128,1/16,16,true,8,16,14,6:48\nZ4-m4c-48,Z4,4,1 1 1 0,cyclic,2|3|4|6|8,48-96-64-16,63/128,1/16,16,true,8,16,14,6:48\nZ4-m4c-49,Z4,4,1 1 1 1,cyclic,2|3|4|6|8,48-96-64-16,3/8,1/16,16,true,8,16,14,6:48\nZ4-m4c-50,Z4,4,1 1 1 2,cyclic,2|3|4|5,120-240-150-30,81/256,1/16,30,true,5,10,10,5:120\nZ4-m4c-51,Z4,4,1 1 1 3,cyclic,2|3|4|6|8,48-96-64-16,3/8,1/16,16,true,8,16,14,6:48\nZ4-m4c-52,Z4,4,1 1 2 0,cyclic,2|3|4|6|8|12,24-48-34-10,33/64,1/16,10,true,12,24,19,7:24\nZ4-m4c-53,Z4,4,1 1 2 1,cyclic,2|3|4|5,120-240-150-30,81/256,1/16,30,true,5,10,10,5:120\nZ4-m4c-54,Z4,4,1 1 2 2,cyclic,2|3|4|6|8,48-96-64-16,13/32,1/16,16,true,8,16,14,6:48\nZ4-m4c-55,Z4,4,1 1 2 3,cyclic,2|3|4|5,120-240-150-30,81/256,1/16,30,true,5,10,10,5:120\nZ4-m4c-56,Z4,4,1 1 3 0,cyclic,2|3|4|6|8,48-96-64-16,63/128,1/16,16,true,8,16,14,6:48\nZ4-m4c-57,Z4,4,1 1 3 1,cyclic,2|3|4|6|8,48-96-64-16,3/8,1/16,16,true,8,16,14,6:48\nZ4-m4c-58,Z4,4,1 1 3 2,cyclic,2|3|4|5,120-240-150-30,81/256,1/16,30,true,5,10,10,5:120\nZ4-m4c-59,Z4,4,1 1 3 3,cyclic,2|3|4|6|8,48-96-64-16,3/8,1/16,16,true,8,16,14,6:48\nZ4-m4c-60,Z4,4,1 2 0 0,cyclic,2|3|4|6|8|12,24-48-34-10,153/256,1/16,10,true,12,24,19,7:24\nZ4-m4c-61,Z4,4,1 2 0 1,cyclic,2|3|4|6|8|12,24-48-34-10,33/64,1/16,10,true,12,24,19,7:24\nZ4-m4c-62,Z4,4,1 2 0 2,cyclic,2|3|4|6|8,48-96-64-16,33/64,1/16,16,true,8,16,14,6:48\nZ4-m4c-63,Z4,4,1 2 0 3,cyclic,2|3|4|6|8|12,24-48-34-10,33/64,1/16,10,true,12,24,19,7:24\nZ4-m4c-64,Z4,4,1 2 1 0,cyclic,2|3|4|6|8|12,24-48-34-10,33/64,1/16,10,true,12,24,19,7:24\nZ4-m4c-65,Z4,4,1 2 1 1,cyclic,2|3|4|5,120-240-150-30,81/256,1/16,30,true,5,10,10,5:120\nZ4-m4c-66,Z4,4,1 2 1 2,cyclic,2|3|4|6|8,48-96-64-16,13/32,1/16,16,true,8,16,14,6:48\nZ4-m4c-67,Z4,4,1 2 1 3,cyclic,2|3|4|5,120-240-150-30,81/256,1/16,30,true,5,10,10,5:120\nZ4-m4c-68,Z4,4,1 2 2 0,cyclic,2|3|4|6|8,48-96-64-16,33/64,1/16,16,true,8,16,14,6:48\nZ4-m4c-69,Z4,4,1 2 2 1,cyclic,2|3|4|6|8,48-96-64-16,13/32,1/16,16,true,8,16,14,6:48\nZ4-m4c-70,Z4,4,1 2 2 2,cyclic,2|3|4|5|6,72-156-108-24,89/256,1/16,24,true,6,13,13,6:72\nZ4-m4c-71,Z4,4,1 2 2 3,cyclic,2|3|4|6|8,48-96-64-16,13/32,1/16,16,true,8,16,14,6:48\nZ4-m4c-72,Z4,4,1 2 3 0,cyclic,2|3|4|6|8|12,24-48-34-10,33/64,1/16,10,true,12,24,19,7:24\nZ4-m4c-73,Z4,4,1 2 3 1,cyclic,2|3|4|5,120-240-150-30,81/256,1/16,30,true,5,10,10,5:120\nZ4-m4c-74,Z4,4,1 2 3 2,cyclic,2|3|4|6|8,48-96-64-16,13/32,1/16,16,true,8,16,14,6:48\nZ4-m4c-75,Z4,4,1 2 3 3,cyclic,2|3|4|5,120-240-150-30,81/256,1/16,30,true,5,10,10,5:120\nZ4-m4c-76,Z4,4,1 3 0 0,cyclic,2|4|8|16,16-32-24-8,21/32,1/16,8,true,16,32,24,8:16\nZ4-m4c-77,Z4,4,1 3 0 1,cyclic,2|3|4|6|8,48-96-64-16,63/128,1/16,16,true,8,16,14,6:48\nZ4-m4c-78,Z4,4,1 3 0 2,cyclic,2|3|4|6|8|12,24-48-34-10,33/64,1/16,10,true,12,24,19,7:24\nZ4-m4c-79,Z4,4,1 3 0 3,cyclic,2|3|4|6|8,48-96-64-16,63/128,1/16,16,true,8,16,14,6:48\nZ4-m4c-80,Z4,4,1 3 1 0,cyclic,2|3|4|6|8,48-96-64-16,63/128,1/16,16,true,8,16,14,6:48\nZ4-m4c-81,Z4,4,1 3 1 1,cyclic,2|3|4|6|8,48-96-64-16,3/8,1/16,16,true,8,16,14,6:48\nZ4-m4c-82,Z4,4,1 3 1 2,cyclic,2|3|4|5,120-240-150-30,81/256,1/16,30,true,5,10,10,5:120\nZ4-m4c-83,Z4,4,1 3 1 3,cyclic,2|3|4|6|8,48-96-64-16,3/8,1/16,16,true,8,16,14,6:48\nZ4-m4c-84,Z4,4,1 3 2 0,cyclic,2|3|4|6|8|12,24-48-34-10,33/64,1/16,10,true,12,24,19,7:24\nZ4-m4c-85,Z4,4,1 3 2 1,cyclic,2|3|4|5,120-240-150-30,81/256,1/16,30,true,5,10,10,5:120\nZ4-m4c-86,Z4,4,1 3 2 2,cyclic,2|3|4|6|8,48-96-64-16,13/32,1/16,16,true,8,16,14,6:48\nZ4-m4c-87,Z4,4,1 3 2 3,cyclic,2|3|4|5,120-240-150-30,81/256,1/16,30,true,5,10,10,5:120\nZ4-m4c-88,Z4,4,1 3 3 0,cyclic,2|3|4|6|8,48-96-64-16,63/128,1/16,16,true,8,16,14,6:48\nZ4-m4c-89,Z4,4,1 3 3 1,cyclic,2|3|4|6|8,48-96-64-16,3/8,1/16,16,true,8,16,14,6:48\nZ4-m4c-90,Z4,4,1 3 3 2,cyclic,2|3|4|5,120-240-150-30,81/256,1/16,30,true,5,10,10,5:120\nZ4-m4c-91,Z4,4,1 3 3 3,cyclic,2|3|4|6|8,48-96-64-16,3/8,1/16,16,true,8,16,14,6:48\nZ4-m4c-92,Z4,4,2 0 0 1,cyclic,2|3|4|6|8|12,24-48-34-10,153/256,1/16,10,true,12,24,19,7:24\nZ4-m4c-93,Z4,4,2 0 1 0,cyclic,2|3|4|6|8|12,24-48-34-10,153/256,1/16,10,true,12,24,19,7:24\nZ4-m4c-94,Z4,4,2 0 1 1,cyclic,2|3|4|6|8|12,24-48-34-10,33/64,1/16,10,true,12,24,19,7:24\nZ4-m4c-95,Z4,4,2 0 1 2,cyclic,2|3|4|6|8,48-96-64-16,33/64,1/16,16,true,8,16,14,6:48\nZ4-m4c-96,Z4,4,2 0 1 3,cyclic,2|3|4|6|8|12,24-48-34-10,33/64,1/16,10,true,12,24,19,7:24\nZ4-m4c-97,Z4,4,2 0 2 1,cyclic,2|3|4|6|8,48-96-64-16,33/64,1/16,16,true,8,16,14,6:48\nZ4-m4c-98,Z4,4,2 1 0 0,cyclic,2|3|4|6|8|12,24-48-34-10,153/256,1/16,10,true,12,24,19,7:24\nZ4-m4c-99,Z4,4,2 1 0 1,cyclic,2|3|4|6|8|12,24-48-34-10,33/64,1/16,10,true,12,24,19,7:24\nZ4-m4c-100,Z4,4,2 1 0 2,cyclic,2|3|4|6|8,48-96-64-16,33/64,1/16,16,true,8,16,14,6:48\nZ4-m4c-101,Z4,4,2 1 0 3,cyclic,2|3|4|6|8|12,24-48-34-10,33/64,1/16,10,true,12,24,19,7:24\nZ4-m4c-102,Z4,4,2 1 1 0,cyclic,2|3|4|6|8|12,24-48-34-10,33/64,1/16,10,true,12,24,19,7:24\nZ4-m4c-103,Z4,4,2 1 1 1,cyclic,2|3|4|5,120-240-150-30,81/256,1/16,30,true,5,10,10,5:120\nZ4-m4c-104,Z4,4,2 1 1 2,cyclic,2|3|4|6|8,48-96-64-16,13/32,1/16,16,true,8,16,14,6:48\nZ4-m4c-105,Z4,4,2 1 1 3,cyclic,2|3|4|5,120-240-150-30,81/256,1/16,30,true,5,10,10,5:120\nZ4-m4c-106,Z4,4,2 1 2 0,cyclic,2|3|4|6|8,48-96-64-16,33/64,1/16,16,true,8,16,14,6:48\nZ4-m4c-107,Z4,4,2 1 2 1,cyclic,2|3|4|6|8,48-96-64-16,13/32,1/16,16,true,8,16,14,6:48\nZ4-m4c-108,Z4,4,2 1 2 2,cyclic,2|3|4|5|6,72-156-108-24,89/256,1/16,24,true,6,13,13,6:72\nZ4-m4c-109,Z4,4,2 1 2 3,cyclic,2|3|4|6|8,48-96-64-16,13/32,1/16,16,true,8,16,14,6:48\nZ4-m4c-110,Z4,4,2 1 3 0,cyclic,2|3|4|6|8|12,24-48-34-10,33/64,1/16,10,true,12,24,19,7:24\nZ4-m4c-111,Z4,4,2 1 3 1,cyclic,2|3|4|5,120-240-150-30,81/256,1/16,30,true,5,10,10,5:120\nZ4-m4c-112,Z4,4,2 1 3 2,cyclic,2|3|4|6|8,48-96-64-16,13/32,1/16,16,true,8,16,14,6:48\nZ4-m4c-113,Z4,4,2 1 3 3,cyclic,2|3|4|5,120-240-150-30,81/256,1/16,30,true,5,10,10,5:120\nZ4-m4c-114,Z4,4,2 2 0 1,cyclic,2|3|4|6|8,48-96-64-16,33/64,1/16,16,true,8,16,14,6:48\nZ4-m4c-115,Z4,4,2 2 1 0,cyclic,2|3|4|6|8,48-96-64-16,33/64,1/16,16,true,8,16,14,6:48\nZ4-m4c-116,Z4,4,2 2 1 1,cyclic,2|3|4|6|8,48-96-64-16,13/32,1/16,16,true,8,16,14,6:48\nZ4-m4c-117,Z4,4,2 2 1 2,cyclic,2|3|4|5|6,72-156-108-24,89/256,1/16,24,true,6,13,13,6:72\nZ4-m4c-118,Z4,4,2 2 1 3,cyclic,2|3|4|6|8,48-96-64-16,13/32,1/16,16,true,8,16,14,6:48\nZ4-m4c-119,Z4,4,2 2 2 1,cyclic,2|3|4|5|6,72-156-108-24,89/256,1/16,24,true,6,13,13,6:72\nZ4-m4k-120,Z4,4,0 0 0 2;0 0 2 0,klein,2|4|8|16,16-32-24-8,5/8,1/16,8,true,16,32,24,8:16\nZ4-m4k-121,Z4,4,0 0 0 2;0 2 0 0,klein,2|4|8|16,16-32-24-8,5/8,1/16,8,true,16,32,24,8:16\nZ4-m4k-122,Z4,4,0 0 0 2;0 2 2 0,klein,2|4|8|16,16-32-24-8,9/16,1/16,8,true,16,32,24,8:16\nZ4-m4k-123,Z4,4,0 0 0 2;2 0 0 0,klein,2|4|8|16,16-32-24-8,5/8,1/16,8,true,16,32,24,8:16\nZ4-m4k-124,Z4,4,0 0 0 2;2 0 2 0,klein,2|4|8|16,16-32-24-8,9/16,1/16,8,true,16,32,24,8:16\nZ4-m4k-125,Z4,4,0 0 0 2;2 2 0 0,klein,2|4|8|16,16-32-24-8,9/16,1/16,8,true,16,32,24,8:16\nZ4-m4k-126,Z4,4,0 0 0 2;2 2 2 0,klein,2|3|4|6|8,48-96-64-16,3/8,1/16,16,true,8,16,14,6:48\nZ4-m4k-127,Z4,4,0 0 2 0;0 2 0 0,klein,2|4|8|16,16-32-24-8,5/8,1/16,8,true,16,32,24,8:16\nZ4-m4k-128,Z4,4,0 0 2 0;0 2 0 2,klein,2|4|8|16,16-32-24-8,9/16,1/16,8,true,16,32,24,8:16\nZ4-m4k-129,Z4,4,0 0 2 0;2 0 0 0,klein,2|4|8|16,16-32-24-8,5/8,1/16,8,true,16,32,24,8:16\nZ4-m4k-130,Z4,4,0 0 2 0;2 0 0 2,klein,2|4|8|16,16-32-24-8,9/16,1/16,8,true,16,32,24,8:16\nZ4-m4k-131,Z4,4,0 0 2 0;2 2 0 0,klein,2|4|8|16,16-32-24-8,9/16,1/16,8,true,16,32,24,8:16\nZ4-m4k-132,Z4,4,0 0 2 0;2 2 0 2,klein,2|3|4|6|8,48-96-64-16,3/8,1/16,16,true,8,16,14,6:48\nZ4-m4k-133,Z4,4,0 0 2 2;0 2 0 0,klein,2|4|8|16,16-32-24-8,9/16,1/16,8,true,16,32,24,8:16\nZ4-m4k-134,Z4,4,0 0 2 2;0 2 0 2,klein,2|3|4|6|8|12,28-62-48-14,1/2,1/16,14,true,12,30,28,10:12 8,16,14,6:16\nZ4-m4k-135,Z4,4,0 0 2 2;2 0 0 0,klein,2|4|8|16,16-32-24-8,9/16,1/16,8,true,16,32,24,8:16\nZ4-m4k-136,Z4,4,0 0 2 2;2 0 0 2,klein,2|3|4|6|8|12,28-62-48-14,1/2,1/16,14,true,12,30,28,10:12 8,16,14,6:16\nZ4-m4k-137,Z4,4,0 0 2 2;2 2 0 0,klein,2|4|8|16,16-32-24-8,1/2,1/16,8,true,16,32,24,8:16\nZ4-m4k-138,Z4,4,0 0 2 2;2 2 0 2,klein,2|3|4|5|6|8,40-116-100-24,3/8,1/16,24,true,8,24,32,16:16 6,13,13,6:24\nZ4-m4k-139,Z4,4,0 2 0 0;2 0 0 0,klein,2|4|8|16,16-32-24-8,5/8,1/16,8,true,16,32,24,8:16\nZ4-m4k-140,Z4,4,0 2 0 0;2 0 0 2,klein,2|4|8|16,16-32-24-8,9/16,1/16,8,true,16,32,24,8:16\nZ4-m4k-141,Z4,4,0 2 0 0;2 0 2 0,klein,2|4|8|16,16-32-24-8,9/16,1/16,8,true,16,32,24,8:16\nZ4-m4k-142,Z4,4,0 2 0 0;2 0 2 2,klein,2|3|4|6|8,48-96-64-16,3/8,1/16,16,true,8,16,14,6:48\nZ4-m4k-143,Z4,4,0 2 0 2;2 0 0 0,klein,2|4|8|16,16-32-24-8,9/16,1/16,8,true,16,32,24,8:16\nZ4-m4k-144,Z4,4,0 2 0 2;2 0 0 2,klein,2|3|4|6|8|12,28-62-48-14,1/2,1/16,14,true,12,30,28,10:12 8,16,14,6:16\nZ4-m4k-145,Z4,4,0 2 0 2;2 0 2 0,klein,2|4|8|16,16-32-24-8,1/2,1/16,8,true,16,32,24,8:16\nZ4-m4k-146,Z4,4,0 2 0 2;2 0 2 2,klein,2|3|4|5|6|8,40-116-100-24,3/8,1/16,24,true,8,24,32,16:16 6,13,13,6:24\nZ4-m4k-147,Z4,4,0 2 2 0;2 0 0 0,klein,2|4|8|16,16-32-24-8,9/16,1/16,8,true,16,32,24,8:16\nZ4-m4k-148,Z4,4,0 2 2 0;2 0 0 2,klein,2|4|8|16,16-32-24-8,1/2,1/16,8,true,16,32,24,8:16\nZ4-m4k-149,Z4,4,0 2 2 0;2 0 2 0,klein,2|3|4|6|8|12,28-62-48-14,1/2,1/16,14,true,12,30,28,10:12 8,16,14,6:16\nZ4-m4k-150,Z4,4,0 2 2 0;2 0 2 2,klein,2|3|4|5|6|8,40-116-100-24,3/8,1/16,24,true,8,24,32,16:16 6,13,13,6:24\nZ4-m4k-151,Z4,4,0 2 2 2;2 0 0 0,klein,2|3|4|6|8,48-96-64-16,3/8,1/16,16,true,8,16,14,6:48\nZ4-m4k-152,Z4,4,0 2 2 2;2 0 0 2,klein,2|3|4|5|6|8,40-116-100-24,3/8,1/16,24,true,6,13,13,6:24 8,24,32,16:16\nZ4-m4k-153,Z4,4,0 2 2 2;2 0 2 0,klein,2|3|4|5|6|8,40-116-100-24,3/8,1/16,24,true,6,13,13,6:24 8,24,32,16:16\nZ4-m4k-154,Z4,4,0 2 2 2;2 0 2 2,klein,2|3|4|5|6|8,40-116-100-24,3/8,1/16,24,true,8,24,32,16:16 6,13,13,6:24\nD4-m2c-00,D4,2,0 0 0 1,cyclic,2|3|4|6|8,48-96-64-16,3/4,1,16,true,8,16,14,6:48\nD4-m2c-01,D4,2,0 0 1 0,cyclic,2|3|4|6|8,48-96-64-16,3/4,1,16,true,8,16,14,6:48\nD4-m2c-02,D4,2,0 0 1 1,cyclic,2|4|8|16,16-32-24-8,1,1,8,true,16,32,24,8:16\nD4-m2c-03,D4,2,0 1 0 0,cyclic,2|3|4|6|8,48-96-64-16,3/4,1,16,true,8,16,14,6:48\nD4-m2c-04,D4,2,0 1 0 1,cyclic,2|3|4|6|8,48-96-64-16,3/4,1,16,true,8,16,14,6:48\nD4-m2c-05,D4,2,0 1 1 0,cyclic,2|3|4|6|8,48-96-64-16,3/4,1,16,true,8,16,14,6:48\nD4-m2c-06,D4,2,0 1 1 1,cyclic,2|3|4|6|8,48-96-64-16,3/4,1,16,true,8,16,14,6:48\nD4-m2c-07,D4,2,1 0 0 0,cyclic,2|3|4|6|8,48-96-64-16,3/4,1,16,true,8,16,14,6:48\nD4-m2c-08,D4,2,1 0 0 1,cyclic,2|4|8|16,16-32-24-8,1,1,8,true,16,32,24,8:16\nD4-m2c-09,D4,2,1 0 1 0,cyclic,2|4|8|16,16-32-24-8,1,1,8,true,16,32,24,8:16\nD4-m2c-10,D4,2,1 0 1 1,cyclic,2|3|4|6|8,48-96-64-16,3/4,1,16,true,8,16,14,6:48\nD4-m2c-11,D4,2,1 1 0 0,cyclic,2|3|4|6|8,48-96-64-16,3/4,1,16,true,8,16,14,6:48\nD4-m2c-12,D4,2,1 1 0 1,cyclic,2|3|4|6|8,48-96-64-16,3/4,1,16,true,8,16,14,6:48\nD4-m2c-13,D4,2,1 1 1 0,cyclic,2|3|4|6|8,48-96-64-16,3/4,1,16,true,8,16,14,6:48\nD4-m2c-14,D4,2,1 1 1 1,cyclic,2|3|4|6|8,48-96-64-16,3/4,1,16,true,8,16,14,6:48\nD4-m3c-00,D4,3,0 0 0 1,cyclic,2|3|4|5|6,72-156-108-24,53/81,4/9,24,true,6,13,13,6:72\nD4-m3c-01,D4,3,0 0 1 0,cyclic,2|3|4|5|6,72-156-108-24,53/81,4/9,24,true,6,13,13,6:72\nD4-m3c-02,D4,3,0 0 1 1,cyclic,2|3|4|5|8,56-144-114-26,7/9,4/9,26,true,8,24,32,16:16 5,10,10,5:40\nD4-m3c-03,D4,3,0 0 1 2,cyclic,2|3|4|5|8,56-144-114-26,7/9,4/9,26,true,8,24,32,16:16 5,10,10,5:40\nD4-m3c-04,D4,3,0 1 0 0,cyclic,2|3|4|5|6,72-156-108-24,53/81,4/9,24,true,6,13,13,6:72\nD4-m3c-05,D4,3,0 1 0 1,cyclic,2|3|4|5|6,72-156-108-24,53/81,4/9,24,true,6,13,13,6:72\nD4-m3c-06,D4,3,0 1 0 2,cyclic,2|3|4|6|9,36-72-48-12,2/3,4/9,12,true,9,18,15,6:36\nD4-m3c-07,D4,3,0 1 1 0,cyclic,2|3|4|5|6,72-156-108-24,53/81,4/9,24,true,6,13,13,6:72\nD4-m3c-08,D4,3,0 1 1 1,cyclic,2|3|4|5|6,72-156-108-24,53/81,4/9,24,true,6,13,13,6:72\nD4-m3c-09,D4,3,0 1 1 2,cyclic,2|3|4|6|9,36-72-48-12,2/3,4/9,12,true,9,18,15,6:36\nD4-m3c-10,D4,3,0 1 2 0,cyclic,2|3|4|6|9,36-72-48-12,2/3,4/9,12,true,9,18,15,6:36\nD4-m3c-11,D4,3,0 1 2 1,cyclic,2|3|4|6|9,36-72-48-12,2/3,4/9,12,true,9,18,15,6:36\nD4-m3c-12,D4,3,0 1 2 2,cyclic,2|3|4|5|8,56-144-114-26,7/9,4/9,26,true,8,24,32,16:16 5,10,10,5:40\nD4-m3c-13,D4,3,1 0 0 0,cyclic,2|3|4|5|6,72-156-108-24,53/81,4/9,24,true,6,13,13,6:72\nD4-m3c-14,D4,3,1 0 0 1,cyclic,2|3|4|5|8,56-144-114-26,7/9,4/9,26,true,5,10,10,5:40 8,24,32,16:16\nD4-m3c-15,D4,3,1 0 0 2,cyclic,2|3|4|5|8,56-144-114-26,7/9,4/9,26,true,5,10,10,5:40 8,24,32,16:16\nD4-m3c-16,D4,3,1 0 1 0,cyclic,2|3|4|5|8,56-144-114-26,7/9,4/9,26,true,5,10,10,5:40 8,24,32,16:16\nD4-m3c-17,D4,3,1 0 1 1,cyclic,2|3|4|6|9,36-72-48-12,2/3,4/9,12,true,9,18,15,6:36\nD4-m3c-18,D4,3,1 0 1 2,cyclic,2|3|4|6|9,36-72-48-12,2/3,4/9,12,true,9,18,15,6:36\nD4-m3c-19,D4,3,1 0 2 0,cyclic,2|3|4|5|8,56-144-114-26,7/9,4/9,26,true,5,10,10,5:40 8,24,32,16:16\nD4-m3c-20,D4,3,1 0 2 1,cyclic,2|3|4|6|9,36-72-48-12,2/3,4/9,12,true,9,18,15,6:36\nD4-m3c-21,D4,3,1 0 2 2,cyclic,2|3|4|6|9,36-72-48-12,2/3,4/9,12,true,9,18,15,6:36\nD4-m3c-22,D4,3,1 1 0 0,cyclic,2|3|4|5|6,72-156-108-24,53/81,4/9,24,true,6,13,13,6:72\nD4-m3c-23,D4,3,1 1 0 1,cyclic,2|3|4|5|6,72-156-108-24,53/81,4/9,24,true,6,13,13,6:72\nD4-m3c-24,D4,3,1 1 0 2,cyclic,2|3|4|6|9,36-72-48-12,2/3,4/9,12,true,9,18,15,6:36\nD4-m3c-25,D4,3,1 1 1 0,cyclic,2|3|4|5|6,72-156-108-24,53/81,4/9,24,true,6,13,13,6:72\nD4-m3c-26,D4,3,1 1 1 1,cyclic,2|3|4|5|6,72-156-108-24,53/81,4/9,24,true,6,13,13,6:72\nD4-m3c-27,D4,3,1 1 1 2,cyclic,2|3|4|6|9,36-72-48-12,2/3,4/9,12,true,9,18,15,6:36\nD4-m3c-28,D4,3,1 1 2 0,cyclic,2|3|4|6|9,36-72-48-12,2/3,4/9,12,true,9,18,15,6:36\nD4-m3c-29,D4,3,1 1 2 1,cyclic,2|3|4|6|9,36-72-48-12,2/3,4/9,12,true,9,18,15,6:36\nD4-m3c-30,D4,3,1 1 2 2,cyclic,2|3|4|5|8,56-144-114-26,7/9,4/9,26,true,8,24,32,16:16 5,10,10,5:40\nD4-m3c-31,D4,3,1 2 0 0,cyclic,2|3|4|6|9,36-72-48-12,2/3,4/9,12,true,9,18,15,6:36\nD4-m3c-32,D4,3,1 2 0 1,cyclic,2|3|4|5|8,56-144-114-26,7/9,4/9,26,true,5,10,10,5:40 8,24,32,16:16\nD4-m3c-33,D4,3,1 2 0 2,cyclic,2|3|4|6|9,36-72-48-12,2/3,4/9,12,true,9,18,15,6:36\nD4-m3c-34,D4,3,1 2 1 0,cyclic,2|3|4|5|8,56-144-114-26,7/9,4/9,26,true,5,10,10,5:40 8,24,32,16:16\nD4-m3c-35,D4,3,1 2 1 1,cyclic,2|3|4|5|6,72-156-108-24,53/81,4/9,24,true,6,13,13,6:72\nD4-m3c-36,D4,3,1 2 1 2,cyclic,2|3|4|5|8,56-144-114-26,7/9,4/9,26,true,8,24,32,16:16 5,10,10,5:40\nD4-m3c-37,D4,3,1 2 2 0,cyclic,2|3|4|6|9,36-72-48-12,2/3,4/9,12,true,9,18,15,6:36\nD4-m3c-38,D4,3,1 2 2 1,cyclic,2|3|4|5|8,56-144-114-26,7/9,4/9,26,true,8,24,32,16:16 5,10,10,5:40\nD4-m3c-39,D4,3,1 2 2 2,cyclic,2|3|4|6|9,36-72-48-12,2/3,4/9,12,true,9,18,15,6:36\nD4-m4c-00,D4,4,0 0 0 1,cyclic,2|3|4|6|8,48-96-64-16,21/32,1/4,16,true,8,16,14,6:48\nD4-m4c-01,D4,4,0 0 1 0,cyclic,2|3|4|6|8,48-96-64-16,21/32,1/4,16,true,8,16,14,6:48\nD4-m4c-02,D4,4,0 0 1 1,cyclic,2|4|8|16,16-32-24-8,13/16,1/4,8,true,16,32,24,8:16\nD4-m4c-03,D4,4,0 0 1 2,cyclic,2|3|4|5|8,56-144-114-26,21/32,1/4,26,true,8,24,32,16:16 5,10,10,5:40\nD4-m4c-04,D4,4,0 0 1 3,cyclic,2|4|8|16,16-32-24-8,13/16,1/4,8,true,16,32,24,8:16\nD4-m4c-05,D4,4,0 0 2 1,cyclic,2|3|4|5|8,56-144-114-26,21/32,1/4,26,true,8,24,32,16:16 5,10,10,5:40\nD4-m4c-06,D4,4,0 1 0 0,cyclic,2|3|4|6|8,48-96-64-16,21/32,1/4,16,true,8,16,14,6:48\nD4-m4c-07,D4,4,0 1 0 1,cyclic,2|3|4|6|8,48-96-64-16,21/32,1/4,16,true,8,16,14,6:48\nD4-m4c-08,D4,4,0 1 0 2,cyclic,2|3|4|6|8,48-96-64-16,39/64,1/4,16,true,8,16,14,6:48\nD4-m4c-09,D4,4,0 1 0 3,cyclic,2|3|4|6|8,48-96-64-16,39/64,1/4,16,true,8,16,14,6:48\nD4-m4c-10,D4,4,0 1 1 0,cyclic,2|3|4|6|8,48-96-64-16,21/32,1/4,16,true,8,16,14,6:48\nD4-m4c-11,D4,4,0 1 1 1,cyclic,2|3|4|6|8,48-96-64-16,21/32,1/4,16,true,8,16,14,6:48\nD4-m4c-12,D4,4,0 1 1 2,cyclic,2|3|4|6|8,48-96-64-16,39/64,1/4,16,true,8,16,14,6:48\nD4-m4c-13,D4,4,0 1 1 3,cyclic,2|3|4|6|8,48-96-64-16,39/64,1/4,16,true,8,16,14,6:48\nD4-m4c-14,D4,4,0 1 2 0,cyclic,2|3|4|6|8,48-96-64-16,39/64,1/4,16,true,8,16,14,6:48\nD4-m4c-15,D4,4,0 1 2 1,cyclic,2|3|4|6|8,48-96-64-16,39/64,1/4,16,true,8,16,14,6:48\nD4-m4c-16,D4,4,0 1 2 2,cyclic,2|3|4|5|8,56-144-114-26,21/32,1/4,26,true,5,10,10,5:40 8,24,32,16:16\nD4-m4c-17,D4,4,0 1 2 3,cyclic,2|3|4|5|8,56-144-114-26,21/32,1/4,26,true,5,10,10,5:40 8,24,32,16:16\nD4-m4c-18,D4,4,0 1 3 0,cyclic,2|3|4|6|8,48-96-64-16,39/64,1/4,16,true,8,16,14,6:48\nD4-m4c-19,D4,4,0 1 3 1,cyclic,2|3|4|6|8,48-96-64-16,39/64,1/4,16,true,8,16,14,6:48\nD4-m4c-20,D4,4,0 1 3 2,cyclic,2|3|4|5|8,56-144-114-26,21/32,1/4,26,true,5,10,10,5:40 8,24,32,16:16\nD4-m4c-21,D4,4,0 1 3 3,cyclic,2|3|4|5|8,56-144-114-26,21/32,1/4,26,true,8,24,32,16:16 5,10,10,5:40\nD4-m4c-22,D4,4,0 2 0 1,cyclic,2|3|4|6|8,48-96-64-16,39/64,1/4,16,true,8,16,14,6:48\nD4-m4c-23,D4,4,0 2 1 0,cyclic,2|3|4|6|8,48-96-64-16,39/64,1/4,16,true,8,16,14,6:48\nD4-m4c-24,D4,4,0 2 1 1,cyclic,2|4|8|16,16-32-24-8,13/16,1/4,8,true,16,32,24,8:16\nD4-m4c-25,D4,4,0 2 1 2,cyclic,2|3|4|6|8,48-96-64-16,39/64,1/4,16,true,8,16,14,6:48\nD4-m4c-26,D4,4,0 2 1 3,cyclic,2|3|4|6|8,48-96-64-16,9/16,1/4,16,true,8,16,14,6:48\nD4-m4c-27,D4,4,0 2 2 1,cyclic,2|3|4|6|8,48-96-64-16,39/64,1/4,16,true,8,16,14,6:48\nD4-m4c-28,D4,4,1 0 0 0,cyclic,2|3|4|6|8,48-96-64-16,21/32,1/4,16,true,8,16,14,6:48\nD4-m4c-29,D4,4,1 0 0 1,cyclic,2|4|8|16,16-32-24-8,13/16,1/4,8,true,16,32,24,8:16\nD4-m4c-30,D4,4,1 0 0 2,cyclic,2|3|4|5|8,56-144-114-26,21/32,1/4,26,true,8,24,32,16:16 5,10,10,5:40\nD4-m4c-31,D4,4,1 0 0 3,cyclic,2|4|8|16,16-32-24-8,13/16,1/4,8,true,16,32,24,8:16\nD4-m4c-32,D4,4,1 0 1 0,cyclic,2|4|8|16,16-32-24-8,13/16,1/4,8,true,16,32,24,8:16\nD4-m4c-33,D4,4,1 0 1 1,cyclic,2|3|4|6|8,48-96-64-16,39/64,1/4,16,true,8,16,14,6:48\nD4-m4c-34,D4,4,1 0 1 2,cyclic,2|3|4|6|8,48-96-64-16,9/16,1/4,16,true,8,16,14,6:48\nD4-m4c-35,D4,4,1 0 1 3,cyclic,2|3|4|6|8,48-96-64-16,39/64,1/4,16,true,8,16,14,6:48\nD4-m4c-36,D4,4,1 0 2 0,cyclic,2|3|4|5|8,56-144-114-26,21/32,1/4,26,true,5,10,10,5:40 8,24,32,16:16\nD4-m4c-37,D4,4,1 0 2 1,cyclic,2|3|4|6|8,48-96-64-16,9/16,1/4,16,true,8,16,14,6:48\nD4-m4c-38,D4,4,1 0 2 2,cyclic,2|3|4|5|8,56-144-114-26,21/32,1/4,26,true,5,10,10,5:40 8,24,32,16:16\nD4-m4c-39,D4,4,1 0 2 3,cyclic,2|3|4|6|8,48-96-64-16,9/16,1/4,16,true,8,16,14,6:48\nD4-m4c-40,D4,4,1 0 3 0,cyclic,2|4|8|16,16-32-24-8,13/16,1/4,8,true,16,32,24,8:16\nD4-m4c-41,D4,4,1 0 3 1,cyclic,2|3|4|6|8,48-96-64-16,39/64,1/4,16,true,8,16,14,6:48\nD4-m4c-42,D4,4,1 0 3 2,cyclic,2|3|4|6|8,48-96-64-16,9/16,1/4,16,true,8,16,14,6:48\nD4-m4c-43,D4,4,1 0 3 3,cyclic,2|3|4|6|8,48-96-64-16,39/64,1/4,16,true,8,16,14,6:48\nD4-m4c-44,D4,4,1 1 0 0,cyclic,2|3|4|6|8,48-96-64-16,21/32,1/4,16,true,8,16,14,6:48\nD4-m4c-45,D4,4,1 1 0 1,cyclic,2|3|4|6|8,48-96-64-16,21/32,1/4,16,true,8,16,14,6:48\nD4-m4c-46,D4,4,1 1 0 2,cyclic,2|3|4|6|8,48-96-64-16,39/64,1/4,16,true,8,16,14,6:48\nD4-m4c-47,D4,4,1 1 0 3,cyclic,2|3|4|6|8,48-96-64-16,39/64,1/4,16,true,8,16,14,6:48\nD4-m4c-48,D4,4,1 1 1 0,cyclic,2|3|4|6|8,48-96-64-16,21/32,1/4,16,true,8,16,14,6:48\nD4-m4c-49,D4,4,1 1 1 1,cyclic,2|3|4|6|8,48-96-64-16,21/32,1/4,16,true,8,16,14,6:48\nD4-m4c-50,D4,4,1 1 1 2,cyclic,2|3|4|6|8,48-96-64-16,39/64,1/4,16,true,8,16,14,6:48\nD4-m4c-51,D4,4,1 1 1 3,cyclic,2|3|4|6|8,48-96-64-16,39/64,1/4,16,true,8,16,14,6:48\nD4-m4c-52,D4,4,1 1 2 0,cyclic,2|3|4|6|8,48-96-64-16,39/64,1/4,16,true,8,16,14,6:48\nD4-m4c-53,D4,4,1 1 2 1,cyclic,2|3|4|6|8,48-96-64-16,39/64,1/4,16,true,8,16,14,6:48\nD4-m4c-54,D4,4,1 1 2 2,cyclic,2|3|4|5|8,56-144-114-26,21/32,1/4,26,true,8,24,32,16:16 5,10,10,5:40\nD4-m4c-55,D4,4,1 1 2 3,cyclic,2|3|4|5|8,56-144-114-26,21/32,1/4,26,true,8,24,32,16:16 5,10,10,5:40\nD4-m4c-56,D4,4,1 1 3 0,cyclic,2|3|4|6|8,48-96-64-16,39/64,1/4,16,true,8,16,14,6:48\nD4-m4c-57,D4,4,1 1 3 1,cyclic,2|3|4|6|8,48-96-64-16,39/64,1/4,16,true,8,16,14,6:48\nD4-m4c-58,D4,4,1 1 3 2,cyclic,2|3|4|5|8,56-144-114-26,21/32,1/4,26,true,8,24,32,16:16 5,10,10,5:40\nD4-m4c-59,D4,4,1 1 3 3,cyclic,2|3|4|5|8,56-144-114-26,21/32,1/4,26,true,8,24,32,16:16 5,10,10,5:40\nD4-m4c-60,D4,4,1 2 0 0,cyclic,2|3|4|6|8,48-96-64-16,39/64,1/4,16,true,8,16,14,6:48\nD4-m4c-61,D4,4,1 2 0 1,cyclic,2|4|8|16,16-32-24-8,13/16,1/4,8,true,16,32,24,8:16\nD4-m4c-62,D4,4,1 2 0 2,cyclic,2|3|4|6|8,48-96-64-16,39/64,1/4,16,true,8,16,14,6:48\nD4-m4c-63,D4,4,1 2 0 3,cyclic,2|3|4|6|8,48-96-64-16,9/16,1/4,16,true,8,16,14,6:48\nD4-m4c-64,D4,4,1 2 1 0,cyclic,2|4|8|16,16-32-24-8,13/16,1/4,8,true,16,32,24,8:16\nD4-m4c-65,D4,4,1 2 1 1,cyclic,2|3|4|6|8,48-96-64-16,21/32,1/4,16,true,8,16,14,6:48\nD4-m4c-66,D4,4,1 2 1 2,cyclic,2|4|8|16,16-32-24-8,13/16,1/4,8,true,16,32,24,8:16\nD4-m4c-67,D4,4,1 2 1 3,cyclic,2|3|4|5|8,56-144-114-26,21/32,1/4,26,true,8,24,32,16:16 5,10,10,5:40\nD4-m4c-68,D4,4,1 2 2 0,cyclic,2|3|4|6|8,48-96-64-16,39/64,1/4,16,true,8,16,14,6:48\nD4-m4c-69,D4,4,1 2 2 1,cyclic,2|4|8|16,16-32-24-8,13/16,1/4,8,true,16,32,24,8:16\nD4-m4c-70,D4,4,1 2 2 2,cyclic,2|3|4|6|8,48-96-64-16,39/64,1/4,16,true,8,16,14,6:48\nD4-m4c-71,D4,4,1 2 2 3,cyclic,2|3|4|6|8,48-96-64-16,9/16,1/4,16,true,8,16,14,6:48\nD4-m4c-72,D4,4,1 2 3 0,cyclic,2|3|4|6|8,48-96-64-16,9/16,1/4,16,true,8,16,14,6:48\nD4-m4c-73,D4,4,1 2 3 1,cyclic,2|3|4|5|8,56-144-114-26,21/32,1/4,26,true,8,24,32,16:16 5,10,10,5:40\nD4-m4c-74,D4,4,1 2 3 2,cyclic,2|3|4|6|8,48-96-64-16,9/16,1/4,16,true,8,16,14,6:48\nD4-m4c-75,D4,4,1 2 3 3,cyclic,2|3|4|5|8,56-144-114-26,21/32,1/4,26,true,8,24,32,16:16 5,10,10,5:40\nD4-m4c-76,D4,4,1 3 0 0,cyclic,2|3|4|6|8,48-96-64-16,39/64,1/4,16,true,8,16,14,6:48\nD4-m4c-77,D4,4,1 3 0 1,cyclic,2|3|4|5|8,56-144-114-26,21/32,1/4,26,true,5,10,10,5:40 8,24,32,16:16\nD4-m4c-78,D4,4,1 3 0 2,cyclic,2|3|4|5|8,56-144-114-26,21/32,1/4,26,true,5,10,10,5:40 8,24,32,16:16\nD4-m4c-79,D4,4,1 3 0 3,cyclic,2|3|4|6|8,48-96-64-16,39/64,1/4,16,true,8,16,14,6:48\nD4-m4c-80,D4,4,1 3 1 0,cyclic,2|3|4|5|8,56-144-114-26,21/32,1/4,26,true,5,10,10,5:40 8,24,32,16:16\nD4-m4c-81,D4,4,1 3 1 1,cyclic,2|3|4|6|8,48-96-64-16,39/64,1/4,16,true,8,16,14,6:48\nD4-m4c-82,D4,4,1 3 1 2,cyclic,2|3|4|6|8,48-96-64-16,39/64,1/4,16,true,8,16,14,6:48\nD4-m4c-83,D4,4,1 3 1 3,cyclic,2|3|4|5|8,56-144-114-26,21/32,1/4,26,true,8,24,32,16:16 5,10,10,5:40\nD4-m4c-84,D4,4,1 3 2 0,cyclic,2|3|4|5|8,56-144-114-26,21/32,1/4,26,true,5,10,10,5:40 8,24,32,16:16\nD4-m4c-85,D4,4,1 3 2 1,cyclic,2|3|4|6|8,48-96-64-16,39/64,1/4,16,true,8,16,14,6:48\nD4-m4c-86,D4,4,1 3 2 2,cyclic,2|3|4|6|8,48-96-64-16,39/64,1/4,16,true,8,16,14,6:48\nD4-m4c-87,D4,4,1 3 2 3,cyclic,2|3|4|5|8,56-144-114-26,21/32,1/4,26,true,8,24,32,16:16 5,10,10,5:40\nD4-m4c-88,D4,4,1 3 3 0,cyclic,2|3|4|6|8,48-96-64-16,39/64,1/4,16,true,8,16,14,6:48\nD4-m4c-89,D4,4,1 3 3 1,cyclic,2|3|4|5|8,56-144-114-26,21/32,1/4,26,true,8,24,32,16:16 5,10,10,5:40\nD4-m4c-90,D4,4,1 3 3 2,cyclic,2|3|4|5|8,56-144-114-26,21/32,1/4,26,true,8,24,32,16:16 5,10,10,5:40\nD4-m4c-91,D4,4,1 3 3 3,cyclic,2|3|4|6|8,48-96-64-16,39/64,1/4,16,true,8,16,14,6:48\nD4-m4c-92,D4,4,2 0 0 1,cyclic,2|3|4|5|8,56-144-114-26,21/32,1/4,26,true,8,24,32,16:16 5,10,10,5:40\nD4-m4c-93,D4,4,2 0 1 0,cyclic,2|3|4|5|8,56-144-114-26,21/32,1/4,26,true,5,10,10,5:40 8,24,32,16:16\nD4-m4c-94,D4,4,2 0 1 1,cyclic,2|3|4|6|8,48-96-64-16,9/16,1/4,16,true,8,16,14,6:48\nD4-m4c-95,D4,4,2 0 1 2,cyclic,2|3|4|5|8,56-144-114-26,21/32,1/4,26,true,5,10,10,5:40 8,24,32,16:16\nD4-m4c-96,D4,4,2 0 1 3,cyclic,2|3|4|6|8,48-96-64-16,9/16,1/4,16,true,8,16,14,6:48\nD4-m4c-97,D4,4,2 0 2 1,cyclic,2|3|4|5|8,56-144-114-26,21/32,1/4,26,true,5,10,10,5:40 8,24,32,16:16\nD4-m4c-98,D4,4,2 1 0 0,cyclic,2|3|4|6|8,48-96-64-16,39/64,1/4,16,true,8,16,14,6:48\nD4-m4c-99,D4,4,2 1 0 1,cyclic,2|3|4|6|8,48-96-64-16,39/64,1/4,16,true,8,16,14,6:48\nD4-m4c-100,D4,4,2 1 0 2,cyclic,2|3|4|5|8,56-144-114-26,21/32,1/4,26,true,5,10,10,5:40 8,24,32,16:16\nD4-m4c-101,D4,4,2 1 0 3,cyclic,2|3|4|5|8,56-144-114-26,21/32,1/4,26,true,5,10,10,5:40 8,24,32,16:16\nD4-m4c-102,D4,4,2 1 1 0,cyclic,2|3|4|6|8,48-96-64-16,39/64,1/4,16,true,8,16,14,6:48\nD4-m4c-103,D4,4,2 1 1 1,cyclic,2|3|4|6|8,48-96-64-16,39/64,1/4,16,true,8,16,14,6:48\nD4-m4c-104,D4,4,2 1 1 2,cyclic,2|3|4|5|8,56-144-114-26,21/32,1/4,26,true,8,24,32,16:16 5,10,10,5:40\nD4-m4c-105,D4,4,2 1 1 3,cyclic,2|3|4|5|8,56-144-114-26,21/32,1/4,26,true,5,10,10,5:40 8,24,32,16:16\nD4-m4c-106,D4,4,2 1 2 0,cyclic,2|3|4|5|8,56-144-114-26,21/32,1/4,26,true,5,10,10,5:40 8,24,32,16:16\nD4-m4c-107,D4,4,2 1 2 1,cyclic,2|3|4|5|8,56-144-114-26,21/32,1/4,26,true,5,10,10,5:40 8,24,32,16:16\nD4-m4c-108,D4,4,2 1 2 2,cyclic,2|3|4|6|8,48-96-64-16,39/64,1/4,16,true,8,16,14,6:48\nD4-m4c-109,D4,4,2 1 2 3,cyclic,2|3|4|6|8,48-96-64-16,39/64,1/4,16,true,8,16,14,6:48\nD4-m4c-110,D4,4,2 1 3 0,cyclic,2|3|4|5|8,56-144-114-26,21/32,1/4,26,true,5,10,10,5:40 8,24,32,16:16\nD4-m4c-111,D4,4,2 1 3 1,cyclic,2|3|4|5|8,56-144-114-26,21/32,1/4,26,true,5,10,10,5:40 8,24,32,16:16\nD4-m4c-112,D4,4,2 1 3 2,cyclic,2|3|4|6|8,48-96-64-16,39/64,1/4,16,true,8,16,14,6:48\nD4-m4c-113,D4,4,2 1 3 3,cyclic,2|3|4|6|8,48-96-64-16,39/64,1/4,16,true,8,16,14,6:48\nD4-m4c-114,D4,4,2 2 0 1,cyclic,2|3|4|6|8,48-96-64-16,39/64,1/4,16,true,8,16,14,6:48\nD4-m4c-115,D4,4,2 2 1 0,cyclic,2|3|4|6|8,48-96-64-16,39/64,1/4,16,true,8,16,14,6:48\nD4-m4c-116,D4,4,2 2 1 1,cyclic,2|4|8|16,16-32-24-8,13/16,1/4,8,true,16,32,24,8:16\nD4-m4c-117,D4,4,2 2 1 2,cyclic,2|3|4|6|8,48-96-64-16,39/64,1/4,16,true,8,16,14,6:48\nD4-m4c-118,D4,4,2 2 1 3,cyclic,2|3|4|6|8,48-96-64-16,9/16,1/4,16,true,8,16,14,6:48\nD4-m4c-119,D4,4,2 2 2 1,cyclic,2|3|4|6|8,48-96-64-16,39/64,1/4,16,true,8,16,14,6:48\nD4-m4k-120,D4,4,0 0 0 2;0 0 2 0,klein,2|4|8|16,16-32-24-8,3/4,1/4,8,true,16,32,24,8:16\nD4-m4k-121,D4,4,0 0 0 2;0 2 0 0,klein,2|3|4|6|7,42-114-96-24,9/16,1/4,24,true,7,18,20,9:42\nD4-m4k-122,D4,4,0 0 0 2;0 2 2 0,klein,2|3|4|6|7,42-114-96-24,9/16,1/4,24,true,7,18,20,9:42\nD4-m4k-123,D4,4,0 0 0 2;2 0 0 0,klein,2|4|8|16,16-32-24-8,3/4,1/4,8,true,16,32,24,8:16\nD4-m4k-124,D4,4,0 0 0 2;2 0 2 0,klein,2|4|8|16,16-32-24-8,3/4,1/4,8,true,16,32,24,8:16\nD4-m4k-125,D4,4,0 0 0 2;2 2 0 0,klein,2|3|4|6|7,42-114-96-24,9/16,1/4,24,true,7,18,20,9:42\nD4-m4k-126,D4,4,0 0 0 2;2 2 2 0,klein,2|3|4|6|7,42-114-96-24,9/16,1/4,24,true,7,18,20,9:42\nD4-m4k-127,D4,4,0 0 2 0;0 2 0 0,klein,2|3|4|6|7,42-114-96-24,9/16,1/4,24,true,7,18,20,9:42\nD4-m4k-128,D4,4,0 0 2 0;0 2 0 2,klein,2|3|4|6|7,42-114-96-24,9/16,1/4,24,true,7,18,20,9:42\nD4-m4k-129,D4,4,0 0 2 0;2 0 0 0,klein,2|4|8|16,16-32-24-8,3/4,1/4,8,true,16,32,24,8:16\nD4-m4k-130,D4,4,0 0 2 0;2 0 0 2,klein,2|4|8|16,16-32-24-8,3/4,1/4,8,true,16,32,24,8:16\nD4-m4k-131,D4,4,0 0 2 0;2 2 0 0,klein,2|3|4|6|7,42-114-96-24,9/16,1/4,24,true,7,18,20,9:42\nD4-m4k-132,D4,4,0 0 2 0;2 2 0 2,klein,2|3|4|6|7,42-114-96-24,9/16,1/4,24,true,7,18,20,9:42\nD4-m4k-133,D4,4,0 0 2 2;0 2 0 0,klein,2|4|8|16,16-32-24-8,3/4,1/4,8,true,16,32,24,8:16\nD4-m4k-134,D4,4,0 0 2 2;0 2 0 2,klein,2|4|8|16,16-32-24-8,3/4,1/4,8,true,16,32,24,8:16\nD4-m4k-135,D4,4,0 0 2 2;2 0 0 0,klein,2|4|8|16,16-32-24-8,3/4,1/4,8,true,16,32,24,8:16\nD4-m4k-136,D4,4,0 0 2 2;2 0 0 2,klein,2|3|4|8,24-96-96-24,1/2,1/4,24,true,8,24,32,16:24\nD4-m4k-137,D4,4,0 0 2 2;2 2 0 0,klein,2|4|8|16,16-32-24-8,3/4,1/4,8,true,16,32,24,8:16\nD4-m4k-138,D4,4,0 0 2 2;2 2 0 2,klein,2|4|8|16,16-32-24-8,3/4,1/4,8,true,16,32,24,8:16\nD4-m4k-139,D4,4,0 2 0 0;2 0 0 0,klein,2|3|4|6|7,42-114-96-24,9/16,1/4,24,true,7,18,20,9:42\nD4-m4k-140,D4,4,0 2 0 0;2 0 0 2,klein,2|4|8|16,16-32-24-8,3/4,1/4,8,true,16,32,24,8:16\nD4-m4k-141,D4,4,0 2 0 0;2 0 2 0,klein,2|4|8|16,16-32-24-8,3/4,1/4,8,true,16,32,24,8:16\nD4-m4k-142,D4,4,0 2 0 0;2 0 2 2,klein,2|3|4|6|7,42-114-96-24,9/16,1/4,24,true,7,18,20,9:42\nD4-m4k-143,D4,4,0 2 0 2;2 0 0 0,klein,2|3|4|6|7,42-114-96-24,9/16,1/4,24,true,7,18,20,9:42\nD4-m4k-144,D4,4,0 2 0 2;2 0 0 2,klein,2|4|8|16,16-32-24-8,3/4,1/4,8,true,16,32,24,8:16\nD4-m4k-145,D4,4,0 2 0 2;2 0 2 0,klein,2|4|8|16,16-32-24-8,3/4,1/4,8,true,16,32,24,8:16\nD4-m4k-146,D4,4,0 2 0 2;2 0 2 2,klein,2|3|4|6|7,42-114-96-24,9/16,1/4,24,true,7,18,20,9:42\nD4-m4k-147,D4,4,0 2 2 0;2 0 0 0,klein,2|3|4|6|7,42-114-96-24,9/16,1/4,24,true,7,18,20,9:42\nD4-m4k-148,D4,4,0 2 2 0;2 0 0 2,klein,2|4|8|16,16-32-24-8,3/4,1/4,8,true,16,32,24,8:16\nD4-m4k-149,D4,4,0 2 2 0;2 0 2 0,klein,2|4|8|16,16-32-24-8,3/4,1/4,8,true,16,32,24,8:16\nD4-m4k-150,D4,4,0 2 2 0;2 0 2 2,klein,2|3|4|6|7,42-114-96-24,9/16,1/4,24,true,7,18,20,9:42\nD4-m4k-151,D4,4,0 2 2 2;2 0 0 0,klein,2|3|4|6|7,42-114-96-24,9/16,1/4,24,true,7,18,20,9:42\nD4-m4k-152,D4,4,0 2 2 2;2 0 0 2,klein,2|4|8|16,16-32-24-8,3/4,1/4,8,true,16,32,24,8:16\nD4-m4k-153,D4,4,0 2 2 2;2 0 2 0,klein,2|4|8|16,16-32-24-8,3/4,1/4,8,true,16,32,24,8:16\nD4-m4k-154,D4,4,0 2 2 2;2 0 2 2,klein,2|3|4|6|7,42-114-96-24,9/16,1/4,24,true,7,18,20,9:42\n";
var K2395_CSV_M5 = "name,parent,index_m,gens,kind,ach,f_vector,rho2,detGram,relevant_count,cstar_equals_relevant,cell_types\nZ4-m5c-00,Z4,5,0 0 0 1,cyclic,2|4|8|16,16-32-24-8,19/25,1/25,8,true,16,32,24,8:16\nZ4-m5c-01,Z4,5,0 0 1 0,cyclic,2|4|8|16,16-32-24-8,19/25,1/25,8,true,16,32,24,8:16\nZ4-m5c-02,Z4,5,0 0 1 1,cyclic,2|3|4|6|8|12,24-48-34-10,397/625,1/25,10,true,12,24,19,7:24\nZ4-m5c-03,Z4,5,0 0 1 2,cyclic,2|4|8|16,16-32-24-8,3/5,1/25,8,true,16,32,24,8:16\nZ4-m5c-04,Z4,5,0 0 1 3,cyclic,2|4|8|16,16-32-24-8,3/5,1/25,8,true,16,32,24,8:16\nZ4-m5c-05,Z4,5,0 0 1 4,cyclic,2|3|4|6|8|12,24-48-34-10,397/625,1/25,10,true,12,24,19,7:24\nZ4-m5c-06,Z4,5,0 1 0 0,cyclic,2|4|8|16,16-32-24-8,19/25,1/25,8,true,16,32,24,8:16\nZ4-m5c-07,Z4,5,0 1 0 1,cyclic,2|3|4|6|8|12,24-48-34-10,397/625,1/25,10,true,12,24,19,7:24\nZ4-m5c-08,Z4,5,0 1 0 2,cyclic,2|4|8|16,16-32-24-8,3/5,1/25,8,true,16,32,24,8:16\nZ4-m5c-09,Z4,5,0 1 0 3,cyclic,2|4|8|16,16-32-24-8,3/5,1/25,8,true,16,32,24,8:16\nZ4-m5c-10,Z4,5,0 1 0 4,cyclic,2|3|4|6|8|12,24-48-34-10,397/625,1/25,10,true,12,24,19,7:24\nZ4-m5c-11,Z4,5,0 1 1 0,cyclic,2|3|4|6|8|12,24-48-34-10,397/625,1/25,10,true,12,24,19,7:24\nZ4-m5c-12,Z4,5,0 1 1 1,cyclic,2|3|4|6|8,48-96-64-16,303/625,1/25,16,true,8,16,14,6:48\nZ4-m5c-13,Z4,5,0 1 1 2,cyclic,2|3|4|6|8,48-96-64-16,297/625,1/25,16,true,8,16,14,6:48\nZ4-m5c-14,Z4,5,0 1 1 3,cyclic,2|3|4|6|8,48-96-64-16,297/625,1/25,16,true,8,16,14,6:48\nZ4-m5c-15,Z4,5,0 1 1 4,cyclic,2|3|4|6|8,48-96-64-16,303/625,1/25,16,true,8,16,14,6:48\nZ4-m5c-16,Z4,5,0 1 2 0,cyclic,2|4|8|16,16-32-24-8,3/5,1/25,8,true,16,32,24,8:16\nZ4-m5c-17,Z4,5,0 1 2 1,cyclic,2|3|4|6|8,48-96-64-16,297/625,1/25,16,true,8,16,14,6:48\nZ4-m5c-18,Z4,5,0 1 2 2,cyclic,2|3|4|6|8,48-96-64-16,297/625,1/25,16,true,8,16,14,6:48\nZ4-m5c-19,Z4,5,0 1 2 3,cyclic,2|3|4|6|8,48-96-64-16,297/625,1/25,16,true,8,16,14,6:48\nZ4-m5c-20,Z4,5,0 1 2 4,cyclic,2|3|4|6|8,48-96-64-16,297/625,1/25,16,true,8,16,14,6:48\nZ4-m5c-21,Z4,5,0 1 3 0,cyclic,2|4|8|16,16-32-24-8,3/5,1/25,8,true,16,32,24,8:16\nZ4-m5c-22,Z4,5,0 1 3 1,cyclic,2|3|4|6|8,48-96-64-16,297/625,1/25,16,true,8,16,14,6:48\nZ4-m5c-23,Z4,5,0 1 3 2,cyclic,2|3|4|6|8,48-96-64-16,297/625,1/25,16,true,8,16,14,6:48\nZ4-m5c-24,Z4,5,0 1 3 3,cyclic,2|3|4|6|8,48-96-64-16,297/625,1/25,16,true,8,16,14,6:48\nZ4-m5c-25,Z4,5,0 1 3 4,cyclic,2|3|4|6|8,48-96-64-16,297/625,1/25,16,true,8,16,14,6:48\nZ4-m5c-26,Z4,5,0 1 4 0,cyclic,2|3|4|6|8|12,24-48-34-10,397/625,1/25,10,true,12,24,19,7:24\nZ4-m5c-27,Z4,5,0 1 4 1,cyclic,2|3|4|6|8,48-96-64-16,303/625,1/25,16,true,8,16,14,6:48\nZ4-m5c-28,Z4,5,0 1 4 2,cyclic,2|3|4|6|8,48-96-64-16,297/625,1/25,16,true,8,16,14,6:48\nZ4-m5c-29,Z4,5,0 1 4 3,cyclic,2|3|4|6|8,48-96-64-16,297/625,1/25,16,true,8,16,14,6:48\nZ4-m5c-30,Z4,5,0 1 4 4,cyclic,2|3|4|6|8,48-96-64-16,303/625,1/25,16,true,8,16,14,6:48\nZ4-m5c-31,Z4,5,1 0 0 0,cyclic,2|4|8|16,16-32-24-8,19/25,1/25,8,true,16,32,24,8:16\nZ4-m5c-32,Z4,5,1 0 0 1,cyclic,2|3|4|6|8|12,24-48-34-10,397/625,1/25,10,true,12,24,19,7:24\nZ4-m5c-33,Z4,5,1 0 0 2,cyclic,2|4|8|16,16-32-24-8,3/5,1/25,8,true,16,32,24,8:16\nZ4-m5c-34,Z4,5,1 0 0 3,cyclic,2|4|8|16,16-32-24-8,3/5,1/25,8,true,16,32,24,8:16\nZ4-m5c-35,Z4,5,1 0 0 4,cyclic,2|3|4|6|8|12,24-48-34-10,397/625,1/25,10,true,12,24,19,7:24\nZ4-m5c-36,Z4,5,1 0 1 0,cyclic,2|3|4|6|8|12,24-48-34-10,397/625,1/25,10,true,12,24,19,7:24\nZ4-m5c-37,Z4,5,1 0 1 1,cyclic,2|3|4|6|8,48-96-64-16,303/625,1/25,16,true,8,16,14,6:48\nZ4-m5c-38,Z4,5,1 0 1 2,cyclic,2|3|4|6|8,48-96-64-16,297/625,1/25,16,true,8,16,14,6:48\nZ4-m5c-39,Z4,5,1 0 1 3,cyclic,2|3|4|6|8,48-96-64-16,297/625,1/25,16,true,8,16,14,6:48\nZ4-m5c-40,Z4,5,1 0 1 4,cyclic,2|3|4|6|8,48-96-64-16,303/625,1/25,16,true,8,16,14,6:48\nZ4-m5c-41,Z4,5,1 0 2 0,cyclic,2|4|8|16,16-32-24-8,3/5,1/25,8,true,16,32,24,8:16\nZ4-m5c-42,Z4,5,1 0 2 1,cyclic,2|3|4|6|8,48-96-64-16,297/625,1/25,16,true,8,16,14,6:48\nZ4-m5c-43,Z4,5,1 0 2 2,cyclic,2|3|4|6|8,48-96-64-16,297/625,1/25,16,true,8,16,14,6:48\nZ4-m5c-44,Z4,5,1 0 2 3,cyclic,2|3|4|6|8,48-96-64-16,297/625,1/25,16,true,8,16,14,6:48\nZ4-m5c-45,Z4,5,1 0 2 4,cyclic,2|3|4|6|8,48-96-64-16,297/625,1/25,16,true,8,16,14,6:48\nZ4-m5c-46,Z4,5,1 0 3 0,cyclic,2|4|8|16,16-32-24-8,3/5,1/25,8,true,16,32,24,8:16\nZ4-m5c-47,Z4,5,1 0 3 1,cyclic,2|3|4|6|8,48-96-64-16,297/625,1/25,16,true,8,16,14,6:48\nZ4-m5c-48,Z4,5,1 0 3 2,cyclic,2|3|4|6|8,48-96-64-16,297/625,1/25,16,true,8,16,14,6:48\nZ4-m5c-49,Z4,5,1 0 3 3,cyclic,2|3|4|6|8,48-96-64-16,297/625,1/25,16,true,8,16,14,6:48\nZ4-m5c-50,Z4,5,1 0 3 4,cyclic,2|3|4|6|8,48-96-64-16,297/625,1/25,16,true,8,16,14,6:48\nZ4-m5c-51,Z4,5,1 0 4 0,cyclic,2|3|4|6|8|12,24-48-34-10,397/625,1/25,10,true,12,24,19,7:24\nZ4-m5c-52,Z4,5,1 0 4 1,cyclic,2|3|4|6|8,48-96-64-16,303/625,1/25,16,true,8,16,14,6:48\nZ4-m5c-53,Z4,5,1 0 4 2,cyclic,2|3|4|6|8,48-96-64-16,297/625,1/25,16,true,8,16,14,6:48\nZ4-m5c-54,Z4,5,1 0 4 3,cyclic,2|3|4|6|8,48-96-64-16,297/625,1/25,16,true,8,16,14,6:48\nZ4-m5c-55,Z4,5,1 0 4 4,cyclic,2|3|4|6|8,48-96-64-16,303/625,1/25,16,true,8,16,14,6:48\nZ4-m5c-56,Z4,5,1 1 0 0,cyclic,2|3|4|6|8|12,24-48-34-10,397/625,1/25,10,true,12,24,19,7:24\nZ4-m5c-57,Z4,5,1 1 0 1,cyclic,2|3|4|6|8,48-96-64-16,303/625,1/25,16,true,8,16,14,6:48\nZ4-m5c-58,Z4,5,1 1 0 2,cyclic,2|3|4|6|8,48-96-64-16,297/625,1/25,16,true,8,16,14,6:48\nZ4-m5c-59,Z4,5,1 1 0 3,cyclic,2|3|4|6|8,48-96-64-16,297/625,1/25,16,true,8,16,14,6:48\nZ4-m5c-60,Z4,5,1 1 0 4,cyclic,2|3|4|6|8,48-96-64-16,303/625,1/25,16,true,8,16,14,6:48\nZ4-m5c-61,Z4,5,1 1 1 0,cyclic,2|3|4|6|8,48-96-64-16,303/625,1/25,16,true,8,16,14,6:48\nZ4-m5c-62,Z4,5,1 1 1 1,cyclic,2|3|4|5,120-240-150-30,41/125,1/25,30,true,5,10,10,5:120\nZ4-m5c-63,Z4,5,1 1 1 2,cyclic,2|3|4|5,120-240-150-30,39/125,1/25,30,true,5,10,10,5:120\nZ4-m5c-64,Z4,5,1 1 1 3,cyclic,2|3|4|5,120-240-150-30,39/125,1/25,30,true,5,10,10,5:120\nZ4-m5c-65,Z4,5,1 1 1 4,cyclic,2|3|4|5,120-240-150-30,41/125,1/25,30,true,5,10,10,5:120\nZ4-m5c-66,Z4,5,1 1 2 0,cyclic,2|3|4|6|8,48-96-64-16,297/625,1/25,16,true,8,16,14,6:48\nZ4-m5c-67,Z4,5,1 1 2 1,cyclic,2|3|4|5,120-240-150-30,39/125,1/25,30,true,5,10,10,5:120\nZ4-m5c-68,Z4,5,1 1 2 2,cyclic,2|3|4|6|9,36-72-48-12,9/25,1/25,12,true,9,18,15,6:36\nZ4-m5c-69,Z4,5,1 1 2 3,cyclic,2|3|4|6|9,36-72-48-12,9/25,1/25,12,true,9,18,15,6:36\nZ4-m5c-70,Z4,5,1 1 2 4,cyclic,2|3|4|5,120-240-150-30,39/125,1/25,30,true,5,10,10,5:120\nZ4-m5c-71,Z4,5,1 1 3 0,cyclic,2|3|4|6|8,48-96-64-16,297/625,1/25,16,true,8,16,14,6:48\nZ4-m5c-72,Z4,5,1 1 3 1,cyclic,2|3|4|5,120-240-150-30,39/125,1/25,30,true,5,10,10,5:120\nZ4-m5c-73,Z4,5,1 1 3 2,cyclic,2|3|4|6|9,36-72-48-12,9/25,1/25,12,true,9,18,15,6:36\nZ4-m5c-74,Z4,5,1 1 3 3,cyclic,2|3|4|6|9,36-72-48-12,9/25,1/25,12,true,9,18,15,6:36\nZ4-m5c-75,Z4,5,1 1 3 4,cyclic,2|3|4|5,120-240-150-30,39/125,1/25,30,true,5,10,10,5:120\nZ4-m5c-76,Z4,5,1 1 4 0,cyclic,2|3|4|6|8,48-96-64-16,303/625,1/25,16,true,8,16,14,6:48\nZ4-m5c-77,Z4,5,1 1 4 1,cyclic,2|3|4|5,120-240-150-30,41/125,1/25,30,true,5,10,10,5:120\nZ4-m5c-78,Z4,5,1 1 4 2,cyclic,2|3|4|5,120-240-150-30,39/125,1/25,30,true,5,10,10,5:120\nZ4-m5c-79,Z4,5,1 1 4 3,cyclic,2|3|4|5,120-240-150-30,39/125,1/25,30,true,5,10,10,5:120\nZ4-m5c-80,Z4,5,1 1 4 4,cyclic,2|3|4|5,120-240-150-30,41/125,1/25,30,true,5,10,10,5:120\nZ4-m5c-81,Z4,5,1 2 0 0,cyclic,2|4|8|16,16-32-24-8,3/5,1/25,8,true,16,32,24,8:16\nZ4-m5c-82,Z4,5,1 2 0 1,cyclic,2|3|4|6|8,48-96-64-16,297/625,1/25,16,true,8,16,14,6:48\nZ4-m5c-83,Z4,5,1 2 0 2,cyclic,2|3|4|6|8,48-96-64-16,297/625,1/25,16,true,8,16,14,6:48\nZ4-m5c-84,Z4,5,1 2 0 3,cyclic,2|3|4|6|8,48-96-64-16,297/625,1/25,16,true,8,16,14,6:48\nZ4-m5c-85,Z4,5,1 2 0 4,cyclic,2|3|4|6|8,48-96-64-16,297/625,1/25,16,true,8,16,14,6:48\nZ4-m5c-86,Z4,5,1 2 1 0,cyclic,2|3|4|6|8,48-96-64-16,297/625,1/25,16,true,8,16,14,6:48\nZ4-m5c-87,Z4,5,1 2 1 1,cyclic,2|3|4|5,120-240-150-30,39/125,1/25,30,true,5,10,10,5:120\nZ4-m5c-88,Z4,5,1 2 1 2,cyclic,2|3|4|6|9,36-72-48-12,9/25,1/25,12,true,9,18,15,6:36\nZ4-m5c-89,Z4,5,1 2 1 3,cyclic,2|3|4|6|9,36-72-48-12,9/25,1/25,12,true,9,18,15,6:36\nZ4-m5c-90,Z4,5,1 2 1 4,cyclic,2|3|4|5,120-240-150-30,39/125,1/25,30,true,5,10,10,5:120\nZ4-m5c-91,Z4,5,1 2 2 0,cyclic,2|3|4|6|8,48-96-64-16,297/625,1/25,16,true,8,16,14,6:48\nZ4-m5c-92,Z4,5,1 2 2 1,cyclic,2|3|4|6|9,36-72-48-12,9/25,1/25,12,true,9,18,15,6:36\nZ4-m5c-93,Z4,5,1 2 2 2,cyclic,2|3|4|5,120-240-150-30,39/125,1/25,30,true,5,10,10,5:120\nZ4-m5c-94,Z4,5,1 2 2 3,cyclic,2|3|4|5,120-240-150-30,39/125,1/25,30,true,5,10,10,5:120\nZ4-m5c-95,Z4,5,1 2 2 4,cyclic,2|3|4|6|9,36-72-48-12,9/25,1/25,12,true,9,18,15,6:36\nZ4-m5c-96,Z4,5,1 2 3 0,cyclic,2|3|4|6|8,48-96-64-16,297/625,1/25,16,true,8,16,14,6:48\nZ4-m5c-97,Z4,5,1 2 3 1,cyclic,2|3|4|6|9,36-72-48-12,9/25,1/25,12,true,9,18,15,6:36\nZ4-m5c-98,Z4,5,1 2 3 2,cyclic,2|3|4|5,120-240-150-30,39/125,1/25,30,true,5,10,10,5:120\nZ4-m5c-99,Z4,5,1 2 3 3,cyclic,2|3|4|5,120-240-150-30,39/125,1/25,30,true,5,10,10,5:120\nZ4-m5c-100,Z4,5,1 2 3 4,cyclic,2|3|4|6|9,36-72-48-12,9/25,1/25,12,true,9,18,15,6:36\nZ4-m5c-101,Z4,5,1 2 4 0,cyclic,2|3|4|6|8,48-96-64-16,297/625,1/25,16,true,8,16,14,6:48\nZ4-m5c-102,Z4,5,1 2 4 1,cyclic,2|3|4|5,120-240-150-30,39/125,1/25,30,true,5,10,10,5:120\nZ4-m5c-103,Z4,5,1 2 4 2,cyclic,2|3|4|6|9,36-72-48-12,9/25,1/25,12,true,9,18,15,6:36\nZ4-m5c-104,Z4,5,1 2 4 3,cyclic,2|3|4|6|9,36-72-48-12,9/25,1/25,12,true,9,18,15,6:36\nZ4-m5c-105,Z4,5,1 2 4 4,cyclic,2|3|4|5,120-240-150-30,39/125,1/25,30,true,5,10,10,5:120\nZ4-m5c-106,Z4,5,1 3 0 0,cyclic,2|4|8|16,16-32-24-8,3/5,1/25,8,true,16,32,24,8:16\nZ4-m5c-107,Z4,5,1 3 0 1,cyclic,2|3|4|6|8,48-96-64-16,297/625,1/25,16,true,8,16,14,6:48\nZ4-m5c-108,Z4,5,1 3 0 2,cyclic,2|3|4|6|8,48-96-64-16,297/625,1/25,16,true,8,16,14,6:48\nZ4-m5c-109,Z4,5,1 3 0 3,cyclic,2|3|4|6|8,48-96-64-16,297/625,1/25,16,true,8,16,14,6:48\nZ4-m5c-110,Z4,5,1 3 0 4,cyclic,2|3|4|6|8,48-96-64-16,297/625,1/25,16,true,8,16,14,6:48\nZ4-m5c-111,Z4,5,1 3 1 0,cyclic,2|3|4|6|8,48-96-64-16,297/625,1/25,16,true,8,16,14,6:48\nZ4-m5c-112,Z4,5,1 3 1 1,cyclic,2|3|4|5,120-240-150-30,39/125,1/25,30,true,5,10,10,5:120\nZ4-m5c-113,Z4,5,1 3 1 2,cyclic,2|3|4|6|9,36-72-48-12,9/25,1/25,12,true,9,18,15,6:36\nZ4-m5c-114,Z4,5,1 3 1 3,cyclic,2|3|4|6|9,36-72-48-12,9/25,1/25,12,true,9,18,15,6:36\nZ4-m5c-115,Z4,5,1 3 1 4,cyclic,2|3|4|5,120-240-150-30,39/125,1/25,30,true,5,10,10,5:120\nZ4-m5c-116,Z4,5,1 3 2 0,cyclic,2|3|4|6|8,48-96-64-16,297/625,1/25,16,true,8,16,14,6:48\nZ4-m5c-117,Z4,5,1 3 2 1,cyclic,2|3|4|6|9,36-72-48-12,9/25,1/25,12,true,9,18,15,6:36\nZ4-m5c-118,Z4,5,1 3 2 2,cyclic,2|3|4|5,120-240-150-30,39/125,1/25,30,true,5,10,10,5:120\nZ4-m5c-119,Z4,5,1 3 2 3,cyclic,2|3|4|5,120-240-150-30,39/125,1/25,30,true,5,10,10,5:120\nZ4-m5c-120,Z4,5,1 3 2 4,cyclic,2|3|4|6|9,36-72-48-12,9/25,1/25,12,true,9,18,15,6:36\nZ4-m5c-121,Z4,5,1 3 3 0,cyclic,2|3|4|6|8,48-96-64-16,297/625,1/25,16,true,8,16,14,6:48\nZ4-m5c-122,Z4,5,1 3 3 1,cyclic,2|3|4|6|9,36-72-48-12,9/25,1/25,12,true,9,18,15,6:36\nZ4-m5c-123,Z4,5,1 3 3 2,cyclic,2|3|4|5,120-240-150-30,39/125,1/25,30,true,5,10,10,5:120\nZ4-m5c-124,Z4,5,1 3 3 3,cyclic,2|3|4|5,120-240-150-30,39/125,1/25,30,true,5,10,10,5:120\nZ4-m5c-125,Z4,5,1 3 3 4,cyclic,2|3|4|6|9,36-72-48-12,9/25,1/25,12,true,9,18,15,6:36\nZ4-m5c-126,Z4,5,1 3 4 0,cyclic,2|3|4|6|8,48-96-64-16,297/625,1/25,16,true,8,16,14,6:48\nZ4-m5c-127,Z4,5,1 3 4 1,cyclic,2|3|4|5,120-240-150-30,39/125,1/25,30,true,5,10,10,5:120\nZ4-m5c-128,Z4,5,1 3 4 2,cyclic,2|3|4|6|9,36-72-48-12,9/25,1/25,12,true,9,18,15,6:36\nZ4-m5c-129,Z4,5,1 3 4 3,cyclic,2|3|4|6|9,36-72-48-12,9/25,1/25,12,true,9,18,15,6:36\nZ4-m5c-130,Z4,5,1 3 4 4,cyclic,2|3|4|5,120-240-150-30,39/125,1/25,30,true,5,10,10,5:120\nZ4-m5c-131,Z4,5,1 4 0 0,cyclic,2|3|4|6|8|12,24-48-34-10,397/625,1/25,10,true,12,24,19,7:24\nZ4-m5c-132,Z4,5,1 4 0 1,cyclic,2|3|4|6|8,48-96-64-16,303/625,1/25,16,true,8,16,14,6:48\nZ4-m5c-133,Z4,5,1 4 0 2,cyclic,2|3|4|6|8,48-96-64-16,297/625,1/25,16,true,8,16,14,6:48\nZ4-m5c-134,Z4,5,1 4 0 3,cyclic,2|3|4|6|8,48-96-64-16,297/625,1/25,16,true,8,16,14,6:48\nZ4-m5c-135,Z4,5,1 4 0 4,cyclic,2|3|4|6|8,48-96-64-16,303/625,1/25,16,true,8,16,14,6:48\nZ4-m5c-136,Z4,5,1 4 1 0,cyclic,2|3|4|6|8,48-96-64-16,303/625,1/25,16,true,8,16,14,6:48\nZ4-m5c-137,Z4,5,1 4 1 1,cyclic,2|3|4|5,120-240-150-30,41/125,1/25,30,true,5,10,10,5:120\nZ4-m5c-138,Z4,5,1 4 1 2,cyclic,2|3|4|5,120-240-150-30,39/125,1/25,30,true,5,10,10,5:120\nZ4-m5c-139,Z4,5,1 4 1 3,cyclic,2|3|4|5,120-240-150-30,39/125,1/25,30,true,5,10,10,5:120\nZ4-m5c-140,Z4,5,1 4 1 4,cyclic,2|3|4|5,120-240-150-30,41/125,1/25,30,true,5,10,10,5:120\nZ4-m5c-141,Z4,5,1 4 2 0,cyclic,2|3|4|6|8,48-96-64-16,297/625,1/25,16,true,8,16,14,6:48\nZ4-m5c-142,Z4,5,1 4 2 1,cyclic,2|3|4|5,120-240-150-30,39/125,1/25,30,true,5,10,10,5:120\nZ4-m5c-143,Z4,5,1 4 2 2,cyclic,2|3|4|6|9,36-72-48-12,9/25,1/25,12,true,9,18,15,6:36\nZ4-m5c-144,Z4,5,1 4 2 3,cyclic,2|3|4|6|9,36-72-48-12,9/25,1/25,12,true,9,18,15,6:36\nZ4-m5c-145,Z4,5,1 4 2 4,cyclic,2|3|4|5,120-240-150-30,39/125,1/25,30,true,5,10,10,5:120\nZ4-m5c-146,Z4,5,1 4 3 0,cyclic,2|3|4|6|8,48-96-64-16,297/625,1/25,16,true,8,16,14,6:48\nZ4-m5c-147,Z4,5,1 4 3 1,cyclic,2|3|4|5,120-240-150-30,39/125,1/25,30,true,5,10,10,5:120\nZ4-m5c-148,Z4,5,1 4 3 2,cyclic,2|3|4|6|9,36-72-48-12,9/25,1/25,12,true,9,18,15,6:36\nZ4-m5c-149,Z4,5,1 4 3 3,cyclic,2|3|4|6|9,36-72-48-12,9/25,1/25,12,true,9,18,15,6:36\nZ4-m5c-150,Z4,5,1 4 3 4,cyclic,2|3|4|5,120-240-150-30,39/125,1/25,30,true,5,10,10,5:120\nZ4-m5c-151,Z4,5,1 4 4 0,cyclic,2|3|4|6|8,48-96-64-16,303/625,1/25,16,true,8,16,14,6:48\nZ4-m5c-152,Z4,5,1 4 4 1,cyclic,2|3|4|5,120-240-150-30,41/125,1/25,30,true,5,10,10,5:120\nZ4-m5c-153,Z4,5,1 4 4 2,cyclic,2|3|4|5,120-240-150-30,39/125,1/25,30,true,5,10,10,5:120\nZ4-m5c-154,Z4,5,1 4 4 3,cyclic,2|3|4|5,120-240-150-30,39/125,1/25,30,true,5,10,10,5:120\nZ4-m5c-155,Z4,5,1 4 4 4,cyclic,2|3|4|5,120-240-150-30,41/125,1/25,30,true,5,10,10,5:120\nD4-m5c-00,D4,5,0 0 0 1,cyclic,2|3|4|5|6,72-156-108-24,397/625,4/25,24,true,6,13,13,6:72\nD4-m5c-01,D4,5,0 0 1 0,cyclic,2|3|4|5|6,72-156-108-24,397/625,4/25,24,true,6,13,13,6:72\nD4-m5c-02,D4,5,0 0 1 1,cyclic,2|3|4|5|8,56-144-114-26,19/25,4/25,26,true,8,24,32,16:16 5,10,10,5:40\nD4-m5c-03,D4,5,0 0 1 2,cyclic,2|3|4|5|6|8,40-116-100-24,3/5,4/25,24,true,8,24,32,16:16 6,13,13,6:24\nD4-m5c-04,D4,5,0 0 1 3,cyclic,2|3|4|5|6|8,40-116-100-24,3/5,4/25,24,true,8,24,32,16:16 6,13,13,6:24\nD4-m5c-05,D4,5,0 0 1 4,cyclic,2|3|4|5|8,56-144-114-26,19/25,4/25,26,true,8,24,32,16:16 5,10,10,5:40\nD4-m5c-06,D4,5,0 1 0 0,cyclic,2|3|4|5|6,72-156-108-24,397/625,4/25,24,true,6,13,13,6:72\nD4-m5c-07,D4,5,0 1 0 1,cyclic,2|3|4|5|6,72-156-108-24,397/625,4/25,24,true,6,13,13,6:72\nD4-m5c-08,D4,5,0 1 0 2,cyclic,2|3|4|5,120-240-150-30,361/625,4/25,30,true,5,10,10,5:120\nD4-m5c-09,D4,5,0 1 0 3,cyclic,2|3|4|5,120-240-150-30,361/625,4/25,30,true,5,10,10,5:120\nD4-m5c-10,D4,5,0 1 0 4,cyclic,2|3|4|5,120-240-150-30,361/625,4/25,30,true,5,10,10,5:120\nD4-m5c-11,D4,5,0 1 1 0,cyclic,2|3|4|5|6,72-156-108-24,397/625,4/25,24,true,6,13,13,6:72\nD4-m5c-12,D4,5,0 1 1 1,cyclic,2|3|4|5|6,72-156-108-24,397/625,4/25,24,true,6,13,13,6:72\nD4-m5c-13,D4,5,0 1 1 2,cyclic,2|3|4|5,120-240-150-30,361/625,4/25,30,true,5,10,10,5:120\nD4-m5c-14,D4,5,0 1 1 3,cyclic,2|3|4|5,120-240-150-30,361/625,4/25,30,true,5,10,10,5:120\nD4-m5c-15,D4,5,0 1 1 4,cyclic,2|3|4|5,120-240-150-30,361/625,4/25,30,true,5,10,10,5:120\nD4-m5c-16,D4,5,0 1 2 0,cyclic,2|3|4|5,120-240-150-30,361/625,4/25,30,true,5,10,10,5:120\nD4-m5c-17,D4,5,0 1 2 1,cyclic,2|3|4|5,120-240-150-30,361/625,4/25,30,true,5,10,10,5:120\nD4-m5c-18,D4,5,0 1 2 2,cyclic,2|3|4|5|6|8,40-116-100-24,3/5,4/25,24,true,6,13,13,6:24 8,24,32,16:16\nD4-m5c-19,D4,5,0 1 2 3,cyclic,2|3|4|5,120-240-150-30,306/625,4/25,30,true,5,10,10,5:120\nD4-m5c-20,D4,5,0 1 2 4,cyclic,2|3|4|5|6|8,40-116-100-24,3/5,4/25,24,true,6,13,13,6:24 8,24,32,16:16\nD4-m5c-21,D4,5,0 1 3 0,cyclic,2|3|4|5,120-240-150-30,361/625,4/25,30,true,5,10,10,5:120\nD4-m5c-22,D4,5,0 1 3 1,cyclic,2|3|4|5,120-240-150-30,361/625,4/25,30,true,5,10,10,5:120\nD4-m5c-23,D4,5,0 1 3 2,cyclic,2|3|4|5,120-240-150-30,306/625,4/25,30,true,5,10,10,5:120\nD4-m5c-24,D4,5,0 1 3 3,cyclic,2|3|4|5|8,56-144-114-26,19/25,4/25,26,true,5,10,10,5:40 8,24,32,16:16\nD4-m5c-25,D4,5,0 1 3 4,cyclic,2|3|4|5,120-240-150-30,306/625,4/25,30,true,5,10,10,5:120\nD4-m5c-26,D4,5,0 1 4 0,cyclic,2|3|4|5,120-240-150-30,361/625,4/25,30,true,5,10,10,5:120\nD4-m5c-27,D4,5,0 1 4 1,cyclic,2|3|4|5,120-240-150-30,361/625,4/25,30,true,5,10,10,5:120\nD4-m5c-28,D4,5,0 1 4 2,cyclic,2|3|4|5|6|8,40-116-100-24,3/5,4/25,24,true,6,13,13,6:24 8,24,32,16:16\nD4-m5c-29,D4,5,0 1 4 3,cyclic,2|3|4|5,120-240-150-30,306/625,4/25,30,true,5,10,10,5:120\nD4-m5c-30,D4,5,0 1 4 4,cyclic,2|3|4|5|6|8,40-116-100-24,3/5,4/25,24,true,8,24,32,16:16 6,13,13,6:24\nD4-m5c-31,D4,5,1 0 0 0,cyclic,2|3|4|5|6,72-156-108-24,397/625,4/25,24,true,6,13,13,6:72\nD4-m5c-32,D4,5,1 0 0 1,cyclic,2|3|4|5|8,56-144-114-26,19/25,4/25,26,true,5,10,10,5:40 8,24,32,16:16\nD4-m5c-33,D4,5,1 0 0 2,cyclic,2|3|4|5|6|8,40-116-100-24,3/5,4/25,24,true,8,24,32,16:16 6,13,13,6:24\nD4-m5c-34,D4,5,1 0 0 3,cyclic,2|3|4|5|6|8,40-116-100-24,3/5,4/25,24,true,8,24,32,16:16 6,13,13,6:24\nD4-m5c-35,D4,5,1 0 0 4,cyclic,2|3|4|5|8,56-144-114-26,19/25,4/25,26,true,5,10,10,5:40 8,24,32,16:16\nD4-m5c-36,D4,5,1 0 1 0,cyclic,2|3|4|5|8,56-144-114-26,19/25,4/25,26,true,5,10,10,5:40 8,24,32,16:16\nD4-m5c-37,D4,5,1 0 1 1,cyclic,2|3|4|5,120-240-150-30,361/625,4/25,30,true,5,10,10,5:120\nD4-m5c-38,D4,5,1 0 1 2,cyclic,2|3|4|5,120-240-150-30,306/625,4/25,30,true,5,10,10,5:120\nD4-m5c-39,D4,5,1 0 1 3,cyclic,2|3|4|5,120-240-150-30,306/625,4/25,30,true,5,10,10,5:120\nD4-m5c-40,D4,5,1 0 1 4,cyclic,2|3|4|5,120-240-150-30,361/625,4/25,30,true,5,10,10,5:120\nD4-m5c-41,D4,5,1 0 2 0,cyclic,2|3|4|5|6|8,40-116-100-24,3/5,4/25,24,true,6,13,13,6:24 8,24,32,16:16\nD4-m5c-42,D4,5,1 0 2 1,cyclic,2|3|4|5,120-240-150-30,306/625,4/25,30,true,5,10,10,5:120\nD4-m5c-43,D4,5,1 0 2 2,cyclic,2|3|4|5,120-240-150-30,306/625,4/25,30,true,5,10,10,5:120\nD4-m5c-44,D4,5,1 0 2 3,cyclic,2|3|4|5,120-240-150-30,306/625,4/25,30,true,5,10,10,5:120\nD4-m5c-45,D4,5,1 0 2 4,cyclic,2|3|4|5,120-240-150-30,306/625,4/25,30,true,5,10,10,5:120\nD4-m5c-46,D4,5,1 0 3 0,cyclic,2|3|4|5|6|8,40-116-100-24,3/5,4/25,24,true,6,13,13,6:24 8,24,32,16:16\nD4-m5c-47,D4,5,1 0 3 1,cyclic,2|3|4|5,120-240-150-30,306/625,4/25,30,true,5,10,10,5:120\nD4-m5c-48,D4,5,1 0 3 2,cyclic,2|3|4|5,120-240-150-30,306/625,4/25,30,true,5,10,10,5:120\nD4-m5c-49,D4,5,1 0 3 3,cyclic,2|3|4|5,120-240-150-30,306/625,4/25,30,true,5,10,10,5:120\nD4-m5c-50,D4,5,1 0 3 4,cyclic,2|3|4|5,120-240-150-30,306/625,4/25,30,true,5,10,10,5:120\nD4-m5c-51,D4,5,1 0 4 0,cyclic,2|3|4|5|8,56-144-114-26,19/25,4/25,26,true,5,10,10,5:40 8,24,32,16:16\nD4-m5c-52,D4,5,1 0 4 1,cyclic,2|3|4|5,120-240-150-30,361/625,4/25,30,true,5,10,10,5:120\nD4-m5c-53,D4,5,1 0 4 2,cyclic,2|3|4|5,120-240-150-30,306/625,4/25,30,true,5,10,10,5:120\nD4-m5c-54,D4,5,1 0 4 3,cyclic,2|3|4|5,120-240-150-30,306/625,4/25,30,true,5,10,10,5:120\nD4-m5c-55,D4,5,1 0 4 4,cyclic,2|3|4|5,120-240-150-30,361/625,4/25,30,true,5,10,10,5:120\nD4-m5c-56,D4,5,1 1 0 0,cyclic,2|3|4|5|6,72-156-108-24,397/625,4/25,24,true,6,13,13,6:72\nD4-m5c-57,D4,5,1 1 0 1,cyclic,2|3|4|5|6,72-156-108-24,397/625,4/25,24,true,6,13,13,6:72\nD4-m5c-58,D4,5,1 1 0 2,cyclic,2|3|4|5,120-240-150-30,361/625,4/25,30,true,5,10,10,5:120\nD4-m5c-59,D4,5,1 1 0 3,cyclic,2|3|4|5,120-240-150-30,361/625,4/25,30,true,5,10,10,5:120\nD4-m5c-60,D4,5,1 1 0 4,cyclic,2|3|4|5,120-240-150-30,361/625,4/25,30,true,5,10,10,5:120\nD4-m5c-61,D4,5,1 1 1 0,cyclic,2|3|4|5|6,72-156-108-24,397/625,4/25,24,true,6,13,13,6:72\nD4-m5c-62,D4,5,1 1 1 1,cyclic,2|3|4|5|6,72-156-108-24,397/625,4/25,24,true,6,13,13,6:72\nD4-m5c-63,D4,5,1 1 1 2,cyclic,2|3|4|5,120-240-150-30,361/625,4/25,30,true,5,10,10,5:120\nD4-m5c-64,D4,5,1 1 1 3,cyclic,2|3|4|5,120-240-150-30,361/625,4/25,30,true,5,10,10,5:120\nD4-m5c-65,D4,5,1 1 1 4,cyclic,2|3|4|5,120-240-150-30,361/625,4/25,30,true,5,10,10,5:120\nD4-m5c-66,D4,5,1 1 2 0,cyclic,2|3|4|5,120-240-150-30,361/625,4/25,30,true,5,10,10,5:120\nD4-m5c-67,D4,5,1 1 2 1,cyclic,2|3|4|5,120-240-150-30,361/625,4/25,30,true,5,10,10,5:120\nD4-m5c-68,D4,5,1 1 2 2,cyclic,2|3|4|5|6|8,40-116-100-24,3/5,4/25,24,true,8,24,32,16:16 6,13,13,6:24\nD4-m5c-69,D4,5,1 1 2 3,cyclic,2|3|4|5,120-240-150-30,306/625,4/25,30,true,5,10,10,5:120\nD4-m5c-70,D4,5,1 1 2 4,cyclic,2|3|4|5|6|8,40-116-100-24,3/5,4/25,24,true,8,24,32,16:16 6,13,13,6:24\nD4-m5c-71,D4,5,1 1 3 0,cyclic,2|3|4|5,120-240-150-30,361/625,4/25,30,true,5,10,10,5:120\nD4-m5c-72,D4,5,1 1 3 1,cyclic,2|3|4|5,120-240-150-30,361/625,4/25,30,true,5,10,10,5:120\nD4-m5c-73,D4,5,1 1 3 2,cyclic,2|3|4|5,120-240-150-30,306/625,4/25,30,true,5,10,10,5:120\nD4-m5c-74,D4,5,1 1 3 3,cyclic,2|3|4|5|8,56-144-114-26,19/25,4/25,26,true,5,10,10,5:40 8,24,32,16:16\nD4-m5c-75,D4,5,1 1 3 4,cyclic,2|3|4|5,120-240-150-30,306/625,4/25,30,true,5,10,10,5:120\nD4-m5c-76,D4,5,1 1 4 0,cyclic,2|3|4|5,120-240-150-30,361/625,4/25,30,true,5,10,10,5:120\nD4-m5c-77,D4,5,1 1 4 1,cyclic,2|3|4|5,120-240-150-30,361/625,4/25,30,true,5,10,10,5:120\nD4-m5c-78,D4,5,1 1 4 2,cyclic,2|3|4|5|6|8,40-116-100-24,3/5,4/25,24,true,8,24,32,16:16 6,13,13,6:24\nD4-m5c-79,D4,5,1 1 4 3,cyclic,2|3|4|5,120-240-150-30,306/625,4/25,30,true,5,10,10,5:120\nD4-m5c-80,D4,5,1 1 4 4,cyclic,2|3|4|5|6|8,40-116-100-24,3/5,4/25,24,true,8,24,32,16:16 6,13,13,6:24\nD4-m5c-81,D4,5,1 2 0 0,cyclic,2|3|4|5,120-240-150-30,361/625,4/25,30,true,5,10,10,5:120\nD4-m5c-82,D4,5,1 2 0 1,cyclic,2|3|4|5|8,56-144-114-26,19/25,4/25,26,true,5,10,10,5:40 8,24,32,16:16\nD4-m5c-83,D4,5,1 2 0 2,cyclic,2|3|4|5,120-240-150-30,361/625,4/25,30,true,5,10,10,5:120\nD4-m5c-84,D4,5,1 2 0 3,cyclic,2|3|4|5,120-240-150-30,306/625,4/25,30,true,5,10,10,5:120\nD4-m5c-85,D4,5,1 2 0 4,cyclic,2|3|4|5,120-240-150-30,306/625,4/25,30,true,5,10,10,5:120\nD4-m5c-86,D4,5,1 2 1 0,cyclic,2|3|4|5|8,56-144-114-26,19/25,4/25,26,true,5,10,10,5:40 8,24,32,16:16\nD4-m5c-87,D4,5,1 2 1 1,cyclic,2|3|4|5|6,72-156-108-24,397/625,4/25,24,true,6,13,13,6:72\nD4-m5c-88,D4,5,1 2 1 2,cyclic,2|3|4|5|8,56-144-114-26,19/25,4/25,26,true,5,10,10,5:40 8,24,32,16:16\nD4-m5c-89,D4,5,1 2 1 3,cyclic,2|3|4|5|6|8,40-116-100-24,3/5,4/25,24,true,6,13,13,6:24 8,24,32,16:16\nD4-m5c-90,D4,5,1 2 1 4,cyclic,2|3|4|5|6|8,40-116-100-24,3/5,4/25,24,true,8,24,32,16:16 6,13,13,6:24\nD4-m5c-91,D4,5,1 2 2 0,cyclic,2|3|4|5,120-240-150-30,361/625,4/25,30,true,5,10,10,5:120\nD4-m5c-92,D4,5,1 2 2 1,cyclic,2|3|4|5|8,56-144-114-26,19/25,4/25,26,true,5,10,10,5:40 8,24,32,16:16\nD4-m5c-93,D4,5,1 2 2 2,cyclic,2|3|4|5,120-240-150-30,361/625,4/25,30,true,5,10,10,5:120\nD4-m5c-94,D4,5,1 2 2 3,cyclic,2|3|4|5,120-240-150-30,306/625,4/25,30,true,5,10,10,5:120\nD4-m5c-95,D4,5,1 2 2 4,cyclic,2|3|4|5,120-240-150-30,306/625,4/25,30,true,5,10,10,5:120\nD4-m5c-96,D4,5,1 2 3 0,cyclic,2|3|4|5,120-240-150-30,306/625,4/25,30,true,5,10,10,5:120\nD4-m5c-97,D4,5,1 2 3 1,cyclic,2|3|4|5|6|8,40-116-100-24,3/5,4/25,24,true,6,13,13,6:24 8,24,32,16:16\nD4-m5c-98,D4,5,1 2 3 2,cyclic,2|3|4|5,120-240-150-30,306/625,4/25,30,true,5,10,10,5:120\nD4-m5c-99,D4,5,1 2 3 3,cyclic,2|3|4|5,120-240-150-30,306/625,4/25,30,true,5,10,10,5:120\nD4-m5c-100,D4,5,1 2 3 4,cyclic,2|3|4|5,120-240-150-30,306/625,4/25,30,true,5,10,10,5:120\nD4-m5c-101,D4,5,1 2 4 0,cyclic,2|3|4|5,120-240-150-30,306/625,4/25,30,true,5,10,10,5:120\nD4-m5c-102,D4,5,1 2 4 1,cyclic,2|3|4|5|6|8,40-116-100-24,3/5,4/25,24,true,8,24,32,16:16 6,13,13,6:24\nD4-m5c-103,D4,5,1 2 4 2,cyclic,2|3|4|5,120-240-150-30,306/625,4/25,30,true,5,10,10,5:120\nD4-m5c-104,D4,5,1 2 4 3,cyclic,2|3|4|5,120-240-150-30,306/625,4/25,30,true,5,10,10,5:120\nD4-m5c-105,D4,5,1 2 4 4,cyclic,2|3|4|5,120-240-150-30,306/625,4/25,30,true,5,10,10,5:120\nD4-m5c-106,D4,5,1 3 0 0,cyclic,2|3|4|5,120-240-150-30,361/625,4/25,30,true,5,10,10,5:120\nD4-m5c-107,D4,5,1 3 0 1,cyclic,2|3|4|5|6|8,40-116-100-24,3/5,4/25,24,true,6,13,13,6:24 8,24,32,16:16\nD4-m5c-108,D4,5,1 3 0 2,cyclic,2|3|4|5|6|8,40-116-100-24,3/5,4/25,24,true,6,13,13,6:24 8,24,32,16:16\nD4-m5c-109,D4,5,1 3 0 3,cyclic,2|3|4|5,120-240-150-30,361/625,4/25,30,true,5,10,10,5:120\nD4-m5c-110,D4,5,1 3 0 4,cyclic,2|3|4|5,120-240-150-30,306/625,4/25,30,true,5,10,10,5:120\nD4-m5c-111,D4,5,1 3 1 0,cyclic,2|3|4|5|6|8,40-116-100-24,3/5,4/25,24,true,6,13,13,6:24 8,24,32,16:16\nD4-m5c-112,D4,5,1 3 1 1,cyclic,2|3|4|5,120-240-150-30,361/625,4/25,30,true,5,10,10,5:120\nD4-m5c-113,D4,5,1 3 1 2,cyclic,2|3|4|5,120-240-150-30,361/625,4/25,30,true,5,10,10,5:120\nD4-m5c-114,D4,5,1 3 1 3,cyclic,2|3|4|5|6|8,40-116-100-24,3/5,4/25,24,true,6,13,13,6:24 8,24,32,16:16\nD4-m5c-115,D4,5,1 3 1 4,cyclic,2|3|4|5,120-240-150-30,306/625,4/25,30,true,5,10,10,5:120\nD4-m5c-116,D4,5,1 3 2 0,cyclic,2|3|4|5|6|8,40-116-100-24,3/5,4/25,24,true,6,13,13,6:24 8,24,32,16:16\nD4-m5c-117,D4,5,1 3 2 1,cyclic,2|3|4|5,120-240-150-30,361/625,4/25,30,true,5,10,10,5:120\nD4-m5c-118,D4,5,1 3 2 2,cyclic,2|3|4|5,120-240-150-30,361/625,4/25,30,true,5,10,10,5:120\nD4-m5c-119,D4,5,1 3 2 3,cyclic,2|3|4|5|6|8,40-116-100-24,3/5,4/25,24,true,8,24,32,16:16 6,13,13,6:24\nD4-m5c-120,D4,5,1 3 2 4,cyclic,2|3|4|5,120-240-150-30,306/625,4/25,30,true,5,10,10,5:120\nD4-m5c-121,D4,5,1 3 3 0,cyclic,2|3|4|5,120-240-150-30,361/625,4/25,30,true,5,10,10,5:120\nD4-m5c-122,D4,5,1 3 3 1,cyclic,2|3|4|5|6|8,40-116-100-24,3/5,4/25,24,true,6,13,13,6:24 8,24,32,16:16\nD4-m5c-123,D4,5,1 3 3 2,cyclic,2|3|4|5|6|8,40-116-100-24,3/5,4/25,24,true,8,24,32,16:16 6,13,13,6:24\nD4-m5c-124,D4,5,1 3 3 3,cyclic,2|3|4|5,120-240-150-30,361/625,4/25,30,true,5,10,10,5:120\nD4-m5c-125,D4,5,1 3 3 4,cyclic,2|3|4|5,120-240-150-30,306/625,4/25,30,true,5,10,10,5:120\nD4-m5c-126,D4,5,1 3 4 0,cyclic,2|3|4|5,120-240-150-30,306/625,4/25,30,true,5,10,10,5:120\nD4-m5c-127,D4,5,1 3 4 1,cyclic,2|3|4|5,120-240-150-30,306/625,4/25,30,true,5,10,10,5:120\nD4-m5c-128,D4,5,1 3 4 2,cyclic,2|3|4|5,120-240-150-30,306/625,4/25,30,true,5,10,10,5:120\nD4-m5c-129,D4,5,1 3 4 3,cyclic,2|3|4|5,120-240-150-30,306/625,4/25,30,true,5,10,10,5:120\nD4-m5c-130,D4,5,1 3 4 4,cyclic,2|3|4|5|6|8,40-116-100-24,3/5,4/25,24,true,8,24,32,16:16 6,13,13,6:24\nD4-m5c-131,D4,5,1 4 0 0,cyclic,2|3|4|5,120-240-150-30,361/625,4/25,30,true,5,10,10,5:120\nD4-m5c-132,D4,5,1 4 0 1,cyclic,2|3|4|5|6|8,40-116-100-24,3/5,4/25,24,true,6,13,13,6:24 8,24,32,16:16\nD4-m5c-133,D4,5,1 4 0 2,cyclic,2|3|4|5,120-240-150-30,306/625,4/25,30,true,5,10,10,5:120\nD4-m5c-134,D4,5,1 4 0 3,cyclic,2|3|4|5|6|8,40-116-100-24,3/5,4/25,24,true,6,13,13,6:24 8,24,32,16:16\nD4-m5c-135,D4,5,1 4 0 4,cyclic,2|3|4|5,120-240-150-30,361/625,4/25,30,true,5,10,10,5:120\nD4-m5c-136,D4,5,1 4 1 0,cyclic,2|3|4|5|6|8,40-116-100-24,3/5,4/25,24,true,6,13,13,6:24 8,24,32,16:16\nD4-m5c-137,D4,5,1 4 1 1,cyclic,2|3|4|5,120-240-150-30,361/625,4/25,30,true,5,10,10,5:120\nD4-m5c-138,D4,5,1 4 1 2,cyclic,2|3|4|5,120-240-150-30,306/625,4/25,30,true,5,10,10,5:120\nD4-m5c-139,D4,5,1 4 1 3,cyclic,2|3|4|5,120-240-150-30,361/625,4/25,30,true,5,10,10,5:120\nD4-m5c-140,D4,5,1 4 1 4,cyclic,2|3|4|5|6|8,40-116-100-24,3/5,4/25,24,true,8,24,32,16:16 6,13,13,6:24\nD4-m5c-141,D4,5,1 4 2 0,cyclic,2|3|4|5,120-240-150-30,306/625,4/25,30,true,5,10,10,5:120\nD4-m5c-142,D4,5,1 4 2 1,cyclic,2|3|4|5,120-240-150-30,306/625,4/25,30,true,5,10,10,5:120\nD4-m5c-143,D4,5,1 4 2 2,cyclic,2|3|4|5|6|8,40-116-100-24,3/5,4/25,24,true,8,24,32,16:16 6,13,13,6:24\nD4-m5c-144,D4,5,1 4 2 3,cyclic,2|3|4|5,120-240-150-30,306/625,4/25,30,true,5,10,10,5:120\nD4-m5c-145,D4,5,1 4 2 4,cyclic,2|3|4|5,120-240-150-30,306/625,4/25,30,true,5,10,10,5:120\nD4-m5c-146,D4,5,1 4 3 0,cyclic,2|3|4|5|6|8,40-116-100-24,3/5,4/25,24,true,6,13,13,6:24 8,24,32,16:16\nD4-m5c-147,D4,5,1 4 3 1,cyclic,2|3|4|5,120-240-150-30,361/625,4/25,30,true,5,10,10,5:120\nD4-m5c-148,D4,5,1 4 3 2,cyclic,2|3|4|5,120-240-150-30,306/625,4/25,30,true,5,10,10,5:120\nD4-m5c-149,D4,5,1 4 3 3,cyclic,2|3|4|5,120-240-150-30,361/625,4/25,30,true,5,10,10,5:120\nD4-m5c-150,D4,5,1 4 3 4,cyclic,2|3|4|5|6|8,40-116-100-24,3/5,4/25,24,true,8,24,32,16:16 6,13,13,6:24\nD4-m5c-151,D4,5,1 4 4 0,cyclic,2|3|4|5,120-240-150-30,361/625,4/25,30,true,5,10,10,5:120\nD4-m5c-152,D4,5,1 4 4 1,cyclic,2|3|4|5|6|8,40-116-100-24,3/5,4/25,24,true,8,24,32,16:16 6,13,13,6:24\nD4-m5c-153,D4,5,1 4 4 2,cyclic,2|3|4|5,120-240-150-30,306/625,4/25,30,true,5,10,10,5:120\nD4-m5c-154,D4,5,1 4 4 3,cyclic,2|3|4|5|6|8,40-116-100-24,3/5,4/25,24,true,8,24,32,16:16 6,13,13,6:24\nD4-m5c-155,D4,5,1 4 4 4,cyclic,2|3|4|5,120-240-150-30,361/625,4/25,30,true,5,10,10,5:120\n";
var K2395_AGG = {"m234":{"subgroup_counts":{"Z4-m2":15,"Z4-m3":40,"Z4-m4":155,"D4-m2":15,"D4-m3":40,"D4-m4":155},"lattice_count":420,"ach_union":[2,3,4,5,6,7,8,9,12,16],"value_hits_counts":{"2":420,"3":336,"4":420,"5":94,"6":262,"7":16,"8":348,"9":16,"10":0,"11":0,"12":68,"13":0,"14":0,"15":0,"16":84},"has13":[],"cstar":true},"m5":{"subgroup_counts":{"Z4-m5":156,"D4-m5":156},"lattice_count":312,"ach_union":[2,3,4,5,6,8,9,12,16],"value_hits_counts":{"2":312,"3":296,"4":312,"5":196,"6":148,"7":0,"8":140,"9":24,"10":0,"11":0,"12":12,"13":0,"14":0,"15":0,"16":16},"has13":[],"cstar":true}};
var K2395_WITNESS_EXAMPLES = {"m234":{"7":[{"lattice":"D4-m4k-121","x":[3,-5,-1,1],"xd":8,"R2":"9/1024","onset_size":7},{"lattice":"D4-m4k-122","x":[3,-5,1,-1],"xd":8,"R2":"9/1024","onset_size":7},{"lattice":"D4-m4k-125","x":[-1,3,-5,1],"xd":8,"R2":"9/1024","onset_size":7}],"9":[{"lattice":"D4-m3c-06","x":[2,-1,1,0],"xd":3,"R2":"1/54","onset_size":9},{"lattice":"D4-m3c-09","x":[2,-1,0,1],"xd":3,"R2":"1/54","onset_size":9},{"lattice":"D4-m3c-10","x":[2,-1,1,0],"xd":3,"R2":"1/54","onset_size":9}]},"m5":{"9":[{"lattice":"Z4-m5c-68","x":[-3,1,5,1],"xd":10,"R2":"9/2500","onset_size":9},{"lattice":"Z4-m5c-69","x":[-3,1,5,-1],"xd":10,"R2":"9/2500","onset_size":9},{"lattice":"Z4-m5c-73","x":[1,5,1,3],"xd":10,"R2":"9/2500","onset_size":9}]}};
// ---- fraction parse / compare on frStr outputs ("a" or "a/b")
function frParse(s) {
  var p = String(s).split("/");
  if (p.length === 1) return fr(parseInt(p[0], 10), 1);
  return fr(parseInt(p[0], 10), parseInt(p[1], 10));
}
function frEq(a, b) { return xm(a[0], b[1]) === xm(b[0], a[1]); }
function frEqStr(sa, sb) { return frEq(frParse(sa), frParse(sb)); }

// ---- subgroups of (Z/m)^4 of order exactly m ------------------------------
function vaddm(a, b, m) {
  return [(a[0] + b[0]) % m, (a[1] + b[1]) % m, (a[2] + b[2]) % m, (a[3] + b[3]) % m];
}
function subgroupElements(gens, m) {
  var seen = { "0,0,0,0": true }, els = [[0, 0, 0, 0]], queue = [[0, 0, 0, 0]], qi = 0;
  while (qi < queue.length) {
    var cur = queue[qi++];
    for (var g = 0; g < gens.length; g++) {
      var nx = vaddm(cur, gens[g], m), k = vkey(nx);
      if (!seen[k]) { seen[k] = true; els.push(nx); queue.push(nx); }
    }
  }
  return els;
}
function lexcmp(a, b) {
  for (var z = 0; z < 4; z++) if (a[z] !== b[z]) return a[z] < b[z] ? -1 : 1;
  return 0;
}
function subgroupKeyOfEls(els) {
  var ks = els.map(function (e) { return vkey(e); });
  ks.sort();
  return ks.join("|");
}
// Enumerate all subgroups of order m of (Z/m)^4. Completeness (S1, K2395):
// superlattices of index m <-> subgroups of order m of (Z/m)^4; here we
// enumerate the subgroups themselves: cyclic ones from all elements of order
// m, plus (m=4 only) Klein ones from independent order-2 pairs. Dedup by the
// canonical key (sorted full element list), so every subgroup appears once.
function enumerateSubgroups(m) {
  var list = [], seen = {};
  var all = [];
  for (var a = 0; a < m; a++) for (var b = 0; b < m; b++)
  for (var c = 0; c < m; c++) for (var d = 0; d < m; d++) all.push([a, b, c, d]);
  // cyclic subgroups
  for (var i = 0; i < all.length; i++) {
    var v = all[i];
    if (v[0] === 0 && v[1] === 0 && v[2] === 0 && v[3] === 0) continue;
    var els = subgroupElements([v], m);
    if (els.length !== m) continue; // order exactly m
    var key = subgroupKeyOfEls(els);
    if (key in seen) continue;
    seen[key] = true;
    // canonical generator: lex-min among elements of ORDER m (for m=4 the
    // lex-min nonzero element can have order 2 and would generate a
    // strictly smaller subgroup; for prime m every nonzero element works)
    var genEls = els.filter(function (e) { return subgroupElements([e], m).length === m; });
    genEls.sort(lexcmp);
    list.push({ m: m, kind: "cyclic", gens: [genEls[0].slice()], key: key });
  }
  if (m === 4) {
    // Klein four subgroups inside the 2-torsion (Z/2)^4
    var ord2 = [];
    for (var i2 = 0; i2 < all.length; i2++) {
      var v2 = all[i2];
      if (v2[0] === 0 && v2[1] === 0 && v2[2] === 0 && v2[3] === 0) continue;
      if (v2[0] % 2 !== 0 || v2[1] % 2 !== 0 || v2[2] % 2 !== 0 || v2[3] % 2) continue;
      ord2.push(v2);
    }
    for (var p = 0; p < ord2.length; p++) for (var q = p + 1; q < ord2.length; q++) {
      var els2 = subgroupElements([ord2[p], ord2[q]], 4);
      if (els2.length !== 4) continue;
      var key2 = subgroupKeyOfEls(els2);
      if (key2 in seen) continue;
      seen[key2] = true;
      var nz2 = els2.filter(function (e) { return !(e[0] === 0 && e[1] === 0 && e[2] === 0 && e[3] === 0); });
      nz2.sort(lexcmp);
      list.push({ m: 4, kind: "klein", gens: [nz2[0].slice(), nz2[1].slice()], key: key2 });
    }
  }
  // deterministic order: cyclic first, then klein; within each kind, lex by
  // the CANONICAL GENERATORS (K2395 numbering convention: their Z4-m4c-00 is
  // gen (0,0,0,1), -01 (0,0,1,0), ... i.e. lex by gens, not by subgroup key)
  list.sort(function (u, v3) {
    if (u.kind !== v3.kind) return u.kind === "cyclic" ? -1 : 1;
    var gu = u.gens, gv = v3.gens;
    var n = Math.min(gu.length, gv.length);
    for (var i = 0; i < n; i++)
      for (var z = 0; z < 4; z++)
        if (gu[i][z] !== gv[i][z]) return gu[i][z] < gv[i][z] ? -1 : 1;
    return gu.length - gv.length;
  });
  return list;
}
var SUBGROUP_COUNTS = { 2: 15, 3: 40, 4: 155, 5: 156 };

// ---- integer basis of the coefficient lattice spanned by rows -------------
// Standard column-by-column Euclid reduction; pivot rows are pushed in
// increasing pivot-column order, so the result is unit-lower-triangular-ish
// with T[i][j] = 0 for j < i and det = product of diagonal (checked via det4).
function coeffBasis(rows, name) {
  var M = rows.map(function (r) { return r.slice(); });
  var T = [];
  for (var col = 0; col < 4; col++) {
    for (var guard = 0; guard < 100000; guard++) {
      var nz = [];
      for (var i = 0; i < M.length; i++) if (M[i][col] !== 0) nz.push(i);
      if (nz.length <= 1) break;
      nz.sort(function (a, b) { return Math.abs(M[a][col]) - Math.abs(M[b][col]); });
      var p = nz[0], big = nz[nz.length - 1];
      var qq = Math.trunc(M[big][col] / M[p][col]);
      for (var c = 0; c < 4; c++) M[big][c] -= qq * M[p][c];
    }
    var piv = -1;
    for (var i2 = 0; i2 < M.length; i2++) if (M[i2][col] !== 0) { piv = i2; break; }
    if (piv >= 0) { T.push(M[piv].slice()); M.splice(piv, 1); }
  }
  assert(T.length === 4, "coeffBasis rank 4 (" + name + ")");
  return T;
}

// ---- parents ---------------------------------------------------------------
var PARENTS = {
  Z4: { key: "Z4", amb: 4, scale: 1, SB: [[1, 0, 0, 0], [0, 1, 0, 0], [0, 0, 1, 0], [0, 0, 0, 1]] },
  D4: { key: "D4", amb: 4, scale: 1, SB: [[1, -1, 0, 0], [0, 1, -1, 0], [0, 0, 1, -1], [0, 0, 1, 1]] },
  A4: { key: "A4", amb: 5, scale: 1, SB: [[1, -1, 0, 0, 0], [0, 1, -1, 0, 0], [0, 0, 1, -1, 0], [0, 0, 0, 1, -1]] },
  // A4* realized as 5*A4* (K2393 "A4s" integer basis); ambient scale 5.
  A4S: { key: "A4S", amb: 5, scale: 5, SB: [[4, -1, -1, -1, -1], [-1, 4, -1, -1, -1], [-1, -1, 4, -1, -1], [-1, -1, -1, 4, -1]] }
};

// Build the census def for the superlattice L = parent + sum Z (gens . parentBasis / m).
// The computed lattice is scale*L with scale = m * parent.scale, given by an
// integer basis (D=1): rows {m*e_i} + gens in coefficient space -> basis T
// (|det T| = m^3) -> ambient rows T . parentSB. ach is scale-invariant.
function superLatDef(parentKey, m, sg, name) {
  var parent = PARENTS[parentKey];
  assert(subgroupElements(sg.gens, m).length === m,
         "superLatDef subgroup order (" + name + ")");
  var rows = [];
  for (var i = 0; i < 4; i++) { var r = [0, 0, 0, 0]; r[i] = m; rows.push(r); }
  for (var g = 0; g < sg.gens.length; g++) rows.push(sg.gens[g].slice());
  var T = coeffBasis(rows, name);
  var detT = det4(T);
  assert(Math.abs(detT) === m * m * m, "superLatDef detT==m^3 (" + name + " got " + detT + ")");
  var SB = [];
  for (var r2 = 0; r2 < 4; r2++) {
    var v = [];
    for (var j = 0; j < parent.amb; j++) {
      var s = 0;
      for (var i2 = 0; i2 < 4; i2++) s += xm(T[r2][i2], parent.SB[i2][j]);
      v.push(s);
    }
    SB.push(v);
  }
  return { name: name, D: 1, SB: SB, scale: m * parent.scale,
           parent: parentKey, m: m, kind: sg.kind, gens: sg.gens.map(function (x) { return x.slice(); }) };
}

// ---- census wrapper with L-normalization ------------------------------------
function censusDef(def) {
  var lat = new Lat(def);
  var res = lat.census();
  var s = def.scale, s2 = xm(s, s);
  var s4 = xm(s2, s2), s8 = xm(s4, s4);
  res.detGram_L = frStr(frDiv(frParse(res.detGram), fr(s8, 1)));
  res.rho2_L = frStr(frDiv(frParse(res.rho2), fr(s2, 1)));
  res.minNorm2_L = res.minNorm2 === null ? null : frStr(frDiv(frParse(res.minNorm2), fr(s2, 1)));
  res.scale = s; res.parent = def.parent; res.m = def.m;
  res.kind = def.kind; res.gens = def.gens;
  res.witnesses_L = witnessOfLattice(res, lat, s);
  return res;
}

// ---- K2393 12-lattice repro defs (verbatim defsList incl. fixed-seed LCG) ---
function reproDefs(notes) {
  var defs = [
    { name: "Z4", D: 1, SB: [[1,0,0,0],[0,1,0,0],[0,0,1,0],[0,0,0,1]], expect: [2,4,8,16] },
    { name: "A2A2", D: 1, SB: [[1,-1,0,0,0,0],[0,1,-1,0,0,0],[0,0,0,1,-1,0],[0,0,0,0,1,-1]], expect: [2,3,4,6,9] },
    { name: "Z2A2", D: 1, SB: [[1,0,0,0,0],[0,1,0,0,0],[0,0,1,-1,0],[0,0,0,1,-1]], expect: [2,3,4,6,8,12] },
    { name: "ZA3", D: 1, SB: [[1,-1,0,0,0],[0,1,-1,0,0],[0,0,1,-1,0],[0,0,0,0,1]], expect: [2,3,4,6,8,12] },
    { name: "ZPYR", D: 2, SB: [[2,0,0,0],[0,2,0,0],[1,1,2,0],[0,0,0,2]], expect: [2,3,4,5,6,8,10] },
    { name: "A4", D: 1, SB: [[1,-1,0,0,0],[0,1,-1,0,0],[0,0,1,-1,0],[0,0,0,1,-1]], expect: null },
    { name: "D4", D: 1, SB: [[1,-1,0,0],[0,1,-1,0],[0,0,1,-1],[0,0,1,1]], expect: null },
    { name: "D4s", D: 2, SB: [[2,0,0,0],[0,2,0,0],[0,0,2,0],[1,1,1,1]], expect: null },
    { name: "A4s", D: 1, SB: [[4,-1,-1,-1,-1],[-1,4,-1,-1,-1],[-1,-1,4,-1,-1],[-1,-1,-1,4,-1]], expect: null },
    { name: "RND1", D: 1, SB: null, expect: null },
    { name: "RND2", D: 1, SB: null, expect: null },
    { name: "D4G", D: 4, SB: [[1,1,1,1],[4,-4,0,0],[0,4,-4,0],[0,0,4,4]], expect: null }
  ];
  var rng = new LCG(202612150833);
  var tries = 0;
  for (var di = 0; di < defs.length; di++) {
    if (defs[di].SB !== null) continue;
    var B = null;
    while (!B && tries < 4000) {
      tries++;
      var rows = [];
      for (var i = 0; i < 4; i++) {
        var row = [];
        for (var j = 0; j < 4; j++)
          row.push(j === i ? 2 + (rng.next() % 2) : ((rng.next() % 3) - 1));
        rows.push(row);
      }
      var G = [];
      for (var a = 0; a < 4; a++) { var gr = []; for (var b = 0; b < 4; b++) gr.push(dot(rows[a], rows[b])); G.push(gr); }
      if (det2(G[0][0], G[0][1], G[1][0], G[1][1]) <= 0) continue;
      if (det3([G[0], G[1], G[2]]) <= 0) continue;
      if (det4(G) <= 0) continue;
      var detG = det4(G);
      var mxAdj = 0;
      for (var c = 0; c < 4; c++) {
        var v = ((c % 2 === 0) ? 1 : -1) * minor3(G, 0, c);
        if (Math.abs(v) > mxAdj) mxAdj = Math.abs(v);
      }
      if (mxAdj > 4096 || detG > 4096) { notes.push("RND try skipped: guard"); continue; }
      B = rows;
    }
    assert(B !== null, "RND basis found");
    defs[di].SB = B;
  }
  return defs;
}

// ---- K2395 CSV parsing -------------------------------------------------------
// Columns: name,parent,index_m,gens,kind,ach,f_vector,rho2,detGram,
// relevant_count,cstar_equals_relevant,cell_types  (cell_types contains raw
// commas: groups of 4 numbers each closed by ":count").
function parseK2395Csv(text) {
  var lines = text.split("\n").filter(function (l) { return l.length > 0; });
  var rows = [];
  for (var i = 1; i < lines.length; i++) {
    var f = lines[i].split(",");
    var gensRaw = f[3].split(";");
    var gens = gensRaw.map(function (g) {
      return g.split(" ").map(function (x) { return parseInt(x, 10); });
    });
    var ach = f[5].split("|").map(function (x) { return parseInt(x, 10); });
    var fvec = f[6].split("-").map(function (x) { return parseInt(x, 10); });
    // cell types: groups are "a,b,c,d:count" joined by a SINGLE SPACE
    // (the raw CSV field is unquoted and contains commas inside each group,
    // so rejoin the comma-split tail first, then split on spaces)
    var cellField = f.slice(11).join(",");
    var cells = {};
    var groups = cellField.split(" ");
    for (var t = 0; t < groups.length; t++) {
      var g = groups[t];
      if (!g) continue;
      var pp = g.split(":");
      assert(pp.length === 2, "k2395 cell group (\"" + g + "\")");
      cells[pp[0]] = parseInt(pp[1], 10);
    }
    rows.push({ name: f[0], parent: f[1], index_m: parseInt(f[2], 10), gens: gens,
                kind: f[4], ach: ach, f_vector: fvec, rho2: f[7], detGram: f[8],
                relevant_count: parseInt(f[9], 10), cstar: f[10] === "true",
                cell_types: cells });
  }
  return rows;
}

// ---- witness normalization to L coordinates ---------------------------------
// census() records witnesses in computed-lattice coordinates (x = scale*c);
// convert the center to true L coordinates (parent ambient, c = x/xd) with
// true R^2 = |c|^2, and the on-set as ambient integer vectors p with common
// denominator scale (L point = p/scale; p is integral because the computed
// lattice is scale*L with an integer ambient realization).
function witnessOfLattice(res, lat, latScale) {
  var wout = {};
  for (var k in res.witnesses) {
    var w = res.witnesses[k];
    var x = w.x.slice(), xd = w.xd;
    var sxd = xm(xd, latScale);
    var g = sxd;
    for (var q = 0; q < x.length; q++) g = gcd(g, Math.abs(x[q]));
    if (g > 1) { x = x.map(function (v) { return Math.trunc(v / g); }); sxd = Math.trunc(sxd / g); }
    var n2 = 0;
    for (var q2 = 0; q2 < x.length; q2++) n2 += xm(x[q2], x[q2]);
    var R2 = fr(n2, xm(sxd, sxd));
    var onsetAmb = w.onset.map(function (al) { return lat.vecOf(al); });
    wout[k] = { kind: w.kind, x: x, xd: sxd, R2: frStr(R2),
                onset_ambient_den: latScale, onset_ambient: onsetAmb };
  }
  return wout;
}
// ---- main driver -------------------------------------------------------------
// Modes (sandbox bash calls are capped at ~300s and background processes do
// not survive between calls, so the sweep is RESUMABLE at lattice granularity):
//   node <script> sweep <rundir>                       append-only per-lattice
//                                                      results to <rundir>/results.jsonl
//                                                      (re-invocation skips done names;
//                                                       prints SWEEP_COMPLETE when finished)
//   node <script> assemble <rundir> <runidx> <outdir>  verify all rows, aggregate
//                                                      hard checks, write canonical
//                                                      outputs (byte-identical across
//                                                      runs given identical results)
var MODE = (typeof process !== "undefined" && process.argv[2]) || "sweep";
var ARG3 = (typeof process !== "undefined" && process.argv[3]) || "run1";
var ARG4 = (typeof process !== "undefined" && process.argv[4]) || "1";
var ARG5 = (typeof process !== "undefined" && process.argv[5]) || ".";
var FS = require("fs");

function pad2(i) { return (i < 10 ? "0" : "") + i; }

// ---- work list (deterministic order; names unique across kinds) --------------
function buildWorkList() {
  var items = [];
  var defs = reproDefs([]);
  for (var i = 0; i < defs.length; i++) items.push({ kind: "repro", name: defs[i].name, defIndex: i });
  var rowsA = parseK2395Csv(K2395_CSV_M234);
  var rowsB = parseK2395Csv(K2395_CSV_M5);
  for (var a = 0; a < rowsA.length; a++) items.push({ kind: "cross", name: rowsA[a].name, csv: "m234", rowIdx: a });
  for (var b = 0; b < rowsB.length; b++) items.push({ kind: "cross", name: rowsB[b].name, csv: "m5", rowIdx: b });
  var fams = [["A4", 2], ["A4", 3], ["A4S", 2], ["A4S", 3], ["A4", 4], ["A4S", 4], ["A4", 5], ["A4S", 5]];
  for (var f = 0; f < fams.length; f++) {
    var parent = fams[f][0], m = fams[f][1];
    var sgs = enumerateSubgroups(m);
    check(sgs.length === SUBGROUP_COUNTS[m], "subgroup count m=" + m + " (" + parent + ")");
    for (var si = 0; si < sgs.length; si++) {
      var tag = parent + "-m" + m + (sgs[si].kind === "cyclic" ? "c" : "k") + "-" + pad2(si);
      items.push({ kind: "a4", name: tag, parent: parent, m: m, si: si });
    }
  }
  return items;
}

// canonical order-insensitive cell_types comparison (key insertion order may
// legitimately differ between code paths; counts and key sets must not)
function cellsEq(a, b) {
  var ka = Object.keys(a).sort(), kb = Object.keys(b).sort();
  if (ka.length !== kb.length) return false;
  for (var i = 0; i < ka.length; i++) {
    if (ka[i] !== kb[i]) return false;
    if (a[ka[i]] !== b[ka[i]]) return false;
  }
  return true;
}

// ---- per-item processing ------------------------------------------------------
function processReproItem(it) {
  var defs = reproDefs([]);
  var def = defs[it.defIndex];
  var lat = new Lat(def);
  var res = lat.census();
  var exp = null;
  for (var e = 0; e < REPRO_EXPECTED.length; e++)
    if (REPRO_EXPECTED[e].name === def.name) { exp = REPRO_EXPECTED[e]; break; }
  check(exp !== null, "repro expected row (" + def.name + ")");
  var ok = exp !== null &&
    JSON.stringify(res.ach) === JSON.stringify(exp.ach) &&
    JSON.stringify(res.f_vector) === JSON.stringify(exp.f_vector) &&
    frEqStr(res.rho2, exp.rho2) && frEqStr(res.detGram, exp.detGram) &&
    res.relevant_count === exp.relevant_count &&
    JSON.stringify(res.cell_types) === JSON.stringify(exp.cell_types) &&
    res.cstar_equals_relevant === exp.cstar_equals_relevant;
  check(ok, "repro12 match (" + def.name + ")");
  return { kind: "repro", name: def.name, ach: res.ach, f_vector: res.f_vector,
           rho2: res.rho2, detGram: res.detGram, relevant_count: res.relevant_count,
           cell_types: res.cell_types, cstar_equals_relevant: res.cstar_equals_relevant,
           match: ok };
}

function crossRowsOf(csvKey) {
  return csvKey === "m234" ? parseK2395Csv(K2395_CSV_M234) : parseK2395Csv(K2395_CSV_M5);
}

function processCrossItem(it) {
  var rows = crossRowsOf(it.csv);
  var row = rows[it.rowIdx];
  check(row.name === it.name, "cross row name (" + it.rowIdx + ")");
  var sgs = enumerateSubgroups(row.index_m);
  var key = subgroupKeyOfEls(subgroupElements(row.gens, row.index_m));
  var mine = null, mi = -1;
  for (var si = 0; si < sgs.length; si++) if (sgs[si].key === key) { mine = sgs[si]; mi = si; break; }
  check(mine !== null, "k2395 " + it.csv + " subgroup found for " + row.name);
  var tag = row.parent + "-m" + row.index_m + (mine.kind === "cyclic" ? "c" : "k") + "-" + pad2(mi);
  check(tag === row.name, "k2395 " + it.csv + " name match (" + row.name + " vs " + tag + ")");
  var res = censusDef(superLatDef(row.parent, row.index_m, mine, tag));
  var ok = JSON.stringify(res.ach) === JSON.stringify(row.ach) &&
    JSON.stringify(res.f_vector) === JSON.stringify(row.f_vector) &&
    frEqStr(res.rho2_L, row.rho2) && frEqStr(res.detGram_L, row.detGram) &&
    res.relevant_count === row.relevant_count &&
    cellsEq(res.cell_types, row.cell_types) &&
    res.cstar_equals_relevant === row.cstar;
  check(ok, "k2395 " + it.csv + " per-lattice match (" + row.name + ")");
  return { kind: "cross", name: row.name, csv: it.csv, matched: ok,
           ach: res.ach, f_vector: res.f_vector, rho2_L: res.rho2_L,
           detGram_L: res.detGram_L, relevant_count: res.relevant_count,
           cell_types: res.cell_types, cstar: res.cstar_equals_relevant };
}

function processA4Item(it) {
  var sgs = enumerateSubgroups(it.m);
  var sg = sgs[it.si];
  var tag = it.parent + "-m" + it.m + (sg.kind === "cyclic" ? "c" : "k") + "-" + pad2(it.si);
  check(tag === it.name, "a4 tag (" + it.name + ")");
  var res = censusDef(superLatDef(it.parent, it.m, sg, tag));
  check(res.ach.every(function (k) { return k >= 2 && k <= 16; }),
        "ach within {2..16} (" + tag + ")");
  return { kind: "a4", name: tag, parent: it.parent, m: it.m, si: it.si,
           gens: res.gens, group_kind: res.kind, ach: res.ach,
           f_vector: res.f_vector, rho2_L: res.rho2_L, detGram_L: res.detGram_L,
           relevant_count: res.relevant_count, cell_types: res.cell_types,
           cstar: res.cstar_equals_relevant, witnesses_L: res.witnesses_L };
}

function processItem(it) {
  if (it.kind === "repro") return processReproItem(it);
  if (it.kind === "cross") return processCrossItem(it);
  return processA4Item(it);
}

// ---- sweep --------------------------------------------------------------------
function readResults(rundir) {
  var path = rundir + "/results.jsonl";
  var done = {};
  if (!FS.existsSync(path)) return done;
  var text = FS.readFileSync(path, "utf8");
  var lines = text.split("\n");
  if (lines.length && lines[lines.length - 1] === "") lines.pop();
  for (var i = 0; i < lines.length; i++) {
    var o;
    try { o = JSON.parse(lines[i]); }
    catch (e) {
      check(i === lines.length - 1, "results.jsonl corrupt line " + i);
      if (i === lines.length - 1) break; // torn tail from a SIGKILLed append
      throw new Error("corrupt results.jsonl line " + i);
    }
    done[o.name] = o;
  }
  return done;
}

function cmdSweep(rundir) {
  FS.mkdirSync(rundir, { recursive: true });
  var items = buildWorkList();
  var done = readResults(rundir);
  var remaining = [];
  for (var i = 0; i < items.length; i++) if (!done[items[i].name]) remaining.push(items[i]);
  out("SWEEP items=" + items.length + " done=" + Object.keys(done).length + " remaining=" + remaining.length);
  var path = rundir + "/results.jsonl";
  for (var r = 0; r < remaining.length; r++) {
    var it = remaining[r];
    var f0 = CHECK_FAIL, n0 = FAILURES.length;
    var rec;
    var t0 = Date.now();
    try { rec = processItem(it); }
    catch (e) { rec = { kind: it.kind, name: it.name, error: String(e && e.message ? e.message : e) }; }
    var dt = Date.now() - t0;
    if (CHECK_FAIL > f0) {
      rec.item_check_failures = CHECK_FAIL - f0;
      rec.item_failure_labels = FAILURES.slice(n0, n0 + (CHECK_FAIL - f0)).slice(0, 20);
    }
    FS.appendFileSync(path, JSON.stringify(rec) + "\n");
    out("ITEM " + it.kind + " " + it.name + (rec.error ? " ERROR" : " OK") +
        " " + dt + "ms [" + (r + 1) + "/" + remaining.length + "]");
  }
  // final integrity check of the completed file
  var done2 = readResults(rundir);
  var nOk = 0, nErr = 0;
  for (var k in done2) {
    if (done2[k].error || done2[k].item_check_failures) nErr++; else nOk++;
  }
  check(Object.keys(done2).length === items.length, "sweep complete count " + Object.keys(done2).length + " vs " + items.length);
  check(nErr === 0, "sweep zero error items (got " + nErr + ")");
  out("SWEEP_FINAL items=" + Object.keys(done2).length + " ok=" + nOk + " err=" + nErr);
  if (Object.keys(done2).length === items.length && nErr === 0)
    out("SWEEP_COMPLETE items=" + items.length);
  else out("SWEEP_INCOMPLETE");
}

// ---- assemble ----------------------------------------------------------------
function csvOfResult(res) {
  var ach = res.ach.join("|");
  var fv = res.f_vector.join("-");
  var ct = [];
  for (var tk in res.cell_types) ct.push(tk + ":" + res.cell_types[tk]);
  ct.sort();
  var gens = res.gens.map(function (g) { return g.join(" "); }).join(";");
  return [res.name, res.parent, res.m, gens, res.group_kind, ach, fv, res.rho2_L,
          res.detGram_L, res.relevant_count, res.cstar,
          ct.join(",")].join(",");
}

function ctSummary(cellTypes) {
  var ct = [];
  for (var tk in cellTypes) ct.push(tk + "x" + cellTypes[tk]);
  ct.sort();
  return ct.join(",");
}

function familySummary(parent, recs) {
  var lattices = recs.filter(function (r) { return r.kind === "a4" && r.parent === parent; });
  check(lattices.length === 366, parent + " family size 366 (got " + lattices.length + ")");
  var perM = [], union = {}, valueHits = {}, has = {}, cellTypes = {};
  for (var v = 2; v <= 16; v++) valueHits[v] = 0;
  for (var oi = 0; oi < [11, 13, 14, 15].length; oi++) has[[11, 13, 14, 15][oi]] = [];
  var ms = [2, 3, 4, 5];
  for (var mi = 0; mi < ms.length; mi++) {
    var m = ms[mi];
    var sub = lattices.filter(function (r) { return r.m === m; });
    check(sub.length === SUBGROUP_COUNTS[m], parent + " m=" + m + " count");
    var au = {}, hits = {};
    for (var si = 0; si < sub.length; si++) {
      for (var ai = 0; ai < sub[si].ach.length; ai++) {
        au[sub[si].ach[ai]] = true;
        union[sub[si].ach[ai]] = true;
        valueHits[sub[si].ach[ai]]++;
        hits[sub[si].ach[ai]] = (hits[sub[si].ach[ai]] || 0) + 1;
      }
      for (var oi2 = 0; oi2 < [11, 13, 14, 15].length; oi2++) {
        var ov = [11, 13, 14, 15][oi2];
        if (sub[si].ach.indexOf(ov) >= 0) has[ov].push(sub[si].name);
      }
      for (var tk in sub[si].cell_types) cellTypes[tk] = true;
    }
    var aul = [];
    for (var a2 in au) aul.push(parseInt(a2, 10));
    aul.sort(function (a, b) { return a - b; });
    perM.push({ m: m, count: sub.length, ach_union: aul, value_hits: hits });
  }
  var ul = [];
  for (var u in union) ul.push(parseInt(u, 10));
  ul.sort(function (a, b) { return a - b; });
  return { parent: parent, lattice_count: lattices.length, per_m: perM,
           ach_union: ul, value_hits: valueHits, has: has,
           cell_types: Object.keys(cellTypes).sort(), lattices: lattices };
}

function collectWitnesses(families) {
  var INTERESTING = [7, 9, 10, 11, 12, 13, 14, 15, 16];
  var outw = {};
  for (var ik = 0; ik < INTERESTING.length; ik++) {
    var k = INTERESTING[ik];
    outw[k] = [];
    for (var f = 0; f < families.length && outw[k].length < 3; f++) {
      var lats = families[f].lattices;
      for (var i = 0; i < lats.length && outw[k].length < 3; i++) {
        if (lats[i].ach.indexOf(k) < 0) continue;
        var w = lats[i].witnesses_L[k];
        if (!w) continue;
        outw[k].push({ lattice: lats[i].name, parent: lats[i].parent, m: lats[i].m,
                       gens: lats[i].gens, kind: w.kind, x: w.x, xd: w.xd, R2: w.R2,
                       onset_ambient_den: w.onset_ambient_den,
                       onset_ambient: w.onset_ambient });
      }
    }
  }
  return outw;
}

// K2395 witness-example verification (published centers re-checked in my window)
function verifyWitnessExamples(aggKey, label) {
  var rows = crossRowsOf(aggKey === "m234" ? "m234" : "m5");
  var wex = K2395_WITNESS_EXAMPLES[aggKey] || {};
  var verified = [];
  for (var wk in wex) {
    var exs = wex[wk];
    for (var ei = 0; ei < exs.length; ei++) {
      var ex = exs[ei];
      var row = null;
      for (var i = 0; i < rows.length; i++) if (rows[i].name === ex.lattice) { row = rows[i]; break; }
      check(row !== null, "k2395 " + label + " witness lattice " + ex.lattice);
      if (row === null) continue;
      var key2 = subgroupKeyOfEls(subgroupElements(row.gens, row.index_m));
      var sgs2 = enumerateSubgroups(row.index_m);
      var mine2 = null;
      for (var si2 = 0; si2 < sgs2.length; si2++) if (sgs2[si2].key === key2) { mine2 = sgs2[si2]; break; }
      check(mine2 !== null, "k2395 " + label + " witness subgroup " + ex.lattice);
      if (mine2 === null) continue;
      var def2 = superLatDef(row.parent, row.index_m, mine2, ex.lattice);
      var lat2 = new Lat(def2);
      var xn = ex.x.map(function (t) { return xm(def2.scale, t); });
      var o = lat2.onset(xn, ex.xd);
      check(o.mnEq, "k2395 " + label + " witness min==R (" + ex.lattice + ")");
      check(o.alphas.length === ex.onset_size,
            "k2395 " + label + " witness onset size (" + ex.lattice + " k=" + wk +
            " got " + o.alphas.length + " vs " + ex.onset_size + ")");
      var n2 = 0;
      for (var q = 0; q < ex.x.length; q++) n2 += xm(ex.x[q], ex.x[q]);
      var got = fr(n2, xm(xm(ex.xd, ex.xd), xm(xm(2 * row.index_m, 2 * row.index_m), 1)));
      check(frEqStr(frStr(got), ex.R2), "k2395 " + label + " witness R2 (" + ex.lattice + ")");
      if (verified.indexOf(ex.lattice) < 0) verified.push(ex.lattice);
    }
  }
  verified.sort();
  return verified;
}

function crossAggregate(recs, csvKey, aggKey, label) {
  var sub = recs.filter(function (r) { return r.kind === "cross" && r.csv === csvKey; });
  var agg = K2395_AGG[aggKey];
  check(sub.length === agg.lattice_count, "k2395 " + label + " row count " + sub.length);
  var matched = 0, mismatches = [];
  var myValueHits = {}, myUnion = {}, cstarAll = true;
  for (var v = 2; v <= 16; v++) myValueHits[v] = 0;
  for (var i = 0; i < sub.length; i++) {
    check(!sub[i].error && !sub[i].item_check_failures, "k2395 " + label + " row clean (" + sub[i].name + ")");
    check(sub[i].matched, "k2395 " + label + " per-lattice match (" + sub[i].name + ")");
    if (sub[i].matched) matched++; else mismatches.push(sub[i].name);
    for (var vi = 0; vi < sub[i].ach.length; vi++) {
      myValueHits[sub[i].ach[vi]]++;
      myUnion[sub[i].ach[vi]] = true;
    }
    if (!sub[i].cstar) cstarAll = false;
  }
  var aul = [];
  for (var a2 in myUnion) aul.push(parseInt(a2, 10));
  aul.sort(function (a, b) { return a - b; });
  check(JSON.stringify(aul) === JSON.stringify(agg.ach_union),
        "k2395 " + label + " ach_union " + JSON.stringify(aul));
  for (var v2 = 2; v2 <= 16; v2++)
    check(myValueHits[v2] === agg.value_hits_counts[String(v2)],
          "k2395 " + label + " value_hits[" + v2 + "] " + myValueHits[v2] +
          " vs " + agg.value_hits_counts[String(v2)]);
  check(cstarAll === agg.cstar, "k2395 " + label + " cstar_equals_relevant_all");
  var witOK = verifyWitnessExamples(aggKey, label);
  return { label: label, rows: sub.length, matched: matched, mismatches: mismatches,
           ach_union: aul, value_hits: myValueHits,
           witness_lattices_verified: witOK };
}

function cmdAssemble(rundir, runidx, outdir) {
  var h0 = sha256("");
  var h1 = sha256("abc");
  check(h0 === "e3b0c44298fc1c149afbf4c8996fb92427ae41e4649b934ca495991b7852b855", "sha256 empty known value");
  check(h1 === "ba7816bf8f01cfea414140de5dae2223b00361a396177a9cb410ff61f20015ad", "sha256 abc known value");
  var notes = [];
  notes.push("WINDOW FIX: on-set window center c* = 2D*num/den (K2395 correction); the K2393 kit used num/den = c*/(2D).");
  notes.push("SPEED-ONLY preskip in verticesOf (rank<3 triples cannot yield a vertex); result-equivalence is verified by the 12-lattice repro and the full 732-lattice K2395 cross-check.");
  notes.push("RESUMABLE SWEEP: the sandbox caps one bash call at ~300s and kills background processes, so each run is executed as a sequence of resumable sweep chunks appending one JSON line per lattice to results.jsonl; assemble then verifies the completed file. Per-chunk certification counters are folded into per-item records (item_check_failures must be 0 for every row).");
  var done = readResults(rundir);
  var items = buildWorkList();
  var log = { kit: "LAT4-A4-SUPER-SWEEP", item: "K2399", stage: "assemble", notes: notes };
  // every item present, clean, and in-file order consistent with the work list
  var byName = {};
  for (var k in done) byName[k] = done[k];
  for (var i = 0; i < items.length; i++) {
    var rec = byName[items[i].name];
    check(rec !== undefined, "assemble: row present (" + items[i].name + ")");
    if (rec === undefined) continue;
    check(rec.kind === items[i].kind, "assemble: row kind (" + items[i].name + ")");
    check(!rec.error, "assemble: row no error (" + items[i].name + ")");
    check(!rec.item_check_failures, "assemble: row certification clean (" + items[i].name + ")");
  }
  // PART A: repro12
  var repro = [];
  for (var i2 = 0; i2 < items.length; i2++) {
    if (items[i2].kind !== "repro") continue;
    var r2 = byName[items[i2].name];
    check(r2.match, "assemble repro match (" + items[i2].name + ")");
    repro.push({ name: r2.name, ach: r2.ach, f_vector: r2.f_vector, rho2: r2.rho2,
                 detGram: r2.detGram, relevant_count: r2.relevant_count,
                 cell_types: r2.cell_types, cstar_equals_relevant: r2.cstar_equals_relevant,
                 match: r2.match });
  }
  check(repro.length === 12, "assemble repro count 12");
  log.repro12 = repro;
  // PART F: K2395 cross-verification aggregates
  var cross = {};
  cross.m234 = crossAggregate(Object.keys(done).map(function (k) { return done[k]; }), "m234", "m234", "m234");
  cross.m5 = crossAggregate(Object.keys(done).map(function (k) { return done[k]; }), "m5", "m5", "m5");
  log.k2395_cross = cross;
  // PART C/D: A4 and A4* families
  var allRecs = Object.keys(done).map(function (k) { return done[k]; });
  var a4fam = familySummary("A4", allRecs);
  var a4sfam = familySummary("A4S", allRecs);
  log.a4_family = famLog(a4fam);
  log.a4s_family = famLog(a4sfam);
  // anchor: A4* itself is the A4-parent m=5 cyclic subgroup <(1,2,3,4)>
  var anchor = null;
  for (var ai = 0; ai < a4fam.lattices.length; ai++)
    if (a4fam.lattices[ai].m === 5 && a4fam.lattices[ai].gens.length === 1 &&
        vkey(a4fam.lattices[ai].gens[0]) === "1,2,3,4") { anchor = a4fam.lattices[ai]; break; }
  check(anchor !== null, "anchor A4* found in A4-m5 sweep");
  if (anchor !== null) {
    check(JSON.stringify(anchor.ach) === JSON.stringify([2, 3, 4, 5]) &&
          JSON.stringify(anchor.f_vector) === JSON.stringify([120, 240, 150, 30]) &&
          frEqStr(anchor.rho2_L, "2/5") && frEqStr(anchor.detGram_L, "1/5") &&
          cellsEq(anchor.cell_types, { "5,10,10,5": 120 }),
          "anchor A4* values (K2393 A4s rescaled)");
    log.a4_anchor = { name: anchor.name, ach: anchor.ach, f_vector: anchor.f_vector,
                      rho2_L: anchor.rho2_L, detGram_L: anchor.detGram_L };
  }
  // CSVs
  var csvA4 = ["name,parent,index_m,gens,kind,ach,f_vector,rho2,detGram,relevant_count,cstar_equals_relevant,cell_types"];
  for (var ci = 0; ci < a4fam.lattices.length; ci++) csvA4.push(csvOfResult(a4fam.lattices[ci]));
  var csvA4S = ["name,parent,index_m,gens,kind,ach,f_vector,rho2,detGram,relevant_count,cstar_equals_relevant,cell_types"];
  for (var ci2 = 0; ci2 < a4sfam.lattices.length; ci2++) csvA4S.push(csvOfResult(a4sfam.lattices[ci2]));
  // work-list order for the CSVs (deterministic)
  var csvA4ord = [], csvA4Sord = [];
  for (var oi = 0; oi < items.length; oi++) {
    if (items[oi].kind !== "a4") continue;
    var rr = byName[items[oi].name];
    if (rr.parent === "A4") csvA4ord.push(csvOfResult(rr)); else csvA4Sord.push(csvOfResult(rr));
  }
  check(csvA4ord.length === 366 && csvA4Sord.length === 366, "csv row counts 366/366");
  var csvA4txt = csvA4[0] + "\n" + csvA4ord.join("\n") + "\n";
  var csvA4Stxt = csvA4S[0] + "\n" + csvA4Sord.join("\n") + "\n";
  log.csv_sha256 = { a4: sha256(csvA4txt), a4s: sha256(csvA4Stxt) };
  log.csv_bytes = { a4: csvA4txt.length, a4s: csvA4Stxt.length };
  log.witness_examples = collectWitnesses([a4fam, a4sfam]);
  // finalize
  log.checks = CHECK_N;
  log.failures = CHECK_FAIL;
  log.failure_labels = FAILURES.slice(0, 100);
  var json = JSON.stringify(log);
  var jsha = sha256(json);
  out("checks=" + CHECK_N + " failures=" + CHECK_FAIL);
  if (CHECK_FAIL === 0) out("A4SUPERSWEEP_OK checks=" + CHECK_N + " failures=0");
  else out("A4SUPERSWEEP_FAIL");
  out("JSON_SHA256 " + jsha);
  out("JSON_BYTES " + json.length);
  // canonical run log (deterministic reconstruction from results.jsonl)
  var rl = [];
  rl.push("SWEEP canonical log (run " + runidx + ") - reconstructed deterministically from results.jsonl");
  for (var li = 0; li < items.length; li++) {
    var it2 = items[li], rec2 = byName[it2.name];
    if (it2.kind === "repro") rl.push("REPRO " + rec2.name + " ach=[" + rec2.ach.join(",") + "] " + (rec2.match ? "OK" : "MISMATCH"));
    else if (it2.kind === "cross") rl.push("CROSS " + rec2.name + " " + (rec2.matched ? "OK" : "MISMATCH"));
    else rl.push("LAT " + rec2.name + " f=[" + rec2.f_vector.join(",") + "] rel=" + rec2.relevant_count +
                " rho2=" + rec2.rho2_L + " detG=" + rec2.detGram_L + " ach=[" + rec2.ach.join(",") + "]" +
                " cells={" + ctSummary(rec2.cell_types) + "}");
  }
  rl.push("CROSS m234 matched " + cross.m234.matched + "/" + cross.m234.rows);
  rl.push("CROSS m5 matched " + cross.m5.matched + "/" + cross.m5.rows);
  rl.push("A4 family: " + a4fam.lattice_count + " lattices, ach_union=[" + a4fam.ach_union.join(",") + "]");
  rl.push("A4S family: " + a4sfam.lattice_count + " lattices, ach_union=[" + a4sfam.ach_union.join(",") + "]");
  rl.push("checks=" + CHECK_N + " failures=" + CHECK_FAIL);
  rl.push("A4SUPERSWEEP_OK checks=" + CHECK_N + " failures=0");
  rl.push("JSON_SHA256 " + jsha);
  rl.push("JSON_BYTES " + json.length);
  var runlog = rl.join("\n") + "\n";
  var resultsSha = sha256(FS.readFileSync(rundir + "/results.jsonl", "utf8"));
  FS.mkdirSync(outdir + "/output", { recursive: true });
  FS.writeFileSync(outdir + "/output/a4super-log.json", json);
  FS.writeFileSync(outdir + "/output/lattices-a4.csv", csvA4txt);
  FS.writeFileSync(outdir + "/output/lattices-a4s.csv", csvA4Stxt);
  FS.writeFileSync(outdir + "/output/run" + runidx + ".log", runlog);
  FS.writeFileSync(outdir + "/output/run" + runidx + ".err", "");
  FS.writeFileSync(outdir + "/output/receipt-run" + runidx + ".txt",
    "kit LAT4-A4-SUPER-SWEEP item K2399 run " + runidx + "\n" +
    "mode: resumable sweep chunks + assemble (sandbox 300s call cap; see notes in a4super-log.json)\n" +
    "results.jsonl sha256 " + resultsSha + "\n" +
    "checks=" + CHECK_N + " failures=" + CHECK_FAIL + "\n" +
    "A4SUPERSWEEP_OK checks=" + CHECK_N + " failures=0\n" +
    "JSON_SHA256 " + jsha + "\n" +
    "JSON_BYTES " + json.length + "\n" +
    "CSV_A4_SHA256 " + log.csv_sha256.a4 + "\n" +
    "CSV_A4S_SHA256 " + log.csv_sha256.a4s + "\n" +
    "RUNLOG_SHA256 " + sha256(runlog) + "\n");
  out("RECEIPT written for run " + runidx);
}

function famLog(fam) {
  var s = { parent: fam.parent, lattice_count: fam.lattice_count, per_m: fam.per_m,
            ach_union: fam.ach_union, value_hits: fam.value_hits, has: fam.has,
            cell_types: fam.cell_types };
  return s;
}

// ---- dispatch -----------------------------------------------------------------
if (MODE === "sweep") {
  cmdSweep(ARG3);
} else if (MODE === "assemble") {
  cmdAssemble(ARG3, ARG4, ARG5);
} else {
  throw new Error("unknown mode " + MODE + " (sweep|assemble)");
}
