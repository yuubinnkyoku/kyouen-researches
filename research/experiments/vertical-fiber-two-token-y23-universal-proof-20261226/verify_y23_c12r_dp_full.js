'use strict';
// verify_y23_c12r_dp_full.js - y=23 universal proof, C12 FULL declared geometry (z=0..120)
// via bottom-up layered DP (third algorithm class: no recursion, R-layer forward fill).
//
// Supersedes the "z>=93 native-only" value-coverage designation of
// research/log/2026-12-26-y23-c12r-deep-blocks.md for the sandbox: the top-down packed
// canonical engine OOMs at z=93 (H alone 15.42MiB of the 16MiB cap), but the R-layered DP
// keeps only two live layers of the state grid (2 x 357,192 bytes = 0.68MiB), so the full
// declared C12 geometry runs in the sandbox.
//
// Geometry (declaration): z=0..120, x=23..120 (98 rows), R=0..x+z+24.
//   pts(z) = 7007 + 98*(z+25); total = 1,855,777 points.
// Per point: raw DP value vs cand23 closed form (K1258 fit, verbatim transcription of the
//   published verifier family); merge corollary (K0832) H(x,23,z,R)=S(x+23,z,R) for x<=z-24
//   (single-token DP cells of the same grid); tail corollary (K3487) R=x+z+24 => (x+23)%2.
// Gates (all fail-closed): declaration-exact per-z point counts; published block values
//   A..G (top-down packed canonical, z=0..92) reproduced exactly (pts+sum); arithmetic
//   merge/tail totals; 2 independent in-process repeats byte-identical (all counts plus
//   FNV-1a 32-bit and polynomial rolling hashes of the root value stream).
// DP grid: a=0..120, b=0..23, z=0..122 (zRootMax+2). Valid cells: empty (0,0,z) z<=122;
//   single (a>=1,b=0,z) z<=121; two-token (a>=b>=1,z) z<=120. Valid cells read only valid
//   cells (children stay in the same token-count class at R-1 with z-1/z/z+1 and a/b
//   decrements or height-1 removal), so superset cells never influence root values.
//   Values are NOT clamped: any mex>2 would surface in cellMax/cellGe3 (observed: max 2,
//   count 0 over the whole grid, both repeats).
// K1258 stays observed. 11x11 UNKNOWN, verdicts not consumed.
// Run: node verify_y23_c12r_dp_full.js   (exit 1 on any gate failure)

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

var STRZ = 121 * 24; // 2904: z-stride over the (b,a) rectangle
var ZROOTMAX = 120;
var RMAX = 120 + ZROOTMAX + 24; // 264
var NS = STRZ * (ZROOTMAX + 3); // 357,192 cells per layer

function runDPOnce() {
  var prev = new Uint8Array(NS);
  var cur = new Uint8Array(NS);
  var pts = 0, bad = 0, sum = 0, mPts = 0, mBad = 0, tPts = 0, tBad = 0, rootGe3 = 0;
  var cellMax = 0, cellGe3 = 0;
  var hist = [0, 0, 0];
  var perZpts = new Array(121).fill(0);
  var perZsum = new Array(121).fill(0);
  var perZbad = new Array(121).fill(0);
  var hFnv = 0x811c9dc5 | 0; // FNV-1a 32-bit over the root value stream
  var hPoly = 0x9747b28c | 0; // independent polynomial rolling hash
  for (var R = 0; R <= RMAX; R++) {
    if (R > 0) {
      for (var z = 0; z <= ZROOTMAX + 2; z++) {
        var base = z * STRZ;
        // empty (0,0,z)
        var mask = 0;
        if (z >= 1) mask |= 1 << (1 ^ prev[base - STRZ]);
        var m0 = 0; while ((mask >> m0) & 1) m0++;
        cur[base] = m0;
        if (m0 > cellMax) cellMax = m0; if (m0 >= 3) cellGe3++;
        // single tokens a=1..120, z<=ZROOTMAX+1
        if (z <= ZROOTMAX + 1) {
          for (var a = 1; a <= 120; a++) {
            var mk = 0;
            if (a > 1) mk |= 1 << prev[base + a - 1];
            else mk |= 1 << prev[base + STRZ]; // (0,0,z+1)
            if (z >= 1) mk |= 1 << (1 ^ prev[base + a - STRZ]);
            var m1 = 0; while ((mk >> m1) & 1) m1++;
            cur[base + a] = m1;
            if (m1 > cellMax) cellMax = m1; if (m1 >= 3) cellGe3++;
          }
        }
        // two tokens b=1..23 (a>=b), z<=ZROOTMAX
        if (z <= ZROOTMAX) {
          for (var b = 1; b <= 23; b++) {
            var rb = base + b * 121;
            for (var a2 = b; a2 <= 120; a2++) {
              var mk2 = 0;
              if (a2 > 1) { var c = a2 - 1; mk2 |= 1 << prev[c >= b ? rb + c : base + c * 121 + b]; }
              else mk2 |= 1 << prev[base + STRZ + 1]; // (1,0,z+1)
              if (b > 1) mk2 |= 1 << prev[rb - 121 + a2];
              else if (a2 > 1) mk2 |= 1 << prev[base + STRZ + a2]; // (a,0,z+1)
              if (z >= 1) mk2 |= 1 << (1 ^ prev[rb + a2 - STRZ]);
              var m2 = 0; while ((mk2 >> m2) & 1) m2++;
              cur[rb + a2] = m2;
              if (m2 > cellMax) cellMax = m2; if (m2 >= 3) cellGe3++;
            }
          }
        }
      }
    }
    // root comparisons at layer R: z=0..120, x=23..120, R<=x+z+24
    for (var zr = 0; zr <= 120; zr++) {
      var rootBase = zr * STRZ + 23 * 121;
      var singBase = zr * STRZ;
      var zp = 0, zs = 0, zb = 0;
      for (var x = 23; x <= 120; x++) {
        if (R > x + zr + 24) continue;
        var v = cur[rootBase + x];
        var c2 = cand23(zr, x, R);
        pts++; zp++; zs += v; sum += v;
        if (v >= 3) rootGe3++;
        if (v <= 2) hist[v]++;
        if (v !== c2) { bad++; zb++; }
        if (x <= zr - 24) { var s = cur[singBase + x + 23]; mPts++; if (v !== s) mBad++; }
        if (R === x + zr + 24) { tPts++; if (v !== ((x + 23) % 2)) tBad++; }
        hFnv = Math.imul(hFnv ^ v, 0x01000193) | 0;
        hPoly = (Math.imul(hPoly, 31) + v) | 0;
      }
      perZpts[zr] += zp; perZsum[zr] += zs; perZbad[zr] += zb;
    }
    var t = prev; prev = cur; cur = t;
  }
  return { pts: pts, bad: bad, sum: sum, mPts: mPts, mBad: mBad, tPts: tPts, tBad: tBad,
           rootGe3: rootGe3, cellMax: cellMax, cellGe3: cellGe3, hist: hist,
           perZpts: perZpts, perZsum: perZsum, perZbad: perZbad,
           hFnv: hFnv >>> 0, hPoly: hPoly >>> 0 };
}

function blockAgg(res, z0, z1) {
  var p = 0, s = 0, b = 0;
  for (var z = z0; z <= z1; z++) { p += res.perZpts[z]; s += res.perZsum[z]; b += res.perZbad[z]; }
  return { pts: p, sum: s, bad: b };
}

function main() {
  var REPEATS = 2;
  var runs = [];
  for (var i = 0; i < REPEATS; i++) runs.push(runDPOnce());
  var r1 = runs[0], r2 = runs[1];
  var A = blockAgg(r1, 0, 40), B = blockAgg(r1, 41, 70), C = blockAgg(r1, 71, 80);
  var D = blockAgg(r1, 81, 82), E = blockAgg(r1, 83, 85), F = blockAgg(r1, 86, 90);
  var G = blockAgg(r1, 91, 92), H = blockAgg(r1, 93, 120);
  var mergeExp93 = 0;
  for (var z = 93; z <= 120; z++) for (var x = 23; x <= z - 24; x++) mergeExp93 += x + z + 25;
  var perZFormula = true;
  for (var z2 = 0; z2 <= 120; z2++) if (r1.perZpts[z2] !== 7007 + 98 * (z2 + 25)) perZFormula = false;
  var identical = JSON.stringify(r1) === JSON.stringify(r2);
  var gates = {
    total_pts_1855777: r1.pts === 1855777,
    bad0: r1.bad === 0,
    mergeBad0: r1.mBad === 0,
    merge_total_466200: r1.mPts === 151340 + mergeExp93 && r1.mPts === 466200,
    tailPts_11858: r1.tPts === 98 * 121,
    tailBad0: r1.tBad === 0,
    rootGe3_0: r1.rootGe3 === 0,
    cellMax2_cellGe3_0: r1.cellMax <= 2 && r1.cellGe3 === 0,
    perZ_formula_all: perZFormula,
    perZbad_all0: r1.perZbad.every(function (b) { return b === 0; }),
    hist_sum: r1.hist[0] + r1.hist[1] + r1.hist[2] === 1855777,
    A_published: A.pts === 468097 && A.sum === 280769,
    B_published: B.pts === 446880 && B.sum === 308069,
    C_published: C.pts === 168560 && C.sum === 120225,
    D_published: D.pts === 34888 && D.sum === 25012,
    E_published: E.pts === 53067 && E.sum === 38133,
    F_published: F.pts === 90405 && F.sum === 65005,
    G_published: G.pts === 36848 && G.sum === 26537,
    H_pts_557032: H.pts === 557032,
    repeats_byte_identical: identical
  };
  var out = {
    check: 'C12r-dp-full', experiment: 'vertical-fiber-two-token-y23-universal-proof-20261226',
    verifier: 'verify_y23_c12r_dp_full.js',
    scope: 'z=0..120, x=23..120, R=0..x+z+24 (full declared C12 geometry)',
    engine: { algorithm: 'bottom-up layered DP (R-layer forward fill, no recursion)',
              grid: 'a=0..120, b=0..23, z=0..122', layers: 'R=0..264, two live layers',
              bytes_per_layer: NS, live_bytes: 2 * NS,
              semantics: 'canonical descending two-token, identical to makePackedCanonical family' },
    pts: r1.pts, bad: r1.bad, sum: r1.sum,
    mergePts: r1.mPts, mergeBad: r1.mBad, mergeExp_z93_120: mergeExp93,
    tailPts: r1.tPts, tailBad: r1.tBad,
    rootGe3: r1.rootGe3, cellMax: r1.cellMax, cellGe3: r1.cellGe3,
    hist: r1.hist, hFnv: r1.hFnv, hPoly: r1.hPoly,
    blocks: { A: A, B: B, C: C, D: D, E: E, F: F, G: G, H: H },
    repeats: REPEATS, repeats_byte_identical: identical,
    gates: gates, gates_all_pass: Object.keys(gates).every(function (k) { return gates[k]; })
  };
  console.log(JSON.stringify(out, null, 2));
  if (!out.gates_all_pass) { console.error('C12r-dp-full GATE FAILURE'); process.exit(1); }
  console.log('C12r-dp-full (z=0..120, 1,855,777 pts) ALL GATES PASS');
}
main();
