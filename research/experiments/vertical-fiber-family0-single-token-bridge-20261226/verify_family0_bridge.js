#!/usr/bin/env node
// K3504: family-0 body = single-token closed form bridge.
// Theorem B0: bodyFor(0)(z,x,R) = v(x,z+1,R) for ALL x>=1, z>=0, R>=0 (all rows).
// Proposition D0: descrFam(0) rows d=0,1 = bodyFor(0) rows (branch identity).
// Corollary: descrFam(0,zp,d,R-z,x) = v(x,z+1,R) for d in {0,1}.
// v is the K0832 single-token closed form (proved = H(R;(x);z)).
// makeEven is verbatim from the repo body (cand26 lineage); descrFam is verbatim
// from verify_ladder_rows.js. Checks S/A/W/C with expected point counts.
// NOTE: at publication time this file has NOT been run natively (lightweight env);
// the recorded numbers in output/audit.json come from the TS sandbox run.
// Usage: node verify_family0_bridge.js   (prints a JSON summary, exits 1 on mismatch)

'use strict';

const q = (k) => (k % 2 === 1 ? k : k - 1);

// ---------- v: K0832 single-token closed form ----------
function v(x, z, R) {
  if (R <= 0) return 0;
  if (z === 0) return Math.min(R, x) % 2;
  if (z === x) {
    if (R % 2 === 1 && R <= 2 * x - 1) return 2;
    if (R % 2 === 0 && R <= x - 1) return 0;
    return x % 2;
  }
  if (z <= x - 1) {
    const m = q(z);
    if (R <= m) return (R % 2 === 1) ? 2 : 0;
    if (R < x + z) return (R + z) % 2;
    return x % 2;
  }
  const m = q(x);
  if (R <= m) return (R % 2 === 1) ? 2 : 0;
  return x % 2;
}

// ---------- brute-force single-token recursion (independent sanity anchor) ----------
const memo = new Map();
function Hs(R, x, z) {
  if (R <= 0) return 0;
  const key = R + ',' + x + ',' + z;
  const hit = memo.get(key); if (hit !== undefined) return hit;
  const opts = new Set();
  if (x - 1 === 0) opts.add(0); else opts.add(Hs(R - 1, x - 1, z)); // A: x->x-1
  if (x === 1) opts.add(0); // B: remove token 1 -> z+1, empty fiber
  if (z >= 1) opts.add(1 ^ Hs(R - 1, x, z - 1)); // C: z->z-1 XOR 1
  let m = 0; while (opts.has(m)) m++;
  memo.set(key, m); return m;
}

// ---------- repo body (verbatim makeEven, Y=0 instance) ----------
function odd(n) { return n % 2 !== 0; }
function qOdd(k) { return odd(k) ? k : k - 1; }
const bk = (off, k) => (1 <= off && off <= 2 * k - 1 && off % 2 === 1);
function makeEven(Y) {
  function inT(z, x, R) {
    if (R <= 0) return false;
    if (x <= z - Y - 1) { const S = x + Y; return odd(R) && R <= qOdd(S); }
    const d = x - z, o = R - z;
    if (d === -Y) {
      if (odd(R) && R <= (odd(z) ? z : z - 1)) return true;
      if (odd(z)) return o % 2 === 0 && 2 <= o && o <= Y;
      return odd(o) && 1 <= o && o <= Y - 1;
    }
    if (odd(z)) {
      const ladder = odd(R) && R <= z;
      if ((d + 3 * Y) % 4 === 0 && -Y + 4 <= d && d <= Y) { if (R === z + (d + 3 * Y) / 2) return true; }
      if (d === Y + 1) return ladder || (o % 2 === 0 && 2 * Y <= o && o <= x + Y);
      if (d >= Y + 2) return ladder || R === z + 2 * Y;
      return ladder;
    }
    const ladder = odd(R) && R <= z - 1;
    if ((d + 3 * Y) % 4 === 2 && -Y + 2 <= d && d <= Y - 2) { if (R === z + (d + 3 * Y) / 2) return true; }
    if (d === Y + 1) return ladder || (odd(o) && 2 * Y + 1 <= o && o <= x + Y);
    if (d >= Y + 2) return ladder || R === z + 2 * Y + 1;
    return ladder;
  }
  function inP(z, x, R) {
    if (R <= 0) return false;
    if (x <= z - Y - 1) { const S = x + Y; return odd(S) && R >= qOdd(S) + 1; }
    const d = x - z, off = R - z;
    const bY = bk(off, Y);
    const band = off % 2 === 0 && 2 * Y + 2 <= off && off <= x + Y;
    const tail = odd(x) && R >= x + z + Y + 1;
    if (odd(z)) {
      if (-Y <= d && d <= Y && d % 2 === 0) {
        const k = Math.floor((d + 3 * Y + 2) / 4);
        const th = 2 * k + (((d + 3 * Y) % 4 === 0) ? 1 : 0);
        return bk(off, k) || off >= th;
      }
      if (-Y + 1 <= d && d <= Y - 1 && odd(d)) return bk(off, Math.floor((d + 3 * Y + 1) / 4));
      if (d === Y + 1) return bY;
      return bY || band || tail;
    }
    if (d === -Y) return false;
    if (-Y + 1 <= d && d <= Y - 1 && odd(d)) { const k = Math.floor((d + 3 * Y - 1) / 4); return bk(off, k) || off >= 2 * k + 1; }
    if (-Y + 2 <= d && d <= Y && d % 2 === 0) return bk(off, Math.floor((d + 3 * Y + 1) / 4));
    return bY || band || tail;
  }
  return function (z, x, R) {
    if (R <= 0) return 0;
    if (inT(z, x, R)) return 2;
    if (inP(z, x, R)) return 1;
    return 0;
  };
}
const body0 = makeEven(0);

// ---------- unified row descriptor (verbatim, verify_ladder_rows.js) ----------
const par = (n) => ((n % 2) + 2) % 2;
function descrFam(f, zp, d, off, x) {
  if (d === -f) {
    const cap = par(f + zp) === 1 ? f : f - 1;
    if (zp === 1) {
      if (off % 2 === 0 && (off <= 0 || (2 <= off && off <= cap))) return 2;
      const kD = par(f) === 0 ? f / 2 : (f - 1) / 2;
      const thD = par(f) === 0 ? f + 1 : f;
      if (bk(off, kD) || off >= thD) return 1;
      return 0;
    } else {
      if (par(off) === 1 && (off <= -1 || (1 <= off && off <= cap))) return 2;
      return 0;
    }
  }
  if (d === f + 1) {
    const Tl = (off <= zp - 1 && par(off + zp) === 1);
    if (zp === 1) {
      if (Tl || (off % 2 === 0 && 2 * f <= off && off <= x + f)) return 2;
      if (bk(off, f)) return 1;
      return 0;
    } else {
      if (Tl || (off % 2 === 1 && 2 * f + 1 <= off && off <= x + f)) return 2;
      if (bk(off, f)) return 1;
      if (off % 2 === 0 && 2 * f + 2 <= off && off <= x + f - 1) return 1;
      if (off >= x + f + 1) return 1;
      return 0;
    }
  }
  if (!(-f + 1 <= d && d <= f)) throw new Error('bad d');
  const m = d + 3 * f;
  if (off <= zp - 1 && par(off + zp) === 1) return 2;
  if (((d - f - 2 * (1 - zp)) % 4 + 4) % 4 === 0) {
    const op = (d + 3 * f) / 2;
    if (f + 1 <= op && op <= 2 * f && off === op) return 2;
  }
  let k, th = null, ext;
  if (zp === 1) {
    ext = par(d - f) === 0;
    if (m % 4 === 0) { k = m / 4; th = 2 * k + 1; }
    else if (m % 4 === 2) {
      if (par(f) === 0) { k = (m + 2) / 4; th = 2 * k; }
      else { k = (m - 2) / 4; th = 2 * k + 1; }
    } else { k = Math.floor((m + 1) / 4); }
  } else {
    ext = par(d - f) === 1;
    if (m % 4 === 1) { k = Math.floor((m - 1) / 4); th = 2 * k + 1; }
    else if (m % 4 === 3) { k = Math.floor((m - 3) / 4); th = 2 * k + 1; }
    else { k = Math.floor((m + 1) / 4); }
  }
  if (bk(off, k)) return 1;
  if (ext && th !== null && off >= th) return 1;
  return 0;
}

// ---------- checks ----------
function checkS() {
  let points = 0, bad = 0;
  for (let x = 1; x <= 16; x++) for (let z = 0; z <= 18; z++) for (let R = 0; R <= x + z + 8; R++) {
    points++;
    if (v(x, z, R) !== Hs(R, x, z)) bad++;
  }
  return { points, bad };
}
function checkA() {
  let points = 0, bad = 0;
  for (let x = 1; x <= 45; x++) for (let z = 0; z <= 90; z++) for (let R = 0; R <= x + z + 70; R++) {
    points++;
    if (body0(z, x, R) !== v(x, z + 1, R)) bad++;
  }
  return { points, bad };
}
function checkW() {
  let points = 0, bad = 0;
  for (let x = 46; x <= 60; x++) for (let z = 0; z <= 110; z++) for (let R = 0; R <= x + z + 90; R++) {
    points++;
    if (body0(z, x, R) !== v(x, z + 1, R)) bad++;
  }
  for (let x = 61; x <= 200; x += 7) for (let z = 0; z <= 130; z += 5) for (let R = 0; R <= x + z + 80; R += 3) {
    points++;
    if (body0(z, x, R) !== v(x, z + 1, R)) bad++;
  }
  return { points, bad };
}
function checkC() {
  let points = 0, bad = 0;
  for (let x = 1; x <= 60; x++) {
    const z = x; // d=0
    for (let R = 0; R <= 2 * x + 70; R++) { points++; if (descrFam(0, par(z), 0, R - z, x) !== v(x, z + 1, R)) bad++; }
  }
  for (let x = 2; x <= 60; x++) {
    const z = x - 1; // d=1
    for (let R = 0; R <= 2 * x - 1 + 70; R++) { points++; if (descrFam(0, par(z), 1, R - z, x) !== v(x, z + 1, R)) bad++; }
  }
  return { points, bad };
}

const EXPECTED = { S: 8056, A: 569205, W: 380745, C: 15708 };
const results = { S: checkS(), A: checkA(), W: checkW(), C: checkC() };
let ok = true;
for (const k of Object.keys(results)) {
  if (results[k].points !== EXPECTED[k] || results[k].bad > 0) ok = false;
}
console.log(JSON.stringify({
  check: 'K3504: family-0 body = single-token closed form bridge (Theorem B0 + Proposition D0 + corollary)',
  EXPECTED, results, ok,
  notes: [
    'bodyFor(0) = makeEven(0) (Y=0 is even)',
    "row correspondence under z'=z+1: d<=0 <-> v high regime; d=1 <-> v diagonal; d>=2 <-> v interior",
    'corollary: descrFam(0,zp,d,R-z,x) = v(x,z+1,R) for d in {0,1}: fit-chain B entries for y=1 ladder rows are true single-token values',
    'remaining for K3502 base y=1: descriptor=body for family 1 (all row types) and family 0 merge/beyond rows',
    '11x11 UNKNOWN, verdicts not consumed, adoption-pending',
    'this node port was NOT run natively at publication time (lightweight env); expected values from the TS sandbox run (output/audit.json)'
  ]
}, null, 2));
process.exit(ok ? 0 : 1);
