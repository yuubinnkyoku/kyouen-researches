'use strict';
// verify_y23_c2b.js - y=23 universal proof, C2b-equivalent: deep-tail identity rows.
// (1) cand22 (Y=22) TS transcription, raw-anchored against the canonical engine
//     on z=0..25, x=22..78, R=0..x+z+31 (140,049 pts).
//     Transcription fix: Python 'd % 2 == 1' with negative odd d needs pmod in JS
//     (first run: 26 false mismatches, e.g. (z,x,R)=(23,22,56)); fixed via isOdd().
// (2) y=23 identity check: for z in {60,72,84,96,108,120,240,400}, x in 23..78 step 5,
//     R=1..x+z+31 (21,984 pts): mex(opts23) == cand23 where opts23 uses the PROVED
//     y=22 closed form as the B-child (cand22(z,x,R-1)), the A-child (x==23 merger row
//     cand22(z,23,R-1), else cand23(z,x-1,R-1)), and the z-child (1^cand23(z-1,x,R-1)).
//     Tail rows R>=x+z+24 additionally checked against (x+23)%2 (K3487).
// Closed forms only - no engine needed for (2). All gates fail-closed.
var Y23 = 23;
function pmod(n, m) { return ((n % m) + m) % m; }
function isOdd(n) { return pmod(n, 2) === 1; }
function q_odd(k) { return isOdd(k) ? k : k - 1; }
function in_T23(z, x, R) {
  if (R <= 0) return false;
  if (x <= z - Y23 - 1) { var S = x + Y23; return isOdd(R) && R <= q_odd(S); }
  var d = x - z, o = R - z;
  if (d === -Y23) {
    var cap = isOdd(z) ? z + Y23 - 1 : z + Y23;
    if (isOdd(R) && R <= (isOdd(z) ? z : z - 1)) return true;
    if (isOdd(z)) return o % 2 === 0 && 2 <= o && o <= cap - z;
    return isOdd(o) && 1 <= o && o <= cap - z;
  }
  if (isOdd(z)) {
    var lad1 = isOdd(R) && R <= z;
    if (pmod(d + 3 * Y23, 4) === 0) {
      var op1 = Math.floor((d + 3 * Y23) / 2);
      if (Y23 + 1 <= op1 && op1 <= 2 * Y23 && R === z + op1) return true;
    }
    if (d === Y23 + 1) return lad1 || (o % 2 === 0 && 2 * Y23 <= o && o <= x + Y23);
    if (d >= Y23 + 2) return lad1 || R === z + 2 * Y23;
    return lad1;
  }
  var lad2 = isOdd(R) && R <= z - 1;
  if (pmod(d + 3 * Y23, 4) === 2) {
    var op2 = Math.floor((d + 3 * Y23) / 2);
    if (Y23 + 1 <= op2 && op2 <= 2 * Y23 && R === z + op2) return true;
  }
  if (d === Y23 + 1) return lad2 || (isOdd(o) && 2 * Y23 + 1 <= o && o <= x + Y23);
  if (d >= Y23 + 2) return lad2 || R === z + 2 * Y23 + 1;
  return lad2;
}
function _bk(off, k) { return 1 <= off && off <= 2 * k - 1 && isOdd(off); }
function in_P23(z, x, R) {
  if (R <= 0) return false;
  if (x <= z - Y23 - 1) { var S = x + Y23; return isOdd(S) && R >= q_odd(S) + 1; }
  var d = x - z, off = R - z;
  var b23 = _bk(off, Y23);
  var band_base = off % 2 === 0 && 2 * Y23 + 2 <= off && off <= x + Y23;
  var band_int = off % 2 === 0 && 2 * Y23 + 2 <= off && off <= x + Y23 - 1;
  var tail = x % 2 === 0 && R >= x + z + Y23 + 1;
  if (isOdd(z)) {
    if (-Y23 <= d && d <= Y23 && isOdd(d)) {
      var k1 = Math.floor((d + 3 * Y23 + 1) / 4);
      return _bk(off, k1) || off >= 2 * k1 + 1;
    }
    if (d === Y23 + 1) return b23;
    if (d >= Y23 + 2) {
      if (d % 2 === 0) return b23 || band_base;
      return b23 || band_int || tail;
    }
    return _bk(off, Math.floor((d + 3 * Y23 + 1) / 4));
  }
  if (d === -Y23) return false;
  if (d === Y23 + 1) return b23 || band_int || tail;
  if (d >= Y23 + 2) {
    if (isOdd(d)) return b23 || band_base;
    return b23 || band_int || tail;
  }
  if (d % 2 === 0) {
    var k2 = Math.floor((d + 3 * Y23 - 1) / 4);
    return _bk(off, k2) || off >= 2 * k2 + 1;
  }
  return _bk(off, Math.floor((d + 3 * Y23 + 1) / 4));
}
function cand23(z, x, R) {
  if (R <= 0) return 0;
  if (in_T23(z, x, R)) return 2;
  if (in_P23(z, x, R)) return 1;
  return 0;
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
function mex(vals) {
  var s = {};
  for (var i = 0; i < vals.length; i++) s[vals[i]] = 1;
  var m = 0; while (s[m]) m++;
  return m;
}
function opts23(z, x, R) {
  var A;
  if (x === 23) A = cand22(z, 23, R - 1);
  else A = cand23(z, x - 1, R - 1);
  var out = [A, cand22(z, x, R - 1)];
  if (z >= 1) out.push(1 ^ cand23(z - 1, x, R - 1));
  return out;
}
function main() {
  var H = makePackedCanonical(78, 22, 27, 134);
  var pts = 0, bad = 0, sum = 0;
  var hist = { 0: 0, 1: 0, 2: 0 };
  for (var z = 0; z <= 25; z++) {
    for (var x = 22; x <= 78; x++) {
      for (var R = 0; R <= x + z + 31; R++) {
        var v = H(x, 22, z, R);
        var c = cand22(z, x, R);
        pts++; sum += v; hist[v]++;
        if (v !== c) bad++;
      }
    }
  }
  var zl = [60, 72, 84, 96, 108, 120, 240, 400];
  var n = 0, ibad = 0, tailPts = 0, tailBad = 0;
  for (var zi = 0; zi < zl.length; zi++) {
    var zz = zl[zi];
    for (var x = 23; x <= 78; x += 5) {
      for (var R = 1; R <= x + zz + 31; R++) {
        n++;
        var got = mex(opts23(zz, x, R));
        var want = cand23(zz, x, R);
        if (got !== want) ibad++;
        if (R >= x + zz + 24) { tailPts++; if (want !== (x + 23) % 2) tailBad++; }
      }
    }
  }
  var gates = {
    cand22_pts_140049: pts === 140049,
    cand22_bad0: bad === 0,
    cand22_sum_81588: sum === 81588,
    cand22_hist: hist[0] === 69485 && hist[1] === 59540 && hist[2] === 11024,
    c2b_pts_21984: n === 21984,
    c2b_bad0: ibad === 0,
    c2b_tail_768: tailPts === 768,
    c2b_tailBad0: tailBad === 0
  };
  var out = { check: 'C2b-y23', cand22_raw_anchor: { pts: pts, bad: bad, sum: sum, hist: hist }, c2b: { pts: n, bad: ibad, tailPts: tailPts, tailBad: tailBad }, gates: gates };
  console.log(JSON.stringify(out, null, 2));
  var allPass = Object.keys(gates).every(function (k) { return gates[k]; });
  if (!allPass) { console.error('C2b-y23 GATE FAILURE'); process.exit(1); }
  console.log('C2b-y23 ALL GATES PASS');
}
main();