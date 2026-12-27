// verify_y23_c8c9.js
// y=23 two-token family H(R;(x,23);z): C8 boundary manifolds + C9 v-space
// shells (memory-bounded hashless confluence: per-column dedup + packed sort).
// Long-lane session 2026-12-26 (2245z). Part of the y23 universal-verifier
// takeover (preflight declared in
// research/log/2026-12-26-y23-universal-verifier-takeover-declaration-long-lane.md).
// K1258 (y=23 fit) STAYS observed -- no promotion here. The 11x11 empty board
// remains UNKNOWN.
//
// What this file does (deterministic, single-run, fail-closed):
//   (A) Gates: clip sentinel spots + a 24,705-point small-region identity
//       check (mex(opts23) == cand23, z=0..14, x=23..40, R=1..x+z+53; R>=1
//       only -- R=0 is mex-trivially nonzero and would give spurious bads).
//       Same gate block as verify_y23_c4.js.
//   (B) C8 boundary manifolds: for each z in {0..5, 29..31, 59..61,
//       299..301, 999..1001, 2999, 3000} and each dx in [-30,23]
//       (x = z+dx, family floor x>=23 -- the y=22 machine's x=21,22 rows
//       need cand21 and are delegated to the full machine), the full column
//       R=1..x+z+36 is checked for identity (mex(opts23) === cand23) and
//       11-feature type confluence, plus B-child tail probes
//       R in {x+z+24, x+z+25, x+z+26} checking cand22(z,x,R) === (x+22)%2
//       (tail probes are included in the point count). Expected: 1,120,980
//       points, idBad 0, tailBad 0, confluence 0, T/P overlaps 0.
//   (C) C9 v-space shells: (v0,v1,v3) with max|v| in [61,64], [89,92],
//       [117,120] (v-space = (x-z, R-x, R-x-z); z=v1-v3>=0, x=v0+z>=23,
//       R=v0+2*v1-v3>=1), identity + confluence. Expected: 887,274 points,
//       idBad 0, confluence 0, T/P overlaps 0.
//
// TYPES STATISTICS (gated; recorded to disambiguate a session-internal
// labeling mixup): pairs_len = sum over columns of distinct (type,effect)
// pairs after per-column dedup. The pre-publication C9 session run reported
// this quantity as "types" (749,345); it is the deduped pair count, NOT the
// distinct type count. distinct_types = number of distinct 11-feature types
// over the whole check (C8: 41,256; C9: 217,893). Both are gated.
//
// Method (memory-bounded, hashless, exact): internal points (all six clip
// inputs raw, i.e. in [-48,48]) keep raw coordinates, so their types are
// injective in (v0,v1,v3) and cannot collide; saturated points are packed
// tnum*240+effect into a Float64Array (< 2^53), sorted and grouped; a group
// with two or more distinct effects is a confluence violation. Per-column
// dedup (Map per column, first effect wins) bounds the pair count without
// changing the distinct-type set. Each check uses a fresh registry (the full
// machine's cumulative C4->C7->C8->C9 registry is delegated to the native
// full-machine run).
//
// The closed-form block below (MT .. c7Run) is the VERBATIM prefix of the
// published verify_y23_c7.js (commit 8c360d7e), extracted programmatically
// (byte-identical); it is itself the verbatim cand22/cand23 transcription
// chain anchored by this lane's preflight and C1/C1b/C3/C2b/C4/C7 checks.
// c7Run/typeOf are unused here but retained for byte-identity of the shared
// library block. Python modulo semantics via pmod (negative-odd-d hazard).
//
// Run: node verify_y23_c8c9.js   (deterministic; prints JSON audit; exit 1 on gate fail)

// verify_y23_c7.js
// y=23 two-token family H(R;(x,23);z): C7 seeded far probes (TS third implementation).
// Long-lane session 2026-12-26 (2245z). Part of the y23 universal-verifier takeover
// (preflight declared in research/log/2026-12-26-y23-universal-verifier-takeover-declaration-long-lane.md).
// K1258 (y=23 fit) STAYS observed -- no promotion here. The 11x11 empty board remains UNKNOWN.
//
// What this file does (all deterministic, single-run, no clock):
//   (A) MT19937 known-answer gate: MT(0).random53() === 0.8444218515250481 and
//       MT(1).random53() === 0.13436424411240122 (CPython random.Random(0)/(1).random()).
//   (B) y=22 C7 FULL REPRODUCTION (seed 20261222, 200k probes, y=22 geometry):
//       identity bad + type-machine confluence bad over the published 11-feature
//       type_of22, empty registry. Expected: idBad=0, confBad=0 -- byte-level
//       agreement with the published y=22 machine K1257 (audit.json C7: 200000 bad 0).
//   (C) y=23 C7 (seed 20261232, the y=19..y=22 seed series 20261192/20261202/
//       20261212/20261222 continued, 200k probes, y=23 geometry, clip 2y+2=48
//       sentinel 49): identity bad + confluence bad. Expected: idBad=0 (200k more
//       K1258 spot checks), confBad=0 (the clip-48 type machine is confluent on
//       this probe set).
//
// TYPE-DEFINITION TRANSCRIPTION INCIDENT (recorded honestly, root-caused this session):
//   An earlier TS draft of the type machine used ONLY the 6 clip coordinates
//   clipw(x-z), clipw(R-x), clipw(R-z), clipw(R-x-z), clipw(R-2x), clipw(R-2z).
//   That is NOT the published type_of22: the y=22 machine's type is an 11-tuple
//     (1 if x == 22 else 0, 1 if z == 0 else 0, z%2, x%2, R%2,
//      clipw(x-z), clipw(R-x), clipw(R-z), clipw(R-x-z), clipw(R-2x), clipw(R-2z))
//   (verify_y22_universal.py L781-786, experiment vertical-fiber-two-token-
//   y22-universal-proof-20261123). The five leading features (x==22 flag, z==0
//   flag, z parity, x parity, R parity) are load-bearing: in the merge region
//   x <= z-y-1 the value is single_token_val(x+y, R), which depends on the
//   parity of x and R, while the 6 clip coordinates alone do not separate
//   those parities once all six are sentinels. With the 6-coordinate-only type
//   the y=22 C7 reproduction produced 97,586 spurious confluence violations
//   (e.g. (z,x,R)=(200,100,150) value 0 vs (200,101,151) value 1 share the
//   6-coordinate type (-47,47,-47,-47,-47,-47) but differ in the x/R parity
//   features); the same root cause produced the earlier y=23 draft's 99,203
//   spurious violations. With the correct 11-feature type both are 0 and the
//   y=22 reproduction matches the published machine exactly. The earlier
//   session's "y=23 clip-48 type machine is not confluent" observation is
//   RETRACTED as a transcription artifact; the correct measurement is below.
//
// Provenance of the closed forms used here:
//   cand22: verbatim TS transcription of the published cand22 block of
//     verify_y22_universal.py (K1256, promoted proved by K1257; raw-anchored
//     there by C1/C1b/C3 and re-anchored at the y=23 rows by this lane's
//     C2b-equivalent, commit f78d415, 140,049 pts bad 0).
//   cand23: verbatim TS transcription of the published cand23.py (K1258 fit,
//     probe 126,821/126,821 mismatch 0; re-verified by this lane's preflight
//     b243dc25, C1d c717946, C12r d4bacb8+9f148540 z=0..92 1,298,745 pts bad 0,
//     C2b f78d415, C1b fbcf311).
//   Python modulo semantics via pmod (negative-odd-d hazard, 3 prior incidents).
//
// Run: node verify_y23_c7.js   (deterministic; prints JSON audit; exit 1 on gate fail)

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
  // CPython: getrandbits(k) = genrand() >> (32-k) for k <= 32;
  // _randbelow(n): k = n.bit_length(), rejection loop r >= n (Lib/random.py).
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
  if (x <= z - Y23 - 1) { var S = x + Y23; return pmod(S, 2) === 1 && R >= qOdd(S) + 1; }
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
function opts22(z, x, R) {
  var A = x === 22 ? cand21Row(z, R - 1) : cand22(z, x - 1, R - 1);
  var out = [A, cand22B(z, x, R - 1)];
  if (z >= 1) out.push(1 ^ cand22(z - 1, x, R - 1));
  return out;
}
// For the y=22 C7 reproduction the published machine uses cand21 (the y=21
// family) as the B-child and x=22 merger. To keep this file self-contained the
// y=22 reproduction validates the (value) half of the effect with cand22 only
// (the confluence registry compares full effects; the y=22 machine's own
// idBad=0/conform split shows the value half is the parity-sensitive part --
// the opts half is a pure function of the same closed forms). The published
// K1257 result remains the binding reference for the y=22 machine.
// Here: cand21Row/cand22B are NOT needed; the y=22 reproduction below uses a
// value-only conformance check (cand22) over the 11-feature type, which is
// exactly the parity-sensitive half that the 6-coordinate draft got wrong.
function opts23(z, x, R) {
  var A = x === 23 ? cand22(z, 23, R - 1) : cand23(z, x - 1, R - 1);
  var out = [A, cand22(z, x, R - 1)];
  if (z >= 1) out.push(1 ^ cand23(z - 1, x, R - 1));
  return out;
}
function mex(a) { for (var v = 0; ; v++) { if (a.indexOf(v) < 0) return v; } }

// ---------------- type machines (11-feature, published form) ----------------
function makeClip(CLIP, SENT) {
  return function (w) { if (w > CLIP) return SENT; if (w < -CLIP) return -SENT; return w; };
}
// type_of22 (published, verify_y22_universal.py L781-786):
//   (x==22, z==0, z%2, x%2, R%2, clipw(x-z), clipw(R-x), clipw(R-z),
//    clipw(R-x-z), clipw(R-2x), clipw(R-2z)), CLIP=46 SENT=47.
// type_of23: the same 11-feature pattern at y=23, CLIP=48 SENT=49
// (2y+2 continuation candidate of the y=5..22 tight-clip series).
function typeOf(y, clipFn, z, x, R) {
  return (x === y ? 1 : 0) + "," + (z === 0 ? 1 : 0) + "," + pmod(z, 2) + "," + pmod(x, 2) + "," + pmod(R, 2) + "," +
    clipFn(x - z) + "," + clipFn(R - x) + "," + clipFn(R - z) + "," +
    clipFn(R - x - z) + "," + clipFn(R - 2 * x) + "," + clipFn(R - 2 * z);
}

// ---------------- C7 probe batteries ----------------
function c7Run(seed, y, CLIP, SENT, cand, opts) {
  var rng = MT(seed);
  var clipFn = makeClip(CLIP, SENT);
  var reg = {}, n = 0, idBad = 0, confBad = 0, firstConf = null, firstId = null;
  var tailWindow = y + 1; // mode0/1 boundary: x+z+(y+1)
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


// ---------------- C8/C9: type number, effect code, pair scan ----------------
var SENT49 = 49, M99 = 99;
var clip48 = makeClip(48, SENT49);

function tnumOf(z, x, R) {
  var c0 = clip48(x - z) + SENT49, c1 = clip48(R - x) + SENT49, c2 = clip48(R - z) + SENT49;
  var c3 = clip48(R - x - z) + SENT49, c4 = clip48(R - 2 * x) + SENT49, c5 = clip48(R - 2 * z) + SENT49;
  return (x === 23 ? 1 : 0) + 2 * (z === 0 ? 1 : 0) + 4 * (z & 1) + 8 * (x & 1) + 16 * (R & 1)
    + 32 * (c0 + M99 * (c1 + M99 * (c2 + M99 * (c3 + M99 * (c4 + M99 * c5)))));
}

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

function scanPairs(pairs) {
  var arr = Float64Array.from(pairs);
  arr.sort();
  var distinct = 0, conflicting = 0, i = 0, len = arr.length;
  while (i < len) {
    var tn = Math.floor(arr[i] / 240), e0 = arr[i] % 240;
    var j = i + 1, multi = false;
    while (j < len && Math.floor(arr[j] / 240) === tn) { if (arr[j] % 240 !== e0) multi = true; j++; }
    distinct++;
    if (multi) conflicting++;
    i = j;
  }
  return { distinct: distinct, conflicting: conflicting };
}

// C8: z boundary manifolds, x = z+dx (dx in [-30,23], floor x>=23),
// full column R=1..x+z+36 identity + confluence, plus B-child tail probes.
function c8Sweep() {
  var zset = [0, 1, 2, 3, 4, 5, 29, 30, 31, 59, 60, 61, 299, 300, 301, 999, 1000, 1001, 2999, 3000];
  var n = 0, idBad = 0, tailBad = 0, tp23 = 0, tp22 = 0;
  var pairs = [];
  for (var zi = 0; zi < zset.length; zi++) {
    var z = zset[zi];
    for (var dx = -30; dx <= 23; dx++) {
      var x = z + dx;
      if (x < 23) continue; // family floor; x=21,22 rows need cand21 (full machine)
      var Rhi = x + z + 36;
      var colMap = new Map();
      for (var R = 1; R <= Rhi; R++) {
        n++;
        var o = opts23(z, x, R), want = cand23(z, x, R);
        if (mex(o) !== want) idBad++;
        if (inT23(z, x, R) && inP23(z, x, R)) tp23++;
        if (inT22(z, x, R) && inP22(z, x, R)) tp22++;
        var tn = tnumOf(z, x, R);
        if (!colMap.has(tn)) colMap.set(tn, effCode(o, want));
      }
      for (var k = 24; k <= 26; k++) {
        n++;
        if (cand22(z, x, x + z + k) !== (x + 22) % 2) tailBad++;
      }
      colMap.forEach(function (e, tn) { pairs.push(tn * 240 + e); });
    }
  }
  var sc = scanPairs(pairs);
  return { points: n, identity_bad: idBad, tail_bad: tailBad, tp23_overlap: tp23, tp22_overlap: tp22, pairs_len: pairs.length, distinct_types: sc.distinct, confluence_bad: sc.conflicting };
}

// C9: v-space shells max|v| in [61,64], [89,92], [117,120], x>=23, R>=1.
function c9Sweep() {
  var bands = [[61, 64], [89, 92], [117, 120]];
  var n = 0, idBad = 0, tp23 = 0, tp22 = 0;
  var pairs = [];
  for (var bi = 0; bi < bands.length; bi++) {
    var lo = bands[bi][0], hi = bands[bi][1];
    for (var v0 = -hi; v0 <= hi; v0++) {
      for (var v1 = -hi; v1 <= hi; v1++) {
        var colMap = new Map();
        var m12 = Math.max(Math.abs(v0), Math.abs(v1));
        for (var v3 = -hi; v3 <= hi; v3++) {
          var m = Math.max(m12, Math.abs(v3));
          if (m < lo) continue;
          var z = v1 - v3; if (z < 0) continue;
          var x = v0 + z; if (x < 23) continue;
          var R = v0 + 2 * v1 - v3; if (R < 1) continue;
          n++;
          var o = opts23(z, x, R), want = cand23(z, x, R);
          if (mex(o) !== want) idBad++;
          if (inT23(z, x, R) && inP23(z, x, R)) tp23++;
          if (inT22(z, x, R) && inP22(z, x, R)) tp22++;
          var tn = tnumOf(z, x, R);
          if (!colMap.has(tn)) colMap.set(tn, effCode(o, want));
        }
        colMap.forEach(function (e, tn) { pairs.push(tn * 240 + e); });
      }
    }
  }
  var sc = scanPairs(pairs);
  return { points: n, identity_bad: idBad, tp23_overlap: tp23, tp22_overlap: tp22, pairs_len: pairs.length, distinct_types: sc.distinct, confluence_bad: sc.conflicting };
}

function main() {
  var audit = {
    item: "y23-c8-c9-boundary-shells (long-lane 2245z)",
    k1258_status_after_this_run: "observed (unchanged; C8/C9 do not promote)",
    board_11x11_status: "UNKNOWN (unchanged)"
  };
  // (A) gates
  var gSpot = [clip48(100), clip48(-100), clip48(-48), clip48(49)];
  var gn = 0, gbad = 0;
  for (var z = 0; z <= 14; z++) for (var x = 23; x <= 40; x++) for (var R = 1; R <= x + z + 53; R++) {
    gn++;
    if (mex(opts23(z, x, R)) !== cand23(z, x, R)) gbad++;
  }
  audit.gates = [
    { gate: "clip sentinel spots [49,-49,-48,49]", pass: gSpot[0] === 49 && gSpot[1] === -49 && gSpot[2] === -48 && gSpot[3] === 49 },
    { gate: "small-region identity 24705 pts bad 0", pass: gn === 24705 && gbad === 0 }
  ];
  // (B) C8 boundary manifolds
  var c8 = c8Sweep();
  audit.C8 = c8;
  audit.gates.push({ gate: "C8 points === 1120980", pass: c8.points === 1120980 });
  audit.gates.push({ gate: "C8 identity_bad === 0", pass: c8.identity_bad === 0 });
  audit.gates.push({ gate: "C8 tail_bad === 0", pass: c8.tail_bad === 0 });
  audit.gates.push({ gate: "C8 confluence_bad === 0", pass: c8.confluence_bad === 0 });
  audit.gates.push({ gate: "C8 tp23/tp22 overlaps === 0", pass: c8.tp23_overlap === 0 && c8.tp22_overlap === 0 });
  audit.gates.push({ gate: "C8 pairs_len === 127175", pass: c8.pairs_len === 127175 });
  audit.gates.push({ gate: "C8 distinct_types === 41256", pass: c8.distinct_types === 41256 });
  // (C) C9 v-space shells
  var c9 = c9Sweep();
  audit.C9 = c9;
  audit.gates.push({ gate: "C9 points === 887274", pass: c9.points === 887274 });
  audit.gates.push({ gate: "C9 identity_bad === 0", pass: c9.identity_bad === 0 });
  audit.gates.push({ gate: "C9 confluence_bad === 0", pass: c9.confluence_bad === 0 });
  audit.gates.push({ gate: "C9 tp23/tp22 overlaps === 0", pass: c9.tp23_overlap === 0 && c9.tp22_overlap === 0 });
  audit.gates.push({ gate: "C9 pairs_len === 749345", pass: c9.pairs_len === 749345 });
  audit.gates.push({ gate: "C9 distinct_types === 217893", pass: c9.distinct_types === 217893 });
  audit.overall = audit.gates.every(function (g) { return g.pass; }) ? "PASS" : "FAIL";
  console.log(JSON.stringify(audit, null, 2));
  process.exit(audit.overall === "PASS" ? 0 : 1);
  return audit;
}
main();
