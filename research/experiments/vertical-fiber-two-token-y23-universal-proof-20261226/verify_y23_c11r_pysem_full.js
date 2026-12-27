'use strict';
// verify_y23_c11r_pysem_full.js - y=23 family: C11r addendum 2 - FULL-GEOMETRY cross-check of
// the PUBLISHED census_rows.py (y=23 edition) recursion semantics against the cand23 closed
// form AND the pinned C11r census ledger SHA-256.
//
// Extends research/log/2026-12-26-y23-c11r-census-ledger-addendum-pysem.md (restricted
// z=0..9) to the full census geometry z=0..79, x=23..70, R=0..x+z+25 (3,840 rows,
// 430,080 points). The Python generator's H is re-implemented VERBATIM in semantics:
// ordered token tuples (no normalization), removal of a value-1 token increments z,
// decrement of a value>1 token, the C option 1^H, mex over the SET of option values.
// Option values may be 3 (= 1^2, normal); STATE values must stay <= 2 (fail-closed throw,
// consistent with the published box engine and the C12r-dp-full superset observation).
//
// Memory: 2-bit packed memos (memo2/memo1/memo0), 6,448,489 bytes total (~6.15MiB, within
// the 16MiB sandbox cap; the published restricted-geometry pysem used 1-byte cells).
//
// Ledger SHA definition (pinned in research/log/2026-12-26-y23-c11r-census-ledger.md):
// the 3,840 row strings joined by a single LF, no blank lines, no trailing newline.
//   joined length = 789,201 bytes; sum of row lengths (no separators) = 785,362.
// The pinned SHA-256 5e32494c... is reproduced ONLY from the LF-joined form (the
// unjoined concatenation hashes to 9c27763b..., which does not match the pin); the
// 785,362 figure quoted in the C11r log is the separator-free row-length sum.
// K1258 stays observed. 11x11 UNKNOWN, verdicts not consumed.
//
// Run: node verify_y23_c11r_pysem_full.js   (exit 1 on any gate failure)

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

// ---------------- SHA-256 (standard; NIST self-tested) ----------------
var K256 = [0x428a2f98,0x71374491,0xb5c0fbcf,0xe9b5dba5,0x3956c25b,0x59f111f1,0x923f82a4,0xab1c5ed5,
  0xd807aa98,0x12835b01,0x243185be,0x550c7dc3,0x72be5d74,0x80deb1fe,0x9bdc06a7,0xc19bf174,
  0xe49b69c1,0xefbe4786,0x0fc19dc6,0x240ca1cc,0x2de92c6f,0x4a7484aa,0x5cb0a9dc,0x76f988da,
  0x983e5152,0xa831c66d,0xb00327c8,0xbf597fc7,0xc6e00bf3,0xd5a79147,0x06ca6351,0x14292967,
  0x27b70a85,0x2e1b2138,0x4d2c6dfc,0x53380d13,0x650a7354,0x766a0abb,0x81c2c92e,0x92722c85,
  0xa2bfe8a1,0xa81a664b,0xc24b8b70,0xc76c51a3,0xd192e819,0xd6990624,0xf40e3585,0x106aa070,
  0x19a4c116,0x1e376c08,0x2748774c,0x34b0bcb5,0x391c0cb3,0x4ed8aa4a,0x5b9cca4f,0x682e6ff3,
  0x748f82ee,0x78a5636f,0x84c87814,0x8cc70208,0x90befffa,0xa4506ceb,0xbef9a3f7,0xc67178f2];
function rotr(x, n) { return (x >>> n) | (x << (32 - n)); }
function sha256(msg) {
  var l = msg.length;
  var bitLenHi = Math.floor(l / 0x20000000), bitLenLo = (l << 3) >>> 0;
  var padded = new Uint8Array((((l + 8) >> 6) + 1) << 6);
  padded.set(msg);
  padded[l] = 0x80;
  var dv = padded.length - 8;
  padded[dv] = bitLenHi >>> 24; padded[dv + 1] = (bitLenHi >>> 16) & 255;
  padded[dv + 2] = (bitLenHi >>> 8) & 255; padded[dv + 3] = bitLenHi & 255;
  padded[dv + 4] = bitLenLo >>> 24; padded[dv + 5] = (bitLenLo >>> 16) & 255;
  padded[dv + 6] = (bitLenLo >>> 8) & 255; padded[dv + 7] = bitLenLo & 255;
  var h0 = 0x6a09e667, h1 = 0xbb67ae85, h2 = 0x3c6ef372, h3 = 0xa54ff53a,
      h4 = 0x510e527f, h5 = 0x9b05688c, h6 = 0x1f83d9ab, h7 = 0x5be0cd19;
  var w = new Int32Array(64);
  for (var off = 0; off < padded.length; off += 64) {
    for (var i = 0; i < 16; i++)
      w[i] = (padded[off + i * 4] << 24) | (padded[off + i * 4 + 1] << 16) | (padded[off + i * 4 + 2] << 8) | padded[off + i * 4 + 3];
    for (var i2 = 16; i2 < 64; i2++) {
      var s0 = rotr(w[i2 - 15], 7) ^ rotr(w[i2 - 15], 18) ^ (w[i2 - 15] >>> 3);
      var s1 = rotr(w[i2 - 2], 17) ^ rotr(w[i2 - 2], 19) ^ (w[i2 - 2] >>> 10);
      w[i2] = (w[i2 - 16] + s0 + w[i2 - 7] + s1) | 0;
    }
    var a = h0, b = h1, c = h2, d = h3, e = h4, f = h5, g = h6, h = h7;
    for (var i3 = 0; i3 < 64; i3++) {
      var S1 = rotr(e, 6) ^ rotr(e, 11) ^ rotr(e, 25);
      var ch = (e & f) ^ (~e & g);
      var t1 = (h + S1 + ch + K256[i3] + w[i3]) | 0;
      var S0 = rotr(a, 2) ^ rotr(a, 13) ^ rotr(a, 22);
      var maj = (a & b) ^ (a & c) ^ (b & c);
      var t2 = (S0 + maj) | 0;
      h = g; g = f; f = e; e = (d + t1) | 0; d = c; c = b; b = a; a = (t1 + t2) | 0;
    }
    h0 = (h0 + a) | 0; h1 = (h1 + b) | 0; h2 = (h2 + c) | 0; h3 = (h3 + d) | 0;
    h4 = (h4 + e) | 0; h5 = (h5 + f) | 0; h6 = (h6 + g) | 0; h7 = (h7 + h) | 0;
  }
  function hex(n) { var s = (n >>> 0).toString(16); while (s.length < 8) s = '0' + s; return s; }
  return hex(h0) + hex(h1) + hex(h2) + hex(h3) + hex(h4) + hex(h5) + hex(h6) + hex(h7);
}
function asciiBytes(s) { var u = new Uint8Array(s.length); for (var i = 0; i < s.length; i++) u[i] = s.charCodeAt(i) & 255; return u; }

// ---------------- pysem engine (verbatim census_rows.py semantics, 2-bit packed) ----------------
var RMAX = 174, ZP = 82; // roots z<=79; z+1<=81; memo z=0..82
var NS2 = (RMAX + 1) * 71 * 24 * (ZP + 1); // 24,749,400
var NS1 = (RMAX + 1) * 71 * (ZP + 1);      // 1,030,025
var NS0 = (RMAX + 1) * (ZP + 1);           // 14,525
var memo2 = new Uint8Array((NS2 + 3) >> 2);
var memo1 = new Uint8Array((NS1 + 3) >> 2);
var memo0 = new Uint8Array((NS0 + 3) >> 2);
var pyMisses = 0, pyMaxValue = 0, opt3Count = 0;
function Hpy(R, len, p, q, z) {
  if (R === 0) return 0;
  var k, slot;
  if (len === 2) { k = ((R * 71 + p) * 24 + q) * (ZP + 1) + z; slot = memo2; }
  else if (len === 1) { k = (R * 71 + p) * (ZP + 1) + z; slot = memo1; }
  else { k = R * (ZP + 1) + z; slot = memo0; }
  var sh = (k & 3) << 1;
  var st = (slot[k >> 2] >> sh) & 3;
  if (st !== 0) return st - 1;
  pyMisses++;
  var o0 = false, o1 = false, o2 = false, o3 = false;
  function put(t) {
    if (t === 0) o0 = true; else if (t === 1) o1 = true; else if (t === 2) o2 = true;
    else if (t === 3) { o3 = true; opt3Count++; }
    else throw new Error('py option value>3 fail-closed: ' + t);
  }
  if (len === 2) {
    if (p > 1) put(Hpy(R - 1, 2, p - 1, q, z)); else put(Hpy(R - 1, 1, q, 0, z + 1));
    if (q > 1) put(Hpy(R - 1, 2, p, q - 1, z)); else put(Hpy(R - 1, 1, p, 0, z + 1));
  } else if (len === 1) {
    if (p > 1) put(Hpy(R - 1, 1, p - 1, 0, z)); else put(Hpy(R - 1, 0, 0, 0, z + 1));
  }
  if (z >= 1) put(1 ^ Hpy(R - 1, len, p, q, z - 1));
  var mex = o0 ? (o1 ? (o2 ? (o3 ? 4 : 3) : 2) : 1) : 0;
  if (mex > pyMaxValue) pyMaxValue = mex;
  if (mex >= 3) throw new Error('pysem state value>=3 fail-closed (2-bit packing): ' + mex);
  slot[k >> 2] = (slot[k >> 2] & ~(3 << sh)) | ((mex + 1) << sh);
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
    for (var R2 = R0; R2 <= hi; R2++) {
      if (values[R2] !== ((R2 - R0) % 2 === 0 ? tail : 1 - tail)) { ok = false; break; }
    }
    if (ok) idx = R0;
    else if (idx !== null) break;
  }
  return { idx: idx, tset: tset, pset: pset };
}
function lineOf(z, x, idx, tail, tset, pset) {
  return 'z=' + z + ' x=' + x + ' idx=' + idx + ' tail=' + tail +
         ' T={' + tset.join(',') + '} P={' + pset.join(',') + '}';
}

var PINNED_LEDGER_SHA = '5e32494c5abac9b2dd3020d89e83664d573f1630f4a90fbe9c5e34a3caa6ea62';
function runOnce() {
  memo2.fill(0); memo1.fill(0); memo0.fill(0);
  pyMisses = 0; pyMaxValue = 0; opt3Count = 0;
  var rows = 0, points = 0, zeros = 0, candBad = 0, tailPts = 0, tailBad = 0, idxBad = 0;
  var hist = [0, 0, 0];
  var lines = [];
  var lineLenSum = 0;
  for (var z = 0; z <= 79; z++) {
    for (var x = 23; x <= 70; x++) {
      var hi = x + z + 25;
      var tail = (x + 23) % 2;
      var vpy = new Array(hi + 1);
      vpy[0] = 0; // H(0, (x,22), z) === 0 (Python row() first element)
      for (var R = 1; R <= hi; R++) vpy[R] = Hpy(R, 2, x, 23, z);
      rows++; points += hi + 1;
      for (var R3 = 0; R3 <= hi; R3++) {
        if (vpy[R3] === 0) zeros++;
        if (vpy[R3] <= 2) hist[vpy[R3]]++;
        if (vpy[R3] !== cand23(z, x, R3)) candBad++;
      }
      for (var R4 = x + z + 24; R4 <= hi; R4++) { tailPts++; if (vpy[R4] !== tail) tailBad++; }
      var d = describeRow(vpy, tail);
      if (d.idx !== hi) idxBad++;
      var line = lineOf(z, x, d.idx, tail, d.tset, d.pset);
      lineLenSum += line.length;
      lines.push(line);
    }
  }
  var joined = lines.join('\n');
  var joinedBytes = asciiBytes(joined);
  return { rows: rows, points: points, zeros: zeros, candBad: candBad,
           tailPts: tailPts, tailBad: tailBad, idxBad: idxBad, hist: hist,
           pyMisses: pyMisses, pyMaxValue: pyMaxValue, opt3Count: opt3Count,
           lineLenSum: lineLenSum, joinedLen: joinedBytes.length,
           shaJoined: sha256(joinedBytes), shaUnjoined: sha256(asciiBytes(lines.join(''))) };
}

function main() {
  var shaSelf = sha256(new Uint8Array(0)) === 'e3b0c44298fc1c149afbf4c8996fb92427ae41e4649b934ca495991b7852b855' &&
                 sha256(asciiBytes('abc')) === 'ba7816bf8f01cfea414140de5dae2223b00361a396177a9cb410ff61f20015ad';
  var REPEATS = 2;
  var runs = [];
  for (var i = 0; i < REPEATS; i++) runs.push(runOnce());
  var r1 = runs[0];
  var identical = runs.every(function (r) { return JSON.stringify(r) === JSON.stringify(runs[0]); });
  var gates = {
    sha256_nist_selftest: shaSelf,
    rows_3840: r1.rows === 3840,
    points_430080: r1.points === 430080,
    zeros_214093: r1.zeros === 214093,
    candBad0: r1.candBad === 0,
    tailPts_7680: r1.tailPts === 7680,
    tailBad0: r1.tailBad === 0,
    idxBad0: r1.idxBad === 0,
    hist_match: r1.hist[0] === 214093 && r1.hist[1] === 139866 && r1.hist[2] === 76121,
    pyMisses_11900276: r1.pyMisses === 11900276,
    pyMaxValue_2: r1.pyMaxValue === 2,
    joinedLen_789201: r1.joinedLen === 789201,
    lineLenSum_785362: r1.lineLenSum === 785362,
    ledger_sha_pinned: r1.shaJoined === PINNED_LEDGER_SHA,
    unjoined_sha_differs: r1.shaUnjoined !== PINNED_LEDGER_SHA,
    repeats_byte_identical: identical
  };
  var out = {
    check: 'C11r-pysem-full', experiment: 'vertical-fiber-two-token-y23-universal-proof-20261226',
    verifier: 'verify_y23_c11r_pysem_full.js',
    scope: 'z=0..79, x=23..70, R=0..x+z+25 (full census geometry, 3,840 rows / 430,080 points)',
    engine: { semantics: 'verbatim census_rows.py H (ordered tuples, no normalization, mex over set)',
              packing: '2-bit packed memo2/memo1/memo0', packed_bytes: (NS2 + 3 >> 2) + (NS1 + 3 >> 2) + (NS0 + 3 >> 2),
              state_value_fail_closed: 'throw on state value >=3 (observed max 2); option value 3 (=1^2) allowed, counted' },
    runs: runs, repeats: REPEATS,
    ledger_sha_pinned: PINNED_LEDGER_SHA,
    ledger_len_note: 'LF-joined ledger = 789,201 bytes (SHA pin reproduces ONLY from this form); separator-free row-length sum = 785,362 (the figure quoted in the C11r log)',
    gates: gates, gates_all_pass: Object.keys(gates).every(function (k) { return gates[k]; })
  };
  console.log(JSON.stringify(out, null, 2));
  if (!out.gates_all_pass) { console.error('C11r-pysem-full GATE FAILURE'); process.exit(1); }
  console.log('C11r-pysem-full (3,840 rows, 430,080 pts, ledger SHA pinned) ALL GATES PASS');
}
main();
