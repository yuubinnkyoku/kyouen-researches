// verify_y23_c11r_census_tamper.js
// Fail-closed tamper battery (v2) for the y=23 C11r census ledger consumer.
// Restricted geometry z=0..9 (480 rows); the full-geometry check is owned by
// verify_y23_c11r_census.js. Self-test that the consumer's gates carry load:
// every injected fault must be detected, the clean control must pass.
// v1 incident (honest record): the first T1 flipped a value-1 point behind a
// value-0 guard (silent no-op) and the battery FAILED; v2 flips
// unconditionally at a verified value-0 point (z=1, x=25, R=29).
// K1258 stays observed. 11x11 UNKNOWN, verdicts not consumed.
//
// Run: node verify_y23_c11r_census_tamper.js  (deterministic; exit 1 on failure)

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

// ---------------- two-token engine (order-preserving top-down, packed box, fail-closed) ----------------
var AM = 70, BM = 23, ZM = 82, RM = 174;
var B1 = BM + 1, Z1 = ZM + 1, R1 = RM + 1;
var NS = (AM + 1) * B1 * Z1 * R1; // 24,750,600
var memo = new Uint8Array((NS + 3) >> 2);
var misses = 0, mexThrows = 0, zGuardThrows = 0;
function H(R, a, b, z) {
  if (R === 0) return 0;
  var k = ((a * B1 + b) * Z1 + z) * R1 + R;
  var sh = (k & 3) << 1;
  var m = (memo[k >> 2] >> sh) & 3;
  if (m !== 0) return m - 1;
  misses++;
  var f0 = false, f1 = false, f2 = false, f3 = false, v;
  if (a > 1) { v = H(R - 1, a - 1, b, z); if (v === 0) f0 = true; else if (v === 1) f1 = true; else if (v === 2) f2 = true; else if (v === 3) f3 = true; else throw new Error("badA " + v); }
  else if (a === 1) { if (z + 1 > ZM) { zGuardThrows++; throw new Error("z-guard"); } v = H(R - 1, b, 0, z + 1); if (v === 0) f0 = true; else if (v === 1) f1 = true; else if (v === 2) f2 = true; else if (v === 3) f3 = true; else throw new Error("badAr " + v); }
  if (b > 1) { v = H(R - 1, a, b - 1, z); if (v === 0) f0 = true; else if (v === 1) f1 = true; else if (v === 2) f2 = true; else if (v === 3) f3 = true; else throw new Error("badB " + v); }
  else if (b === 1) { if (z + 1 > ZM) { zGuardThrows++; throw new Error("z-guard"); } v = H(R - 1, a, 0, z + 1); if (v === 0) f0 = true; else if (v === 1) f1 = true; else if (v === 2) f2 = true; else if (v === 3) f3 = true; else throw new Error("badBr " + v); }
  if (z >= 1) { v = 1 ^ H(R - 1, a, b, z - 1); if (v === 0) f0 = true; else if (v === 1) f1 = true; else if (v === 2) f2 = true; else if (v === 3) f3 = true; else throw new Error("badC " + v); }
  var mex = f0 ? (f1 ? (f2 ? (f3 ? 4 : 3) : 2) : 1) : 0;
  if (mex > 2) { mexThrows++; throw new Error("mex>2 fail-closed"); }
  memo[k >> 2] = (memo[k >> 2] & ~(3 << sh)) | ((mex + 1) << sh);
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
function main() {
  var ledger = [];
  var rawRows = {};
  for (var z = 0; z <= ZMAX_BATT; z++) {
    for (var x = 23; x <= 70; x++) {
      var hi = x + z + 25;
      var values = new Array(hi + 1);
      values[0] = 0;
      for (var R = 1; R <= hi; R++) values[R] = H(R, x, 23, z);
      var tail = (x + 23) % 2;
      var dr = describeRow(values, tail);
      ledger.push({ z: z, x: x, line: lineOf(z, x, dr.idx, tail, dr.tset, dr.pset) });
      rawRows[z + "_" + x] = values;
    }
  }
  var EXPECT_ROWS = 10 * 48;
  function consume(entries, tailFlip) {
    var res = { rows: 0, points: 0, lineBad: 0, keyBad: 0, structural: null };
    var ei = 0;
    for (var z = 0; z <= ZMAX_BATT; z++) {
      for (var x = 23; x <= 70; x++) {
        if (ei >= entries.length) { res.structural = "missing entry z=" + z + " x=" + x; return res; }
        var e = entries[ei++];
        if (e.z !== z || e.x !== x) {
          res.keyBad++;
          if (!res.structural) res.structural = "key mismatch at index " + (ei - 1) + ": got z=" + e.z + " x=" + e.x + " want z=" + z + " x=" + x;
        }
        res.rows++;
        var hi = x + z + 25;
        res.points += hi + 1;
        var tail = tailFlip ? (x + 22) % 2 : (x + 23) % 2;
        var cvals = new Array(hi + 1);
        for (var R = 0; R <= hi; R++) cvals[R] = cand23(z, x, R);
        var dc = describeRow(cvals, tail);
        var want = lineOf(z, x, dc.idx, tail, dc.tset, dc.pset);
        if (e.line !== want) res.lineBad++;
      }
    }
    if (ei !== entries.length) res.structural = "extra entries: " + (entries.length - ei);
    if (res.rows !== EXPECT_ROWS && !res.structural) res.structural = "row count " + res.rows + " != " + EXPECT_ROWS;
    return res;
  }
  function detected(r) { return r.lineBad > 0 || r.keyBad > 0 || r.structural !== null; }
  var results = [];
  var t0 = consume(ledger, false);
  results.push({ case: "T0 control (clean restricted ledger)", pass: !detected(t0) && t0.rows === EXPECT_ROWS, detail: { rows: t0.rows, points: t0.points, lineBad: t0.lineBad, keyBad: t0.keyBad } });
  var t1pointValue = rawRows["1_25"][29];
  var led1 = ledger.map(function (e) { return { z: e.z, x: e.x, line: e.line }; });
  (function () {
    var z = 1, x = 25, R = 29;
    var values = rawRows[z + "_" + x].slice();
    values[R] = (values[R] + 1) % 3;
    var tail = (x + 23) % 2;
    var dr = describeRow(values, tail);
    var i = z * 48 + (x - 23);
    led1[i].line = lineOf(z, x, dr.idx, tail, dr.tset, dr.pset);
  })();
  var t1 = consume(led1, false);
  results.push({ case: "T1 raw value flip (z=1 x=25 R=29, v -> (v+1)%3)", pass: detected(t1) && t1pointValue === 0, detail: { lineBad: t1.lineBad, pointValueBefore: t1pointValue } });
  var led2 = ledger.slice(); led2.splice(5 * 48 + 10, 1);
  var t2 = consume(led2, false);
  results.push({ case: "T2 row deletion (z=5 x=33 removed)", pass: detected(t2), detail: { structural: t2.structural } });
  var led3 = ledger.slice(); led3.splice(3 * 48 + 7, 0, JSON.parse(JSON.stringify(ledger[3 * 48 + 7])));
  var t3 = consume(led3, false);
  results.push({ case: "T3 row duplication (z=3 x=30 duplicated)", pass: detected(t3), detail: { structural: t3.structural } });
  var led4 = ledger.map(function (e) { return { z: e.z, x: e.x, line: e.line }; });
  var t4meta = null;
  for (var i = 0; i < led4.length; i++) {
    var m = led4[i].line.match(/T=\{(\d+)/);
    if (m) {
      var oldEl = m[1];
      var neu = String(parseInt(oldEl, 10) + 1);
      var cand = led4[i].line.replace("T={" + oldEl + ",", "T={" + neu + ",");
      if (cand !== led4[i].line) { led4[i].line = cand; t4meta = { index: i, z: led4[i].z, x: led4[i].x, old: oldEl, neu: neu }; break; }
    }
  }
  var t4 = consume(led4, false);
  results.push({ case: "T4 T-set tamper (first T element +1, valid-looking)", pass: detected(t4) && t4meta !== null, detail: { lineBad: t4.lineBad, meta: t4meta } });
  var led5 = ledger.map(function (e) { return { z: e.z, x: e.x, line: e.line }; });
  led5[4 * 48 + 20].line = led5[4 * 48 + 20].line.replace(/idx=\d+/, function (mm) { return "idx=" + (parseInt(mm.slice(4), 10) - 1); });
  var t5 = consume(led5, false);
  results.push({ case: "T5 idx tamper (idx-1)", pass: detected(t5), detail: { lineBad: t5.lineBad } });
  var t6 = consume(ledger, true);
  results.push({ case: "T6 tail expectation flip ((x+22)%2)", pass: detected(t6), detail: { lineBad: t6.lineBad } });
  var led7 = ledger.map(function (e) { return { z: e.z, x: e.x, line: e.line }; });
  var t7meta = null;
  for (var i2 = 0; i2 < led7.length; i2++) {
    var m3 = led7[i2].line.match(/P=\{(\d+),/);
    if (m3) {
      var cand3 = led7[i2].line.replace("P={" + m3[1] + ",", "P={");
      if (cand3 !== led7[i2].line) { led7[i2].line = cand3; t7meta = { index: i2, z: led7[i2].z, x: led7[i2].x, removed: m3[1] }; break; }
    }
  }
  var t7 = consume(led7, false);
  results.push({ case: "T7 P-set tamper (first P element removed, valid-looking)", pass: detected(t7) && t7meta !== null, detail: { lineBad: t7.lineBad, meta: t7meta } });
  var led8 = ledger.map(function (e) { return { z: e.z, x: e.x, line: e.line }; });
  led8[6 * 48 + 3].x = 24;
  var t8 = consume(led8, false);
  results.push({ case: "T8 key tamper (x key 23->24, z=6)", pass: detected(t8), detail: { keyBad: t8.keyBad, structural: t8.structural } });
  var all = results.every(function (r) { return r.pass; });
  var out = {
    battery: "y23 C11r census consumer fail-closed tamper battery (v2)",
    geometry: "z=0..9 (480 rows); full-geometry coverage owned by verify_y23_c11r_census.js",
    battery_rows: ledger.length,
    t1_flip_point: { z: 1, x: 25, R: 29, value_before: t1pointValue },
    cases: results,
    all_pass: all
  };
  console.log(JSON.stringify(out, null, 1));
  if (!all) process.exit(1);
  return 0;
}
main();
