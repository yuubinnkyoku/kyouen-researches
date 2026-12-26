// verify_y23_c11r_dp.js
// y=23 family: C11r-EQUIVALENT third-implementation census check (bottom-up
// layered DP, no recursion) on the census geometry z=0..79, x=23..70,
// R=0..x+z+25 (declaration machine prediction: 430,080 points, 3,840 rows).
// Post-preflight full-machine-scope contribution, chunk-executed per the
// 2026-12-26 takeover declaration ("full machine = native or subsequent chunk
// execution"). HONEST LABELING: this is a third implementation by algorithm
// class (forward R-layered DP vs memoized top-down recursion), NOT the
// published census_rows.py structure; the native full machine still owns the
// census_rows.py ledger consumption (C11r proper).
// K1258 stays observed. K1266 unused. 11x11 UNKNOWN, verdicts not consumed.
//
// Run: node verify_y23_c11r_dp.js  (deterministic; JSON audit; exit 1 on gate failure)

"use strict";

function pmod(n, m) { return ((n % m) + m) % m; }
function isOdd(n) { return pmod(n, 2) === 1; }

var Y = 23;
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

// ---------------- bottom-up layered DP engine (third implementation, no recursion) --------
// Forward fill over R layers: every state's options read exclusively from the
// fully computed R-1 layer. Box: a=0..70, b=0..23, z=0..82 (covers the two
// removal increments above the z=79 query ceiling plus the (0,0,z+2) corner),
// R=0..174. 24,750,600 states, 2-bit packed (~6.2MB).
var AM = 70, BM = 23, ZM = 82, RM = 174;
var B1 = BM + 1, Z1 = ZM + 1, R1 = RM + 1;
var NS = (AM + 1) * B1 * Z1 * R1;
var memo = new Uint8Array((NS + 3) >> 2);
function get(a, b, z, R) {
  if (R === 0) return 0;
  var k = ((a * B1 + b) * Z1 + z) * R1 + R;
  return ((memo[k >> 2] >> ((k & 3) << 1)) & 3) - 1;
}
var o = [false, false, false, false];
function fillDp() {
  for (var R = 1; R <= RM; R++) {
    for (var a = 0; a <= AM; a++) {
      for (var b = 0; b <= BM; b++) {
        for (var z = 0; z <= ZM; z++) {
          o[0] = false; o[1] = false; o[2] = false; o[3] = false;
          var zr = z + 1;
          if (b >= 1) {
            if (a > 1) { var c = a - 1; o[c >= b ? get(c, b, z, R - 1) : get(b, c, z, R - 1)] = true; }
            else if (zr <= ZM) o[get(1, 0, zr, R - 1)] = true;
            if (b > 1) o[get(a, b - 1, z, R - 1)] = true;
            else if (a > 1 && zr <= ZM) o[get(a, 0, zr, R - 1)] = true;
          } else if (a >= 1) {
            if (a > 1) o[get(a - 1, 0, z, R - 1)] = true;
            else if (zr <= ZM) o[get(0, 0, zr, R - 1)] = true;
          }
          if (z >= 1) o[1 ^ get(a, b, z - 1, R - 1)] = true;
          var mex = 0; while (o[mex]) mex++;
          var k = ((a * B1 + b) * Z1 + z) * R1 + R;
          var sh = (k & 3) << 1;
          memo[k >> 2] = (memo[k >> 2] & ~(3 << sh)) | ((mex + 1) << sh);
        }
      }
    }
  }
}

function main() {
  fillDp();
  var S = makeSinglePacked(93, 79, 174);
  var pts = 0, bad = 0, mPts = 0, mBad = 0, tPts = 0, tBad = 0, rows = 0;
  for (var z = 0; z <= 79; z++) {
    for (var x = 23; x <= 70; x++) {
      rows++;
      for (var R = 0; R <= x + z + 25; R++) {
        var v = get(x, 23, z, R);
        var c = cand23(z, x, R);
        pts++;
        if (v !== c) bad++;
        if (x <= z - 24) { mPts++; if (v !== S(x + 23, z, R)) mBad++; }
        if (R === x + z + 24 || R === x + z + 25) { tPts++; if (v !== (x + 23) % 2) tBad++; }
      }
    }
  }
  var gates = [
    ["rows===3840", rows === 3840],
    ["pts===430080 (declaration prediction)", pts === 430080],
    ["bad===0", bad === 0],
    ["mergeBad===0", mBad === 0],
    ["tailBad===0", tBad === 0],
  ];
  var audit = {
    item: "y23 C11r-equivalent third-implementation census (bottom-up layered DP)",
    k1258_status_after_this_run: "observed (unchanged)",
    rows: rows, pts: pts, bad: bad,
    mergePts: mPts, mergeBad: mBad,
    tailPts: tPts, tailBad: tBad,
    dp_states: NS,
    gates: gates.map(function (g) { return { gate: g[0], pass: g[1] }; }),
    all_gates_pass: gates.every(function (g) { return g[1]; }),
    notes: [
      "Third implementation by algorithm class: forward R-layered DP (no recursion, options read only from the completed R-1 layer) vs the preflight's memoized top-down engines. Same game semantics as verify_tail_corollary.js.",
      "NOT the published census_rows.py structure; the native full machine still owns census_rows.py ledger consumption (C11r proper).",
      "Grid extends the C11 census by one R line (R=x+z+25): new tail-corollary points 3,840 and new merge points 561, all bad 0.",
      "Merge corollary checked against the K0832 single-token engine S(x+23,z,R); tail corollary R>=x+z+24 => (x+23) mod 2 is K3487 (proved), compared here as a raw anchor.",
      "Standard 11x11 empty board: UNKNOWN, unchanged. Verdicts not consumed.",
    ],
  };
  console.log(JSON.stringify(audit, null, 1));
  if (!audit.all_gates_pass) process.exit(1);
}

main();
