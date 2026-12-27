#!/usr/bin/env node
// verify_family1_bridge.js - K3505 machine audit (node port of the TS-sandbox audit)
// All definitions below are verbatim slices of the published repo verifiers:
//   descrFam/makeOdd/makeEven/bodyFor/par/bk (from verify_ladder_y12.js, which itself
//   carries them verbatim from verify_ladder_rows.js / verify_identity_cases.js),
//   Hs (brute-force single-token recursion, from verify_family0_bridge.js).
//   H2 is a re-implementation of the published move structure (descrChildren).
// Checks (deterministic, fixed expected values):
//   A1: descrFam(1, par(z), d, R-z, x) === makeOdd(1)(z,x,R) dense sweep, d in {-1,0,1,2},
//       z = zmin..zmin+250 (zmin = max(0,1-d)), R = 0..x+z+150. Expected 404612 pts, bad 0.
//   A2: wide sparse sweep, z = zmin+7i (i=0..100), R = 0..x+z+200 step 3. Expected 121739 pts, bad 0.
//   A3: independent two-token recursion H2 (memoized) vs makeOdd(1), x=1..9, z=0..12,
//       R=0..x+z+36. Expected 5616 pts, bad 0.
// NOTE (2026-12-27): published from a lightweight environment; native node execution pending.
// The TS sandbox run of the same loops (against freshly fetched repo verbatim slices) is
// recorded in output/audit.json.

'use strict';

const par = (n) => ((n % 2) + 2) % 2;
const bk = (off, k) => (1 <= off && off <= 2 * k - 1 && off % 2 === 1);
const mexOf = (vals) => {
  const s = new Set(vals.filter((v) => v !== null));
  let m = 0;
  while (s.has(m)) m++;
  return m; // set semantics: mex{0,0,0}=1
};

// ---------- unified row descriptor (verbatim, verify_ladder_rows.js) ----------
function descrFam(f, zp, d, off, x) {
  // diagonal row d = -f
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
  // band row d = f+1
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
      if (off >= x + f + 1) return 1; // tail
      return 0;
    }
  }
  // ladder rows -f+1 <= d <= f
  if (!(-f + 1 <= d && d <= f)) throw new Error('bad d');
  const m = d + 3 * f;
  // (1) T-ladder
  if (off <= zp - 1 && par(off + zp) === 1) return 2;
  // (2) pin
  if (((d - f - 2 * (1 - zp)) % 4 + 4) % 4 === 0) {
    const op = (d + 3 * f) / 2;
    if (f + 1 <= op && op <= 2 * f && off === op) return 2;
  }
  // (3) extension & k/th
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
  // (4) body
  if (bk(off, k)) return 1;
  if (ext && th !== null && off >= th) return 1;
  return 0;
}

// children of the identity at (y, zp, d, off, x) in descriptor terms
function descrChildren(y, zp, d, off, x, z) {
  const A = (x === y)
    ? descrFam(y - 1, zp, d, off - 1, y)
    : descrFam(y, zp, d - 1, off - 1, x - 1);
  const B = descrFam(y - 1, zp, d, off - 1, x);
  const C = (z >= 1) ? (1 ^ descrFam(y, 1 - zp, d + 1, off, x)) : null;
  return [A, B, C];
}

// ---------- repo bodies (verbatim, verify_identity_cases.js) ----------
function odd(n) { return n % 2 !== 0; }
function qOdd(k) { return odd(k) ? k : k - 1; }
function makeOdd(Y) {
  function inT(z, x, R) {
    if (R <= 0) return false;
    if (x <= z - Y - 1) { const S = x + Y; return odd(R) && R <= qOdd(S); }
    const d = x - z, o = R - z;
    if (d === -Y) {
      const cap = odd(z) ? z + Y - 1 : z + Y;
      if (odd(R) && R <= (odd(z) ? z : z - 1)) return true;
      if (odd(z)) return o % 2 === 0 && 2 <= o && o <= cap - z;
      return odd(o) && 1 <= o && o <= cap - z;
    }
    if (odd(z)) {
      const ladder = odd(R) && R <= z;
      if ((d + 3 * Y) % 4 === 0) { const op = (d + 3 * Y) / 2; if (Y + 1 <= op && op <= 2 * Y && R === z + op) return true; }
      if (d === Y + 1) return ladder || (o % 2 === 0 && 2 * Y <= o && o <= x + Y);
      if (d >= Y + 2) return ladder || R === z + 2 * Y;
      return ladder;
    }
    const ladder = odd(R) && R <= z - 1;
    if ((d + 3 * Y) % 4 === 2) { const op = (d + 3 * Y) / 2; if (Y + 1 <= op && op <= 2 * Y && R === z + op) return true; }
    if (d === Y + 1) return ladder || (odd(o) && 2 * Y + 1 <= o && o <= x + Y);
    if (d >= Y + 2) return ladder || R === z + 2 * Y + 1;
    return ladder;
  }
  function inP(z, x, R) {
    if (R <= 0) return false;
    if (x <= z - Y - 1) { const S = x + Y; return odd(S) && R >= qOdd(S) + 1; }
    const d = x - z, off = R - z;
    const bY = bk(off, Y);
    const bandBase = off % 2 === 0 && 2 * Y + 2 <= off && off <= x + Y;
    const bandInt = off % 2 === 0 && 2 * Y + 2 <= off && off <= x + Y - 1;
    const tail = x % 2 === 0 && R >= x + z + Y + 1;
    if (odd(z)) {
      if (-Y <= d && d <= Y && odd(d)) { const k = Math.floor((d + 3 * Y + 1) / 4); return bk(off, k) || off >= 2 * k + 1; }
      if (d === Y + 1) return bY;
      if (d >= Y + 2) { if (d % 2 === 0) return bY || bandBase; return bY || bandInt || tail; }
      return bk(off, Math.floor((d + 3 * Y + 1) / 4));
    }
    if (d === -Y) return false;
    if (d === Y + 1) return bY || bandInt || tail;
    if (d >= Y + 2) { if (odd(d)) return bY || bandBase; return bY || bandInt || tail; }
    if (d % 2 === 0) { const k = Math.floor((d + 3 * Y - 1) / 4); return bk(off, k) || off >= 2 * k + 1; }
    return bk(off, Math.floor((d + 3 * Y + 1) / 4));
  }
  return function (z, x, R) {
    if (R <= 0) return 0;
    if (inT(z, x, R)) return 2;
    if (inP(z, x, R)) return 1;
    return 0;
  };
}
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
function bodyFor(y) { return odd(y) ? makeOdd(y) : makeEven(y); }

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

// ---------- H2: two-token Grundy recursion (family y=1), re-implementation of the ----------
// ---------- published move structure (descrChildren, verify_ladder_y12.js) ----------
// state (R, x, z): family-1 two-token state at lower token (x, z).
// A: x>1 -> (R-1, x-1, z) [upper absorbs the step]; x=1 -> single token at (1, z+1).
// B: remove lower token -> single token at (x, z+1).
// C: z>=1 -> 1 XOR (R-1, x, z-1).
const memoH2 = new Map();
function H2(R, x, z) {
  if (R <= 0) return 0;
  const key = R + ',' + x + ',' + z;
  const hit = memoH2.get(key); if (hit !== undefined) return hit;
  const opts = new Set();
  if (x > 1) {
    opts.add(H2(R - 1, x - 1, z));
  } else {
    opts.add(Hs(R - 1, 1, z + 1));
  }
  opts.add(Hs(R - 1, x, z + 1));
  if (z >= 1) {
    opts.add(1 ^ H2(R - 1, x, z - 1));
  }
  let m = 0;
  while (opts.has(m)) m++;
  memoH2.set(key, m); return m;
}

// ---------- checks (expected values from the TS sandbox run, audit.json) ----------
const EXPECTED = { A1: 404612, A2: 121739, A3: 5616 };
// check A1: descrFam(1) vs makeOdd(1), dense sweep, all rows d in {-1,0,1,2}
let bad = 0, pts = 0;
const results = {};
const body1 = makeOdd(1);
for (const d of [-1, 0, 1, 2]) {
  const zmin = Math.max(0, 1 - d);
  for (let i = 0; i <= 250; i++) {
    const z = zmin + i;
    const x = z + d;
    for (let R = 0; R <= x + z + 150; R++) {
      pts++;
      const D = descrFam(1, par(z), d, R - z, x);
      const B = body1(z, x, R);
      if (D !== B) { if (bad < 5) console.log("A1 DIFF", d, z, R, D, B); bad++; }
    }
  }
}
results.A1 = pts; console.log("A1", pts, "bad", bad);
// check A2: wide sparse sweep
let bad2 = 0, pts2 = 0;
for (const d of [-1, 0, 1, 2]) {
  const zmin = Math.max(0, 1 - d);
  for (let i = 0; i <= 100; i++) {
    const z = zmin + 7 * i;
    const x = z + d;
    for (let R = 0; R <= x + z + 200; R += 3) {
      pts2++;
      const D = descrFam(1, par(z), d, R - z, x);
      const B = body1(z, x, R);
      if (D !== B) { if (bad2 < 5) console.log("A2 DIFF", d, z, R, D, B); bad2++; }
    }
  }
}
results.A2 = pts2; console.log("A2", pts2, "bad", bad2);
// check A3: independent two-token recursion H2 vs makeOdd(1)
let bad3 = 0, pts3 = 0;
for (let x = 1; x <= 9; x++) {
  for (let z = 0; z <= 12; z++) {
    for (let R = 0; R <= x + z + 36; R++) {
      pts3++;
      const H = H2(R, x, z);
      const B = body1(z, x, R);
      if (H !== B) { if (bad3 < 5) console.log("A3 DIFF", x, z, R, H, B); bad3++; }
    }
  }
}
results.A3 = pts3; console.log("A3", pts3, "bad", bad3);
const okA1 = bad === 0 && results.A1 === EXPECTED.A1;
const okA2 = bad2 === 0 && results.A2 === EXPECTED.A2;
const okA3 = bad3 === 0 && results.A3 === EXPECTED.A3;
console.log("verify_family1_bridge:", okA1 && okA2 && okA3 ? "PASS" : "FAIL");
process.exit(okA1 && okA2 && okA3 ? 0 : 1);
