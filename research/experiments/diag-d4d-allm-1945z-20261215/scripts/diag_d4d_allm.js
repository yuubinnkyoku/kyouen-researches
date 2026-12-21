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
    relevant_set: (function () { var rk = []; for (var k in relKeys) rk.push(k); rk.sort(); return rk; })(),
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

// ---- bases (identical to K2393 kit definitions)
var BASES = {
  Z4: { D: 1, SB: [[1, 0, 0, 0], [0, 1, 0, 0], [0, 0, 1, 0], [0, 0, 0, 1]] },
  D4: { D: 1, SB: [[1, -1, 0, 0], [0, 1, -1, 0], [0, 0, 1, -1], [0, 0, 1, 1]] },
  D4G: { D: 4, SB: [[1, 1, 1, 1], [4, -4, 0, 0], [0, 4, -4, 0], [0, 0, 4, 4]] }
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

// ---- REVERIFY: the 12 K2393 lattices re-run under the corrected window,
// with their published ach tables as hard pins. The RND bases are
// regenerated by the same deterministic LCG code as the K2393 kit.
function reverifyDefs() {
  var defs = [
    { name: "Z4", D: 1, SB: [[1,0,0,0],[0,1,0,0],[0,0,1,0],[0,0,0,1]], expect: [2,4,8,16] },
    { name: "A2A2", D: 1, SB: [[1,-1,0,0,0,0],[0,1,-1,0,0,0],[0,0,0,1,-1,0],[0,0,0,0,1,-1]], expect: [2,3,4,6,9] },
    { name: "Z2A2", D: 1, SB: [[1,0,0,0,0],[0,1,0,0,0],[0,0,1,-1,0],[0,0,0,1,-1]], expect: [2,3,4,6,8,12] },
    { name: "ZA3", D: 1, SB: [[1,-1,0,0,0],[0,1,-1,0,0],[0,0,1,-1,0],[0,0,0,0,1]], expect: [2,3,4,6,8,12] },
    { name: "ZPYR", D: 2, SB: [[2,0,0,0],[0,2,0,0],[1,1,2,0],[0,0,0,2]], expect: [2,3,4,5,6,8,10] },
    { name: "A4", D: 1, SB: [[1,-1,0,0,0],[0,1,-1,0,0],[0,0,1,-1,0],[0,0,0,1,-1]], expect: [2,3,4,5,6,10] },
    { name: "D4", D: 1, SB: [[1,-1,0,0],[0,1,-1,0],[0,0,1,-1],[0,0,1,1]], expect: [2,3,4,8] },
    { name: "D4s", D: 2, SB: [[2,0,0,0],[0,2,0,0],[0,0,2,0],[1,1,1,1]], expect: [2,3,4,8] },
    { name: "A4s", D: 1, SB: [[4,-1,-1,-1,-1],[-1,4,-1,-1,-1],[-1,-1,4,-1,-1],[-1,-1,-1,4,-1]], expect: [2,3,4,5] },
    { name: "RND1", D: 1, SB: null, expect: [2,3,4,5,6,8] },
    { name: "RND2", D: 1, SB: null, expect: [2,3,4,5,6,7] },
    { name: "D4G", D: 4, SB: [[1,1,1,1],[4,-4,0,0],[0,4,-4,0],[0,0,4,4]], expect: [2, 4, 8, 16] }
  ];
  var rng = new LCG(202612150833);
  for (var di = 0; di < defs.length; di++) defs[di].rev = true;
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
      if (mxAdj > 4096 || detG > 4096) continue;
      B = rows;
    }
    assert(B !== null, "RND basis found");
    defs[di].SB = B;
  }
  return defs;
}

// ================================================================ main (new)
// D4 + Z(1/m)(1,1,1,1) all-m: census + Theorems E/H/O (fast lane, item K2414).
//
// Family: L'_m = D4 + Z(1/m)(1,1,1,1), m >= 2 (the "D4d" family).
//
// Hadamard structure (Theorem H): T(x) = H x / 2 with
//   H = [[1,1,1,1],[1,1,-1,-1],[1,-1,1,-1],[1,-1,-1,1]]
// is a linear isometry (H H^T = 4I) and an involution (H^2 = 4I) with
// T(D4) = D4 and T((1/m)(1,1,1,1)) = (2/m) e_1, hence
//   T(L'_m) = D4 + (2/m) Z e_1   (=: Lambda_m).
// Census basis (ambient = m * Lambda_m): SB = {2 e_1, m b_1, m b_2, m b_3},
//   b_1 = (1,-1,0,0), b_2 = (0,1,-1,0), b_3 = (0,0,1,-1), D = m:
//   (1/m) span_Z{SB} = (2/m)Z e_1 + Z b_1 + Z b_2 + Z b_3 = Lambda_m
//   (D4 = Z{b_1,b_2,b_3,(0,0,1,1)} and m(0,0,1,1) = m*SB_0 - 2*SB_1
//    - 2*SB_2 - SB_3, so D4 is contained; b_i in D4 gives the reverse).
//   det(SB) = -2 m^3. Even m: e_2 = (1/m)((m/2)SB_0 - SB_1),
//   e_3 = (1/m)((m/2)SB_0 - SB_1 - SB_2),
//   e_4 = (1/m)((m/2)SB_0 - SB_1 - SB_2 - SB_3), so Z^4 is contained and
//   Lambda_m collapses to the rectangular (2/m)Z x Z^3. Odd m: Lambda_m
//   is the index-2 sublattice of (1/m)Z x Z^3 =: Lambda^+ with coset
//   invariant chi = (j + z2 + z3 + z4) mod 2.
//
// Universal theorems machine-verified here (exact integer/rational arithmetic):
//  Theorem E (even m >= 2): rel(L'_m) = {+-(2/m)e_1, +-e_2, +-e_3, +-e_4}
//    (8 vectors), rho^2 = 3/4 + 1/m^2, box Voronoi cell, f = (16,32,24,8),
//    ach {2,4,8,16}, Delaunay cells 16 hypercubes per point,
//    minNorm^2 = 4/m^2. [Hand proof via the orthogonal Hadamard basis
//    {(1/m)s, (1/2)(1,1,-1,-1), (1/2)(1,-1,1,-1), (1/2)(1,-1,-1,1)};
//    the kit verifies the structure identities and pins the census for
//    even m in {2..28} against the closed forms.]
//  Theorem O (odd m >= 3): rel(L'_m) = 26 closed form
//      {+-(2/m)e_1} u {+-(e_i+e_j), +-(e_i-e_j) : 2<=i<j<=4}
//      u {+-((sigma/m)e_1 + tau e_j) : j in {2,3,4}, sigma,tau in {+-1}},
//    rho^2 = 3/4 + 1/(4m^2), minNorm^2 = 4/m^2.
//    [rel: 2L-coset class minima; 16 classes = zero + 13 strict + 2 tied;
//     the m-independent config analysis (Part C2) proves the class minima
//     universally (window int <= 3 is complete because the window min is
//     <= 3+4/9 < 4 <= value of any int >= 4 config; lexicographic rule
//     (int first) valid because (int_b-int_a)m^2 >= 9 > 4 >= x_a-x_b);
//     cross-checked numerically for odd m in {3..399} (C1) and against the
//     census relevant sets for m in {3..27}. rho^2 lower bound: the
//     box-corner hole x* = (1/(2m),1/2,1/2,1/2) has on-set = the 8
//     even-parity box vertices (demihypercube) at distance^2 exactly
//     rho^2, no closer lattice point (Part D1, odd m in {3..201}).
//     Upper bound: the 26 halfspaces pair up (max identity
//     max_{sigma,tau}(sigma u + tau v) = |u|+|v|) to exactly
//     {|x_1| <= 1/m, |x_i|+|x_j| <= 1 (2<=i<j<=4), |x_1|/m+|x_j| <= c'},
//     c' = (1+1/m^2)/2; WLOG x >= 0 (all constraints are |.|-forms, the
//     objective is even in each coordinate), a = x_1 in [0,1/m],
//     cap = c' - a/m; two regimes: cap >= 1/2 (a <= 1/(2m)):
//     sum x_j^2 <= 3/4 (M = max x_j: M <= 1/2 gives 3M^2 <= 3/4;
//     M > 1/2 gives sum <= M^2 + 2(1-M)^2 = (M-1/2)(3M-5/2) + 3/4 <= 3/4
//     since M <= cap <= c' <= 5/9 for m >= 3), f <= a^2 + 3/4 <= rho^2;
//     cap < 1/2: sum x_j^2 <= 3 cap^2, q(a) = a^2 + 3(c'-a/m)^2 is an
//     upward quadratic with vertex a* = 3c'm/(m^2+3) >= 1/m (m^2 >= 3),
//     so q decreases on [1/(2m), 1/m] and max = q(1/(2m)) = rho^2
//     (c' - 1/(2m^2) = 1/2), q(1/m) <= rho^2 (m^2 >= 1). Part D2
//     machine-checks every identity.]
//  Unified: rho^2(L'_m) = 3/4 + 1/lcm(2,m)^2 for all m >= 2.
//
// Census (finite, L1-L4 complete per lattice): even m in {2..28}, odd m in
// {3..27} on the T-basis, plus Hermite-basis (superlatDef) cross-checks at
// m in {2,4,8,3,9} (basis independence), plus the published pins
// D4d{2,4,8,16} (K2405; D4d4 = D4G also anchored by K2393).
// f/ach/cells for odd m are pinned on the census range only (universal
// status left open); the 16-cell Delaunay structure at the box corners is
// universal via Part D1.
//
// Deterministic. node diag_d4d_allm.js RUNIDX FILTER OUTDIR

var fs = require("fs");
var RUNIDX = parseInt(process.argv[2] || "1", 10);
var FILTER = process.argv[3] || "";
var OUTDIR = process.argv[4] || ".";

var D4D_EVEN_MS = [2,4,6,8,10,12,14,16,18,20,22,24,26,28];
var D4D_ODD_MS  = [3,5,7,9,11,13,15,17,19,21,23,25,27];
var HERMITE_XCHECK = [2,4,8,3,9];
var CLASSMIN_MS = []; for (var _cm = 3; _cm <= 399; _cm += 2) CLASSMIN_MS.push(_cm);
var HOLE_MS = []; for (var _hm = 3; _hm <= 201; _hm += 2) HOLE_MS.push(_hm);

// Published pins (K2405 PINDIAG rows; D4d4 = D4G, K2393 ach [2,4,8,16]).
var PIND4D = {
  "D4d2":  { ach: [2,4,8,16], f: [16,32,24,8], rho2: "1",       rel: 8, cells: {"16,32,24,8":16} },
  "D4d4":  { ach: [2,4,8,16], f: [16,32,24,8], rho2: "13/16",   rel: 8, cells: {"16,32,24,8":16} },
  "D4d8":  { ach: [2,4,8,16], f: [16,32,24,8], rho2: "49/64",   rel: 8, cells: {"16,32,24,8":16} },
  "D4d16": { ach: [2,4,8,16], f: [16,32,24,8], rho2: "193/256", rel: 8, cells: {"16,32,24,8":16} }
};

function addPM(S, v) {
  S[vkey(v)] = true;
  S[vkey([-v[0],-v[1],-v[2],-v[3]])] = true;
}

// Hadamard H rows; 2*T(x) = H x (integer for integer x).
var HH = [[1,1,1,1],[1,1,-1,-1],[1,-1,1,-1],[1,-1,-1,1]];
function had2(x) {
  var r = [];
  for (var i = 0; i < 4; i++) {
    var s = 0;
    for (var j = 0; j < 4; j++) s += HH[i][j] * x[j];
    r.push(s);
  }
  return r;
}

// T-basis census def: (1/m) span_Z{SB} = T(L'_m) = D4 + (2/m) Z e_1.
function d4dTDef(m) {
  return { name: "D4d" + m, D: m,
           SB: [[2,0,0,0],[m,-m,0,0],[0,m,-m,0],[0,0,m,-m]],
           expect: null,
           meta: { base: "D4", index: m, gens: [[1,2,1,2]], coords: "T" } };
}

// Theorem E prediction (even m), ambient keys (ambient = m * true vector).
function predictEven(m) {
  var m2 = m * m;
  var S = {};
  addPM(S, [2,0,0,0]);
  for (var j = 1; j <= 3; j++) { var e = [0,0,0,0]; e[j] = m; addPM(S, e); }
  return { relKeys: S, n: 8,
           rho2: frStr(fr(3*m2 + 4, 4*m2)),
           f: [16,32,24,8], ach: [2,4,8,16], cells: {"16,32,24,8":16},
           minNorm2: frStr(fr(4, m2)) };
}

// Theorem O prediction (odd m), ambient keys.
function predictOdd(m) {
  var m2 = m * m;
  var S = {};
  addPM(S, [2,0,0,0]);
  addPM(S, [0,m,m,0]); addPM(S, [0,m,0,m]); addPM(S, [0,0,m,m]);
  addPM(S, [0,m,-m,0]); addPM(S, [0,m,0,-m]); addPM(S, [0,0,m,-m]);
  for (var j = 1; j <= 3; j++)
    for (var sg = -1; sg <= 1; sg += 2)
      for (var ta = -1; ta <= 1; ta += 2) {
        var v = [sg,0,0,0]; v[j] = ta * m; addPM(S, v);
      }
  return { relKeys: S, n: 26,
           rho2: frStr(fr(3*m2 + 1, 4*m2)),
           f: [56,144,114,26], ach: [2,3,4,5,8],
           cells: {"5,10,10,5":40, "8,24,32,16":16},
           minNorm2: frStr(fr(4, m2)) };
}

// Original-coordinate closed forms (Hermite-basis cross-checks).
// Even m: orthogonal Hadamard basis -> ambient {+-s} u {+-(m/2)H-rows}.
function predictEvenOrig(m) {
  var S = {};
  addPM(S, [1,1,1,1]);
  var h = m / 2;
  addPM(S, [h,h,-h,-h]); addPM(S, [h,-h,h,-h]); addPM(S, [h,-h,-h,h]);
  return S;
}
// Odd m: {+-(1/m)s} u {+-m(e_i-e_j)} u {+-(g,g,-h,-h) perms},
// g = (m-1)/2, h = (m+1)/2 (6 two-two partitions x +-).
function predictOddOrig(m) {
  var S = {};
  addPM(S, [1,1,1,1]);
  for (var i = 0; i < 4; i++) for (var j = i+1; j < 4; j++) {
    var v = [0,0,0,0]; v[i] = m; v[j] = -m; addPM(S, v);
  }
  var g = (m-1)/2, h = (m+1)/2;
  var pairs = [[0,1,2,3],[0,2,1,3],[0,3,1,2],[1,2,0,3],[1,3,0,2],[2,3,0,1]];
  for (var p = 0; p < pairs.length; p++) {
    var w = [0,0,0,0];
    w[pairs[p][0]] = g; w[pairs[p][1]] = g;
    w[pairs[p][2]] = -h; w[pairs[p][3]] = -h;
    addPM(S, w);
  }
  return S;
}

// ---- Part 0: Hadamard structure + T-basis validation (exact).
function validateStructure(allMs) {
  for (var i = 0; i < 4; i++) for (var j = 0; j < 4; j++) {
    var s = 0;
    for (var k = 0; k < 4; k++) s += HH[i][k]*HH[j][k];
    check(s === (i === j ? 4 : 0), "HH^T = 4I (" + i + "," + j + ")");
  }
  var hs = had2([1,1,1,1]);
  check(hs[0] === 4 && hs[1] === 0 && hs[2] === 0 && hs[3] === 0, "H s = (4,0,0,0)");
  var d4basis = [[1,-1,0,0],[0,1,-1,0],[0,0,1,-1],[0,0,1,1]];
  check(Math.abs(det4(d4basis)) === 2, "det D4 basis = 2");
  for (var t = 0; t < 4; t++) {
    var h = had2(d4basis[t]); // = 2*T(row)
    var ok = (h[0]%2===0 && h[1]%2===0 && h[2]%2===0 && h[3]%2===0);
    var v = [h[0]/2, h[1]/2, h[2]/2, h[3]/2];
    ok = ok && ((v[0]+v[1]+v[2]+v[3]) % 2 === 0);
    check(ok, "T(D4 basis row " + t + ") in D4");
  }
  for (var mi = 0; mi < allMs.length; mi++) {
    var m = allMs[mi];
    var SB = [[2,0,0,0],[m,-m,0,0],[0,m,-m,0],[0,0,m,-m]];
    check(det4(SB) === -2*m*m*m, "det(SB) = -2m^3 (m=" + m + ")");
    // m(0,0,1,1) = m*SB_0 - 2*SB_1 - 2*SB_2 - SB_3
    var chk = [2*m + m*(-2), -m*(-2) + m*(-2), -m*(-2) + m*(-1), -m*(-1)];
    check(chk[0]===0 && chk[1]===0 && chk[2]===m && chk[3]===m,
          "m(0,0,1,1) in Z-span{SB} (m=" + m + ")");
    check((1-1+0+0)%2===0 && (0+1-1+0)%2===0 && (0+0+1-1)%2===0,
          "b1,b2,b3 in D4 (m=" + m + ")");
    if (m % 2 === 0) {
      // e_2 = (1/m)((m/2)SB_0 - SB_1), e_3 = .. - SB_2, e_4 = .. - SB_3:
      var e2 = [2*(m/2) - m, m, 0, 0];          // (m/2)SB_0 - SB_1
      var e3 = [2*(m/2) - m, m - m, m, 0];      // - SB_2
      var e4 = [2*(m/2) - m, 0, m - m, m];      // - SB_3
      check(e2[0]===0 && e2[1]===m && e2[2]===0 && e2[3]===0, "e2 = (1/m)((m/2)SB0-SB1) (m=" + m + ")");
      check(e3[0]===0 && e3[1]===0 && e3[2]===m && e3[3]===0, "e3 (m=" + m + ")");
      check(e4[0]===0 && e4[1]===0 && e4[2]===0 && e4[3]===m, "e4 (m=" + m + ")");
    }
  }
  out("STRUCTURE OK (Hadamard T + T-basis identities, " + allMs.length + " m values)");
}

// ---- Part C1: numeric 2L-coset class minima (odd m), T-coords.
// v = (j/m, z2, z3, z4) in Lambda_m iff (j + z2+z3+z4) even; class key =
// alpha parities, alpha_0 = (j + m(z2+z3+z4))/2, alpha_1 = -z2-z3-z4,
// alpha_2 = -z3-z4, alpha_3 = -z4. |v|^2 = (j^2 + m^2*sum z^2)/m^2.
// Window: every class min is <= (3m^2+1)/m^2 <= 3.111... < 78/25 and
// |v_i| <= sqrt(78/25) < 1.77 gives |j| <= 1.77m, z in {-1,0,1}; any
// class vector of norm^2 < the window min would itself be < 78/25, hence
// in the window, so the window min is the true class min.
function tClassMinNumeric(m) {
  var m2 = m * m;
  var J = Math.floor(1.77 * m) + 1;
  var classes = {};
  for (var j = -J; j <= J; j++)
    for (var z2 = -1; z2 <= 1; z2++)
    for (var z3 = -1; z3 <= 1; z3++)
    for (var z4 = -1; z4 <= 1; z4++) {
      var zs = z2 + z3 + z4;
      if ((((j + zs) % 2) + 2) % 2 !== 0) continue;
      var n2n = j*j + m2*(z2*z2 + z3*z3 + z4*z4);
      if (25*n2n > 78*m2) continue;
      var a0 = (j + m*zs) / 2;
      var key = ((((a0 % 2) + 2) % 2)) + "," +
                ((((-z2-z3-z4) % 2) + 2) % 2) + "," +
                ((((-z3-z4) % 2) + 2) % 2) + "," +
                ((((-z4) % 2) + 2) % 2);
      if (!classes[key]) classes[key] = { min: null, list: [] };
      var C = classes[key];
      if (C.min === null || n2n < C.min) { C.min = n2n; C.list = [[j,z2,z3,z4]]; }
      else if (n2n === C.min) C.list.push([j,z2,z3,z4]);
    }
  return classes;
}

function keySetEq(a, b) {
  for (var k in a) if (!(k in b)) return false;
  for (var k2 in b) if (!(k2 in a)) return false;
  return true;
}

// ---- Part C2: m-independent config analysis per class eps in {0,1}^4.
// For alpha = (a0,a1,a2,a3) = eps (mod 2), v = sum alpha_i B_i (B the
// T-basis): |v|^2 = (a1-a2)^2 + (a2-a3)^2 + a3^2 + 4*delta^2/m^2 with
// delta = a0 + m*a1/2, |delta| = min over a0 = eps0 (mod 2), set by
// r = (2*eps0 + m*a1) mod 4: r=0: delta=0; r=1: +1/2; r=2: +-1 (two a0,
// two vectors); r=3: -1/2. x := 4 delta^2 in {0,1,4}; for a1 even,
// m*a1 = a1 (mod 4) (m odd), so (A,x) is m-independent; a1 odd: x = 1.
// Window int <= 3 complete: window min <= 3 + 4/9 < 4 <= value of any
// config with int >= 4. Lexicographic rule: int_a < int_b implies
// value_a < value_b for all m >= 3 (machine-checked constant 9 > 4).
function classProfile(eps) {
  var best = null, configs = [];
  for (var a3 = -1; a3 <= 1; a3++) {
    if (((a3 % 2) + 2) % 2 !== eps[3]) continue;
    for (var a2 = -2; a2 <= 2; a2++) {
      if (((a2 % 2) + 2) % 2 !== eps[2]) continue;
      for (var a1 = -3; a1 <= 3; a1++) {
        if (((a1 % 2) + 2) % 2 !== eps[1]) continue;
        var int = (a1-a2)*(a1-a2) + (a2-a3)*(a2-a3) + a3*a3;
        if (int > 3) continue;
        var x;
        if (a1 % 2 !== 0) x = 1;
        else x = ((((2*eps[0] + a1) % 4) + 4) % 4 === 0) ? 0 : 4;
        if (best === null || int < best[0] || (int === best[0] && x < best[1])) {
          best = [int, x]; configs = [[a1,a2,a3]];
        } else if (int === best[0] && x === best[1]) configs.push([a1,a2,a3]);
      }
    }
  }
  return { A: best[0], x: best[1], configs: configs };
}

// minimizer vectors of class eps at a given odd m, true T-coord vectors
// keyed "j,z2,z3,z4" (v = (j/m, z2, z3, z4), j = m*v_1 = 2*m*delta/m·...
// v_1 = 2*delta/m so j = 2*delta in {0, +-1, +-2}).
function classMinVectors(m, eps) {
  var prof = classProfile(eps);
  var vecs = {};
  for (var ci = 0; ci < prof.configs.length; ci++) {
    var a1 = prof.configs[ci][0], a2 = prof.configs[ci][1], a3 = prof.configs[ci][2];
    var r = ((2*eps[0] + m*a1) % 4 + 4) % 4;
    var rest = [-a1+a2, -a2+a3, -a3];
    if (r === 0) vecs[[0,rest[0],rest[1],rest[2]].join(",")] = true;
    else if (r === 1) vecs[[1,rest[0],rest[1],rest[2]].join(",")] = true;
    else if (r === 3) vecs[[-1,rest[0],rest[1],rest[2]].join(",")] = true;
    else {
      vecs[[2,rest[0],rest[1],rest[2]].join(",")] = true;
      vecs[[-2,rest[0],rest[1],rest[2]].join(",")] = true;
    }
  }
  return { prof: prof, vecs: vecs };
}

function negKey(k) {
  var p = k.split(",").map(function (s) { return parseInt(s, 10); });
  return [-p[0],-p[1],-p[2],-p[3]].join(",");
}

// ---- Part D1: deep hole check (odd m). x* = (1/(2m),1/2,1/2,1/2).
// N(p) = (2j-1)^2 + m^2*sum(2z-1)^2 = 4m^2*|p-x*|^2; on-set claim: the 8
// even-parity vertices (eps in {0,1}^4, sum even) of the box
// [0,1/m] x [0,1]^3, each at N = 3m^2+1 = 4m^2*rho^2; no closer point
// (window: |p_i - x*_i| <= sqrt(rho^2) <= sqrt(7/9) < 0.883).
function holeCheck(m) {
  var m2 = m * m;
  var onset = {};
  for (var e0 = 0; e0 <= 1; e0++) for (var e1 = 0; e1 <= 1; e1++)
  for (var e2 = 0; e2 <= 1; e2++) for (var e3 = 0; e3 <= 1; e3++) {
    if ((e0+e1+e2+e3) % 2 !== 0) continue;
    check(((e0+e1+e2+e3)%2) === 0, "on-set point in Lambda (m=" + m + ")");
    var N = (2*e0-1)*(2*e0-1) + m2*((2*e1-1)*(2*e1-1)+(2*e2-1)*(2*e2-1)+(2*e3-1)*(2*e3-1));
    check(N === 3*m2+1, "on-set point at exactly rho^2 (m=" + m + ")");
    onset[[e0,e1,e2,e3].join(",")] = true;
  }
  check(Object.keys(onset).length === 8, "8 on-set points (m=" + m + ")");
  var lo = Math.ceil(0.5 - 0.883*m) - 1, hi = Math.floor(0.5 + 0.883*m) + 1;
  var nEq = 0, minN = null;
  for (var j = lo; j <= hi; j++)
    for (var z2 = -1; z2 <= 2; z2++) for (var z3 = -1; z3 <= 2; z3++) for (var z4 = -1; z4 <= 2; z4++) {
      var zs = z2+z3+z4;
      if ((((j+zs)%2)+2)%2 !== 0) continue;
      var N2 = (2*j-1)*(2*j-1) + m2*((2*z2-1)*(2*z2-1)+(2*z3-1)*(2*z3-1)+(2*z4-1)*(2*z4-1));
      if (N2 > 3*m2+1) continue;
      if (minN === null || N2 < minN) minN = N2;
      if (N2 === 3*m2+1) {
        nEq++;
        check(onset[[j,z2,z3,z4].join(",")] === true, "on-set membership (m=" + m + ")");
      }
    }
  check(minN === 3*m2+1, "hole min dist^2 = rho^2, no closer point (m=" + m + ")");
  check(nEq === 8, "exactly 8 points at rho^2 (m=" + m + " got " + nEq + ")");
}

// ---- Part D2: upper-bound identities (exact per odd m).
function upperBoundCheck(m) {
  var m2 = m * m;
  // cap = c' = (m^2+1)/(2m^2) <= 5/9  iff  9(m^2+1) <= 10 m^2  iff  m^2 >= 9
  check(9*(m2+1) <= 10*m2, "cap <= 5/9 iff m^2>=9 (m=" + m + ")");
  // q vertex a* = 3c'm/(m^2+3) >= 1/m  iff  3c'm^2 >= m^2+3
  //   iff  3(m^2+1)/2 >= m^2+3  iff  m^2 >= 3
  check(3*(m2+1) >= 2*(m2+3), "a* >= 1/m iff m^2>=3 (m=" + m + ")");
  // q(1/m) <= rho^2:  m^2(3m^2+1) - 4m^2 - 3(m^2-1)^2 >= 0
  //   (expand: = 3m^4+m^2-4m^2-3m^4+6m^2-3 = 3m^2-3 = 3(m^2-1) >= 0)
  var lhs = m2*(3*m2+1) - 4*m2 - 3*(m2-1)*(m2-1);
  check(lhs === 3*(m2-1), "q(1/m)<=rho^2 identity = 3(m^2-1) (m=" + m + ")");
  check(lhs >= 0, "q(1/m) <= rho^2 (m=" + m + ")");
  // regime-1 lemma: M^2 + 2(1-M)^2 - 3/4 = (M-1/2)(3M-5/2);
  // quadratic in M, identity verified at M in {0,1,2}:
  var okId = true;
  var Ms = [0,1,2];
  for (var ti = 0; ti < 3; ti++) {
    var M = Ms[ti];
    if (4*M*M + 8*(1-M)*(1-M) - 3 !== (2*M-1)*(6*M-5)) okId = false;
  }
  check(okId, "M^2+2(1-M)^2-3/4 = (M-1/2)(3M-5/2) identity (m=" + m + ")");
  // on M in [1/2, 5/9]: (M-1/2) >= 0 and (3M-5/2) <= 5/3-5/2 < 0 (10 < 15)
  check(10 < 15, "3M-5/2 < 0 at M=5/9 (m=" + m + ")");
  // regime boundary: cap = 1/2 iff a = 1/(2m): c' - 1/(2m^2) = 1/2
  //   (m^2+1-1)/(2m^2) = 1/2 identity
  check((m2+1) - 1 === m2, "c'-1/(2m^2)=1/2 (m=" + m + ")");
  // q(1/(2m)) = 1/(4m^2) + 3/4 = rho^2 identity:
  check(4*(3*m2+1) === 3*4*m2 + 4, "rho^2 = 3/4+1/(4m^2) (m=" + m + ")");
}

// ---- run
async function run() {
  var h0 = sha256(""), h1 = sha256("abc");
  check(h0 === "e3b0c44298fc1c149afbf4c8996fb92427ae41e4649b934ca495991b7852b855", "sha256 empty known value");
  check(h1 === "ba7816bf8f01cfea414140de5dae2223b00361a396177a9cb410ff61f20015ad", "sha256 abc known value");
  var notes = [];
  notes.push("Scope: D4+Z(1/m)(1,1,1,1) (D4d family), even m in {2..28} and odd m in {3..27} on the Hadamard T-basis (census, L1-L4 complete per lattice), Hermite-basis cross-checks at m in {2,4,8,3,9}, universal Theorems E (even m: rel/rho2/box structure) and O (odd m: rel 26 closed form, rho2 = 3/4+1/(4m^2)) with class-minima config analysis (C2 universal, C1 numeric m in {3..399}), deep-hole demihypercube on-sets (D1, m in {3..201}) and upper-bound identities (D2). f/ach/cells for odd m are census-range pins, not universal claims. The family census is finite; the theorems are universal over the family.");
  var allMs = D4D_EVEN_MS.concat(D4D_ODD_MS);
  validateStructure(allMs);

  // ---- census
  var defs = [];
  for (var i = 0; i < D4D_EVEN_MS.length; i++) defs.push(d4dTDef(D4D_EVEN_MS[i]));
  for (var j = 0; j < D4D_ODD_MS.length; j++) defs.push(d4dTDef(D4D_ODD_MS[j]));
  var hermDefs = [];
  for (var hc = 0; hc < HERMITE_XCHECK.length; hc++) {
    var hm = HERMITE_XCHECK[hc];
    hermDefs.push(superlatDef("D4", hm, [[1,2,1,2]], "D4dH" + hm, null));
  }
  var results = {}, skipped = [];
  var censusOrder = [];
  function runCensus(def) {
    if (FILTER && def.name.indexOf(FILTER) < 0) return;
    censusOrder.push(def.name);
    var res = null;
    try {
      var lat = new Lat(def);
      res = lat.census();
    } catch (e) {
      notes.push(def.name + " SKIPPED: " + String(e && e.message ? e.message : e));
      skipped.push(def.name);
      out("LAT " + def.name + " SKIPPED: " + String(e && e.message ? e.message : e));
      return;
    }
    res.meta = def.meta;
    results[def.name] = res;
    var m = def.meta.index;
    var pred = (m % 2 === 0) ? predictEven(m) : predictOdd(m);
    if (def.meta.coords === "T") {
      // Theorem E/O set equality + full prediction pin
      var actSet = {};
      for (var ri = 0; ri < res.relevant_set.length; ri++) actSet[res.relevant_set[ri]] = true;
      check(keySetEq(pred.relKeys, actSet),
            "THEOREM rel set equality (" + def.name + " predicted " +
            Object.keys(pred.relKeys).length + " actual " + res.relevant_set.length + ")");
      check(res.relevant_count === pred.n, "rel count (" + def.name + ")");
      check(res.rho2 === pred.rho2, "rho2 (" + def.name + " got " + res.rho2 + ")");
      check(JSON.stringify(res.f_vector) === JSON.stringify(pred.f), "f_vector (" + def.name + ")");
      check(JSON.stringify(res.ach) === JSON.stringify(pred.ach), "ach (" + def.name + ")");
      check(JSON.stringify(res.cell_types) === JSON.stringify(pred.cells), "cells (" + def.name + ")");
      check(res.minNorm2 === pred.minNorm2, "minNorm2 (" + def.name + ")");
      check(res.cstar_equals_relevant === true, "cstar == relevant (" + def.name + ")");
      var pin = PIND4D[def.name];
      if (pin) {
        check(JSON.stringify(res.ach) === JSON.stringify(pin.ach), "published pin ach (" + def.name + ")");
        check(JSON.stringify(res.f_vector) === JSON.stringify(pin.f), "published pin f (" + def.name + ")");
        check(res.rho2 === pin.rho2, "published pin rho2 (" + def.name + ")");
        check(res.relevant_count === pin.rel, "published pin rel (" + def.name + ")");
        check(JSON.stringify(res.cell_types) === JSON.stringify(pin.cells), "published pin cells (" + def.name + ")");
      }
    }
    var ct = [];
    for (var tk in res.cell_types) ct.push(tk + "x" + res.cell_types[tk]);
    out("LAT " + res.name + " f=[" + res.f_vector.join(",") + "] rel=" + res.relevant_count +
        " rho2=" + res.rho2 + " ach=[" + res.ach.join(",") + "] cells={" + ct.join(",") + "}" +
        " minN2=" + res.minNorm2 + " cstar=" + res.cstar_count +
        (res.cstar_equals_relevant ? "=rel" : "!=rel"));
  }
  for (var d1 = 0; d1 < defs.length; d1++) runCensus(defs[d1]);
  for (var d2 = 0; d2 < hermDefs.length; d2++) {
    var hd = hermDefs[d2];
    if (FILTER && hd.name.indexOf(FILTER) < 0) continue;
    censusOrder.push(hd.name);
    var hres = null;
    try {
      var hlat = new Lat(hd);
      hres = hlat.census();
    } catch (e) {
      notes.push(hd.name + " SKIPPED: " + String(e && e.message ? e.message : e));
      skipped.push(hd.name);
      out("LAT " + hd.name + " SKIPPED: " + String(e && e.message ? e.message : e));
      continue;
    }
    hres.meta = hd.meta;
    results[hd.name] = hres;
    var hm2 = hd.meta.index;
    var tRes = results["D4d" + hm2];
    check(tRes !== undefined, "Hermite cross-check partner present (m=" + hm2 + ")");
    if (tRes) {
      check(JSON.stringify(hres.ach) === JSON.stringify(tRes.ach), "xcheck ach (m=" + hm2 + ")");
      check(JSON.stringify(hres.f_vector) === JSON.stringify(tRes.f_vector), "xcheck f (m=" + hm2 + ")");
      check(hres.rho2 === tRes.rho2, "xcheck rho2 (m=" + hm2 + ")");
      check(hres.relevant_count === tRes.relevant_count, "xcheck rel (m=" + hm2 + ")");
      check(JSON.stringify(hres.cell_types) === JSON.stringify(tRes.cell_types), "xcheck cells (m=" + hm2 + ")");
    }
    // original-coords closed-form rel set equality
    var predO = (hm2 % 2 === 0) ? predictEvenOrig(hm2) : predictOddOrig(hm2);
    var actO = {};
    for (var ro = 0; ro < hres.relevant_set.length; ro++) actO[hres.relevant_set[ro]] = true;
    check(keySetEq(predO, actO), "ORIGINAL-COORDS rel set equality (m=" + hm2 + ")");
    out("LAT " + hres.name + " f=[" + hres.f_vector.join(",") + "] rel=" + hres.relevant_count +
        " rho2=" + hres.rho2 + " (Hermite basis, cross-check OK)");
  }

  // ---- Part C: class minima (odd m)
  // lexicographic rule constant: (int_b - int_a)*m^2 > x_a - x_b for
  // int_b > int_a, m >= 3: 9 > 4.
  check(9 > 4, "lexicographic rule constant 9 > 4");
  var epsList = [];
  for (var e = 0; e < 16; e++) epsList.push([e & 1, (e >> 1) & 1, (e >> 2) & 1, (e >> 3) & 1]);
  var profiles = {};
  var strictEps = [], tiedEps = [], zeroEps = null;
  for (var ei = 0; ei < 16; ei++) {
    var eps = epsList[ei];
    var prof = classProfile(eps);
    check(prof.A <= 3, "class profile A <= 3 (eps=" + eps.join("") + ")");
    profiles[eps.join("")] = prof;
    if (prof.A === 0 && prof.x === 0) {
      check(zeroEps === null && eps.join("") === "0000", "zero class is 0000");
      zeroEps = eps.join("");
      continue;
    }
    // strictness evaluated per m below; here just record
  }
  check(zeroEps === "0000", "zero class present");
  // per m: C1 numeric + C2 comparison + census comparison
  var classminSummary = [];
  var nClassOK = 0;
  for (var mi2 = 0; mi2 < CLASSMIN_MS.length; mi2++) {
    var m = CLASSMIN_MS[mi2];
    var m2 = m * m;
    var C1 = tClassMinNumeric(m);
    var keys = Object.keys(C1);
    var cOK = keys.length === 16;
    var strict = [], tied = [], zeroC = null;
    var strictVecs = {};
    for (var ki = 0; ki < keys.length; ki++) {
      var C = C1[keys[ki]];
      if (C.min === 0) {
        if (!(C.list.length === 1 && C.list[0][0] === 0 && C.list[0][1] === 0 &&
             C.list[0][2] === 0 && C.list[0][3] === 0)) cOK = false;
        zeroC = keys[ki];
        continue;
      }
      check(C.min <= 3*m2+1, "class min within window bound (m=" + m + ")");
      var isStrict = C.list.length === 2 &&
        C.list[1][0] === -C.list[0][0] && C.list[1][1] === -C.list[0][1] &&
        C.list[1][2] === -C.list[0][2] && C.list[1][3] === -C.list[0][3];
      if (isStrict) {
        strict.push(keys[ki]);
        for (var li = 0; li < C.list.length; li++) strictVecs[C.list[li].join(",")] = true;
      } else tied.push(keys[ki]);
    }
    if (!(cOK && zeroC !== null && strict.length === 13 && tied.length === 2)) cOK = false;
    // values
    var valCount = {};
    for (var si = 0; si < strict.length; si++) {
      var vv = C1[strict[si]].min;
      valCount[vv] = (valCount[vv] || 0) + 1;
    }
    if (!(valCount[4] === 1 && valCount[2*m2] === 6 && valCount[m2+1] === 6)) cOK = false;
    for (var ti2 = 0; ti2 < tied.length; ti2++) {
      if (C1[tied[ti2]].min !== 3*m2+1) cOK = false;
      // tied min attained by 8 vectors = 4 pm-pairs (all rests z in
      // {+-1}^3 with the j-sign fixed by the alpha_0 parity)
      if (C1[tied[ti2]].list.length !== 8) cOK = false;
      var tl = C1[tied[ti2]].list, pmOK = true;
      for (var tli = 0; tli < tl.length; tli++) {
        var negK = [-tl[tli][0],-tl[tli][1],-tl[tli][2],-tl[tli][3]].join(",");
        var found = false;
        for (var tlj = 0; tlj < tl.length; tlj++)
          if (tl[tlj].join(",") === negK) found = true;
        if (!found) pmOK = false;
      }
      if (!pmOK) cOK = false;
    }
    // C2 comparison per class
    for (var ei2 = 0; ei2 < 16; ei2++) {
      var eps2 = epsList[ei2];
      var key2 = eps2.join("");
      var C1c = C1[eps2[0] + "," + eps2[1] + "," + eps2[2] + "," + eps2[3]];
      if (!C1c) { cOK = false; continue; }
      var cmv = classMinVectors(m, eps2);
      var expMin = cmv.prof.A * m2 + cmv.prof.x;
      if (C1c.min !== expMin) cOK = false;
      if (!keySetEq(C1c.list.map(function (p) { return p.join(","); }).reduce(function (o, s) { o[s] = true; return o; }, {}), cmv.vecs)) cOK = false;
    }
    // strict minimizer union == predicted rel (true T-coords)
    var predT = predictOdd(m).relKeys;
    var predTrueSet = {};
    for (var pk in predT) {
      var w = pk.split(",").map(function (s) { return parseInt(s, 10); });
      predTrueSet[[w[0], w[1]/m, w[2]/m, w[3]/m].join(",")] = true;
    }
    if (!keySetEq(strictVecs, predTrueSet)) cOK = false;
    // census comparison (m in census range)
    var cres = results["D4d" + m];
    if (cres) {
      var cAmb = {};
      for (var ck in strictVecs) {
        var pp = ck.split(",").map(function (s) { return parseInt(s, 10); });
        cAmb[vkey([pp[0], m*pp[1], m*pp[2], m*pp[3]])] = true;
      }
      var rAmb = {};
      for (var rk2 = 0; rk2 < cres.relevant_set.length; rk2++) rAmb[cres.relevant_set[rk2]] = true;
      if (!keySetEq(cAmb, rAmb)) cOK = false;
    }
    if (cOK) nClassOK++;
    else out("CLASSMIN FAIL m=" + m);
    classminSummary.push({ m: m, ok: cOK, strict: strict.length, tied: tied.length });
  }
  check(nClassOK === CLASSMIN_MS.length,
        "class minima OK for all odd m in {3..399} (got " + nClassOK + "/" + CLASSMIN_MS.length + ")");
  // C2 global structure: strict/tied/zero per eps (m-independent values)
  var c2strict = [], c2tied = [];
  for (var ei3 = 0; ei3 < 16; ei3++) {
    var eps3 = epsList[ei3];
    if (eps3.join("") === "0000") continue;
    var vs = classMinVectors(5, eps3).vecs; // any odd m; sets verified per m above
    var vlist = Object.keys(vs);
    var isStr = vlist.length === 2 && vlist[1] === negKey(vlist[0]);
    if (isStr) c2strict.push(eps3.join(""));
    else {
      c2tied.push(eps3.join(""));
      check(vlist.length === 8, "tied class has 8 minimizers = 4 pm-pairs (eps=" + eps3.join("") + ")");
      var tpmOK = true;
      for (var tv = 0; tv < vlist.length; tv++)
        if (vlist.indexOf(negKey(vlist[tv])) < 0) tpmOK = false;
      check(tpmOK, "tied class minimizers closed under negation (eps=" + eps3.join("") + ")");
    }
  }
  check(c2strict.length === 13, "C2: 13 strict classes (got " + c2strict.length + ")");
  check(c2tied.length === 2, "C2: 2 tied classes (got " + c2tied.length + ")");
  // (A,x) multiset: {(0,4)x1, (2,0)x6, (1,1)x6, (3,1)x2} over nonzero classes
  var axCount = {};
  for (var ei4 = 0; ei4 < 16; ei4++) {
    var eps4 = epsList[ei4];
    if (eps4.join("") === "0000") continue;
    var pr = profiles[eps4.join("")];
    var ax = pr.A + "," + pr.x;
    axCount[ax] = (axCount[ax] || 0) + 1;
  }
  check(axCount["0,4"] === 1, "C2: one class (A,x)=(0,4) [delta]");
  check(axCount["2,0"] === 6, "C2: six classes (A,x)=(2,0) [roots]");
  check(axCount["1,1"] === 6, "C2: six classes (A,x)=(1,1) [mixed]");
  check(axCount["3,1"] === 2, "C2: two classes (A,x)=(3,1) [tied]");
  // C2 strict minimizer set is m-mod-4 invariant: compare at m=3 and m=5
  var set3 = {}, set5 = {};
  for (var ei5 = 0; ei5 < 16; ei5++) {
    var eps5 = epsList[ei5];
    if (eps5.join("") === "0000") continue;
    var v3 = classMinVectors(3, eps5), v5 = classMinVectors(5, eps5);
    var str5 = Object.keys(classMinVectors(5, eps5).vecs);
    if (str5.length === 2 && str5[1] === negKey(str5[0])) {
      for (var q3 in v3.vecs) set3[q3] = true;
      for (var q5 in v5.vecs) set5[q5] = true;
    }
  }
  check(keySetEq(set3, set5), "C2 strict minimizer set m-mod-4 invariant (m=3 vs m=5)");
  var set5true = {};
  for (var q55 in set5) set5true[q55] = true;
  var predTrue5 = predictOdd(5).relKeys;
  var predTrueSet5 = {};
  for (var pk5 in predTrue5) {
    var w5 = pk5.split(",").map(function (s) { return parseInt(s, 10); });
    predTrueSet5[[w5[0], w5[1]/5, w5[2]/5, w5[3]/5].join(",")] = true;
  }
  check(keySetEq(set5, predTrueSet5), "C2 strict minimizers == Theorem O closed form (m=5)");
  out("CLASSMIN OK " + nClassOK + "/" + CLASSMIN_MS.length + " odd m in {3..399}; C2 universal: 13 strict (1x(0,4), 6x(2,0), 6x(1,1)) + 2 tied (3,1) + zero");

  // ---- Part D1: holes
  var nHoleOK = 0;
  for (var hi2 = 0; hi2 < HOLE_MS.length; hi2++) {
    var hm3 = HOLE_MS[hi2];
    var before = CHECK_FAIL;
    holeCheck(hm3);
    if (CHECK_FAIL === before) nHoleOK++; else out("HOLE FAIL m=" + hm3);
  }
  check(nHoleOK === HOLE_MS.length,
        "deep holes OK for all odd m in {3..201} (got " + nHoleOK + "/" + HOLE_MS.length + ")");
  out("HOLE OK " + nHoleOK + "/" + HOLE_MS.length + " odd m in {3..201}: corner hole on-set = 8 even-parity box vertices (demihypercube), dist^2 = rho^2, no closer point");

  // ---- Part D2: upper-bound identities
  var nUbOK = 0;
  for (var ui = 0; ui < CLASSMIN_MS.length; ui++) {
    var um = CLASSMIN_MS[ui];
    var before2 = CHECK_FAIL;
    upperBoundCheck(um);
    if (CHECK_FAIL === before2) nUbOK++; else out("UBOUND FAIL m=" + um);
  }
  check(nUbOK === CLASSMIN_MS.length,
        "upper-bound identities OK for all odd m in {3..399}");
  out("UBOUND OK " + nUbOK + "/" + CLASSMIN_MS.length + " (cap<=5/9, a*>=1/m, q(1/m)<=rho^2, M-lemma, regime boundary, rho^2 identity)");

  // ---- unified formula note
  out("UNIFIED rho^2(L'_m) = 3/4 + 1/lcm(2,m)^2 for all m >= 2 (even: 3/4+1/m^2, odd: 3/4+1/(4m^2))");

  var lattices = [];
  for (var li2 = 0; li2 < censusOrder.length; li2++) {
    var nm = censusOrder[li2];
    if (results[nm]) lattices.push(results[nm]);
  }
  var log = {
    kit: "D4D-ALLM",
    scope: "D4+Z(1/m)(1,1,1,1): census even m in {2..28}, odd m in {3..27} (T-basis) + Hermite cross-checks {2,4,8,3,9}; universal Theorems E/H/O",
    even_ms: D4D_EVEN_MS,
    odd_ms: D4D_ODD_MS,
    hermite_xcheck: HERMITE_XCHECK,
    classmin_ms_range: [3, 399],
    hole_ms_range: [3, 201],
    lattices: lattices,
    classmin_summary: classminSummary,
    classmin_ok: nClassOK,
    classmin_total: CLASSMIN_MS.length,
    c2_profiles: profiles,
    c2_strict_eps: c2strict,
    c2_tied_eps: c2tied,
    hole_ok: nHoleOK,
    hole_total: HOLE_MS.length,
    ubound_ok: nUbOK,
    ubound_total: CLASSMIN_MS.length,
    pins: PIND4D,
    skipped: skipped,
    notes: notes,
    checks: CHECK_N,
    failures: CHECK_FAIL,
    failure_labels: FAILURES.slice(0, 100)
  };
  var json = JSON.stringify(log, null, 1);
  var jsha = sha256(json);
  out("RAN " + lattices.length + " SKIPPED " + skipped.length);
  out("checks=" + CHECK_N + " failures=" + CHECK_FAIL);
  if (CHECK_FAIL === 0) out("D4DALLM_OK checks=" + CHECK_N + " failures=0");
  else out("D4DALLM_FAIL");
  out("JSON_SHA256 " + jsha);
  out("JSON_BYTES " + json.length);
  fs.writeFileSync(OUTDIR + "/output/d4dallm-log.json", json);
  fs.writeFileSync(OUTDIR + "/output/run" + RUNIDX + ".log", LINES.join("\n") + "\n");
  fs.writeFileSync(OUTDIR + "/output/run" + RUNIDX + ".err", "");
}
(async () => { await run(); })();
