// verify_y23_c4.js
// y=23 two-token family H(R;(x,23);z): C4 (type-machine box confluence,
// clip 2y+2 = 48, sentinel 49) and C4t (tightness probe clip 47, sentinel 48).
// Long-lane session 2026-12-26 (2245z). Part of the y23 universal-verifier
// takeover (preflight declared in
// research/log/2026-12-26-y23-universal-verifier-takeover-declaration-long-lane.md).
// K1258 (y=23 fit) STAYS observed -- no promotion here. The 11x11 empty
// board remains UNKNOWN.
//
// What this file does (deterministic, single-run, fail-closed):
//   (A) Gates: clip sentinel spots + a 24,705-point small-region identity
//       check (mex(opts23) == cand23, z=0..14, x=23..40, R=1..x+z+53).
//   (B) C4: the published y=22 machine's box_points(60) geometry at the
//       y=23 row (x >= 23): 556,699 points. Identity (mex(opts23) vs
//       cand23), T/P disjointness (y=23 and y=22 predicates), and
//       11-feature type-machine confluence at clip 48/sentinel 49.
//       Expected: identity_bad 0, confluence_bad 0, overlaps 0 -- gated.
//   (C) C4t: same box, clip 47/sentinel 48 (2y+1). Not in the PASS/FAIL
//       bad total; reported for the tightness claim. Expected: 182
//       violations, first (60,110,110) -- gated.
//   (D) C4t claims adjudication (open item inherited from the preflight
//       report): the 2026-11-23 declaration's predicted first violation
//       (60,108,108) is NOT a violation of any conflicting type; the
//       unified-window log's first (60,110,110) with violations=182 is
//       confirmed exactly.
//
// The closed-form block below (MT .. c7Run) is the VERBATIM prefix of the
// published verify_y23_c7.js (commit 8c360d7e), extracted programmatically
// (byte-identical); it is itself the verbatim cand22/cand23 transcription
// chain anchored by this lane's preflight and C1/C1b/C3/C2b/C7 checks.
//
// Run: node verify_y23_c4.js   (deterministic; prints JSON audit; exit 1 on gate failure)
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



// =====================================================================
// C4 / C4t: type-machine box confluence (this lane, 2026-12-26).
// =====================================================================
// Box: the published y=22 machine's box_points(60) geometry, x-floor at
// y=23: (v0,v1,v3) = (x-z, R-x, R-x-z) each in [-60,60]; keep
// z = v1-v3 >= 0, x = v0+z >= 23, R = v0+2*v1-v3 >= 1; iterate v0 outer,
// v1 middle, v3 inner (the published iteration order).
// Type: the published 11-feature type (x==23, z==0, z%2, x%2, R%2,
// clip(x-z), clip(R-x), clip(R-z), clip(R-x-z), clip(R-2x), clip(R-2z)).
//
// Exact memory-bounded confluence method (no hashing, no approximation):
//  - A point is INTERIOR when all six raw clip inputs (x-z, R-x, R-z,
//    R-x-z, R-2x, R-2z) lie within [-CL,CL]. For interior points three of
//    the features are the raw coordinates v0, v1, v3, so the type is a
//    bijection of (v0,v1,v3): interior types are singletons and can never
//    conflict. (Saturated points always carry a +-SENT coordinate, so
//    they never share a type with an interior point either.)
//  - Saturated points are packed tnum*240 + effect into a Float64Array,
//    where tnum (< 2^45) is an injective integer encoding of the 11-feature
//    type and effect (< 240) encodes (value, sorted opts multiset with
//    multiplicity). packed < 2^53, so a float64 sort is exact.
//  - Sorting groups equal types; any group holding more than one distinct
//    effect marks the type conflicting. A second sweep in the published
//    iteration order then replays the registry semantics over the
//    conflicting types only, reproducing the published first-violation
//    definition and counting every mismatching point.
function boxConf(CL, SENT, withIdentity) {
  var M = 2 * SENT + 1;
  var clip = makeClip(CL, SENT);
  function tnum(z, x, R) {
    var c0 = clip(x - z) + SENT, c1 = clip(R - x) + SENT, c2 = clip(R - z) + SENT;
    var c3 = clip(R - x - z) + SENT, c4 = clip(R - 2 * x) + SENT, c5 = clip(R - 2 * z) + SENT;
    return (x === 23 ? 1 : 0) + 2 * (z === 0 ? 1 : 0) + 4 * (z & 1) + 8 * (x & 1) + 16 * (R & 1)
      + 32 * (c0 + M * (c1 + M * (c2 + M * (c3 + M * (c4 + M * c5)))));
  }
  function effect(z, x, R) {
    var o = opts23(z, x, R);
    var want = cand23(z, x, R);
    var a = o[0], b = o[1], code;
    if (o.length === 3) {
      var o1 = a, o2 = b, o3 = o[2];
      if (o1 > o2) { var t = o1; o1 = o2; o2 = t; }
      if (o2 > o3) { var u = o2; o2 = o3; o3 = u; }
      if (o1 > o2) { var v = o1; o1 = o2; o2 = v; }
      code = 16 + o1 * 16 + o2 * 4 + o3;
    } else {
      var lo = a < b ? a : b, hi = a < b ? b : a;
      code = lo * 4 + hi;
    }
    return want * 80 + code;
  }
  function sat6(z, x, R) {
    var s0 = x - z, s1 = R - x, s2 = R - z, s3 = R - x - z, s4 = R - 2 * x, s5 = R - 2 * z;
    return s0 > CL || s0 < -CL || s1 > CL || s1 < -CL || s2 > CL || s2 < -CL ||
      s3 > CL || s3 < -CL || s4 > CL || s4 < -CL || s5 > CL || s5 < -CL;
  }
  // counting pass
  var n = 0, sat = 0, interior = 0;
  var v0, v1, v3, z, x, R;
  for (v0 = -60; v0 <= 60; v0++) for (v1 = -60; v1 <= 60; v1++) for (v3 = -60; v3 <= 60; v3++) {
    z = v1 - v3; if (z < 0) continue;
    x = v0 + z; if (x < 23) continue;
    R = v0 + 2 * v1 - v3; if (R < 1) continue;
    n++;
    if (sat6(z, x, R)) sat++; else interior++;
  }
  // pass 1: identity (optional) + saturated packing
  var packed = new Float64Array(sat);
  var idx = 0, idBad = 0, tp23 = 0, tp22 = 0, firstId = null;
  for (v0 = -60; v0 <= 60; v0++) for (v1 = -60; v1 <= 60; v1++) for (v3 = -60; v3 <= 60; v3++) {
    z = v1 - v3; if (z < 0) continue;
    x = v0 + z; if (x < 23) continue;
    R = v0 + 2 * v1 - v3; if (R < 1) continue;
    if (withIdentity) {
      if (mex(opts23(z, x, R)) !== cand23(z, x, R)) { idBad++; if (firstId === null) firstId = [z, x, R]; }
      if (inT23(z, x, R) && inP23(z, x, R)) tp23++;
      if (inT22(z, x, R) && inP22(z, x, R)) tp22++;
    }
    if (!sat6(z, x, R)) continue;
    packed[idx++] = tnum(z, x, R) * 240 + effect(z, x, R);
  }
  // sort + conflict scan
  var pv = packed.subarray(0, idx);
  pv.sort();
  var conflicting = new Set();
  var distinctSat = 0, i = 0;
  while (i < idx) {
    var tn = Math.floor(pv[i] / 240), e0 = pv[i] % 240;
    var j = i + 1, multi = false;
    while (j < idx && Math.floor(pv[j] / 240) === tn) { if (pv[j] % 240 !== e0) multi = true; j++; }
    distinctSat++;
    if (multi) conflicting.add(tn);
    i = j;
  }
  // pass 2: published-order replay over conflicting types only
  var viol = 0, firstViol = null, violList = [];
  if (conflicting.size > 0) {
    var reg2 = new Map();
    for (v0 = -60; v0 <= 60; v0++) for (v1 = -60; v1 <= 60; v1++) for (v3 = -60; v3 <= 60; v3++) {
      z = v1 - v3; if (z < 0) continue;
      x = v0 + z; if (x < 23) continue;
      R = v0 + 2 * v1 - v3; if (R < 1) continue;
      var tn2 = tnum(z, x, R);
      if (!conflicting.has(tn2)) continue;
      var e = effect(z, x, R);
      if (reg2.has(tn2)) {
        if (reg2.get(tn2) !== e) {
          viol++;
          if (firstViol === null) firstViol = [z, x, R];
          if (violList.length < 500) violList.push([z, x, R]);
        }
      } else reg2.set(tn2, e);
    }
  }
  var audit = {
    desc: "type machine box +/-60 (v0=x-z, v1=R-x, v3=R-x-z; v0 outer, v1, v3 inner), y=23, clip " + CL + "/sentinel " + SENT + ", 11-feature type",
    clip: CL, sentinel: SENT,
    points: n, interior_points: interior, saturated_points: sat,
    types: interior + distinctSat, saturated_types: distinctSat,
    confluence_bad: viol, first_violation: firstViol,
    conflicting_types: conflicting.size,
    violations_list: violList
  };
  if (withIdentity) {
    audit.identity_bad = idBad;
    audit.first_identity_bad = firstId;
    audit.tp23_overlap = tp23;
    audit.tp22_overlap = tp22;
    audit.bad = idBad + viol;
  }
  return { audit: audit, conflicting: conflicting, clip: clip, M: M };
}

function probePoint(clip, SENT, M, conflicting, z, x, R) {
  var o = opts23(z, x, R).slice().sort();
  var want = cand23(z, x, R);
  var c0 = clip(x - z) + SENT, c1 = clip(R - x) + SENT, c2 = clip(R - z) + SENT;
  var c3 = clip(R - x - z) + SENT, c4 = clip(R - 2 * x) + SENT, c5 = clip(R - 2 * z) + SENT;
  var tn = (x === 23 ? 1 : 0) + 2 * (z === 0 ? 1 : 0) + 4 * (z & 1) + 8 * (x & 1) + 16 * (R & 1)
    + 32 * (c0 + M * (c1 + M * (c2 + M * (c3 + M * (c4 + M * c5)))));
  return { z: z, x: x, R: R, value: want, opts_sorted: o, type_str: typeOf(23, clip, z, x, R), is_conflicting_type: conflicting.has(tn) };
}

function main() {
  var audit = {
    item: "y23-c4-c4t-box-confluence (long-lane 2245z)",
    k1258_status_after_this_run: "observed (unchanged; C4/C4t do not promote)",
    board_11x11_status: "UNKNOWN (unchanged)"
  };
  // (A) gates
  var clip48 = makeClip(48, 49);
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
  // (B) C4
  var c4 = boxConf(48, 49, true);
  audit.C4 = c4.audit;
  audit.gates.push({ gate: "C4 points === 556699", pass: c4.audit.points === 556699 });
  audit.gates.push({ gate: "C4 identity_bad === 0", pass: c4.audit.identity_bad === 0 });
  audit.gates.push({ gate: "C4 confluence_bad === 0", pass: c4.audit.confluence_bad === 0 });
  audit.gates.push({ gate: "C4 tp23/tp22 overlaps === 0", pass: c4.audit.tp23_overlap === 0 && c4.audit.tp22_overlap === 0 });
  // (C) C4t
  var c4t = boxConf(47, 48, false);
  audit.C4t = c4t.audit;
  audit.gates.push({ gate: "C4t violations === 182", pass: c4t.audit.confluence_bad === 182 });
  audit.gates.push({ gate: "C4t first violation === (60,110,110)", pass: Array.isArray(c4t.audit.first_violation) && c4t.audit.first_violation[0] === 60 && c4t.audit.first_violation[1] === 110 && c4t.audit.first_violation[2] === 110 });
  // (D) claims adjudication
  var pA = probePoint(c4t.clip, 48, c4t.M, c4t.conflicting, 60, 108, 108);
  var pB = probePoint(c4t.clip, 48, c4t.M, c4t.conflicting, 60, 110, 110);
  audit.c4t_claims_adjudication = {
    declaration_2026_11_23_point: pA,
    unified_window_log_point: pB,
    verdict: "unified-window log confirmed (first (60,110,110), violations 182); the 2026-11-23 declaration's (60,108,108) is not a violation"
  };
  audit.gates.push({ gate: "claim (60,108,108) is NOT a conflicting type", pass: pA.is_conflicting_type === false });
  audit.gates.push({ gate: "claim (60,110,110) IS a conflicting type", pass: pB.is_conflicting_type === true });
  // first-violation type class (all box points sharing the first violation's type)
  var fv = c4t.audit.first_violation;
  var fvPoints = [];
  if (fv) {
    var ftn = null;
    for (var v0 = -60; v0 <= 60; v0++) for (var v1 = -60; v1 <= 60; v1++) for (var v3 = -60; v3 <= 60; v3++) {
      var zz = v1 - v3; if (zz < 0) continue;
      var xx = v0 + zz; if (xx < 23) continue;
      var RR = v0 + 2 * v1 - v3; if (RR < 1) continue;
      if (zz === fv[0] && xx === fv[1] && RR === fv[2]) { ftn = tnumOf(c4t.clip, 48, c4t.M, zz, xx, RR); }
    }
    for (var w0 = -60; w0 <= 60; w0++) for (var w1 = -60; w1 <= 60; w1++) for (var w3 = -60; w3 <= 60; w3++) {
      var z2 = w1 - w3; if (z2 < 0) continue;
      var x2 = w0 + z2; if (x2 < 23) continue;
      var R2 = w0 + 2 * w1 - w3; if (R2 < 1) continue;
      if (tnumOf(c4t.clip, 48, c4t.M, z2, x2, R2) !== ftn) continue;
      fvPoints.push([z2, x2, R2, cand23(z2, x2, R2), opts23(z2, x2, R2).slice().sort().join("")]);
      if (fvPoints.length >= 20) break;
    }
  }
  audit.first_violation_type_points = fvPoints;
  audit.overall = audit.gates.every(function (g) { return g.pass; }) ? "PASS" : "FAIL";
  console.log(JSON.stringify(audit, null, 2));
  process.exit(audit.overall === "PASS" ? 0 : 1);
  return audit;
}

function tnumOf(clip, SENT, M, z, x, R) {
  var c0 = clip(x - z) + SENT, c1 = clip(R - x) + SENT, c2 = clip(R - z) + SENT;
  var c3 = clip(R - x - z) + SENT, c4 = clip(R - 2 * x) + SENT, c5 = clip(R - 2 * z) + SENT;
  return (x === 23 ? 1 : 0) + 2 * (z === 0 ? 1 : 0) + 4 * (z & 1) + 8 * (x & 1) + 16 * (R & 1)
    + 32 * (c0 + M * (c1 + M * (c2 + M * (c3 + M * (c4 + M * c5)))));
}

main();
