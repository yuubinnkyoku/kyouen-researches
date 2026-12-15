// DIAG-ACH-PARITY kit script (fast lane, item K2404).
// Structure classification and ach census of the diagonal family
//   L_m = Z^4 + Z(1/m)(1,1,1,1),  m in {2..24} u {28,32}.
// Machinery (exact fractions, guarded 2^52 products, deterministic LCG,
// sha256 self-test, Voronoi growth + face enumeration + on-set census with
// L1-L4 certification) is copied VERBATIM from the LAT4-D4G-SUPER-SWEEP kit
// (K2400), which copied it from LAT4-ACH-CENSUS (K2393); see those kit
// READMEs and items for the hand proofs of L1-L4. The driver below is new.
var fs = require("fs");
var RUNIDX = parseInt(process.argv[2] || "1", 10);
var FILTER = process.argv[3] || "";
var OUTDIR = process.argv[4] || ".";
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
    // WINDOW-CENTER FIX (K2399): num/den is G^-1 SB^t x / 2 = y/(2D) where
    // y = D G^-1 SB^t x is the TRUE coefficient vector of x in the basis
    // SB/D. The original K2393 code centered the integer window at y/(2D);
    // the half-width W_i > R*D*sqrt(Ginv_ii) is correct, but the center must
    // be y = 2D*num/den. On-points p satisfy |c-p| <= R = |c| (0 is on),
    // hence |alpha_i(p) - y_i| <= R*D*sqrt(Ginv_ii) < W_i (Cauchy-Schwarz in
    // the G-metric), so [y-W, y+W] provably contains every on-point and
    // every closer point (emptiness certification unchanged). The old center
    // y/(2D) has no such guarantee; it was masked by the +1 slack for all 12
    // K2393 lattices and fails e.g. for Z4+Z(0,1,1,1)/4 (alpha(v) outside).
    lo.push(ceilDiv(xm(2 * this.D, num[i3]) - xm(W[i3], den), den));
    hi.push(floorDiv(xm(2 * this.D, num[i3]) + xm(W[i3], den), den));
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

// ---------------------------------------------------------------- census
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
      if (!witnesses[k] && k === 13)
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

// ---- integer row-space basis (Hermite-style elimination over Z)
function zRowBasis(rows) {
  var M = rows.map(function (r) { return r.slice(); });
  var top = 0;
  for (var c = 0; c < 4; c++) {
    var has = -1;
    for (var r = top; r < M.length; r++) if (M[r][c] !== 0) { has = r; break; }
    if (has < 0) continue;
    var t = M[top]; M[top] = M[has]; M[has] = t;
    var guard = 0;
    while (guard++ < 10000) {
      var best = -1, bestAbs = 0;
      for (var r2 = top; r2 < M.length; r2++)
        if (M[r2][c] !== 0 && (best < 0 || Math.abs(M[r2][c]) < bestAbs)) { best = r2; bestAbs = Math.abs(M[r2][c]); }
      assert(best >= 0, "zRowBasis pivot");
      var t2 = M[top]; M[top] = M[best]; M[best] = t2;
      var anyLeft = false;
      for (var r3 = top + 1; r3 < M.length; r3++) {
        if (M[r3][c] !== 0) {
          var q = Math.trunc(M[r3][c] / M[top][c]);
          if (q !== 0) for (var j = 0; j < 4; j++) M[r3][j] -= xm(q, M[top][j]);
          if (M[r3][c] !== 0) anyLeft = true;
        }
      }
      if (!anyLeft) break;
    }
    for (var r4 = top + 1; r4 < M.length; r4++)
      assert(M[r4][c] === 0, "zRowBasis eliminated col " + c);
    top++;
  }
  assert(top === 4, "zRowBasis rank 4");
  var B = M.slice(0, 4);
  for (var i = 0; i < 4; i++) {
    var piv = -1;
    for (var j2 = 0; j2 < 4; j2++) if (B[i][j2] !== 0) { piv = j2; break; }
    if (piv >= 0 && B[i][piv] < 0) B[i] = B[i].map(function (x) { return -x; });
  }
  return B;
}
var BASES = {
  Z4: { D: 1, SB: [[1, 0, 0, 0], [0, 1, 0, 0], [0, 0, 1, 0], [0, 0, 0, 1]] },
  D4: { D: 1, SB: [[1, -1, 0, 0], [0, 1, -1, 0], [0, 0, 1, -1], [0, 0, 1, 1]] }
};
function superlatDef(baseName, m, gens, name, expect) {
  var base = BASES[baseName];
  var rows = [];
  for (var i = 0; i < 4; i++) {
    var r = [];
    for (var j = 0; j < 4; j++) r.push(xm(m, base.SB[i][j]));
    rows.push(r);
  }
  for (var g = 0; g < gens.length; g++) {
    var v = [0, 0, 0, 0];
    for (var i2 = 0; i2 < 4; i2++)
      for (var j2 = 0; j2 < 4; j2++)
        v[j2] += xm(base.SB[i2][j2], gens[g][i2]);
    rows.push(v);
  }
  var B = zRowBasis(rows);
  var Dp = xm(m, base.D);
  var gAll = Dp;
  for (var i3 = 0; i3 < 4; i3++) for (var j3 = 0; j3 < 4; j3++) gAll = gcd(gAll, Math.abs(B[i3][j3]));
  if (gAll > 1) {
    for (var i4 = 0; i4 < 4; i4++) for (var j4 = 0; j4 < 4; j4++) B[i4][j4] = Math.trunc(B[i4][j4] / gAll);
    Dp = Math.trunc(Dp / gAll);
  }
  var D4_ = xm(xm(base.D, base.D), xm(base.D, base.D));
  var Dp4 = xm(xm(Dp, Dp), xm(Dp, Dp));
  var lhs = xm(Math.abs(det4(B)), xm(m, D4_));
  var rhs = xm(Math.abs(det4(base.SB)), Dp4);
  check(lhs === rhs, "index identity [L:base]=" + m + " (" + name + ")");
  return { name: name, D: Dp, SB: B, expect: expect,
           meta: { base: baseName, index: m, gens: gens.map(function (g2) { return g2.slice(); }) } };
}

// ===================== DRIVER (new in K2404) =====================
// Family: L_m = Z^4 + Z(1/m)(1,1,1,1), d = (1,1,1,1), u = d/2,
// H = d^perp, pi = orthogonal projection onto H, A3* := pi(Z^4) (the dual of
// the A3 root lattice, isometric to BCC -- S-BCC below).
// Fiber decomposition: every x in L_m is x = a + (k/m)d (a in Z^4, k in Z),
// lambda = pi(x) = pi(a) in A3*, tau = (sum x_i)/2 = s(a)/2 + 2k/m, so the
// fiber over lambda is o(lambda) + (2/m)Z with phase
//   o(lambda) = s(a)/2 mod (2/m),  s(a) = sum a_i  (well defined mod 4).
// Phase collapse by parity of m (S-ALIGN / S-TWIST / S-QUARTER machine checks):
//   4|m      : o === 0 for all lambda  =>  L_m = A3* (+) (2/m)Z u (orthogonal)
//   m=2      : L_2 = D4 / sqrt(2)       (S-D4ROOT; exception)
//   m=2(4)>=6: two phases {0, 1/m}, phase-0 part over pi(D4)
//   m odd    : four phases {0,1,2,3}/(2m), phase = s(a)*m mod 4
var MS = [2,3,4,5,6,7,8,9,10,11,12,13,14,15,16,17,18,19,20,21,22,23,24,28,32];
var PIN_PUBLISHED = {
  2: [2,3,4,8],     // K2395 CSV Z4-m2c-14 (= K2399 pin)
  3: [2,3,4,5],     // K2395 CSV Z4-m3c-26
  4: [2,3,4,6,8],   // K2395 CSV Z4-m4c-49
  5: [2,3,4,5],     // K2395 CSV Z4-m5c-62
  6: [2,3,4,5,6], 7: [2,3,4,5], 8: [2,3,4,6,8], 9: [2,3,4,5],
  10: [2,3,4,5,6], 12: [2,3,4,6,8], 16: [2,3,4,6,8]   // K2400
};
var ACH_A3S = [2,3,4];   // ach(BCC) = ach(A3*), K2386 type-E census (kit-cited)
var ACH_R1 = [2];        // ach of any rank-1 lattice: on-set is always {p-,p+}
var ACH_D4 = [2,3,4,8];  // K2393

function classOf(m) { return (m % 4 === 0) ? "4m" : ((m % 2 === 0) ? "2mod4" : "odd"); }
function prodAch(a1, a2) {  // K2383 PRODUCT-ACH: {r*s}\{1}, r in a1 u {1}, s in a2 u {1}
  var s = {};
  for (var i = -1; i < a1.length; i++)
    for (var j = -1; j < a2.length; j++) {
      var r1 = i < 0 ? 1 : a1[i], r2 = j < 0 ? 1 : a2[j];
      if (r1 * r2 >= 2) s[r1 * r2] = true;
    }
  var o = []; for (var k in s) o.push(parseInt(k, 10));
  o.sort(function (x, y) { return x - y; }); return o;
}
function predictedAch(m) {
  if (m === 2) return ACH_D4.slice();                     // exception (S-D4ROOT)
  if (m % 4 === 0) return prodAch(ACH_A3S, ACH_R1);       // THEOREM (this item)
  if (m % 2 === 0) return [2,3,4,5,6];                    // conjecture (tested)
  return [2,3,4,5];                                       // conjecture (tested)
}
function expectedSource(m) {
  if (PIN_PUBLISHED[m]) return "pin-published";
  if (m % 4 === 0) return "theorem";
  return "conjecture";
}
function frDot(x, y) {
  var s = fr(0,1);
  for (var i = 0; i < x.length; i++) s = frAdd(s, frMul(x[i], y[i]));
  return s;
}
function frEq(a, b) { return frCmp(a, b) === 0; }
function frIsInt(a) { return a[1] === 1; }
function im(x) { return ((x % 4) + 4) % 4; }  // x mod 4 in {0,1,2,3}

// ---- S-CRAIG: mL_m = C'_{4,m} = {y in Z^4 : y1=y2=y3=y4 (mod m)} (window).
// The kit's L_m is the basis representation; membership of an integer vector
// w in m*L_m is tested by alphaOf(w) (integral coefficient solution).
function sCraig(m, lat) {
  var W = 2, nOK = 0;
  // (a) mL_m window subset of C'_{4,m}: y = m*a + k*d must be congruent
  for (var a0 = -W; a0 <= W; a0++) for (var a1 = -W; a1 <= W; a1++)
  for (var a2 = -W; a2 <= W; a2++) for (var a3 = -W; a3 <= W; a3++)
  for (var k = -W; k <= W; k++) {
    var y = [m*a0+k, m*a1+k, m*a2+k, m*a3+k];
    var cong = (y[0]-y[1])%m===0 && (y[1]-y[2])%m===0 && (y[2]-y[3])%m===0;
    assert(cong, "S-CRAIG(a) congruence m=" + m + " y=" + y.join(","));
    var al = lat.alphaOf(y);  // asserts integrality: y in m*L_m (basis rep)
    nOK++;
  }
  // (b) C'_{4,m} window subset of mL_m: y = m*n + t*d, t in {0..m-1}
  for (var n0 = -W; n0 <= W; n0++) for (var n1 = -W; n1 <= W; n1++)
  for (var n2 = -W; n2 <= W; n2++) for (var n3 = -W; n3 <= W; n3++)
  for (var t = 0; t < m; t++) {
    var y2 = [m*n0+t, m*n1+t, m*n2+t, m*n3+t];
    lat.alphaOf(y2);  // must be integral
    nOK++;
  }
  return nOK;
}

// ---- S-ALIGN (4|m): L_m = A3* (+) (2/m)Z u as sets (window, exact fractions).
function sAlign(m) {
  var W = 3, nOK = 0;
  var q4 = fr(1,4), h2 = fr(1,2);
  // (a) every x = a + (k/m)d decomposes with lambda in A3*, tau in (2/m)Z
  for (var a0 = -W; a0 <= W; a0++) for (var a1 = -W; a1 <= W; a1++)
  for (var a2 = -W; a2 <= W; a2++) for (var a3 = -W; a3 <= W; a3++)
  for (var k = -W; k <= W; k++) {
    var a = [a0,a1,a2,a3];
    var x = a.map(function (ai) { return frAdd(fr(ai,1), fr(k,m)); });
    var S = fr(0,1); for (var i = 0; i < 4; i++) S = frAdd(S, x[i]);
    var lam = x.map(function (xi) { return frSub(xi, frMul(S, q4)); });
    var Sl = fr(0,1); for (var i2 = 0; i2 < 4; i2++) Sl = frAdd(Sl, lam[i2]);
    assert(frIsZero(Sl), "S-ALIGN(a) lambda in H m=" + m);
    for (var i3 = 0; i3 < 3; i3++)
      assert(frIsInt(frSub(lam[i3], lam[i3+1])), "S-ALIGN(a) lambda in A3* m=" + m);
    var tau = frMul(S, h2);
    assert(frIsInt(frMul(tau, fr(m,2))), "S-ALIGN(a) tau in (2/m)Z m=" + m);
    nOK++;
  }
  // (b) every lambda = pi(z) in A3*, tau = 2j/m gives x = lambda + tau*u in L_m
  for (var z0 = -W; z0 <= W; z0++) for (var z1 = -W; z1 <= W; z1++)
  for (var z2 = -W; z2 <= W; z2++) for (var z3 = -W; z3 <= W; z3++)
  for (var j = -W; j <= W; j++) {
    var z = [z0,z1,z2,z3];
    var Sz = z0+z1+z2+z3;
    var pz = z.map(function (zi) { return fr(4*zi - Sz, 4); });
    var x2 = pz.map(function (pi2) { return frAdd(pi2, fr(j,m)); });
    // x = z + c*d with c = j/m - Sz/4; c*m integer since 4|m
    var cnum = 4*j - m*Sz;
    assert(cnum % 4 === 0, "S-ALIGN(b) c*m integral m=" + m);
    // and the induced tau equals 2j/m
    var S2 = fr(0,1); for (var i4 = 0; i4 < 4; i4++) S2 = frAdd(S2, x2[i4]);
    var tau2 = frMul(S2, h2);
    assert(frEq(tau2, fr(2*j, m)), "S-ALIGN(b) tau = 2j/m m=" + m);
    nOK++;
  }
  return nOK;
}

// ---- S-TWIST (m=2 mod 4, m>=6): exactly two phases {0, 1/m};
// phase(tau) = (s(a)*m + 4k) mod 4 in {0,2}, = 2*(s(a) mod 2).
function sTwist(m) {
  var W = 3, nOK = 0, phases = {};
  for (var a0 = -W; a0 <= W; a0++) for (var a1 = -W; a1 <= W; a1++)
  for (var a2 = -W; a2 <= W; a2++) for (var a3 = -W; a3 <= W; a3++)
  for (var k = -W; k <= W; k++) {
    var s = a0+a1+a2+a3;
    var c = im(s*m + 4*k);
    assert(c === 0 || c === 2, "S-TWIST phase in {0,2} m=" + m);
    assert(c === 2*(((s % 2) + 2) % 2), "S-TWIST phase = 2*(s mod 2) m=" + m);
    // tau = (s*m + 4k)/(2m); tau mod (2/m) = c/(2m)
    var tau = fr(s*m + 4*k, 2*m);
    var q = Math.floor((s*m + 4*k) / 4);  // JS floor
    var tauMod = frSub(tau, fr(4*q, 2*m));
    assert(frEq(tauMod, fr(c, 2*m)), "S-TWIST tau mod (2/m) = c/(2m) m=" + m);
    phases[c] = true;
    nOK++;
  }
  var keys = []; for (var p in phases) keys.push(p);
  assert(keys.length === 2, "S-TWIST both phases occur m=" + m);
  return nOK;
}

// ---- S-QUARTER (m odd): four phases j/(2m), j = s(a)*m mod 4; all occur.
function sQuarter(m) {
  var W = 3, nOK = 0, phases = {};
  for (var a0 = -W; a0 <= W; a0++) for (var a1 = -W; a1 <= W; a1++)
  for (var a2 = -W; a2 <= W; a2++) for (var a3 = -W; a3 <= W; a3++)
  for (var k = -W; k <= W; k++) {
    var s = a0+a1+a2+a3;
    var c = im(s*m + 4*k);
    assert(c === im(s*m), "S-QUARTER phase = s*m mod 4 m=" + m);
    var tau = fr(s*m + 4*k, 2*m);
    var q = Math.floor((s*m + 4*k) / 4);
    var tauMod = frSub(tau, fr(4*q, 2*m));
    assert(frEq(tauMod, fr(c, 2*m)), "S-QUARTER tau mod (2/m) = c/(2m) m=" + m);
    phases[c] = true;
    nOK++;
  }
  var keys = []; for (var p in phases) keys.push(p);
  assert(keys.length === 4, "S-QUARTER all 4 phases occur m=" + m);
  return nOK;
}

// ---- S-D4ROOT: L_2 = D4/sqrt(2). beta = {(1,0,1,0),(1,0,-1,0),(0,1,0,1),
// (1,1,0,0)} subset D4 (even sums), Gram(beta) = 2*Gram(e1,e2,e3,d/2),
// det = 4 = det Gram(D4 basis) => beta is a Z-basis of D4 and
// e_i |-> beta_i/sqrt(2) extends to an isometry L_2 -> D4/sqrt(2).
function sD4Root() {
  var BETA = [[1,0,1,0],[1,0,-1,0],[0,1,0,1],[1,1,0,0]];
  // 2*Gram of the L_2 basis (e1, e2, e3, u=d/2), entrywise as integers:
  //   2*(e_i.e_j) = 2*delta,  2*(e_i.u) = 1,  2*(u.u) = 2.
  var G2 = [[2,0,0,1],[0,2,0,1],[0,0,2,1],[1,1,1,2]];
  for (var i = 0; i < 4; i++) {
    var sB = BETA[i][0]+BETA[i][1]+BETA[i][2]+BETA[i][3];
    assert(sB % 2 === 0, "S-D4ROOT beta_i in D4 (even sum)");
  }
  var Gb = [];
  for (var a = 0; a < 4; a++) { var rb = [];
    for (var b = 0; b < 4; b++) rb.push(dot(BETA[a], BETA[b]));
    Gb.push(rb);
  }
  for (var a2 = 0; a2 < 4; a2++) for (var b2 = 0; b2 < 4; b2++)
    assert(Gb[a2][b2] === G2[a2][b2], "S-D4ROOT Gram(beta) = 2*Gram(L2 basis)");
  assert(det4(Gb) === 4, "S-D4ROOT det Gram(beta) = 4");
  var GD4 = [];
  for (var a3 = 0; a3 < 4; a3++) { var r3 = [];
    for (var b3 = 0; b3 < 4; b3++) r3.push(dot(BASES.D4.SB[a3], BASES.D4.SB[b3]));
    GD4.push(r3);
  }
  assert(det4(GD4) === 4, "S-D4ROOT det Gram(D4) = 4 (covol D4 = 2)");
  return { beta: BETA, gramBeta: Gb };
}

// ---- S-BCC: A3* = pi(Z^4) is isometric to BCC = Z^3 + (1/2)(1,1,1) via the
// orthonormal b-basis b1=pi(e1+e2), b2=pi(e1+e3), b3=pi(e1+e4):
// pi(e1)=(1/2,1/2,1/2), pi(e2)=(1/2,-1/2,-1/2), pi(e3)=(-1/2,1/2,-1/2),
// pi(e4)=(-1/2,-1/2,1/2) in b-coords, and the window set identity
// {n1*pi(e1)+n2*pi(e2)+n3*pi(e3)} = {y in (1/2)Z^3 : 2y1=2y2=2y3 (mod 2)}.
function sBcc() {
  var bvs = [
    [fr(1,2),fr(1,2),fr(-1,2),fr(-1,2)],
    [fr(1,2),fr(-1,2),fr(1,2),fr(-1,2)],
    [fr(1,2),fr(-1,2),fr(-1,2),fr(1,2)]
  ];
  for (var i = 0; i < 3; i++) {
    assert(frEq(frDot(bvs[i], bvs[i]), fr(1,1)), "S-BCC |b_i|^2 = 1");
    for (var j = i+1; j < 3; j++)
      assert(frIsZero(frDot(bvs[i], bvs[j])), "S-BCC b_i.b_j = 0");
  }
  // pi(e_i) in b-coords (halves, kept as integer numerators over 2)
  var gnum = [[1,1,1],[1,-1,-1],[-1,1,-1],[-1,-1,1]];  // 2*pi(e_{i+1}) in b-coords
  for (var e = 0; e < 4; e++) {
    // pi(e_{e+1}) = e_{e+1} - (1/4)d in R^4 (exact fractions)
    var v = [fr(0,1),fr(0,1),fr(0,1),fr(0,1)];
    v[e] = fr(1,1);
    for (var c = 0; c < 4; c++) v[c] = frSub(v[c], fr(1,4));
    // reconstruct from b-coords g[e] = gnum[e]/2
    var rec = [fr(0,1),fr(0,1),fr(0,1),fr(0,1)];
    for (var j2 = 0; j2 < 3; j2++)
      for (var c2 = 0; c2 < 4; c2++)
        rec[c2] = frAdd(rec[c2], frMul(fr(gnum[e][j2], 2), bvs[j2][c2]));
    for (var c3 = 0; c3 < 4; c3++)
      assert(frEq(rec[c3], v[c3]), "S-BCC pi(e_i) = sum g_ij b_j (i=" + e + ")");
  }
  // window set identity (b-coords, doubled to integers):
  //   setA = {2*(n1*g1 + n2*g2 + n3*g3) : n in {-6..6}^3, |2y_k| <= 4}
  //   setB = {v in {-4..4}^3 : v1=v2=v3 (mod 2)}   (v = 2y)
  var setA = {};
  for (var n1 = -6; n1 <= 6; n1++) for (var n2 = -6; n2 <= 6; n2++)
  for (var n3 = -6; n3 <= 6; n3++) {
    var y2 = [
      n1*gnum[0][0] + n2*gnum[1][0] + n3*gnum[2][0],
      n1*gnum[0][1] + n2*gnum[1][1] + n3*gnum[2][1],
      n1*gnum[0][2] + n2*gnum[1][2] + n3*gnum[2][2]
    ];
    if (Math.abs(y2[0]) <= 4 && Math.abs(y2[1]) <= 4 && Math.abs(y2[2]) <= 4)
      setA[y2.join(",")] = true;
  }
  var setB = {};
  for (var v0 = -4; v0 <= 4; v0++) for (var v1 = -4; v1 <= 4; v1++)
  for (var v2 = -4; v2 <= 4; v2++) {
    var p0 = ((v0 % 2) + 2) % 2, p1 = ((v1 % 2) + 2) % 2, p2 = ((v2 % 2) + 2) % 2;
    if (p0 === p1 && p1 === p2)
      setB[[v0,v1,v2].join(",")] = true;
  }
  var ka = 0, missA = 0;
  for (var k1 in setA) { ka++; if (!(k1 in setB)) missA++; }
  var kb = 0, missB = 0;
  for (var k2 in setB) { kb++; if (!(k2 in setA)) missB++; }
  assert(missA === 0 && missB === 0, "S-BCC window identity A3* = BCC (" + missA + "/" + missB + " misses)");
  return { a_points: ka, b_points: kb };
}

// ---- S-UNIQ: census(L_4) = {2,3,4,6,8} and K2383 PRODUCT-ACH force
// ach(A3*) uniquely: enumerate ALL A subset of {2..16} with A u 2A = S4.
function sUniq(S4) {
  var sols = [];
  for (var mask = 0; mask < 32768; mask++) {
    var A = [];
    for (var v = 2; v <= 16; v++) if (mask & (1 << (v-2))) A.push(v);
    var S = {};
    for (var i = 0; i < A.length; i++) { S[A[i]] = true; S[2*A[i]] = true; }
    var list = []; for (var k in S) list.push(parseInt(k,10));
    list.sort(function (x,y) { return x-y; });
    if (JSON.stringify(list) === JSON.stringify(S4)) sols.push(A);
  }
  assert(sols.length === 1, "S-UNIQ unique solution (got " + sols.length + ")");
  assert(JSON.stringify(sols[0]) === JSON.stringify([2,3,4]), "S-UNIQ solution = {2,3,4}");
  return sols;
}

async function run() {
  var hh0 = sha256(""), hh1 = sha256("abc");
  check(hh0 === "e3b0c44298fc1c149afbf4c8996fb92427ae41e4649b934ca495991b7852b855", "sha256 empty known value");
  check(hh1 === "ba7816bf8f01cfea414140de5dae2223b00361a396177a9cb410ff61f20015ad", "sha256 abc known value");
  var notes = [];
  notes.push("Family: L_m = Z^4 + Z(1/m)(1,1,1,1), m in {2..24} u {28,32}. Per-lattice ach is a complete determination (L1-L4). The 4|m class values are THEOREM predictions (A3* (+) (2/m)Z u, PRODUCT-ACH K2383, ach(A3*)={2,3,4} K2386); odd and m=2(4) class values for uncensused m are CONJECTURE tests; censused m are reproduction pins (K2395/K2400/K2393).");
  out("DEFS " + (MS.length + 1));

  // ---- structure checks
  var struct = { craig: {}, align: {}, twist: {}, quarter: {} };
  var latByM = {};
  for (var mi = 0; mi < MS.length; mi++) {
    var m = MS[mi];
    var def = superlatDef("Z4", m, [[1,1,1,1]], "Z4d" + m, null);
    var lat = new Lat(def);
    latByM[m] = lat;
    struct.craig[m] = sCraig(m, lat);
    if (m % 4 === 0) struct.align[m] = sAlign(m);
    else if (m % 2 === 0 && m >= 6) struct.twist[m] = sTwist(m);
    else if (m % 2 === 1) struct.quarter[m] = sQuarter(m);
    out("STRUCT m=" + m + " class=" + classOf(m) +
        " craig=" + struct.craig[m] +
        (struct.align[m] !== undefined ? " align=" + struct.align[m] : "") +
        (struct.twist[m] !== undefined ? " twist=" + struct.twist[m] : "") +
        (struct.quarter[m] !== undefined ? " quarter=" + struct.quarter[m] : ""));
  }
  var d4root = sD4Root();
  out("STRUCT S-D4ROOT ok (beta basis of D4, L_2 = D4/sqrt2)");
  var bcc = sBcc();
  out("STRUCT S-BCC ok (A3* = BCC window identity, " + bcc.a_points + " points)");
  var uniqSols = null;

  // ---- census
  var defs = [{ name: "D4", D: 1, SB: BASES.D4.SB.map(function (r) { return r.slice(); }), expect: ACH_D4, meta: { kind: "D4" } }];
  for (var mi2 = 0; mi2 < MS.length; mi2++) {
    var m2 = MS[mi2];
    defs.push(superlatDef("Z4", m2, [[1,1,1,1]], "Z4d" + m2, predictedAch(m2)));
  }
  var results = [], skipped = [];
  for (var di = 0; di < defs.length; di++) {
    var def2 = defs[di];
    var res = null;
    try {
      var lat2 = new Lat(def2);
      res = lat2.census();
    } catch (e) {
      notes.push(def2.name + " SKIPPED: " + String(e && e.message ? e.message : e));
      skipped.push(def2.name);
      out("LAT " + def2.name + " SKIPPED: " + String(e && e.message ? e.message : e));
      continue;
    }
    var mm = def2.meta && def2.meta.index ? def2.meta.index : null;
    var src = mm === null ? "pin-published" : expectedSource(mm);
    res.expect = def2.expect;
    res.source = src;
    res.m = mm;
    res.klass = mm === null ? "D4" : classOf(mm);
    results.push(res);
    if (def2.expect !== null)
      check(JSON.stringify(res.ach) === JSON.stringify(def2.expect),
            "ach == expected [" + src + "] (" + def2.name + " got [" + res.ach.join(",") + "])");
    var ct = [];
    for (var tk in res.cell_types) ct.push(tk + "x" + res.cell_types[tk]);
    out("LAT " + res.name + " class=" + res.klass + " f=[" + res.f_vector.join(",") + "] rel=" + res.relevant_count +
        " rho2=" + res.rho2 + " ach=[" + res.ach.join(",") + "] cells={" + ct.join(",") + "}" +
        " src=" + src);
    if (res.ach.indexOf(13) >= 0 && res.witnesses[13])
      out("OPEN13 HIT " + res.name + " x=" + res.witnesses[13].x.join(",") + "/" + res.witnesses[13].xd +
          " R2=" + res.witnesses[13].R2 + " onset=" + JSON.stringify(res.witnesses[13].onset));
  }

  // ---- S-UNIQ after census(L_4)
  var l4 = null;
  for (var ri = 0; ri < results.length; ri++) if (results[ri].name === "Z4d4") l4 = results[ri];
  assert(l4 !== null, "S-UNIQ requires census(L_4)");
  uniqSols = sUniq(l4.ach);
  out("STRUCT S-UNIQ ok: ach(A3*) = {2,3,4} unique given census(L_4)=" +
      JSON.stringify(l4.ach) + " and PRODUCT-ACH");
  check(JSON.stringify(l4.ach) === JSON.stringify([2,3,4,6,8]), "S-UNIQ census(L_4) = {2,3,4,6,8}");

  // ---- S-PROD: theorem product check for every 4|m in range
  var prodExpected = prodAch(ACH_A3S, ACH_R1);
  check(JSON.stringify(prodExpected) === JSON.stringify([2,3,4,6,8]), "S-PROD product = {2,3,4,6,8}");
  for (var ri2 = 0; ri2 < results.length; ri2++) {
    var r = results[ri2];
    if (r.klass === "4m")
      check(JSON.stringify(r.ach) === JSON.stringify(prodExpected),
            "S-PROD 4|m theorem holds (" + r.name + ")");
  }
  // ---- S-RHO: product covering radius rho2(L_m) = rho2(A3*) + (1/m)^2
  // = 5/16 + 1/m^2 = (5m^2+16)/(16m^2) for every 4|m (orthogonal product;
  // rho((2/m)Z) = 1/m). Census rho2 strings must equal the reduced fraction.
  var rhoOK = {};
  for (var riR = 0; riR < results.length; riR++) {
    var rr = results[riR];
    if (rr.klass !== "4m") continue;
    var mmR = rr.m;
    var numR = 5*mmR*mmR + 16, denR = 16*mmR*mmR;
    var gR = gcd(numR, denR);
    numR = Math.trunc(numR/gR); denR = Math.trunc(denR/gR);
    var parts = String(rr.rho2).split("/");
    var pn = parseInt(parts[0], 10), pd = parseInt(parts[1] || "1", 10);
    check(pn === numR && pd === denR,
          "S-RHO rho2 = 5/16+1/m^2 (" + rr.name + " got " + rr.rho2 + " want " + numR + "/" + denR + ")");
    rhoOK[mmR] = true;
  }
  out("STRUCT S-RHO ok: rho2 = 5/16 + 1/m^2 for 4|m in {" +
      Object.keys(rhoOK).map(Number).sort(function (a,b){return a-b;}).join(",") + "}");
  // m=2 exception: census equality with D4
  var l2 = null, d4r = null;
  for (var ri3 = 0; ri3 < results.length; ri3++) {
    if (results[ri3].name === "Z4d2") l2 = results[ri3];
    if (results[ri3].name === "D4") d4r = results[ri3];
  }
  assert(l2 !== null && d4r !== null, "S-D4ROOT census cross-check needs L_2 and D4");
  check(JSON.stringify(l2.ach) === JSON.stringify(d4r.ach), "S-D4ROOT ach(L_2) == ach(D4)");
  check(JSON.stringify(l2.ach) === JSON.stringify(ACH_D4), "S-D4ROOT ach(L_2) == {2,3,4,8}");

  // ---- parity table
  var table = [];
  for (var ri4 = 0; ri4 < results.length; ri4++) {
    var r2 = results[ri4];
    if (r2.m === null) continue;
    table.push({ m: r2.m, class: r2.klass, ach: r2.ach, expected: r2.expect, source: r2.source });
  }
  table.sort(function (a, b) { return a.m - b.m; });
  out("PARITY-TABLE");
  for (var ti = 0; ti < table.length; ti++)
    out("  m=" + table[ti].m + " " + table[ti].class + " ach=[" + table[ti].ach.join(",") + "] src=" + table[ti].source);

  var open13 = [];
  for (var r5 = 0; r5 < results.length; r5++)
    if (results[r5].ach.indexOf(13) >= 0) open13.push(results[r5].name);
  for (var r6 = 0; r6 < results.length; r6++)
    check(results[r6].ach.every(function (k) { return k >= 2 && k <= 16; }),
          "ach within {2..16} (" + results[r6].name + ")");

  var log = {
    kit: "DIAG-ACH-PARITY",
    family: "L_m = Z^4 + Z(1/m)(1,1,1,1)",
    ms: MS,
    structure_checks: struct,
    rho_product_ms: Object.keys(rhoOK).map(Number).sort(function (a,b){return a-b;}),
    d4root: d4root,
    bcc_window_points: bcc.a_points,
    uniq_solutions: uniqSols,
    lattices: results,
    parity_table: table,
    open13_hits: open13,
    skipped: skipped,
    notes: notes,
    checks: CHECK_N,
    failures: CHECK_FAIL,
    failure_labels: FAILURES.slice(0, 100)
  };
  var json = JSON.stringify(log, null, 1);
  var jsha = sha256(json);
  out("RAN " + results.length + " SKIPPED " + skipped.length);
  out("OPEN13 " + (open13.length ? open13.join(",") : "none"));
  out("checks=" + CHECK_N + " failures=" + CHECK_FAIL);
  if (CHECK_FAIL === 0) out("DIAGPARITY_OK checks=" + CHECK_N + " failures=0");
  else out("DIAGPARITY_FAIL");
  out("JSON_SHA256 " + jsha);
  out("JSON_BYTES " + json.length);
  fs.writeFileSync(OUTDIR + "/output/diag-parity-log.json", json);
  fs.writeFileSync(OUTDIR + "/output/run" + RUNIDX + ".log", LINES.join("\n") + "\n");
  fs.writeFileSync(OUTDIR + "/output/run" + RUNIDX + ".err", "");
}
(async () => { await run(); })();
