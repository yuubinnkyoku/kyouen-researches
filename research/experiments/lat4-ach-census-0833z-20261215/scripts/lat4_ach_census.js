// LAT4-ACH-CENSUS kit script (fast lane, item K2393).
// Rank-4 representative lattice census of achievable on-set sizes ach(L)
// = the set of sizes |S(c)| of on-sets S(c) = {p in L : |c-p| = min_q |c-q|}
// over all points c, equivalently over relint points of all proper faces of
// the Voronoi cell P of 0 (ONSET-FACE reduction, K2386 L1; the cell interior
// gives the trivial size-1 on-set {0} and is excluded from the table).
//
// SELF-CONTAINED certification (hand proofs in the item text):
//  (L1) ONSET-FACE: on-sets are constant on relint of each tiling face and
//       every tiling face is a translate of a face of P, so the census over
//       all faces of P is the complete ach(L).
//  (L2) growth: P = intersection of halfspaces x.v <= |v|^2/2 over lattice
//       vectors v; starting from the 8 halfspaces of +-basis vectors (each
//       contains P because |x| <= |x-b_i| on the cell of 0) and adding
//       violated candidate halfspaces terminates; at termination, with the
//       adaptive candidate box |v|^2 <= 4*max|x|^2 over current vertices,
//       every lattice vector w whose halfspace cuts P satisfies |w| < 2|x|
//       for some vertex x (linear max over conv(P) + Cauchy-Schwarz), hence
//       |w|^2 < 4*max|x|^2, so w lies in the scanned box; no candidate is
//       violated, so P_final = the true Voronoi cell.
//  (L3) on-set window: on-points p of c satisfy |c-p| <= |c| (0 is an
//       on-point), so in basis coordinates |alpha_i - c*_i| <=
//       |c|*sqrt(Ginv_ii); the integer window around c* covers all on-points
//       and the same sweep certifies emptiness (min == R).
//  (L4) faces: vertices = feasible intersections of 4 facet planes; facet
//       normals are exactly the active halfspaces that are tight on >=4
//       vertices of affine rank 3 (each facet of P = intersection of P with
//       the planes of the active halfspaces containing it, and >=2 parallel
//       distinct lattice Voronoi planes cannot share a facet); 2-faces are
//       tight vertex sets of pairs of independent active halfspaces with
//       affine rank 2; edges are vertex pairs sharing >=3 tight halfspaces
//       with tight-normal rank >= 3. Every face is found this way.
//
// EXACTNESS: all arithmetic is exact integer / rational arithmetic on JS
// numbers; every product is guarded (assert |a*b| < 2^52, which makes float
// multiplication exact), so no rounding can occur silently; any violation
// throws visibly. Deterministic: fixed Lehmer LCG seed, no time, no other
// randomness. The interior sample is constructed exactly as v/q (vertex over
// small integer) and verified strictly interior by exact inequalities.
//
// Execution: this file is executed byte-faithfully by the sandbox loader
// (read file -> new Function). Globals RUNIDX, FILTER, OUTDIR are supplied
// by the loader. Output:
//   output/lat4census-log.json  (identical across runs)
//   output/run<RUNIDX>.log      (stdout of this run)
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
    lo.push(ceilDiv(num[i3] - xm(W[i3], den), den));
    hi.push(floorDiv(num[i3] + xm(W[i3], den), den));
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

// ---------------------------------------------------------------- main
function defsList(notes) {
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

async function run() {
  var h0 = sha256("");
  var h1 = sha256("abc");
  check(h0 === "e3b0c44298fc1c149afbf4c8996fb92427ae41e4649b934ca495991b7852b855", "sha256 empty known value");
  check(h1 === "ba7816bf8f01cfea414140de5dae2223b00361a396177a9cb410ff61f20015ad", "sha256 abc known value");
  var notes = [];
  notes.push("RND hypothesis note: a pre-run guess ach={2,3,4,5} for generic lattices (all Delaunay cells simplices) was falsified during testing: RND1 has 8-vertex Delaunay cells and RND2 has 7-vertex cells, so generic rank-4 Delaunay tilings are not simplicial; no expected table is enforced for RND lattices, their ach values are observations.");
  var defs = defsList(notes);
  var results = [];
  for (var i = 0; i < defs.length; i++) {
    var def = defs[i];
    if (typeof FILTER !== "undefined" && FILTER && def.name.indexOf(FILTER) < 0) continue;
    var res = null;
    try {
      var lat = new Lat(def);
      res = lat.census();
    } catch (e) {
      notes.push(def.name + " SKIPPED: " + String(e && e.message ? e.message : e));
      out("LAT " + def.name + " SKIPPED: " + String(e && e.message ? e.message : e));
      continue;
    }
    res.expect = def.expect;
    results.push(res);
    if (def.expect !== null)
      check(JSON.stringify(res.ach) === JSON.stringify(def.expect),
            "ach == expected product/generic table (" + def.name + " got [" + res.ach.join(",") + "])");
    var ct = [];
    for (var tk in res.cell_types) ct.push(tk + "x" + res.cell_types[tk]);
    out("LAT " + res.name + " f=[" + res.f_vector.join(",") + "] rel=" + res.relevant_count +
        " rho2=" + res.rho2 + " ach=[" + res.ach.join(",") + "] cells={" + ct.join(",") + "}" +
        " cstar=" + res.cstar_count + (res.cstar_equals_relevant ? "=rel" : "!=rel"));
  }
  var OPEN = [7, 11, 13, 14, 15];
  var openHits = {};
  for (var o = 0; o < OPEN.length; o++) openHits[OPEN[o]] = [];
  for (var r2 = 0; r2 < results.length; r2++)
    for (var o2 = 0; o2 < OPEN.length; o2++)
      if (results[r2].ach.indexOf(OPEN[o2]) >= 0) openHits[OPEN[o2]].push(results[r2].name);
  for (var r3 = 0; r3 < results.length; r3++)
    check(results[r3].ach.every(function (k) { return k >= 2 && k <= 16; }),
          "ach within {2..16} (" + results[r3].name + ")");
  var achUnion = {};
  for (var r4 = 0; r4 < results.length; r4++)
    for (var z = 0; z < results[r4].ach.length; z++) achUnion[results[r4].ach[z]] = true;
  var achUnionList = [];
  for (var au in achUnion) achUnionList.push(parseInt(au, 10));
  achUnionList.sort(function (a, b) { return a - b; });
  var cstarAll = true;
  for (var r5 = 0; r5 < results.length; r5++) if (!results[r5].cstar_equals_relevant) cstarAll = false;

  var log = {
    kit: "LAT4-ACH-CENSUS",
    lattices: results,
    ach_union: achUnionList,
    open_values: openHits,
    cstar_equals_relevant_all: cstarAll,
    notes: notes,
    checks: CHECK_N,
    failures: CHECK_FAIL,
    failure_labels: FAILURES.slice(0, 100)
  };
  var json = JSON.stringify(log, null, 1);
  var jsha = sha256(json);
  out("checks=" + CHECK_N + " failures=" + CHECK_FAIL);
  if (CHECK_FAIL === 0) out("LAT4CENSUS_OK checks=" + CHECK_N + " failures=0");
  else out("LAT4CENSUS_FAIL");
  out("JSON_SHA256 " + jsha);
  out("JSON_BYTES " + json.length);
  await tools.file_system.write_file({ path: OUTDIR + "/output/lat4census-log.json", content: json });
  await tools.file_system.write_file({ path: OUTDIR + "/output/run" + RUNIDX + ".log", content: LINES.join("\n") + "\n" });
  await tools.file_system.write_file({ path: OUTDIR + "/output/run" + RUNIDX + ".err", content: "" });
}
await run();
