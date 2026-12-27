'use strict';
// verify_y23_c12r_deep.js - y=23 universal proof, C12r deep-grid blocks E (z=83..85), F (z=86..90), G (z=91..92).
// Extends sandbox C12r coverage to z=0..92. Block z=93 was attempted and OOMs in the 16MiB sandbox
// (H engine alone 15.42MiB + single 0.50MiB); z>=93 stays native-machine territory.
// Point-count declarations (98 rows x=23..120, sum_x=7007): pts(z)=7007+98*(z+25).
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
function runBlock(z0, z1, svm) {
  var ZM = z1 + 1, RM = 120 + z1 + 24;
  var H = makePackedCanonical(120, 23, ZM, RM);
  var S = makeSinglePacked(svm, z1, RM);
  var pts = 0, bad = 0, sum = 0, mPts = 0, mBad = 0, tPts = 0, tBad = 0;
  var perZ = {};
  for (var z = z0; z <= z1; z++) {
    var zp = 0, zb = 0;
    for (var x = 23; x <= 120; x++) {
      for (var R = 0; R <= x + z + 24; R++) {
        var v = H(x, 23, z, R);
        var c = cand23(z, x, R);
        pts++; zp++; sum += v;
        if (v !== c) { bad++; zb++; }
        if (x <= z - 24) { mPts++; if (v !== S(x + 23, z, R)) mBad++; }
        if (R === x + z + 24) { tPts++; if (v !== (x + 23) % 2) tBad++; }
      }
    }
    perZ[z] = { pts: zp, bad: zb };
  }
  return { zrange: [z0, z1], pts: pts, bad: bad, sum: sum, perZ: perZ, mergePts: mPts, mergeBad: mBad, tailPts: tPts, tailBad: tBad };
}
function main() {
  var E = runBlock(83, 85, 146);
  var F = runBlock(86, 90, 146);
  var G = runBlock(91, 92, 91);
  var gates = {
    E_pts_53067: E.pts === 53067, E_bad0: E.bad === 0, E_merge_17160: E.mergePts === 17160, E_mergeBad0: E.mergeBad === 0, E_tail_294: E.tailPts === 294, E_tailBad0: E.tailBad === 0,
    E_sum_38133: E.sum === 38133,
    F_pts_90405: F.pts === 90405, F_bad0: F.bad === 0, F_merge_32880: F.mergePts === 32880, F_mergeBad0: F.mergeBad === 0, F_tail_490: F.tailPts === 490, F_tailBad0: F.tailBad === 0,
    F_sum_65005: F.sum === 65005,
    G_pts_36848: G.pts === 36848, G_bad0: G.bad === 0, G_merge_14720: G.mergePts === 14720, G_mergeBad0: G.mergeBad === 0, G_tail_196: G.tailPts === 196, G_tailBad0: G.tailBad === 0,
    G_sum_26537: G.sum === 26537,
    perZ_exact: E.perZ[83].pts === 17591 && E.perZ[84].pts === 17689 && E.perZ[85].pts === 17787 && F.perZ[86].pts === 17885 && F.perZ[87].pts === 17983 && F.perZ[88].pts === 18081 && F.perZ[89].pts === 18179 && F.perZ[90].pts === 18277 && G.perZ[91].pts === 18375 && G.perZ[92].pts === 18473
  };
  var out = { check: 'C12r-deep', blocks: { E: E, F: F, G: G }, gates: gates };
  console.log(JSON.stringify(out, null, 2));
  var allPass = Object.keys(gates).every(function (k) { return gates[k]; });
  if (!allPass) { console.error('C12r-deep GATE FAILURE'); process.exit(1); }
  console.log('C12r-deep (E/F/G) ALL GATES PASS');
}
main();