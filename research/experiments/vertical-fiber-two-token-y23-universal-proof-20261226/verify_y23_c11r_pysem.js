// verify_y23_c11r_pysem.js
// y=23 family: C11r addendum - cross-check of the PUBLISHED census_rows.py
// (y=23 edition) recursion semantics against the C11r box engine and the
// cand23 closed form, restricted geometry z=0..9, x=23..70 (480 rows,
// 36,960 points). The Python generator's H is re-implemented here
// VERBATIM in semantics: ordered token tuples (no normalization), removal
// of a value-1 token increments z, decrement of a value>1 token, the C
// option 1^H, and mex over the SET of option values (values may reach 3
// in principle; >4 throws fail-closed). The published census_rows.py itself
// (full geometry, LRU-bounded memo) remains owned by the native full
// machine; this file verifies that its semantics compute the already
// verified values on the restricted geometry.
// REPEATS=2 cold-memo runs must be identical and must match the published
// sandbox audit (output/audit-c11r-pysem.json).
// K1258 stays observed. 11x11 UNKNOWN, verdicts not consumed.
//
// Run: node verify_y23_c11r_pysem.js  (deterministic; JSON audit; exit 1 on gate failure)

"use strict";

// ---------------- cand23 closed form (verbatim from verify_y23_c11r_dp.js) ----------------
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

// ---------------- box engine (order-preserving top-down, packed, fail-closed; as published in verify_y23_c11r_census.js) ----------------
var AM = 70, BM = 23, ZM = 82, RM = 174;
var B1 = BM + 1, Z1 = ZM + 1, R1 = RM + 1;
var NS = (AM + 1) * B1 * Z1 * R1; // 24,750,600
var memo = new Uint8Array((NS + 3) >> 2);
var misses = 0;
function H(R, a, b, z) {
  if (R === 0) return 0;
  var k = ((a * B1 + b) * Z1 + z) * R1 + R;
  var sh = (k & 3) << 1;
  var m = (memo[k >> 2] >> sh) & 3;
  if (m !== 0) return m - 1;
  misses++;
  var f0 = false, f1 = false, f2 = false, f3 = false, v;
  if (a > 1) { v = H(R - 1, a - 1, b, z); if (v === 0) f0 = true; else if (v === 1) f1 = true; else if (v === 2) f2 = true; else if (v === 3) f3 = true; else throw new Error("badA " + v); }
  else if (a === 1) { if (z + 1 > ZM) throw new Error("z-guard"); v = H(R - 1, b, 0, z + 1); if (v === 0) f0 = true; else if (v === 1) f1 = true; else if (v === 2) f2 = true; else if (v === 3) f3 = true; else throw new Error("badAr " + v); }
  if (b > 1) { v = H(R - 1, a, b - 1, z); if (v === 0) f0 = true; else if (v === 1) f1 = true; else if (v === 2) f2 = true; else if (v === 3) f3 = true; else throw new Error("badB " + v); }
  else if (b === 1) { if (z + 1 > ZM) throw new Error("z-guard"); v = H(R - 1, a, 0, z + 1); if (v === 0) f0 = true; else if (v === 1) f1 = true; else if (v === 2) f2 = true; else if (v === 3) f3 = true; else throw new Error("badBr " + v); }
  if (z >= 1) { v = 1 ^ H(R - 1, a, b, z - 1); if (v === 0) f0 = true; else if (v === 1) f1 = true; else if (v === 2) f2 = true; else if (v === 3) f3 = true; else throw new Error("badC " + v); }
  var mex = f0 ? (f1 ? (f2 ? (f3 ? 4 : 3) : 2) : 1) : 0;
  if (mex > 2) throw new Error("mex>2 fail-closed");
  memo[k >> 2] = (memo[k >> 2] & ~(3 << sh)) | ((mex + 1) << sh);
  return mex;
}

// ---------------- Python-semantics engine (verbatim re-implementation of the published census_rows.py H) ----------------
// Ordered token tuples, no normalization, removal of a value-1 token increments z,
// mex over the set of option values. Values may reach 3 in principle; >4 throws.
var RMAX = 104, ZP = 11; // restricted z=0..9 queries; z climbs to at most 11
var memo2 = new Uint8Array((RMAX + 1) * 71 * 24 * (ZP + 1));
var memo1 = new Uint8Array((RMAX + 1) * 71 * (ZP + 1));
var memo0 = new Uint8Array((RMAX + 1) * (ZP + 1));
var pyMisses = 0, pyMaxValue = 0;
function Hpy(R, len, p, q, z) {
  if (R === 0) return 0;
  var slot, key;
  if (len === 2) { key = ((R * 71 + p) * 24 + q) * (ZP + 1) + z; slot = memo2; }
  else if (len === 1) { key = (R * 71 + p) * (ZP + 1) + z; slot = memo1; }
  else { key = R * (ZP + 1) + z; slot = memo0; }
  var st = slot[key];
  if (st !== 0) return st - 1;
  pyMisses++;
  var o0 = false, o1 = false, o2 = false, o3 = false, o4 = false;
  function put(t) {
    if (t === 0) o0 = true; else if (t === 1) o1 = true; else if (t === 2) o2 = true;
    else if (t === 3) o3 = true; else if (t === 4) o4 = true; else throw new Error("py value " + t);
  }
  if (len === 2) {
    if (p > 1) put(Hpy(R - 1, 2, p - 1, q, z)); else put(Hpy(R - 1, 1, q, 0, z + 1));
    if (q > 1) put(Hpy(R - 1, 2, p, q - 1, z)); else put(Hpy(R - 1, 1, p, 0, z + 1));
  } else if (len === 1) {
    if (p > 1) put(Hpy(R - 1, 1, p - 1, 0, z)); else put(Hpy(R - 1, 0, 0, 0, z + 1));
  }
  if (z >= 1) put(1 ^ Hpy(R - 1, len, p, q, z - 1));
  var mex = o0 ? (o1 ? (o2 ? (o3 ? (o4 ? 5 : 4) : 3) : 2) : 1) : 0;
  if (mex > pyMaxValue) pyMaxValue = mex;
  slot[key] = mex + 1;
  return mex;
}

// ---------------- census_rows.py structure (y=23 edition) ----------------
function describeRow(values, tail) {
  var tset = [], pset = [];
  for (var R = 0; R < values.length; R++) {
    if (values[R] === 2) tset.push(R);
    else if (values[R] === 1) pset.push(R);
  }
  var hi = values.length - 1;
  var idx = null;
  for (var R0 = hi; R0 >= 0; R0--) {
    var ok = true;
    for (var R = R0; R <= hi; R++) {
      if (values[R] !== ((R - R0) % 2 === 0 ? tail : 1 - tail)) { ok = false; break; }
    }
    if (ok) idx = R0;
    else if (idx !== null) break;
  }
  return { idx: idx, tset: tset, pset: pset };
}
function lineOf(z, x, idx, tail, tset, pset) {
  return "z=" + z + " x=" + x + " idx=" + idx + " tail=" + tail +
         " T={" + tset.join(",") + "} P={" + pset.join(",") + "}";
}

var ZMAX_BATT = 9;
function runOnce() {
  memo.fill(0); misses = 0;
  memo2.fill(0); memo1.fill(0); memo0.fill(0); pyMisses = 0; pyMaxValue = 0;
  var rows = 0, points = 0;
  var pyBoxBad = 0, pyCandBad = 0, lineBad = 0, tailBad = 0, tailPts = 0, idxBad = 0;
  for (var z = 0; z <= ZMAX_BATT; z++) {
    for (var x = 23; x <= 70; x++) {
      var hi = x + z + 25;
      var tail = (x + 23) % 2;
      var vpy = new Array(hi + 1), vbox = new Array(hi + 1);
      vpy[0] = 0; vbox[0] = 0; // H(0,(x,22),z) === 0 (Python row() first element)
      for (var R = 1; R <= hi; R++) {
        vpy[R] = Hpy(R, 2, x, 23, z);
        vbox[R] = H(R, x, 23, z);
      }
      rows++; points += hi + 1;
      for (var R2 = 0; R2 <= hi; R2++) {
        if (vpy[R2] !== vbox[R2]) pyBoxBad++;
        if (vpy[R2] !== cand23(z, x, R2)) pyCandBad++;
      }
      for (var R3 = x + z + 24; R3 <= hi; R3++) { tailPts++; if (vpy[R3] !== tail) tailBad++; }
      var dpy = describeRow(vpy, tail);
      var dbox = describeRow(vbox, tail);
      if (lineOf(z, x, dpy.idx, tail, dpy.tset, dpy.pset) !== lineOf(z, x, dbox.idx, tail, dbox.tset, dbox.pset)) lineBad++;
      if (dpy.idx !== hi) idxBad++;
    }
  }
  return { rows: rows, points: points, pyBoxBad: pyBoxBad, pyCandBad: pyCandBad, lineBad: lineBad,
           idxBad: idxBad, tailPts: tailPts, tailBad: tailBad,
           pyMisses: pyMisses, boxMisses: misses, pyMaxValue: pyMaxValue };
}

var EXPECTED = { rows: 480, points: 36960, pyBoxBad: 0, pyCandBad: 0, lineBad: 0, idxBad: 0,
                 tailPts: 960, tailBad: 0, pyMisses: 901421, boxMisses: 901421, pyMaxValue: 2 };

function main() {
  var REPEATS = 2;
  var runs = [];
  for (var i = 0; i < REPEATS; i++) runs.push(runOnce());
  var keys = Object.keys(EXPECTED);
  var perRunOk = runs.every(function (r) { return keys.every(function (k) { return r[k] === EXPECTED[k]; }); });
  var identical = runs.every(function (r) { return JSON.stringify(r) === JSON.stringify(runs[0]); });
  var gates = [
    ["rows===480", runs.every(function (r) { return r.rows === 480; })],
    ["points===36960", runs.every(function (r) { return r.points === 36960; })],
    ["py vs box all match", runs.every(function (r) { return r.pyBoxBad === 0; })],
    ["py vs cand23 all match", runs.every(function (r) { return r.pyCandBad === 0; })],
    ["ledger lines identical (480 rows)", runs.every(function (r) { return r.lineBad === 0; })],
    ["idx===hi on all rows", runs.every(function (r) { return r.idxBad === 0; })],
    ["python tail assert bad 0 (960 pts)", runs.every(function (r) { return r.tailBad === 0 && r.tailPts === 960; })],
    ["pyMaxValue<=2 (no mex=3 escalation)", runs.every(function (r) { return r.pyMaxValue <= 2; })],
    ["state counts 901421 both engines", runs.every(function (r) { return r.pyMisses === 901421 && r.boxMisses === 901421; })],
    ["2 repeats identical", identical],
    ["matches published sandbox audit", perRunOk]
  ];
  var audit = {
    item: "y23 C11r addendum: census_rows.py recursion semantics 3-way cross-check (restricted z=0..9)",
    k1258_status_after_this_run: "observed (unchanged)",
    repeats: REPEATS,
    runs: runs,
    gates: gates.map(function (g) { return { gate: g[0], pass: g[1] }; }),
    all_gates_pass: gates.every(function (g) { return g[1]; }),
    notes: [
      "The published census_rows.py H re-implemented verbatim in semantics (ordered tuples, no normalization, mex over set); values match the C11r box engine and cand23 on all 36,960 restricted-geometry points.",
      "pyMaxValue=2: the Python recursion could in principle produce value 3 (mex over a set containing 0,1,2); it never does on this closure (901,421 states), consistent with the box engine's 0 mex>2 throws.",
      "Restricted geometry only; the full-geometry census_rows.py run remains owned by the native full machine.",
      "Standard 11x11 empty board: UNKNOWN, unchanged. Verdicts not consumed."
    ]
  };
  console.log(JSON.stringify(audit, null, 1));
  if (!audit.all_gates_pass) process.exit(1);
}

main();
