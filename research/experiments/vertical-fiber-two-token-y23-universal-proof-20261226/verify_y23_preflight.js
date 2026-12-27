// verify_y23_preflight.js
// y=23 two-token family H(R;(x,23);z) universal-verifier PREFLIGHT (raw-anchored core checks).
// Takeover declared in research/log/2026-12-26-y23-universal-verifier-takeover-declaration-long-lane.md
// (first-completer rule: the 2026-11-23 fastlane declaration stayed 33 days unexecuted;
// verify_y23_universal.py never existed on main).
// Scope: preflight only. K1258 (y=23 fit) STAYS observed -- no promotion here.
// K1266 (provisional number of the 2026-11-23 declaration) is NOT used.
// The full 14-check native machine (C4/C4t/C7/C8/C9/C1d/C11r, fail-closed tamper
// battery, 3x byte-identical reruns) remains future work.
//
// cand23 is a verbatim TS/JS transcription of the published
// research/experiments/vertical-fiber-two-token-y23-parametric-fit-20261123/cand23.py
// (K1258 fit, probe 126,821/126,821 mismatch 0). Python modulo semantics are
// reproduced with pmod/isOdd: the naive JS "d % 2 === 1" is FALSE for negative
// odd d while Python "d % 2 == 1" is TRUE -- the first TS draft produced 242
// spurious mismatches (e.g. raw=1 cand=0 at (z,x,R)=(25,24,60))... fixed before
// any result was recorded; the fixed transcription reproduces the published
// probe histogram {0:62566,1:52845,2:11410} exactly).
// The raw engines (canonical descending-multiset + ordered) use the same game
// semantics as the published verify_tail_corollary.js (K3487, 2026-12-26).
// single_token is the K0832 single-token game engine (all-z), used for the
// merge corollary x <= z-24 => H(x,23,z,R) = S(x+23,z,R).
// The tail corollary R >= x+z+24 => (x+23) mod 2 is K3487 (proved, |X|=2
// specialization of the K0832 regime lemma); tail raw comparisons here are
// transcription anchors, not the proof.
//
// Environment note: the checks were first executed in a sandboxed TS runtime
// with a ~16MiB memory cap, in chunks; this single file re-runs the identical
// logic natively. C12 is REDUCED to z=0..80 (blocks A/B/C) because the z=81..120
// blocks exceed the sandbox cap (block C packed memo ~13.4MB was the practical
// limit); the declaration's full C12 (z=0..120, 1,855,777 pts) belongs to the
// native full machine.
//
// Run: node verify_y23_preflight.js
// Deterministic. Prints a JSON audit to stdout. Exits 1 if any gate fails
// (fail-closed: point counts are the declaration's machine predictions).

"use strict";

// ---------------- Python-semantics helpers (transcription incident fix) ----------------
function pmod(n, m) { return ((n % m) + m) % m; }
function isOdd(n) { return pmod(n, 2) === 1; }

// ---------------- cand23 (verbatim transcription of published cand23.py, Y=23) ---------
var Y = 23;
function q_odd(k) { return isOdd(k) ? k : k - 1; }
function single_token_val(S, R) {
  if (R === 0) return 0;
  if (isOdd(R) && R <= q_odd(S)) return 2;
  if (isOdd(S) && R >= q_odd(S) + 1) return 1;
  return 0;
}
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

// ---------------- packed raw engines (same semantics as verify_tail_corollary.js) --------
// 2-bit packed memo: 0 = uninitialized, v+1 = value. FLAGS indexed by R (every
// move decrements R by exactly 1, so in-progress frames never share an index;
// avoids allocating an options array inside the recursion).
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
function makePackedOrdered(AM, BM, ZM, RM) {
  var NS = (AM + 1) * (BM + 1) * (ZM + 1) * (RM + 1);
  var memo = new Uint8Array((NS + 3) >> 2);
  var FL = new Uint8Array((RM + 1) * 4);
  var B1 = BM + 1, Z1 = ZM + 1, R1 = RM + 1;
  function Ho(a, b, z, R) {
    if (R === 0) return 0;
    var k = ((a * B1 + b) * Z1 + z) * R1 + R;
    var sh = (k & 3) << 1;
    var m = (memo[k >> 2] >> sh) & 3;
    if (m !== 0) return m - 1;
    var f = R << 2;
    if (a >= 1 && b >= 1) {
      if (a > 1) FL[f + Ho(a - 1, b, z, R - 1)] = 1; else FL[f + Ho(b, 0, z + 1, R - 1)] = 1;
      if (b > 1) FL[f + Ho(a, b - 1, z, R - 1)] = 1; else if (a > 1) FL[f + Ho(a, 0, z + 1, R - 1)] = 1;
    } else if (a >= 1) {
      if (a > 1) FL[f + Ho(a - 1, 0, z, R - 1)] = 1; else FL[f + Ho(0, 0, z + 1, R - 1)] = 1;
    } else if (b >= 1) {
      if (b > 1) FL[f + Ho(b - 1, 0, z, R - 1)] = 1; else FL[f + Ho(0, 0, z + 1, R - 1)] = 1;
    }
    if (z >= 1) FL[f + (1 ^ Ho(a, b, z - 1, R - 1))] = 1;
    var mex = 0; while (FL[f + mex]) mex++;
    FL[f] = 0; FL[f + 1] = 0; FL[f + 2] = 0; FL[f + 3] = 0;
    memo[k >> 2] = (memo[k >> 2] & ~(3 << sh)) | ((mex + 1) << sh);
    return mex;
  }
  return Ho;
}
// K0832 single-token game engine (all-z), packed. S(v,z,R): token at height v,
// counter z, budget R. v=1 removal -> option 0 (empty game); v=0: C-moves only.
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

// ---------------- checks ----------------
// P0: probe replication, z=0..30, x=23..z+45, R=1..x+z+48 (probe_rows geometry).
// Gates: the published K1258 fit numbers.
function checkP0() {
  var H = makePackedCanonical(75, 23, 31, 153);
  var pts = 0, mm = 0, ov = 0, hist = [0, 0, 0];
  for (var z = 0; z <= 30; z++) {
    for (var x = 23; x <= z + 45; x++) {
      for (var R = 1; R <= x + z + 48; R++) {
        var v = H(x, 23, z, R);
        var c = cand23(z, x, R);
        pts++; hist[v]++;
        if (v !== c) mm++;
        if (in_T23(z, x, R) && in_P23(z, x, R)) ov++;
      }
    }
  }
  return { pts: pts, mismatch: mm, overlap: ov, hist: hist };
}

// C1: z=0..14, x=23..41, R=0..x+z+54, both engines vs cand23 (declaration: 26,790/engine).
// + tail corollary anchor (R>=x+z+24 => (x+23) mod 2; 31 tail points per row -> 8,835)
// + determinism (canonical engine built and run twice, byte-identical results).
function runC1Grid(engine) {
  var pts = 0, bad = 0, sum = 0, tailPts = 0, tailBad = 0;
  for (var z = 0; z <= 14; z++) {
    for (var x = 23; x <= 41; x++) {
      for (var R = 0; R <= x + z + 54; R++) {
        var v = engine(x, 23, z, R);
        var c = cand23(z, x, R);
        pts++; sum += v;
        if (v !== c) bad++;
        if (R >= x + z + 24) { tailPts++; if (v !== (x + 23) % 2) tailBad++; }
      }
    }
  }
  return { pts: pts, bad: bad, sum: sum, tailPts: tailPts, tailBad: tailBad };
}
function checkC1() {
  var canonical = runC1Grid(makePackedCanonical(41, 23, 15, 109));
  var ordered = runC1Grid(makePackedOrdered(41, 23, 15, 109));
  var det = runC1Grid(makePackedCanonical(41, 23, 15, 109));
  var identical = JSON.stringify(det) === JSON.stringify(canonical);
  return { canonical: canonical, ordered: ordered, determinism: det, identical: identical };
}

// C3: choice decomposition raw anchor on the C1 box, R>=1: recompute the mex of
// the raw children (canonical move set of (x,23,z,R)) and compare against both
// cand23 and the raw value. 26,505 points.
function checkC3() {
  var H = makePackedCanonical(41, 23, 15, 109);
  var pts = 0, badCand = 0, badRaw = 0;
  for (var z = 0; z <= 14; z++) {
    for (var x = 23; x <= 41; x++) {
      for (var R = 1; R <= x + z + 54; R++) {
        var o = [false, false, false, false];
        var c = x - 1;
        o[c >= 23 ? H(c, 23, z, R - 1) : H(23, c, z, R - 1)] = true; // A-move
        o[H(x, 22, z, R - 1)] = true;                               // B-move
        if (z >= 1) o[1 ^ H(x, 23, z - 1, R - 1)] = true;           // C-move
        var mex = 0; while (o[mex]) mex++;
        pts++;
        if (mex !== cand23(z, x, R)) badCand++;
        if (mex !== H(x, 23, z, R)) badRaw++;
      }
    }
  }
  return { pts: pts, badCand: badCand, badRaw: badRaw };
}

// C2: z=0..48, x=23..65, R=0..x+z+48 (declaration: 246,519) + merge corollary
// (x<=z-24 => S(x+23,z,R); 360 points) + tail anchor (52,675 points).
function checkC2() {
  var H = makePackedCanonical(65, 23, 49, 161);
  var S = makeSinglePacked(88, 48, 161);
  var pts = 0, bad = 0, sum = 0, mPts = 0, mBad = 0, tPts = 0, tBad = 0;
  for (var z = 0; z <= 48; z++) {
    for (var x = 23; x <= 65; x++) {
      for (var R = 0; R <= x + z + 48; R++) {
        var v = H(x, 23, z, R);
        var c = cand23(z, x, R);
        pts++; sum += v;
        if (v !== c) bad++;
        if (x <= z - 24) { mPts++; if (v !== S(x + 23, z, R)) mBad++; }
        if (R >= x + z + 24) { tPts++; if (v !== (x + 23) % 2) tBad++; }
      }
    }
  }
  return { pts: pts, bad: bad, sum: sum, mergePts: mPts, mergeBad: mBad, tailPts: tPts, tailBad: tBad };
}

// C11 census: z=0..79, x=23..70, R=0..x+z+24 (declaration: 426,240/engine,
// merge 71,247/engine, tail 3,840/engine). Run per engine.
function runC11(makeEngine) {
  var H = makeEngine(70, 23, 80, 173);
  var S = makeSinglePacked(93, 79, 173);
  var pts = 0, bad = 0, sum = 0, mPts = 0, mBad = 0, tPts = 0, tBad = 0, hist = [0, 0, 0];
  for (var z = 0; z <= 79; z++) {
    for (var x = 23; x <= 70; x++) {
      for (var R = 0; R <= x + z + 24; R++) {
        var v = H(x, 23, z, R);
        var c = cand23(z, x, R);
        pts++; sum += v; hist[v]++;
        if (v !== c) bad++;
        if (x <= z - 24) { mPts++; if (v !== S(x + 23, z, R)) mBad++; }
        if (R === x + z + 24) { tPts++; if (v !== (x + 23) % 2) tBad++; }
      }
    }
  }
  return { pts: pts, bad: bad, sum: sum, mergePts: mPts, mergeBad: mBad, tailPts: tPts, tailBad: tBad, hist: hist };
}
function checkC11() {
  return { canonical: runC11(makePackedCanonical), ordered: runC11(makePackedOrdered) };
}

// C12r: REDUCED deep grid z=0..80 (blocks A/B/C), x=23..120, R=0..x+z+24.
// Declaration's full C12 is z=0..120 (1,855,777); z>=81 blocks exceed the
// sandbox memory cap and belong to the native full machine.
function runC12Block(z0, z1) {
  var ZM = z1 + 1, RM = 120 + z1 + 24;
  var H = makePackedCanonical(120, 23, ZM, RM);
  var S = makeSinglePacked(143, z1, RM);
  var pts = 0, bad = 0, sum = 0, mPts = 0, mBad = 0, tPts = 0, tBad = 0;
  for (var z = z0; z <= z1; z++) {
    for (var x = 23; x <= 120; x++) {
      for (var R = 0; R <= x + z + 24; R++) {
        var v = H(x, 23, z, R);
        var c = cand23(z, x, R);
        pts++; sum += v;
        if (v !== c) bad++;
        if (x <= z - 24) { mPts++; if (v !== S(x + 23, z, R)) mBad++; }
        if (R === x + z + 24) { tPts++; if (v !== (x + 23) % 2) tBad++; }
      }
    }
  }
  return { zrange: [z0, z1], pts: pts, bad: bad, sum: sum, mergePts: mPts, mergeBad: mBad, tailPts: tPts, tailBad: tBad };
}
function checkC12r() {
  return { blockA: runC12Block(0, 40), blockB: runC12Block(41, 70), blockC: runC12Block(71, 80) };
}

// ---------------- gates + audit ----------------
function gates(audit) {
  var g = [];
  var p0 = audit.P0_probe_replication;
  g.push(["P0 pts===126821", p0.pts === 126821]);
  g.push(["P0 mismatch===0", p0.mismatch === 0]);
  g.push(["P0 overlap===0", p0.overlap === 0]);
  g.push(["P0 hist===[62566,52845,11410]", JSON.stringify(p0.hist) === "[62566,52845,11410]"]);
  var c1c = audit.C1.canonical, c1o = audit.C1.ordered;
  g.push(["C1 canonical pts===26790", c1c.pts === 26790]);
  g.push(["C1 ordered pts===26790", c1o.pts === 26790]);
  g.push(["C1 canonical bad===0", c1c.bad === 0]);
  g.push(["C1 ordered bad===0", c1o.bad === 0]);
  g.push(["C1 tailPts===8835", c1c.tailPts === 8835 && c1o.tailPts === 8835]);
  g.push(["C1 tailBad===0", c1c.tailBad === 0 && c1o.tailBad === 0]);
  g.push(["C1 determinism identical", audit.C1.identical === true]);
  var c3 = audit.C3_choice_decomposition;
  g.push(["C3 pts===26505", c3.pts === 26505]);
  g.push(["C3 badCand===0", c3.badCand === 0]);
  g.push(["C3 badRaw===0", c3.badRaw === 0]);
  var c2 = audit.C2;
  g.push(["C2 pts===246519", c2.pts === 246519]);
  g.push(["C2 bad===0", c2.bad === 0]);
  g.push(["C2 mergePts===360", c2.mergePts === 360]);
  g.push(["C2 mergeBad===0", c2.mergeBad === 0]);
  g.push(["C2 tailPts===52675", c2.tailPts === 52675]);
  g.push(["C2 tailBad===0", c2.tailBad === 0]);
  var c11c = audit.C11_census.canonical, c11o = audit.C11_census.ordered;
  g.push(["C11 canonical pts===426240", c11c.pts === 426240]);
  g.push(["C11 ordered pts===426240", c11o.pts === 426240]);
  g.push(["C11 canonical bad===0", c11c.bad === 0]);
  g.push(["C11 ordered bad===0", c11o.bad === 0]);
  g.push(["C11 mergePts===71247/engine", c11c.mergePts === 71247 && c11o.mergePts === 71247]);
  g.push(["C11 mergeBad===0", c11c.mergeBad === 0 && c11o.mergeBad === 0]);
  g.push(["C11 tailPts===3840/engine", c11c.tailPts === 3840 && c11o.tailPts === 3840]);
  g.push(["C11 tailBad===0", c11c.tailBad === 0 && c11o.tailBad === 0]);
  g.push(["C11 cross-engine sum equal", c11c.sum === c11o.sum]);
  var A = audit.C12r.blockA, B = audit.C12r.blockB, C = audit.C12r.blockC;
  g.push(["C12r A pts===468097", A.pts === 468097]);
  g.push(["C12r B pts===446880", B.pts === 446880]);
  g.push(["C12r C pts===168560", C.pts === 168560]);
  g.push(["C12r total pts===1083537", A.pts + B.pts + C.pts === 1083537]);
  g.push(["C12r bad===0", A.bad + B.bad + C.bad === 0]);
  g.push(["C12r merge A0/B35400/C40760", A.mergePts === 0 && B.mergePts === 35400 && C.mergePts === 40760]);
  g.push(["C12r mergeBad===0", A.mergeBad + B.mergeBad + C.mergeBad === 0]);
  g.push(["C12r tail A4018/B2940/C980", A.tailPts === 4018 && B.tailPts === 2940 && C.tailPts === 980]);
  g.push(["C12r tailBad===0", A.tailBad + B.tailBad + C.tailBad === 0]);
  return g;
}

function main() {
  var audit = {
    item: "y23-universal-preflight (takeover declared 2026-12-26, long-lane)",
    k1258_status_after_this_run: "observed (unchanged; preflight does not promote)",
    P0_probe_replication: checkP0(),
    C1: checkC1(),
    C3_choice_decomposition: checkC3(),
    C2: checkC2(),
    C11_census: checkC11(),
    C12r: checkC12r(),
  };
  var g = gates(audit);
  audit.gates = g.map(function (x) { return { gate: x[0], pass: x[1] }; });
  audit.all_gates_pass = g.every(function (x) { return x[1]; });
  var c2 = audit.C2, c11c = audit.C11_census.canonical, c11o = audit.C11_census.ordered;
  var A = audit.C12r.blockA, B = audit.C12r.blockB, C = audit.C12r.blockC;
  audit.totals = {
    cand_vs_raw_points: audit.P0_probe_replication.pts + audit.C1.canonical.pts + audit.C1.ordered.pts + audit.C3_choice_decomposition.pts + c2.pts + c11c.pts + c11o.pts + A.pts + B.pts + C.pts,
    cand_vs_raw_bad: audit.P0_probe_replication.mismatch + audit.C1.canonical.bad + audit.C1.ordered.bad + audit.C3_choice_decomposition.badCand + c2.bad + c11c.bad + c11o.bad + A.bad + B.bad + C.bad,
    merge_corollary_points: c2.mergePts + c11c.mergePts + c11o.mergePts + A.mergePts + B.mergePts + C.mergePts,
    merge_corollary_bad: c2.mergeBad + c11c.mergeBad + c11o.mergeBad + A.mergeBad + B.mergeBad + C.mergeBad,
    tail_corollary_points: audit.C1.canonical.tailPts + audit.C1.ordered.tailPts + c2.tailPts + c11c.tailPts + c11o.tailPts + A.tailPts + B.tailPts + C.tailPts,
    tail_corollary_bad: audit.C1.canonical.tailBad + audit.C1.ordered.tailBad + c2.tailBad + c11c.tailBad + c11o.tailBad + A.tailBad + B.tailBad + C.tailBad,
  };
  audit.notes = [
    "cand23 is a verbatim transcription of the published cand23.py with Python modulo semantics restored (pmod/isOdd); the naive JS negative-modulo draft produced 242 spurious mismatches and was fixed before any result was recorded.",
    "C12 is reduced to z=0..80 (C12r): the z>=81 blocks exceed the sandbox 16MiB cap (block C packed memo ~13.4MB is the practical limit). Full C12 z=0..120 (1,855,777 pts) belongs to the native full machine.",
    "Tail corollary R>=x+z+24 => (x+23) mod 2 is proved universally as K3487 (2026-12-26); the tail comparisons here are raw-anchored transcription checks, not the proof.",
    "Merge corollary x<=z-24 => S(x+23,z,R) is checked 3-way (raw = cand23 = K0832 single-token engine).",
    "C4t prediction discrepancy (recorded, not adjudicated here): the 2026-11-23 declaration predicts clip47 first violation (60,108,108); the unified-window log records first (60,110,110) with violations=182. C4/C4t belong to the full machine.",
    "Remaining full-machine checks: C4/C4t, C7 seed scatter, C8 boundary manifold (needs cand22 verbatim), C9 v-space shells, C1d published-slice anchors (z=8/9/10/15/16/17 closed forms), C11r third-implementation census consumption, fail-closed tamper battery, 3x byte-identical reruns.",
    "Standard 11x11 empty board: UNKNOWN, unchanged. Verdicts not consumed. This run is residual-game closed-form verification, not a win/loss determination.",
  ];
  console.log(JSON.stringify(audit, null, 1));
  if (!audit.all_gates_pass) process.exit(1);
}

main();
