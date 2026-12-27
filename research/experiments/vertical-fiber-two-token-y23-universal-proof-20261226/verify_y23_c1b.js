'use strict';
// verify_y23_c1b.js - y=23 universal proof, C1b-equivalent: raw anchors.
// (i)   single_token closed form (K0832) vs raw canonical engine: z=0..20, x=1..20, R=0..x+z+20 (17,430 pts).
// (ii)  cand22 (proved y=22 form, the B-child of y=23 points) raw anchor: z=0..24, x=22..35, R=0..x+z+36 (27,125 pts).
// (iii) x=23 multiset merger: H(22,23,z,R-1) == H(23,22,z,R-1) == cand22(z,23,R-1), z=0..30, R=1..z+50 (2,015 pts).
// Engine note: (iii) requires BM=23 so the non-canonical index (22,23) is valid; first run with BM=22 produced
// 176 index-collision mismatches (out-of-range b), root-caused to engine dims, not to the forms.
// All gates fail-closed.
function pmod(n, m) { return ((n % m) + m) % m; }
function isOdd(n) { return pmod(n, 2) === 1; }
function q_odd(k) { return isOdd(k) ? k : k - 1; }
function single_token(x, z, R) {
  if (R === 0 || x <= 0) return 0;
  if (z === 0) return Math.min(R, x) % 2;
  if (z === x) {
    if (R % 2 === 1 && R <= 2 * x - 1) return 2;
    if (R % 2 === 0 && R <= x - 1) return 0;
    return x % 2;
  }
  if (1 <= z && z <= x - 1) {
    var m = q_odd(z);
    if (R <= m) return R % 2 === 1 ? 2 : 0;
    if (m < R && R < x + z) return (R + z) % 2;
    return x % 2;
  }
  if (z >= x + 1) {
    var m2 = q_odd(x);
    if (R <= m2) return R % 2 === 1 ? 2 : 0;
    return x % 2;
  }
  return -1;
}
function in_T22(z, x, R) {
  if (R <= 0) return false;
  if (x <= z - 23) { var S = x + 22; return R % 2 === 1 && R <= q_odd(S); }
  var d = x - z, o = R - z;
  if (d === -22) {
    if (R % 2 === 1 && R <= (z % 2 === 1 ? z : z - 1)) return true;
    if (z % 2 === 1) return o % 2 === 0 && 2 <= o && o <= 22;
    return o % 2 === 1 && 1 <= o && o <= 21;
  }
  if (z % 2 === 1) {
    var ladder = R % 2 === 1 && R <= z;
    if ((d + 66) % 4 === 0 && -18 <= d && d <= 22) {
      if (R === z + Math.floor((d + 66) / 2)) return true;
    }
    if (d === 23) return ladder || (o % 2 === 0 && 44 <= o && o <= x + 22);
    if (d >= 24) return ladder || R === z + 44;
    return ladder;
  }
  var ladder2 = R % 2 === 1 && R <= z - 1;
  if ((d + 66) % 4 === 2 && -20 <= d && d <= 20) {
    if (R === z + Math.floor((d + 66) / 2)) return true;
  }
  if (d === 23) return ladder2 || (o % 2 === 1 && 45 <= o && o <= x + 22);
  if (d >= 24) return ladder2 || R === z + 45;
  return ladder2;
}
function _bk(off, k) { return 1 <= off && off <= 2 * k - 1 && off % 2 === 1; }
function in_P22(z, x, R) {
  if (R <= 0) return false;
  if (x <= z - 23) { var S = x + 22; return S % 2 === 1 && R >= q_odd(S) + 1; }
  var d = x - z, off = R - z;
  var b22 = _bk(off, 22);
  var band = off % 2 === 0 && 46 <= off && off <= x + 22;
  var tail = x % 2 === 1 && R >= x + z + 23;
  if (z % 2 === 1) {
    if (-22 <= d && d <= 22 && d % 2 === 0) {
      var k = Math.floor((d + 68) / 4);
      var th = 2 * k + (((d + 66) % 4 === 0) ? 1 : 0);
      return _bk(off, k) || off >= th;
    }
    if (-21 <= d && d <= 21 && isOdd(d)) return _bk(off, Math.floor((d + 67) / 4));
    if (d === 23) return b22;
    return b22 || band || tail;
  }
  if (d === -22) return false;
  if (-21 <= d && d <= 21 && isOdd(d)) {
    var k2 = Math.floor((d + 65) / 4);
    return _bk(off, k2) || off >= 2 * k2 + 1;
  }
  if (-20 <= d && d <= 22 && d % 2 === 0) return _bk(off, Math.floor((d + 67) / 4));
  return b22 || band || tail;
}
function cand22(z, x, R) {
  if (R <= 0) return 0;
  if (in_T22(z, x, R)) return 2;
  if (in_P22(z, x, R)) return 1;
  return 0;
}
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
function main() {
  var H1 = makePackedCanonical(20, 0, 21, 60);
  var n1 = 0, bad1 = 0;
  for (var z = 0; z <= 20; z++) {
    for (var x = 1; x <= 20; x++) {
      for (var R = 0; R <= x + z + 20; R++) {
        n1++;
        if (H1(x, 0, z, R) !== single_token(x, z, R)) bad1++;
      }
    }
  }
  var H2 = makePackedCanonical(35, 22, 26, 95);
  var n2 = 0, bad2 = 0;
  for (var z2 = 0; z2 <= 24; z2++) {
    for (var x2 = 22; x2 <= 35; x2++) {
      for (var R2 = 0; R2 <= x2 + z2 + 36; R2++) {
        n2++;
        if (H2(x2, 22, z2, R2) !== cand22(z2, x2, R2)) bad2++;
      }
    }
  }
  var H3 = makePackedCanonical(23, 23, 32, 80);
  var n3 = 0, bad3 = 0;
  for (var z3 = 0; z3 <= 30; z3++) {
    for (var R3 = 1; R3 <= z3 + 50; R3++) {
      n3++;
      var a = H3(22, 23, z3, R3 - 1);
      var b = H3(23, 22, z3, R3 - 1);
      var c = cand22(z3, 23, R3 - 1);
      if (a !== b || a !== c) bad3++;
    }
  }
  var gates = {
    p1_17430: n1 === 17430, p1_bad0: bad1 === 0,
    p2_27125: n2 === 27125, p2_bad0: bad2 === 0,
    p3_2015: n3 === 2015, p3_bad0: bad3 === 0
  };
  var out = { check: 'C1b-y23', p1_single_token: { pts: n1, bad: bad1 }, p2_cand22_anchor: { pts: n2, bad: bad2 }, p3_merger: { pts: n3, bad: bad3 }, gates: gates };
  console.log(JSON.stringify(out, null, 2));
  var allPass = Object.keys(gates).every(function (k) { return gates[k]; });
  if (!allPass) { console.error('C1b-y23 GATE FAILURE'); process.exit(1); }
  console.log('C1b-y23 ALL GATES PASS');
}
main();