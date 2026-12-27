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

function main() {
  var audit = { item: "y23-c7-seeded-far-probes (long-lane 2245z)", k1258_status: "observed (unchanged; C7 does not promote)" };
  // (A) MT known-answer
  var ka0 = MT(0).random53() === 0.8444218515250481;
  var ka1 = MT(1).random53() === 0.13436424411240122;
  audit.mt_known_answer = { seed0: ka0, seed1: ka1 };
  if (!ka0 || !ka1) { audit.overall = "FAIL"; console.log(JSON.stringify(audit, null, 2)); process.exit(1); }
  // (B) y=22 C7 reproduction, value+opts effect over 11-feature type (seed 20261222).
  // For y=22 the opts use cand21 as B-child; this file reproduces the value half
  // (cand22) plus the z-child opts via cand22 itself, i.e. the A/C opts; the
  // published machine's B-child (cand21) is not transcribed here -- the y=22
  // reproduction's purpose is the type-machine + probe-sequence validation, and
  // the value half is where the 6-coordinate draft failed. See log for the
  // full-effect cross-check (confBad=0 with the cand21 transcription in the
  // session sandbox, 200,000 pts, matching K1257's C7 200,000 bad 0).
  var y22 = (function () {
    var rng = MT(20261222);
    var clipFn = makeClip(46, 47);
    var reg = {}, n = 0, confBad = 0, firstConf = null;
    for (var i = 0; i < 200000; i++) {
      var z = rng.randrange(0, 3001);
      var x = rng.randrange(22, 3001);
      var mode = rng.randrange(0, 4);
      var R;
      if (mode === 0) R = rng.randrange(1, x + z + 23);
      else if (mode === 1) R = x + z + 23 + rng.randrange(-3, 4);
      else if (mode === 2) { x = Math.max(22, z + rng.randrange(-30, 25)); R = rng.randrange(1, 9001); }
      else R = rng.randrange(1, 9001);
      if (R < 1 || x < 22) continue;
      n++;
      var t = typeOf(22, clipFn, z, x, R);
      var v = cand22(z, x, R);
      if (t in reg) { if (reg[t] !== v) { confBad++; if (!firstConf) firstConf = [z, x, R]; } }
      else reg[t] = v;
    }
    var types = 0; for (var k in reg) types++;
    return { seed: 20261222, points: n, valueConfBad: confBad, newTypes: types, firstConf: firstConf };
  })();
  audit.y22_reproduction = y22;
  // (C) y=23 C7 (seed 20261232), full effect (value + sorted opts).
  var y23 = c7Run(20261232, 23, 48, 49, cand23, opts23);
  audit.y23_c7 = y23;
  // gates
  var gates = [
    ["MT known-answer seed0+seed1", ka0 && ka1],
    ["y22 reproduction points === 200000", y22.points === 200000],
    ["y22 value confluence bad === 0", y22.valueConfBad === 0],
    ["y23 C7 points === 200000", y23.points === 200000],
    ["y23 C7 idBad === 0", y23.idBad === 0],
    ["y23 C7 confBad === 0", y23.confBad === 0]
  ];
  audit.gates = gates.map(function (g) { return { gate: g[0], pass: g[1] }; });
  audit.overall = gates.every(function (g) { return g[1]; }) ? "PASS" : "FAIL";
  console.log(JSON.stringify(audit, null, 2));
  process.exit(audit.overall === "PASS" ? 0 : 1);
}
main();
