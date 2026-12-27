// verify_y23_cumulative_registry.js
// y=23 two-token universal proof: CUMULATIVE REGISTRY conflict check.
// A single registry receives the saturated points of ALL FOUR check families
// (C4 box confluence, C7 seeded far probes, C8 boundary manifolds, C9 v-shells)
// and fails on any (same tnum, different effect) pair -- the cross-family
// analogue of a WIN/LOSS cache conflict. No first-wins dedup: every saturated
// point is compared, closing the per-column first-wins blindspot of the
// published independent C8/C9 registries.
//
// Long-lane session 2026-12-27 (0005z). Executed in the sandbox as 7 c0-partition
// chunks (2-second limit) x 2 byte-identical runs; this file is the same
// computation as a single native verifier.
// K1258 (y=23 fit) STAYS observed -- no promotion here.
// The 11x11 empty board remains UNKNOWN. Verdicts not consumed.
//
// Completeness of the c0 partition: tnum's most significant component is
// c0 = clip48w(x-z)+49 in [0,98] (verify_y23_c4.js tnumOf). Two positions with
// different c0 never share a tnum, so per-c0-range registries detect every
// same-tnum conflict. 7 disjoint partitions cover [0,98]:
//   {0,98} (clipped sentinels), [1,16], [17,32], [33,48], [49,64], [65,80], [81,97].
// All counters (points/idBad/tp/pairsLen/interior/fed/added) are partition-additive;
// C8 tail probes (2,124 pts) are a separate gate.
// Interior (non-saturated) points are excluded from the registry: their types are
// injective in (v0,v1,v3) and cannot collide with saturated types (C4 argument).
//
// Run: node verify_y23_cumulative_registry.js
// (deterministic; REPEATS=2 with byte-identical range JSON required;
//  prints JSON audit, writes output/audit-cumulative-registry.json; exit 1 on fail)

"use strict";


// ---------------- MT19937 (CPython random.Random compatible) ----------------
function MT(seed) {
  var mt = new Array(624), mti = 624;
  mt[0] = 19650218;
  for (var i = 1; i < 624; i++) mt[i] = (Math.imul(1812433253, mt[i - 1] ^ (mt[i - 1] >>> 30)) + i) >>> 0;
  var ii = 1;
  for (var kk = 624; kk; kk--) {
    mt[ii] = ((mt[ii] ^ (Math.imul(mt[ii - 1] ^ (mt[ii - 1] >>> 30), 1664525))) + (seed >>> 0)) >>> 0;
    ii++; if (ii >= 624) { mt[0] = mt[623]; ii = 1; }
  }
  for (var k2 = 623; k2; k2--) {
    mt[ii] = ((mt[ii] ^ (Math.imul(mt[ii - 1] ^ (mt[ii - 1] >>> 30), 1566083941))) - ii) >>> 0;
    ii++; if (ii >= 624) { mt[0] = mt[623]; ii = 1; }
  }
  mt[0] = 0x80000000;
  function genrand() {
    if (mti >= 624) {
      var y2, k;
      for (k = 0; k < 227; k++) {
        y2 = (mt[k] & 0x80000000) | (mt[k + 1] & 0x7fffffff);
        mt[k] = mt[k + 397] ^ (y2 >>> 1) ^ (y2 & 1 ? 0x9908b0df : 0);
      }
      for (; k < 623; k++) {
        y2 = (mt[k] & 0x80000000) | (mt[k + 1] & 0x7fffffff);
        mt[k] = mt[k - 227] ^ (y2 >>> 1) ^ (y2 & 1 ? 0x9908b0df : 0);
      }
      y2 = (mt[623] & 0x80000000) | (mt[0] & 0x7fffffff);
      mt[623] = mt[396] ^ (y2 >>> 1) ^ (y2 & 1 ? 0x9908b0df : 0);
      mti = 0;
    }
    var y = mt[mti++];
    y ^= y >>> 11;
    y ^= (y << 7) & 0x9d2c5680;
    y ^= (y << 15) & 0xefc60000;
    y ^= y >>> 18;
    return y >>> 0;
  }
  function randrange(lo, hi) {
    var n = hi - lo, k = 32 - Math.clz32(n), r = genrand() >>> (32 - k);
    while (r >= n) r = genrand() >>> (32 - k);
    return lo + r;
  }
  function random53() {
    var a = genrand() >>> 5, b = genrand() >>> 6;
    return (a * 67108864 + b) / 9007199254740992;
  }
  return { randrange: randrange, random53: random53 };
}

// ---------------- Python-semantics helpers ----------------
function pmod(n, m) { return ((n % m) + m) % m; }

// ---------------- cand22 (verbatim, Y=22, even-y body) ----------------
var Y22 = 22;
function qOdd(k) { return pmod(k, 2) === 1 ? k : k - 1; }
function inT22(z, x, R) {
  if (R <= 0) return false;
  if (x <= z - Y22 - 1) { return pmod(R, 2) === 1 && R <= qOdd(x + Y22); }
  var d = x - z, o = R - z;
  if (d === -Y22) {
    if (pmod(R, 2) === 1 && R <= (pmod(z, 2) === 1 ? z : z - 1)) return true;
    if (pmod(z, 2) === 1) return pmod(o, 2) === 0 && 2 <= o && o <= Y22;
    return pmod(o, 2) === 1 && 1 <= o && o <= Y22 - 1;
  }
  if (pmod(z, 2) === 1) {
    var la1 = pmod(R, 2) === 1 && R <= z;
    if (pmod(d + 3 * Y22, 4) === 0 && -Y22 + 4 <= d && d <= Y22 && R === z + ((d + 3 * Y22) >> 1)) return true;
    if (d === Y22 + 1) return la1 || (pmod(o, 2) === 0 && 2 * Y22 <= o && o <= x + Y22);
    if (d >= Y22 + 2) return la1 || R === z + 2 * Y22;
    return la1;
  }
  var la2 = pmod(R, 2) === 1 && R <= z - 1;
  if (pmod(d + 3 * Y22, 4) === 2 && -Y22 + 2 <= d && d <= Y22 - 2 && R === z + ((d + 3 * Y22) >> 1)) return true;
  if (d === Y22 + 1) return la2 || (pmod(o, 2) === 1 && 2 * Y22 + 1 <= o && o <= x + Y22);
  if (d >= Y22 + 2) return la2 || R === z + 2 * Y22 + 1;
  return la2;
}
function bk(off, k) { return 1 <= off && off <= 2 * k - 1 && pmod(off, 2) === 1; }
function inP22(z, x, R) {
  if (R <= 0) return false;
  if (x <= z - Y22 - 1) { var S = x + Y22; return pmod(S, 2) === 1 && R >= qOdd(S) + 1; }
  var d = x - z, off = R - z;
  var b22 = bk(off, Y22);
  var band = pmod(off, 2) === 0 && 2 * Y22 + 2 <= off && off <= x + Y22;
  var tail = pmod(x, 2) === 1 && R >= x + z + Y22 + 1;
  if (pmod(z, 2) === 1) {
    if (-Y22 <= d && d <= Y22 && pmod(d, 2) === 0) {
      var k1 = (d + 3 * Y22 + 2) >> 2;
      return bk(off, k1) || off >= 2 * k1 + (pmod(d + 3 * Y22, 4) === 0 ? 1 : 0);
    }
    if (-Y22 + 1 <= d && d <= Y22 - 1 && pmod(d, 2) === 1) return bk(off, (d + 3 * Y22 + 1) >> 2);
    if (d === Y22 + 1) return b22;
    return b22 || band || tail;
  }
  if (d === -Y22) return false;
  if (-Y22 + 1 <= d && d <= Y22 - 1 && pmod(d, 2) === 1) {
    var k2 = (d + 3 * Y22 - 1) >> 2;
    return bk(off, k2) || off >= 2 * k2 + 1;
  }
  if (-Y22 + 2 <= d && d <= Y22 && pmod(d, 2) === 0) return bk(off, (d + 3 * Y22 + 1) >> 2);
  return b22 || band || tail;
}
function cand22(z, x, R) {
  if (R <= 0) return 0;
  if (inT22(z, x, R)) return 2;
  if (inP22(z, x, R)) return 1;
  return 0;
}

// ---------------- cand23 (verbatim, Y=23, odd-y body, K1258) ----------------
var Y23 = 23;
function inT23(z, x, R) {
  if (R <= 0) return false;
  if (x <= z - Y23 - 1) { var S = x + Y23; return pmod(R, 2) === 1 && R <= qOdd(S); }
  var d = x - z, o = R - z;
  if (d === -Y23) {
    var cap = pmod(z, 2) === 1 ? z + Y23 - 1 : z + Y23;
    if (pmod(R, 2) === 1 && R <= (pmod(z, 2) === 1 ? z : z - 1)) return true;
    if (pmod(z, 2) === 1) return pmod(o, 2) === 0 && 2 <= o && o <= cap - z;
    return pmod(o, 2) === 1 && 1 <= o && o <= cap - z;
  }
  if (pmod(z, 2) === 1) {
    var lb1 = pmod(R, 2) === 1 && R <= z;
    if (pmod(d + 3 * Y23, 4) === 0) {
      var op1 = (d + 3 * Y23) >> 1;
      if (Y23 + 1 <= op1 && op1 <= 2 * Y23 && R === z + op1) return true;
    }
    if (d === Y23 + 1) return lb1 || (pmod(o, 2) === 0 && 2 * Y23 <= o && o <= x + Y23);
    if (d >= Y23 + 2) return lb1 || R === z + 2 * Y23;
    return lb1;
  }
  var lb2 = pmod(R, 2) === 1 && R <= z - 1;
  if (pmod(d + 3 * Y23, 4) === 2) {
    var op2 = (d + 3 * Y23) >> 1;
    if (Y23 + 1 <= op2 && op2 <= 2 * Y23 && R === z + op2) return true;
  }
  if (d === Y23 + 1) return lb2 || (pmod(o, 2) === 1 && 2 * Y23 + 1 <= o && o <= x + Y23);
  if (d >= Y23 + 2) return lb2 || R === z + 2 * Y23 + 1;
  return lb2;
}
function inP23(z, x, R) {
  if (R <= 0) return false;
  if (x <= z - Y23 - 1) { var S2 = x + Y23; return pmod(S2, 2) === 1 && R >= qOdd(S2) + 1; }
  var d = x - z, off = R - z;
  var b23 = bk(off, Y23);
  var band_base = pmod(off, 2) === 0 && 2 * Y23 + 2 <= off && off <= x + Y23;
  var band_int = pmod(off, 2) === 0 && 2 * Y23 + 2 <= off && off <= x + Y23 - 1;
  var tail = pmod(x, 2) === 0 && R >= x + z + Y23 + 1;
  if (pmod(z, 2) === 1) {
    if (-Y23 <= d && d <= Y23 && pmod(d, 2) === 1) {
      var k1 = (d + 3 * Y23 + 1) >> 2;
      return bk(off, k1) || off >= 2 * k1 + 1;
    }
    if (d === Y23 + 1) return b23;
    if (d >= Y23 + 2) {
      if (pmod(d, 2) === 0) return b23 || band_base;
      return b23 || band_int || tail;
    }
    return bk(off, (d + 3 * Y23 + 1) >> 2);
  }
  if (d === -Y23) return false;
  if (d === Y23 + 1) return b23 || band_int || tail;
  if (d >= Y23 + 2) {
    if (pmod(d, 2) === 1) return b23 || band_base;
    return b23 || band_int || tail;
  }
  if (pmod(d, 2) === 0) {
    var k2 = (d + 3 * Y23 - 1) >> 2;
    return bk(off, k2) || off >= 2 * k2 + 1;
  }
  return bk(off, (d + 3 * Y23 + 1) >> 2);
}
function cand23(z, x, R) {
  if (R <= 0) return 0;
  if (inT23(z, x, R)) return 2;
  if (inP23(z, x, R)) return 1;
  return 0;
}

// ---------------- option decomposition ----------------
function opts23(z, x, R) {
  var A = x === 23 ? cand22(z, 23, R - 1) : cand23(z, x - 1, R - 1);
  var out = [A, cand22(z, x, R - 1)];
  if (z >= 1) out.push(1 ^ cand23(z - 1, x, R - 1));
  return out;
}
function mex(a) { for (var v = 0; ; v++) { if (a.indexOf(v) < 0) return v; } }

// ---------------- type machines (published form, from verify_y23_c7.js) --------
function makeClip(CLIP, SENT) {
  return function (w) { if (w > CLIP) return SENT; if (w < -CLIP) return -SENT; return w; };
}
function typeOf(y, clipFn, z, x, R) {
  return (x === y ? 1 : 0) + "," + (z === 0 ? 1 : 0) + "," + pmod(z, 2) + "," + pmod(x, 2) + "," + pmod(R, 2) + "," +
    clipFn(x - z) + "," + clipFn(R - x) + "," + clipFn(R - z) + "," +
    clipFn(R - x - z) + "," + clipFn(R - 2 * x) + "," + clipFn(R - 2 * z);
}

// ---------------- tnum / effect / saturation (verify_y23_c4.js transcription) --
function clip48w(w) { if (w > 48) return 49; if (w < -48) return -49; return w; }
var SENT49 = 49, M99 = 99;
function tnumOf(z, x, R) {
  var c0 = clip48w(x - z) + SENT49, c1 = clip48w(R - x) + SENT49, c2 = clip48w(R - z) + SENT49;
  var c3 = clip48w(R - x - z) + SENT49, c4 = clip48w(R - 2 * x) + SENT49, c5 = clip48w(R - 2 * z) + SENT49;
  return (x === 23 ? 1 : 0) + 2 * (z === 0 ? 1 : 0) + 4 * (z & 1) + 8 * (x & 1) + 16 * (R & 1)
    + 32 * (c0 + M99 * (c1 + M99 * (c2 + M99 * (c3 + M99 * (c4 + M99 * c5)))));
}
// effCode: want*80 + (3-option: 16 + o1*16 + o2*4 + o3, sorted ascending
//                        2-option: lo*4 + hi). Max 214 < 240.
function effCode(o, want) {
  var a = o[0], b = o[1];
  if (o.length === 3) {
    var o1 = a, o2 = b, o3 = o[2];
    if (o1 > o2) { var t1 = o1; o1 = o2; o2 = t1; }
    if (o2 > o3) { var t2 = o2; o2 = o3; o3 = t2; }
    if (o1 > o2) { var t3 = o1; o1 = o2; o2 = t3; }
    return want * 80 + 16 + o1 * 16 + o2 * 4 + o3;
  }
  var lo = a < b ? a : b, hi = a < b ? b : a;
  return want * 80 + lo * 4 + hi;
}
function sat6(z, x, R) {
  var s0 = x - z, s1 = R - x, s2 = R - z, s3 = R - x - z, s4 = R - 2 * x, s5 = R - 2 * z;
  return s0 > 48 || s0 < -48 || s1 > 48 || s1 < -48 || s2 > 48 || s2 < -48 ||
    s3 > 48 || s3 < -48 || s4 > 48 || s4 < -48 || s5 > 48 || s5 < -48;
}

// ---------------- cumulative registry (origin-bitmask merge, no first-wins) -----
var RANGES = null;
function c0In(c) {
  for (var i = 0; i < RANGES.length; i++) if (c >= RANGES[i][0] && c <= RANGES[i][1]) return true;
  return false;
}
var BLOCKCAP = 50000;
var gArr = new Float64Array(0), gMask = new Uint8Array(0), gLen = 0;
var block = new Float64Array(BLOCKCAP), blockLen = 0;
var added = 0;
function regMerge(bit) {
  if (blockLen === 0) return;
  var bv = block.subarray(0, blockLen);
  bv.sort();
  var nA = gLen, nB = blockLen;
  var outA = new Float64Array(nA + nB), outM = new Uint8Array(nA + nB);
  var i = 0, j = 0, w = 0;
  while (i < nA && j < nB) {
    var g = gArr[i], b = bv[j];
    if (g < b) { outA[w] = g; outM[w] = gMask[i]; w++; i++; }
    else if (b < g) { outA[w] = b; outM[w] = bit; w++; j++; added++; while (j < nB && bv[j] === b) j++; }
    else { outA[w] = g; outM[w] = gMask[i] | bit; w++; i++; j++; while (j < nB && bv[j] === b) j++; }
  }
  while (i < nA) { outA[w] = gArr[i]; outM[w] = gMask[i]; w++; i++; }
  while (j < nB) { var b2 = bv[j]; outA[w] = b2; outM[w] = bit; w++; j++; added++; while (j < nB && bv[j] === b2) j++; }
  gArr = outA.subarray(0, w); gMask = outM.subarray(0, w); gLen = w;
  blockLen = 0;
}
function regPush(tn, eff, bit) {
  block[blockLen++] = tn * 240 + eff;
  if (blockLen === BLOCKCAP) regMerge(bit);
}

// ---------------- one c0-partition: C4 + C7 + C8 + C9 into one registry ---------
function runRange(ranges) {
  RANGES = ranges;
  gArr = new Float64Array(0); gMask = new Uint8Array(0); gLen = 0; blockLen = 0;
  var res = { ranges: ranges, checks: {} };
  // C4: box confluence sweep (v0,v1,v3 in [-60,60])
  added = 0;
  {
    var n = 0, sat = 0, interior = 0, idBad = 0, tp23 = 0, tp22 = 0, fed = 0;
    for (var v0 = -60; v0 <= 60; v0++) {
      if (!c0In(clip48w(v0) + 49)) continue;
      for (var v1 = -60; v1 <= 60; v1++) for (var v3 = -60; v3 <= 60; v3++) {
        var z = v1 - v3; if (z < 0) continue;
        var x = v0 + z; if (x < 23) continue;
        var R = v0 + 2 * v1 - v3; if (R < 1) continue;
        n++;
        var isSat = sat6(z, x, R);
        if (isSat) { sat++; fed++; } else interior++;
        var o = opts23(z, x, R), want = cand23(z, x, R);
        if (mex(o) !== want) idBad++;
        if (inT23(z, x, R) && inP23(z, x, R)) tp23++;
        if (inT22(z, x, R) && inP22(z, x, R)) tp22++;
        if (isSat) regPush(tnumOf(z, x, R), effCode(o, want), 1);
      }
    }
    regMerge(1);
    res.checks.C4 = { points: n, interior: interior, saturated: sat, idBad: idBad, tp23: tp23, tp22: tp22, fed: fed, added: added };
  }
  // C7: seeded far probes (MT seed 20261232, same sequence as verify_y23_c7.js)
  added = 0;
  {
    var rng = MT(20261232);
    var fed7 = 0;
    for (var i7 = 0; i7 < 200000; i7++) {
      var z7 = rng.randrange(0, 3001);
      var x7 = rng.randrange(23, 3001);
      var mode = rng.randrange(0, 4);
      var R7;
      if (mode === 0) R7 = rng.randrange(1, x7 + z7 + 24);
      else if (mode === 1) R7 = x7 + z7 + 24 + rng.randrange(-3, 4);
      else if (mode === 2) { x7 = Math.max(23, z7 + rng.randrange(-30, 25)); R7 = rng.randrange(1, 9001); }
      else R7 = rng.randrange(1, 9001);
      if (R7 < 1 || x7 < 23) continue;
      if (!c0In(clip48w(x7 - z7) + 49)) continue;
      if (sat6(z7, x7, R7)) { regPush(tnumOf(z7, x7, R7), effCode(opts23(z7, x7, R7), cand23(z7, x7, R7)), 2); fed7++; }
    }
    regMerge(2);
    res.checks.C7 = { fed: fed7, added: added };
  }
  // C8: boundary manifolds (20 z-columns x dx in [-30,23], R to x+z+36)
  added = 0;
  {
    var zset = [0, 1, 2, 3, 4, 5, 29, 30, 31, 59, 60, 61, 299, 300, 301, 999, 1000, 1001, 2999, 3000];
    var n8 = 0, idBad8 = 0, tp238 = 0, tp228 = 0, pairsLen = 0, interior8 = 0, fed8 = 0;
    for (var zi = 0; zi < zset.length; zi++) {
      var zc = zset[zi];
      for (var dx = -30; dx <= 23; dx++) {
        if (!c0In(clip48w(dx) + 49)) continue;
        var x8 = zc + dx;
        if (x8 < 23) continue;
        var Rhi = x8 + zc + 36;
        var colMap = new Map();
        for (var R8 = 1; R8 <= Rhi; R8++) {
          n8++;
          var o8 = opts23(zc, x8, R8), want8 = cand23(zc, x8, R8);
          if (mex(o8) !== want8) idBad8++;
          if (inT23(zc, x8, R8) && inP23(zc, x8, R8)) tp238++;
          if (inT22(zc, x8, R8) && inP22(zc, x8, R8)) tp228++;
          var tn8 = tnumOf(zc, x8, R8);
          if (!colMap.has(tn8)) colMap.set(tn8, effCode(o8, want8));
          if (sat6(zc, x8, R8)) { regPush(tn8, effCode(o8, want8), 4); fed8++; } else interior8++;
        }
        pairsLen += colMap.size;
      }
    }
    regMerge(4);
    res.checks.C8 = { points: n8, idBad: idBad8, tp23: tp238, tp22: tp228, pairsLen: pairsLen, interior: interior8, fed: fed8, added: added };
  }
  // C9: v-shells (max-norm bands 61..64, 89..92, 117..120)
  added = 0;
  {
    var bands = [[61, 64], [89, 92], [117, 120]];
    var n9 = 0, idBad9 = 0, tp239 = 0, tp229 = 0, pairsLen9 = 0, interior9 = 0, fed9 = 0;
    for (var bi = 0; bi < bands.length; bi++) {
      var loB = bands[bi][0], hiB = bands[bi][1];
      for (var v09 = -hiB; v09 <= hiB; v09++) {
        if (!c0In(clip48w(v09) + 49)) continue;
        for (var v19 = -hiB; v19 <= hiB; v19++) {
          var colMap9 = new Map();
          var m12 = Math.max(Math.abs(v09), Math.abs(v19));
          for (var v39 = -hiB; v39 <= hiB; v39++) {
            var m = Math.max(m12, Math.abs(v39));
            if (m < loB) continue;
            var z9 = v19 - v39; if (z9 < 0) continue;
            var x9 = v09 + z9; if (x9 < 23) continue;
            var R9 = v09 + 2 * v19 - v39; if (R9 < 1) continue;
            n9++;
            var o9 = opts23(z9, x9, R9), want9 = cand23(z9, x9, R9);
            if (mex(o9) !== want9) idBad9++;
            if (inT23(z9, x9, R9) && inP23(z9, x9, R9)) tp239++;
            if (inT22(z9, x9, R9) && inP22(z9, x9, R9)) tp229++;
            var tn9 = tnumOf(z9, x9, R9);
            if (!colMap9.has(tn9)) colMap9.set(tn9, effCode(o9, want9));
            if (sat6(z9, x9, R9)) { regPush(tn9, effCode(o9, want9), 8); fed9++; } else interior9++;
          }
          pairsLen9 += colMap9.size;
        }
      }
    }
    regMerge(8);
    res.checks.C9 = { points: n9, idBad: idBad9, tp23: tp239, tp22: tp229, pairsLen: pairsLen9, interior: interior9, fed: fed9, added: added };
  }
  // final scan: same-tnum different-effect = conflict (complete, no first-wins)
  {
    var distinct = 0, conflicting = 0;
    var perCheck = [0, 0, 0, 0];
    var pop = { 0: 0, 1: 0, 2: 0, 3: 0, 4: 0 };
    var pairOv = {};
    var firstConf = [];
    var i = 0;
    while (i < gLen) {
      var tn = Math.floor(gArr[i] / 240);
      var j = i + 1, gm = gMask[i];
      var effSet = [gArr[i] % 240];
      while (j < gLen && Math.floor(gArr[j] / 240) === tn) {
        var e = gArr[j] % 240;
        if (effSet.indexOf(e) < 0) effSet.push(e);
        gm |= gMask[j]; j++;
      }
      distinct++;
      if (effSet.length > 1) { conflicting++; if (firstConf.length < 8) firstConf.push({ tn: tn, effects: effSet }); }
      var c = 0;
      for (var b = 0; b < 4; b++) if (gm & (1 << b)) { perCheck[b]++; c++; }
      pop[c]++;
      for (var b1 = 0; b1 < 4; b1++) for (var b2 = b1 + 1; b2 < 4; b2++) if ((gm & (1 << b1)) && (gm & (1 << b2))) { var key = b1 + "-" + b2; pairOv[key] = (pairOv[key] || 0) + 1; }
      i = j;
    }
    var hFnv = 0x811c9dc5;
    for (var kF = 0; kF < gLen; kF++) {
      var v = gArr[kF], lo32 = v % 4294967296, hi32 = Math.floor(v / 4294967296);
      hFnv = (((hFnv ^ (lo32 >>> 0)) >>> 0) * 16777619) >>> 0;
      hFnv = (((hFnv ^ (hi32 >>> 0)) >>> 0) * 16777619) >>> 0;
    }
    var hPoly = 0;
    for (var kP = 0; kP < gLen; kP++) hPoly = (hPoly * 1000003 + (gArr[kP] % 4294967291)) % 4294967291;
    res.reg = { pairs: gLen, distinct: distinct, conflicting: conflicting, perCheck: perCheck, pop: pop, pairOv: pairOv, firstConf: firstConf, hFnv: hFnv, hPoly: hPoly };
  }
  return res;
}

// ---------------- C7 verbatim gate (from verify_y23_c7.js) ----------------
function c7Run(seed, y, CLIP, SENT, cand, opts) {
  var rng = MT(seed);
  var clipFn = makeClip(CLIP, SENT);
  var reg = {}, n = 0, idBad = 0, confBad = 0, firstConf = null, firstId = null;
  var tailWindow = y + 1;
  for (var i = 0; i < 200000; i++) {
    var z = rng.randrange(0, 3001);
    var x = rng.randrange(y, 3001);
    var mode = rng.randrange(0, 4);
    var R;
    if (mode === 0) R = rng.randrange(1, x + z + tailWindow);
    else if (mode === 1) R = x + z + tailWindow + rng.randrange(-3, 4);
    else if (mode === 2) { x = Math.max(y, z + rng.randrange(-30, 25)); R = rng.randrange(1, 9001); }
    else R = rng.randrange(1, 9001);
    if (R < 1 || x < y) continue;
    n++;
    var optsArr = opts(z, x, R);
    var got = mex(optsArr);
    var want = cand(z, x, R);
    if (got !== want) { idBad++; if (!firstId) firstId = [z, x, R, got, want]; }
    var t = typeOf(y, clipFn, z, x, R);
    var e = want + "|" + optsArr.slice().sort().join(",");
    if (t in reg) {
      if (reg[t] !== e) { confBad++; if (!firstConf) firstConf = [z, x, R]; }
    } else reg[t] = e;
  }
  var types = 0; for (var k in reg) types++;
  return { seed: seed, points: n, idBad: idBad, confBad: confBad, newTypes: types, firstConf: firstConf, firstId: firstId };
}

// ---------------- main ----------------
var REPEATS = 2;
var RANGESETS = [[[0, 0], [98, 98]], [[1, 16]], [[17, 32]], [[33, 48]], [[49, 64]], [[65, 80]], [[81, 97]]];
var RANGE_PINS = [
  { pairs: 192274, hFnv: 1581105848, hPoly: 2093034427 },
  { pairs: 49829, hFnv: 1301814784, hPoly: 976129354 },
  { pairs: 57409, hFnv: 3105747263, hPoly: 817832870 },
  { pairs: 35491, hFnv: 4171647892, hPoly: 3181218310 },
  { pairs: 34369, hFnv: 829989000, hPoly: 397141399 },
  { pairs: 83517, hFnv: 2774501680, hPoly: 3750844099 },
  { pairs: 117020, hFnv: 1612066160, hPoly: 197308162 }
];
function main() {
  var audit = {
    item: "y23-cumulative-registry (long-lane 0005z)",
    k1258_status: "observed (unchanged; cumulative registry does not promote)",
    eleven_by_eleven: "UNKNOWN",
    verdicts: "not consumed"
  };
  var gates = [];
  function gate(name, ok) { gates.push({ gate: name, pass: ok }); return ok; }
  // (A) MT known-answer
  var ka0 = MT(0).random53() === 0.8444218515250481;
  var ka1 = MT(1).random53() === 0.13436424411240122;
  audit.mt_known_answer = { seed0: ka0, seed1: ka1 };
  gate("MT known-answer seed0+seed1", ka0 && ka1);
  // (B) small-region gate: z=0..14, x=23..40, R=1..x+z+53
  var sr = { points: 0, bad: 0 };
  for (var z = 0; z <= 14; z++) for (var x = 23; x <= 40; x++) for (var R = 1; R <= x + z + 53; R++) {
    sr.points++;
    if (mex(opts23(z, x, R)) !== cand23(z, x, R)) sr.bad++;
  }
  audit.small_region = sr;
  gate("small-region 24705 pts bad 0", sr.points === 24705 && sr.bad === 0);
  // (C) C4t anchors (clip47 machine makeClip(47,48), per published C4t audit)
  var clip47 = makeClip(47, 48);
  var anchors = [
    { z: 60, x: 108, R: 108, v: 1, opts: [2, 0, 0], ts: "0,0,0,0,0,48,0,48,-48,-48,-12" },
    { z: 60, x: 110, R: 110, v: 1, opts: [0, 0, 0], ts: "0,0,0,0,0,48,0,48,-48,-48,-10" },
    { z: 58, x: 106, R: 106, v: 1, opts: [2, 0, 0], ts: "0,0,0,0,0,48,0,48,-48,-48,-10" }
  ];
  var anchorBad = 0;
  for (var ai = 0; ai < anchors.length; ai++) {
    var A = anchors[ai];
    var o = opts23(A.z, A.x, A.R);
    if (cand23(A.z, A.x, A.R) !== A.v) anchorBad++;
    if (o.length !== A.opts.length) anchorBad++;
    else for (var oi = 0; oi < o.length; oi++) if (o[oi] !== A.opts[oi]) anchorBad++;
    if (typeOf(23, clip47, A.z, A.x, A.R) !== A.ts) anchorBad++;
  }
  var clip47Collision = typeOf(23, clip47, 60, 110, 110) === typeOf(23, clip47, 58, 106, 106);
  var tnumSep = tnumOf(60, 110, 110) !== tnumOf(58, 106, 106);
  var c0Sep = clip48w(50) + 49 === 98 && clip48w(48) + 49 === 97;
  audit.c4t_anchors = { checked: anchors.length, bad: anchorBad, clip47_collision_a2_a3: clip47Collision, registry_tnum_separates: tnumSep, c0_values_ok: c0Sep };
  gate("C4t anchors 3/3 (values+opts+clip47 ts)", anchorBad === 0);
  gate("registry tnum separates clip47-colliding anchors", tnumSep && c0Sep && clip47Collision);
  // (D) C7 verbatim gate
  var y23c7 = c7Run(20261232, 23, 48, 49, cand23, opts23);
  audit.c7_verbatim = y23c7;
  gate("C7 verbatim 200000 pts idBad 0 confBad 0 newTypes 8968",
    y23c7.points === 200000 && y23c7.idBad === 0 && y23c7.confBad === 0 && y23c7.newTypes === 8968);
  // (E) C8 tail probes: cand22(z,x,x+z+k) === (x+22)%2 for k=24..26
  var tail = { cols: 0, probes: 0, tailBad: 0 };
  var zset = [0, 1, 2, 3, 4, 5, 29, 30, 31, 59, 60, 61, 299, 300, 301, 999, 1000, 1001, 2999, 3000];
  for (var zi = 0; zi < zset.length; zi++) {
    var zt = zset[zi];
    for (var dxt = -30; dxt <= 23; dxt++) {
      var xt = zt + dxt;
      if (xt < 23) continue;
      tail.cols++;
      for (var k = 24; k <= 26; k++) {
        var Rt = xt + zt + k;
        tail.probes++;
        if (cand22(zt, xt, Rt) !== (xt + 22) % 2) tail.tailBad++;
      }
    }
  }
  audit.c8_tail = tail;
  gate("C8 tail 708 cols x3 = 2124 probes tailBad 0", tail.cols === 708 && tail.probes === 2124 && tail.tailBad === 0);
  // (F) ranges x REPEATS, byte-identical
  var runJson = [], rangeObjs = [];
  for (var rep = 0; rep < REPEATS; rep++) {
    runJson.push([]);
    for (var ri = 0; ri < RANGESETS.length; ri++) {
      var obj = runRange(RANGESETS[ri]);
      runJson[rep].push(JSON.stringify(obj));
      if (rep === 0) rangeObjs.push(obj);
    }
  }
  var identical = true;
  for (var ri2 = 0; ri2 < RANGESETS.length; ri2++) if (runJson[0][ri2] !== runJson[1][ri2]) identical = false;
  audit.repeats = { runs: REPEATS, byte_identical: identical };
  gate("7 ranges x 2 runs byte-identical", identical);
  // per-range pins
  var pinBad = 0;
  for (var ri3 = 0; ri3 < RANGESETS.length; ri3++) {
    var ro = rangeObjs[ri3], P = RANGE_PINS[ri3];
    if (ro.reg.pairs !== P.pairs || ro.reg.hFnv !== P.hFnv || ro.reg.hPoly !== P.hPoly) pinBad++;
  }
  gate("per-range registry fingerprints match pins", pinBad === 0);
  // aggregates
  var agg = { C4: { points: 0, interior: 0, saturated: 0, idBad: 0, tp23: 0, tp22: 0, fed: 0 }, C7: { fed: 0 }, C8: { points: 0, idBad: 0, pairsLen: 0, interior: 0, fed: 0 }, C9: { points: 0, idBad: 0, pairsLen: 0, interior: 0, fed: 0 }, reg: { pairs: 0, distinct: 0, conflicting: 0, perCheck: [0, 0, 0, 0], pop: { 0: 0, 1: 0, 2: 0, 3: 0, 4: 0 }, pairOv: {} } };
  for (var r4 = 0; r4 < rangeObjs.length; r4++) {
    var o4 = rangeObjs[r4];
    agg.C4.points += o4.checks.C4.points; agg.C4.interior += o4.checks.C4.interior; agg.C4.saturated += o4.checks.C4.saturated;
    agg.C4.idBad += o4.checks.C4.idBad; agg.C4.tp23 += o4.checks.C4.tp23; agg.C4.tp22 += o4.checks.C4.tp22; agg.C4.fed += o4.checks.C4.fed;
    agg.C7.fed += o4.checks.C7.fed;
    agg.C8.points += o4.checks.C8.points; agg.C8.idBad += o4.checks.C8.idBad; agg.C8.pairsLen += o4.checks.C8.pairsLen; agg.C8.interior += o4.checks.C8.interior; agg.C8.fed += o4.checks.C8.fed;
    agg.C9.points += o4.checks.C9.points; agg.C9.idBad += o4.checks.C9.idBad; agg.C9.pairsLen += o4.checks.C9.pairsLen; agg.C9.interior += o4.checks.C9.interior; agg.C9.fed += o4.checks.C9.fed;
    agg.reg.pairs += o4.reg.pairs; agg.reg.distinct += o4.reg.distinct; agg.reg.conflicting += o4.reg.conflicting;
    for (var b3 = 0; b3 < 4; b3++) agg.reg.perCheck[b3] += o4.reg.perCheck[b3];
    for (var pk in o4.reg.pop) agg.reg.pop[pk] += o4.reg.pop[pk];
    for (var ok in o4.reg.pairOv) agg.reg.pairOv[ok] = (agg.reg.pairOv[ok] || 0) + o4.reg.pairOv[ok];
  }
  audit.aggregates = agg;
  gate("C4 aggregate 556699/91905/464794 idBad 0 tp 0",
    agg.C4.points === 556699 && agg.C4.interior === 91905 && agg.C4.saturated === 464794 && agg.C4.idBad === 0 && agg.C4.tp23 === 0 && agg.C4.tp22 === 0);
  gate("C7 aggregate fed 199987", agg.C7.fed === 199987);
  gate("C8 aggregate 1118856 pts pairsLen 127175 idBad 0 interior 8554",
    agg.C8.points === 1118856 && agg.C8.pairsLen === 127175 && agg.C8.idBad === 0 && agg.C8.interior === 8554);
  gate("C9 aggregate 887274 pts pairsLen 749345 idBad 0",
    agg.C9.points === 887274 && agg.C9.pairsLen === 749345 && agg.C9.idBad === 0 && agg.C9.interior === 0);
  gate("registry 569909 pairs distinct, conflicting 0",
    agg.reg.pairs === 569909 && agg.reg.distinct === 569909 && agg.reg.conflicting === 0);
  gate("perCheck sums [374034, 8955, 32702, 217893]",
    agg.reg.perCheck[0] === 374034 && agg.reg.perCheck[1] === 8955 && agg.reg.perCheck[2] === 32702 && agg.reg.perCheck[3] === 217893);
  gate("pop sums {1:518840, 2:39373, 3:10786, 4:910}",
    agg.reg.pop[0] === 0 && agg.reg.pop[1] === 518840 && agg.reg.pop[2] === 39373 && agg.reg.pop[3] === 10786 && agg.reg.pop[4] === 910);
  gate("pairOv sums {0-1:1592, 0-2:18125, 0-3:24451, 1-2:2103, 1-3:7325, 2-3:23595}",
    agg.reg.pairOv["0-1"] === 1592 && agg.reg.pairOv["0-2"] === 18125 && agg.reg.pairOv["0-3"] === 24451 &&
    agg.reg.pairOv["1-2"] === 2103 && agg.reg.pairOv["1-3"] === 7325 && agg.reg.pairOv["2-3"] === 23595);
  // cross-check type-sharing (new measurement; independent registries cannot see this)
  audit.cross_check_shared_types = agg.reg.pairOv;
  audit.ranges = rangeObjs;
  audit.gates = gates;
  audit.overall = gates.every(function (g) { return g.pass; }) ? "PASS" : "FAIL";
  var out = JSON.stringify(audit, null, 2);
  console.log(out);
  try {
    var fs = require("fs");
    fs.writeFileSync(__dirname + "/output/audit-cumulative-registry.json", out + "\n");
  } catch (e) { /* stdout is authoritative when the output dir is absent */ }
  process.exit(audit.overall === "PASS" ? 0 : 1);
}
main();
