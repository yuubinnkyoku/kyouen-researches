'use strict';
// verify_y23_c1d.js - y=23 universal proof, check C1d: published slice anchors (A8u/A9u/A10u/A15u/A16u/A17u)
// 3-way check on full anchor box: raw engine == published A-form == cand23 transcription.
// Preflight sub-box (x=23..48, R<=x+z0+30) point counts must equal the declaration exactly.
// lowR: cand23 vs single-token game engine S(x+23, z0, R) for R<=z0+6 (y=22 machine used its closed-form
// single_token function; here the K0832 single-token game engine is used instead - game-level equivalent evidence).
// All gates fail-closed: any mismatch exits 1.
var Y = 23;
function pmod(n, m) { return ((n % m) + m) % m; }
function isOdd(n) { return pmod(n, 2) === 1; }
function q_odd(k) { return isOdd(k) ? k : k - 1; }
function in_T23(z, x, R) {
  if (R <= 0) return false;
  if (x <= z - Y - 1) { var S = x + Y; return isOdd(R) && R <= q_odd(S); }
  var d = x - z, o = R - z;
  if (d === -Y) {
    var cap = isOdd(z) ? z + Y - 1 : z + Y;
    if (isOdd(R) && R <= (isOdd(z) ? z : z - 1)) return true;
    if (isOdd(z)) return o % 2 === 0 && 2 <= o && o <= cap - z;
    return isOdd(o) && 1 <= o && o <= cap - z;
  }
  if (isOdd(z)) {
    var lad1 = isOdd(R) && R <= z;
    if (pmod(d + 3 * Y, 4) === 0) {
      var op1 = Math.floor((d + 3 * Y) / 2);
      if (Y + 1 <= op1 && op1 <= 2 * Y && R === z + op1) return true;
    }
    if (d === Y + 1) return lad1 || (o % 2 === 0 && 2 * Y <= o && o <= x + Y);
    if (d >= Y + 2) return lad1 || R === z + 2 * Y;
    return lad1;
  }
  var lad2 = isOdd(R) && R <= z - 1;
  if (pmod(d + 3 * Y, 4) === 2) {
    var op2 = Math.floor((d + 3 * Y) / 2);
    if (Y + 1 <= op2 && op2 <= 2 * Y && R === z + op2) return true;
  }
  if (d === Y + 1) return lad2 || (isOdd(o) && 2 * Y + 1 <= o && o <= x + Y);
  if (d >= Y + 2) return lad2 || R === z + 2 * Y + 1;
  return lad2;
}
function _bk(off, k) { return 1 <= off && off <= 2 * k - 1 && isOdd(off); }
function in_P23(z, x, R) {
  if (R <= 0) return false;
  if (x <= z - Y - 1) { var S = x + Y; return isOdd(S) && R >= q_odd(S) + 1; }
  var d = x - z, off = R - z;
  var b23 = _bk(off, Y);
  var band_base = off % 2 === 0 && 2 * Y + 2 <= off && off <= x + Y;
  var band_int = off % 2 === 0 && 2 * Y + 2 <= off && off <= x + Y - 1;
  var tail = x % 2 === 0 && R >= x + z + Y + 1;
  if (isOdd(z)) {
    if (-Y <= d && d <= Y && isOdd(d)) {
      var k1 = Math.floor((d + 3 * Y + 1) / 4);
      return _bk(off, k1) || off >= 2 * k1 + 1;
    }
    if (d === Y + 1) return b23;
    if (d >= Y + 2) {
      if (d % 2 === 0) return b23 || band_base;
      return b23 || band_int || tail;
    }
    return _bk(off, Math.floor((d + 3 * Y + 1) / 4));
  }
  if (d === -Y) return false;
  if (d === Y + 1) return b23 || band_int || tail;
  if (d >= Y + 2) {
    if (isOdd(d)) return b23 || band_base;
    return b23 || band_int || tail;
  }
  if (d % 2 === 0) {
    var k2 = Math.floor((d + 3 * Y - 1) / 4);
    return _bk(off, k2) || off >= 2 * k2 + 1;
  }
  return _bk(off, Math.floor((d + 3 * Y + 1) / 4));
}
function cand23(z, x, R) {
  if (R <= 0) return 0;
  if (in_T23(z, x, R)) return 2;
  if (in_P23(z, x, R)) return 1;
  return 0;
}
// ---- published uniform slice forms (verbatim transcription from verify_y22_universal.py lines 544-772) ----
function _od(r, a, b) { return r % 2 === 1 && a <= r && r <= b; }
function _ev(r, a, b) { return r % 2 === 0 && a <= r && r <= b; }
function A8u(x, y, r) {
  if (r === 0) return 0;
  if (r >= x + y + 9) return (x + y) % 2;
  var d = x - y;
  var t = ((r === 1 || r === 3 || r === 5 || r === 7) ||
    (d === 2 && r === 2 * y + 5) ||
    (d === 6 && r === 2 * y + 7) ||
    (d === 9 && _od(r, 2 * y + 9, 2 * y + 17)) ||
    (d >= 10 && r === 2 * y + 9));
  if (t) return 2;
  var p;
  if (d === 0) p = _od(r, 9, 2 * y + 3);
  else if (d === 1) p = _od(r, 9, 2 * y + 9) || _ev(r, 2 * y + 6, 2 * y + 9);
  else if (d === 2) p = _od(r, 9, 2 * y + 3);
  else if (d === 3) p = _od(r, 9, 2 * y + 11) || _ev(r, 2 * y + 6, 2 * y + 11);
  else if (d === 4) p = _od(r, 9, 2 * y + 5);
  else if (d === 5) p = _od(r, 9, 2 * y + 13) || _ev(r, 2 * y + 8, 2 * y + 13);
  else if (d === 6) p = _od(r, 9, 2 * y + 5);
  else if (d === 7) p = _od(r, 9, 2 * y + 15) || _ev(r, 2 * y + 8, 2 * y + 15);
  else if (d === 8) p = _od(r, 9, 2 * y + 7);
  else if (d === 9) p = _od(r, 9, 2 * y + 7) || _ev(r, 2 * y + 10, 2 * y + 16);
  else p = _od(r, 9, 2 * y + 7) || _ev(r, 2 * y + 10, x + y + 8);
  return p ? 1 : 0;
}
function A9u(x, y, r) {
  if (r === 0) return 0;
  if (r >= x + y + 10) return (x + y) % 2;
  var d = x - y;
  var top = x + y + 9;
  var t = ((r === 1 || r === 3 || r === 5 || r === 7 || r === 9) ||
    (d === 1 && r === 2 * y + 5) ||
    (d === 5 && r === 2 * y + 7) ||
    (d === 9 && r === 2 * y + 9) ||
    (d === 10 && _od(r, 2 * y + 9, 2 * y + 19)) ||
    (d >= 11 && r === 2 * y + 9));
  if (t) return 2;
  var p;
  if (d === 10) p = _ev(r, 10, 2 * y + 8);
  else if (d % 2 === 1) {
    if (d <= 3) p = _ev(r, 10, 2 * y + 6) || r >= 2 * y + 7;
    else if (d <= 7) p = _ev(r, 10, 2 * y + 8) || r >= 2 * y + 9;
    else if (d === 9) p = _ev(r, 10, 2 * y + 8) || r >= 2 * y + 10;
    else p = _ev(r, 10, 2 * y + 8) || _od(r, 2 * y + 11, top);
  } else {
    var ht;
    if (d <= 2) ht = 2 * y + 4;
    else if (d <= 6) ht = 2 * y + 6;
    else ht = 2 * y + 8;
    if (d >= 12) p = _ev(r, 10, ht) || _od(r, 2 * y + 11, top);
    else p = _ev(r, 10, ht);
  }
  return p ? 1 : 0;
}
function A10u(x, y, r) {
  if (r === 0) return 0;
  var S = x + y;
  if (r >= S + 11) return S % 2;
  var d = x - y;
  var t = ((r === 1 || r === 3 || r === 5 || r === 7 || r === 9) ||
    ((d === 0 || d === 4 || d === 8) && r === 2 * y + 5 + Math.floor(d / 2)) ||
    (d === 11 && _od(r, 2 * y + 11, S + 10)) ||
    (d >= 12 && r === 2 * y + 11));
  if (t) return 2;
  var p;
  if (d % 2 === 0 && d <= 10) p = _od(r, 11, 2 * y + 3 + 2 * Math.floor((d + 3) / 4));
  else if (d % 2 === 0) p = _od(r, 11, 2 * y + 9) || _ev(r, 2 * y + 12, S + 10);
  else if (d <= 9) p = _od(r, 11, S + 10) || _ev(r, 2 * y + 6 + 2 * Math.floor((d + 1) / 4), S + 9);
  else p = _od(r, 11, 2 * y + 9) || _ev(r, 2 * y + 12, S + 9);
  return p ? 1 : 0;
}
function A15u(x, y, r) {
  var d = x - y;
  var YY = 2 * y;
  var S = x + y;
  if (r === 0) return 0;
  if (r >= S + 16) return S % 2;
  var t = (_od(r, 1, 15) ||
    ((d === 3 || d === 7 || d === 11 || d === 15) && r === YY + Math.floor((d + 15) / 2)) ||
    (d === 16 && _od(r, YY + 15, S + 15)) ||
    (d >= 17 && r === YY + 15));
  if (t) return 2;
  var p;
  if (d % 2 === 0 && d <= 14) p = _ev(r, 16, YY + 6 + 2 * Math.floor((d + 3) / 4));
  else if (d % 2 === 1 && d <= 15) p = (_ev(r, 16, S + 15) || _od(r, YY + 7 + 2 * Math.floor((d + 5) / 4), S + 14) || r >= S + 16);
  else if (d === 16) p = _ev(r, 16, YY + 14);
  else {
    var hi = S + (d % 2 === 0 ? 15 : 14);
    p = (_ev(r, 16, YY + 14) || _od(r, YY + 17, hi) || (d % 2 === 1 && r >= S + 16));
  }
  return p ? 1 : 0;
}
function A16u(x, y, r) {
  var d = x - y;
  var YY = 2 * y;
  var S = x + y;
  if (r === 0) return 0;
  if (r >= S + 17) return S % 2;
  var t = (_od(r, 1, 15) ||
    ((d === 2 || d === 6 || d === 10 || d === 14) && r === YY + Math.floor((d + 16) / 2)) ||
    (d === 17 && _od(r, YY + 17, S + 16)) ||
    (d >= 18 && r === YY + 17));
  if (t) return 2;
  var p;
  if (d % 2 === 0 && d <= 14) p = _od(r, 17, YY + 7 + 2 * Math.floor(d / 4));
  else if (d % 2 === 1 && d <= 15) p = (_od(r, 17, S + 16) || _ev(r, YY + 10 + 2 * Math.floor((d - 1) / 4), S + 15) || r >= S + 17);
  else if (d === 16) p = _od(r, 17, YY + 15);
  else if (d % 2 === 1) p = (_od(r, 17, YY + 15) || _ev(r, YY + 18, S + 15) || r >= S + 17);
  else p = _od(r, 17, YY + 15) || _ev(r, YY + 18, S + 16);
  return p ? 1 : 0;
}
function A17u(x, y, r) {
  var d = x - y;
  var YY = 2 * y;
  var S = x + y;
  if (r === 0) return 0;
  if (r >= S + 18) return S % 2;
  if (_od(r, 1, 17)) return 2;
  if (d === 18 && _od(r, YY + 17, S + 17)) return 2;
  if (d >= 19 && r === YY + 17) return 2;
  if (d % 2 === 1 && d % 4 === 1 && d <= 17 && r === YY + Math.floor((d + 17) / 2)) return 2;
  if (d >= 19) {
    if (_ev(r, 18, YY + 16)) return 1;
    if (_od(r, YY + 19, S + 17)) return 1;
    if (S % 2 === 1 && r >= S + 18) return 1;
    return 0;
  }
  if (d === 18) return _ev(r, 18, YY + 16) ? 1 : 0;
  if (d % 2 === 1) {
    var rt = YY + Math.floor((d + 17) / 2);
    var p;
    if (d % 4 === 1) p = _ev(r, 18, rt - 1) || r >= rt + 1;
    else p = _ev(r, 18, rt - 2) || r >= rt;
    return p ? 1 : 0;
  }
  var U = YY + 8 + 2 * Math.floor(d / 4);
  return _ev(r, 18, U) ? 1 : 0;
}
// ---- canonical two-token raw engine (packed mex, same game as verify_y23_preflight.js) ----
function makePackedCanonical(AM, BM, ZM, RM) {
  var NS = (AM + 1) * (BM + 1) * (ZM + 1) * (RM + 1);
  var memo = new Uint8Array((NS + 3) >> 2);
  var FL = new Uint8Array((RM + 1) * 4);
  var B1 = BM + 1, Z1 = ZM + 1, R1 = RM + 1;
  function H(a, b, z, R) {
    if (R === 0) return 0;
    var k = ((a * B1 + b) * Z1 + z) * R1 + R;
    var sh = (k & 3) << 1;
    var m = (memo[k >> 2] >> sh) & 3;
    if (m !== 0) return m - 1;
    var f = R << 2;
    if (b >= 1) {
      if (a > 1) { var c = a - 1; FL[f + (c >= b ? H(c, b, z, R - 1) : H(b, c, z, R - 1))] = 1; }
      else FL[f + H(1, 0, z + 1, R - 1)] = 1;
      if (b > 1) FL[f + H(a, b - 1, z, R - 1)] = 1;
      else if (a > 1) FL[f + H(a, 0, z + 1, R - 1)] = 1;
    } else if (a >= 1) {
      if (a > 1) FL[f + H(a - 1, 0, z, R - 1)] = 1;
      else FL[f + H(0, 0, z + 1, R - 1)] = 1;
    }
    if (z >= 1) FL[f + (1 ^ H(a, b, z - 1, R - 1))] = 1;
    var mex = 0; while (FL[f + mex]) mex++;
    FL[f] = 0; FL[f + 1] = 0; FL[f + 2] = 0; FL[f + 3] = 0;
    memo[k >> 2] = (memo[k >> 2] & ~(3 << sh)) | ((mex + 1) << sh);
    return mex;
  }
  return H;
}
// ---- single-token game engine (K0832 game level; substitutes the y=22 machine's closed-form single_token fn) ----
function makeSinglePacked(VM, ZM, RM) {
  var NS = (VM + 1) * (ZM + 1) * (RM + 1);
  var memo = new Uint8Array((NS + 3) >> 2);
  var FL = new Uint8Array((RM + 1) * 4);
  var Z1 = ZM + 1, R1 = RM + 1;
  function S(v, z, R) {
    if (R === 0) return 0;
    var k = (v * Z1 + z) * R1 + R;
    var sh = (k & 3) << 1;
    var m = (memo[k >> 2] >> sh) & 3;
    if (m !== 0) return m - 1;
    var f = R << 2;
    if (v >= 1) { if (v > 1) FL[f + S(v - 1, z, R - 1)] = 1; else FL[f] = 1; }
    if (z >= 1) FL[f + (1 ^ S(v, z - 1, R - 1))] = 1;
    var mex = 0; while (FL[f + mex]) mex++;
    FL[f] = 0; FL[f + 1] = 0; FL[f + 2] = 0; FL[f + 3] = 0;
    memo[k >> 2] = (memo[k >> 2] & ~(3 << sh)) | ((mex + 1) << sh);
    return mex;
  }
  return S;
}
function main() {
  var anchors = [[8, A8u], [9, A9u], [10, A10u], [15, A15u], [16, A16u], [17, A17u]];
  var H = makePackedCanonical(159, 23, 19, 220);
  var Seng = makeSinglePacked(182, 17, 23);
  var rawVsA = 0, rawVsAbad = 0, AvsC = 0, AvsCbad = 0;
  var prePts = [0, 0, 0, 0, 0, 0], preBad = [0, 0, 0, 0, 0, 0];
  var perZ = [0, 0, 0, 0, 0, 0];
  for (var zi = 0; zi < 6; zi++) {
    var z0 = anchors[zi][0], fn = anchors[zi][1];
    for (var x = 23; x <= 159; x++) {
      for (var r = 1; r <= x + 61; r++) {
        var av = fn(x, 23, r);
        var cv = cand23(z0, x, r);
        var rv = H(x, 23, z0, r);
        rawVsA++; AvsC++; perZ[zi]++;
        if (rv !== av) rawVsAbad++;
        if (av !== cv) AvsCbad++;
        if (x <= 48 && r <= x + z0 + 30) { prePts[zi]++; if (rv !== av) preBad[zi]++; }
      }
    }
  }
  var lowPts = 0, lowBad = 0;
  var lz = [15, 16, 17];
  for (var li = 0; li < 3; li++) {
    var zl = lz[li];
    for (var x2 = 23; x2 <= 159; x2++) {
      for (var R = 1; R <= zl + 6; R++) {
        lowPts++;
        if (cand23(zl, x2, R) !== Seng(x2 + 23, zl, R)) lowBad++;
      }
    }
  }
  var gates = {
    rawVsA_124944: rawVsA === 124944,
    rawVsAbad0: rawVsAbad === 0,
    AvsC_124944: AvsC === 124944,
    AvsCbad0: AvsCbad === 0,
    perZ_each_20824: perZ.every(function (n) { return n === 20824; }),
    preflight_exact: JSON.stringify(prePts) === JSON.stringify([1911, 1937, 1963, 2093, 2119, 2145]) && preBad.every(function (n) { return n === 0; }),
    lowR_9042: lowPts === 9042,
    lowRBad0: lowBad === 0
  };
  var out = { check: 'C1d', y: 23, rawVsA: rawVsA, rawVsAbad: rawVsAbad, AvsCand: AvsC, AvsCandBad: AvsCbad, perZ: perZ, preflightPts: prePts, preflightBad: preBad, lowR: lowPts, lowRBad: lowBad, gates: gates };
  console.log(JSON.stringify(out, null, 2));
  var allPass = Object.keys(gates).every(function (k) { return gates[k]; });
  if (!allPass) { console.error('C1d GATE FAILURE'); process.exit(1); }
  console.log('C1d ALL GATES PASS');
}
main();