#!/usr/bin/env node
// verify_beyond_universal.js - K3506 machine audit (node port of the TS-sandbox audit)
// All definitions below are a verbatim slice of verify_beyond_rows.js (par/bk/odd/qOdd,
// makeOdd/makeEven/bodyFor, descrBeyondGen/descrBand).
// Checks (deterministic, fixed expected values):
//   B1: descrBeyondGen(f, par(z), R-z, x) === bodyFor(f)(z,x,R) for f=0..20, d=f+2..f+10,
//       z=0..60, R=0..x+z+f+50. Expected 1579473 pts, bad 0.
//       (The published verify_beyond_rows.js check 1 covers f<=16 with d up to f+14;
//       B1 extends f to 20, B2 below extends f to 60.)
//   B2: sparse wide sweep f=0..60, d=f+2..f+5, z=0..40 step 2, R=0..x+z+f+40 step 5.
//       Expected 150133 pts, bad 0.
// NOTE (2026-12-27): published from a lightweight environment; native node execution pending.
// The TS sandbox run of the same loops (against a freshly fetched repo verbatim slice) is
// recorded in output/audit.json.

'use strict';

function odd(n) { return n % 2 !== 0; }
function qOdd(k) { return odd(k) ? k : k - 1; }
const par = (n) => ((n % 2) + 2) % 2;
const bk = (off, k) => (1 <= off && off <= 2 * k - 1 && odd(off));
const mexOf = (vals) => { const s = new Set(vals.filter((v) => v !== null)); let m = 0; while (s.has(m)) m++; return m; };

// ---------- repo bodies (identical to verify_identity_cases.js) ----------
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
  return function (z, x, R) { if (R <= 0) return 0; if (inT(z, x, R)) return 2; if (inP(z, x, R)) return 1; return 0; };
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
  return function (z, x, R) { if (R <= 0) return 0; if (inT(z, x, R)) return 2; if (inP(z, x, R)) return 1; return 0; };
}
const bodyFor = (y) => (odd(y) ? makeOdd(y) : makeEven(y));

// ---------- descriptors ----------
// universal beyond closed form: valid for ALL rows d >= f+2 of family f;
// d enters only through x = z + d (addendum 5 universality).
function descrBeyondGen(f, zp, off, x) {
  if (off <= zp - 1 && par(off + zp) === 1) return 2;
  if (off === 2 * f + (1 - zp)) return 2;
  if (bk(off, f)) return 1;
  if (par(off) === 0 && 2 * f + 2 <= off && off <= x + f) return 1;
  if (par(x + f) === 1 && off >= x + f + 1) return 1; // tail value (x+f) mod 2 = 1
  return 0;
}
// band row d = f+1 of family f (K3503 addendum 3/4)
function descrBand(f, zp, off, x) {
  const Tl = (off <= zp - 1 && par(off + zp) === 1);
  if (zp === 1) {
    if (Tl || (par(off) === 0 && 2 * f <= off && off <= x + f)) return 2;
    if (bk(off, f)) return 1;
    return 0;
  } else {
    if (Tl || (par(off) === 1 && 2 * f + 1 <= off && off <= x + f)) return 2;
    if (bk(off, f)) return 1;
    if (par(off) === 0 && 2 * f + 2 <= off && off <= x + f - 1) return 1;
    if (off >= x + f + 1) return 1; // tail
    return 0;
  }
}

// ---------- checks (expected values from the TS sandbox run, audit.json) ----------
const EXPECTED = { B1: 1579473, B2: 150133 };
// check B1: dense sweep f=0..20, d=f+2..f+10, z=0..60, R=0..x+z+f+50
let bad = 0, pts = 0;
for (let f = 0; f <= 20; f++) {
  const body = bodyFor(f);
  for (let d = f + 2; d <= f + 10; d++) {
    for (let z = 0; z <= 60; z++) {
      const x = z + d;
      for (let R = 0; R <= x + z + f + 50; R++) {
        pts++;
        const D = descrBeyondGen(f, par(z), R - z, x);
        const B = body(z, x, R);
        if (D !== B) { if (bad < 5) console.log("B1 DIFF", f, d, z, R, D, B); bad++; }
      }
    }
  }
}
console.log("B1", pts, "bad", bad);
// check B2: sparse wide sweep f=0..60, d=f+2..f+5, z=0..40 step 2, R=0..x+z+f+40 step 5
let bad2 = 0, pts2 = 0;
for (let f = 0; f <= 60; f++) {
  const body = bodyFor(f);
  for (let d = f + 2; d <= f + 5; d++) {
    for (let z = 0; z <= 40; z += 2) {
      const x = z + d;
      for (let R = 0; R <= x + z + f + 40; R += 5) {
        pts2++;
        const D = descrBeyondGen(f, par(z), R - z, x);
        const B = body(z, x, R);
        if (D !== B) { if (bad2 < 5) console.log("B2 DIFF", f, d, z, R, D, B); bad2++; }
      }
    }
  }
}
console.log("B2", pts2, "bad", bad2);
const okB1 = bad === 0 && pts === EXPECTED.B1;
const okB2 = bad2 === 0 && pts2 === EXPECTED.B2;
console.log("verify_beyond_universal:", okB1 && okB2 ? "PASS" : "FAIL");
process.exit(okB1 && okB2 ? 0 : 1);
