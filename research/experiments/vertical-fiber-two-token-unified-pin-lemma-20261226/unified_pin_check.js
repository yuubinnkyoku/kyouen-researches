#!/usr/bin/env node
// unified_pin_check.js - K3492: even-y body pin d-range restrictions are vacuous
// The unified pin rule (identical in form for BOTH bodies):
//   z odd : (d + 3Y) % 4 === 0, op = (d + 3Y)/2 in [Y+1, 2Y], R === z + op
//   z even: (d + 3Y) % 4 === 2, op = (d + 3Y)/2 in [Y+1, 2Y], R === z + op
// The published even-y body (cand22 lineage, carried into cand24/cand26) states the
// same rule with explicit d-range restrictions: z-odd d in [-Y+4, Y], z-even d in [-Y+2, Y-2].
// HAND PROOF (elementary, all Y even):
//   z-odd: class d ≡ Y (mod 4). op-range gives d in [-Y+2, Y].
//     d = -Y+2 is in the class iff -Y+2 ≡ Y (mod 4) iff 2Y ≡ 2 (mod 4) iff Y odd:
//     false for even Y, so class members in range start at -Y+4. Upper: d = Y is in
//     the class (differs by 0) and d = Y+4 gives op = 2Y+2 > 2Y. So pins ⊆ [-Y+4, Y].
//   z-even: class d ≡ Y+2 (mod 4). d = -Y+2 is in the class iff -2Y ≡ 0 (mod 4),
//     true for even Y, and the restriction is d >= -Y+2 (inclusive) so it is allowed.
//     Upper: d = Y is not in the class (differs by 2); the largest class member <= Y
//     is Y-2; d = Y+2 gives op = 2Y+1 > 2Y. So pins ⊆ [-Y+2, Y-2].
//   Hence for even Y the restrictions are implied by (class + op-range): VACUOUS.
//   For odd Y the odd-y body already uses the unified form (no restriction), and the
//   class/op-range arithmetic is the same. So the pin rule is literally identical in
//   form for both parities.
// MACHINE CONFIRMATION (TS sandbox, 2026-12-26; y=26 even-y body with restrictions
// deleted = unified form): box1 z=0..14 x=26..40 R<=x+z+50: 20,475 pts engine bad 0;
// box2 z=15..30 x=26..46 R<=x+z+40: 33,432 pts bad 0. A 323-pt targeted scan of the
// boundary rows (d=-Y+2 z-odd window, d=Y z-even window) found both forms agree with
// the engine there (as the proof predicts, those rows are non-pin for Y=26).
// This file re-runs the confirmation battery in node (not natively executed at
// publication time; measured values are in output/audit.json).
'use strict';

function qOdd(k) { return (k % 2 === 1) ? k : k - 1; }
function odd(n) { return n % 2 !== 0; }
function bk(off, k) { return 1 <= off && off <= 2 * k - 1 && odd(off); }

const Y = 26; // even-y body, unified (unrestricted) pin form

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
function cand(z, x, R) {
  if (R <= 0) return 0;
  if (inT(z, x, R)) return 2;
  if (inP(z, x, R)) return 1;
  return 0;
}

function makeEngine(AS, BS, ZS, RS) {
  const memo = new Int8Array(AS * BS * ZS * RS).fill(-1);
  const key = (a, b, z, R) => ((a * BS + b) * ZS + z) * RS + R;
  function H(A2, B2, z, R) {
    let a = A2, b = B2;
    if (a < b) { const t = a; a = b; b = t; }
    const k = key(a, b, z, R);
    const m = memo[k];
    if (m >= 0) return m;
    let v = 0;
    if (R >= 1) {
      const s0 = [false, false, false, false, false];
      if (b === 0) {
        if (a === 0) { if (z >= 1) s0[1 ^ H(0, 0, z - 1, R - 1)] = true; }
        else if (a > 1) { s0[H(a - 1, 0, z, R - 1)] = true; if (z >= 1) s0[1 ^ H(a, 0, z - 1, R - 1)] = true; }
        else { s0[H(0, 0, z + 1, R - 1)] = true; if (z >= 1) s0[1 ^ H(1, 0, z - 1, R - 1)] = true; }
      } else {
        if (a > 1) s0[H(a - 1, b, z, R - 1)] = true; else s0[H(b, 0, z + 1, R - 1)] = true;
        if (b > 1) s0[H(a, b - 1, z, R - 1)] = true; else s0[H(a, 0, z + 1, R - 1)] = true;
        if (z >= 1) s0[1 ^ H(a, b, z - 1, R - 1)] = true;
      }
      while (s0[v]) v++;
    }
    memo[k] = v;
    return v;
  }
  return H;
}

function main() {
  const res = {};
  {
    const H = makeEngine(41, 27, 20, 108);
    let n = 0, bad = 0;
    for (let z = 0; z <= 14; z++) for (let x = 26; x <= 40; x++) {
      const Rmax = x + z + 50;
      for (let R = 0; R <= Rmax; R++) { n++; if (H(x, Y, z, R) !== cand(z, x, R)) bad++; }
    }
    res.box1 = { points: n, bad: bad };
  }
  {
    const H = makeEngine(47, 27, 34, 124);
    let n = 0, bad = 0;
    for (let z = 15; z <= 30; z++) for (let x = 26; x <= 46; x++) {
      const Rmax = x + z + 40;
      for (let R = 0; R <= Rmax; R++) { n++; if (H(x, Y, z, R) !== cand(z, x, R)) bad++; }
    }
    res.box2 = { points: n, bad: bad };
  }
  console.log(JSON.stringify(res, null, 2));
}
main();
