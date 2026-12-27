#!/usr/bin/env node
// cand27.js - 2-token residual game H(R; (x,27); z) closed-form candidate (odd-y body, Y=27)
// Fit-level verifier (K3491). Node port of the TS-sandbox logic executed 2026-12-26.
// NOT natively executed at publication time; measured values are in output/audit.json.
// This fit completed the prediction spot-check of the general-y conjecture (K3490):
// the body was transplanted BEFORE any y=27-specific exploration and the spot-check
// passed; this file records the full battery.
// Depends on cand26 (K3489, even-y body Y=26): the B-child of (x,27) is cand26(z,x,R-1)
// and the x=27 A-child confluences to cand26(z,27,R-1) via sort(26,27)=(27,26).
// Memo sizing (K3489 lesson): AS must exceed the max a ever queried:
// box1 AS=41, box2 AS=47, box3 AS=63 (merge single_token a<=62), far LCG AS=54 (x<=53).
'use strict';

function qOdd(k) { return (k % 2 === 1) ? k : k - 1; }
function odd(n) { return n % 2 !== 0; }
function bk(off, k) { return 1 <= off && off <= 2 * k - 1 && odd(off); }

// ---------- cand26: even-y body Y=26 (K3489 fit, dependency) ----------
const Y26 = 26;
function inT26(z, x, R) {
  if (R <= 0) return false;
  if (x <= z - Y26 - 1) { const S = x + Y26; return odd(R) && R <= qOdd(S); }
  const d = x - z, o = R - z;
  if (d === -Y26) {
    if (odd(R) && R <= (odd(z) ? z : z - 1)) return true;
    if (odd(z)) return o % 2 === 0 && 2 <= o && o <= Y26;
    return odd(o) && 1 <= o && o <= Y26 - 1;
  }
  if (odd(z)) {
    const ladder = odd(R) && R <= z;
    if ((d + 3 * Y26) % 4 === 0 && -Y26 + 4 <= d && d <= Y26) { if (R === z + (d + 3 * Y26) / 2) return true; }
    if (d === Y26 + 1) return ladder || (o % 2 === 0 && 2 * Y26 <= o && o <= x + Y26);
    if (d >= Y26 + 2) return ladder || R === z + 2 * Y26;
    return ladder;
  }
  const ladder = odd(R) && R <= z - 1;
  if ((d + 3 * Y26) % 4 === 2 && -Y26 + 2 <= d && d <= Y26 - 2) { if (R === z + (d + 3 * Y26) / 2) return true; }
  if (d === Y26 + 1) return ladder || (odd(o) && 2 * Y26 + 1 <= o && o <= x + Y26);
  if (d >= Y26 + 2) return ladder || R === z + 2 * Y26 + 1;
  return ladder;
}
function inP26(z, x, R) {
  if (R <= 0) return false;
  if (x <= z - Y26 - 1) { const S = x + Y26; return odd(S) && R >= qOdd(S) + 1; }
  const d = x - z, off = R - z;
  const bY = bk(off, Y26);
  const band = off % 2 === 0 && 2 * Y26 + 2 <= off && off <= x + Y26;
  const tail = odd(x) && R >= x + z + Y26 + 1;
  if (odd(z)) {
    if (-Y26 <= d && d <= Y26 && d % 2 === 0) {
      const k = Math.floor((d + 3 * Y26 + 2) / 4);
      const th = 2 * k + (((d + 3 * Y26) % 4 === 0) ? 1 : 0);
      return bk(off, k) || off >= th;
    }
    if (-Y26 + 1 <= d && d <= Y26 - 1 && odd(d)) return bk(off, Math.floor((d + 3 * Y26 + 1) / 4));
    if (d === Y26 + 1) return bY;
    return bY || band || tail;
  }
  if (d === -Y26) return false;
  if (-Y26 + 1 <= d && d <= Y26 - 1 && odd(d)) { const k = Math.floor((d + 3 * Y26 - 1) / 4); return bk(off, k) || off >= 2 * k + 1; }
  if (-Y26 + 2 <= d && d <= Y26 && d % 2 === 0) return bk(off, Math.floor((d + 3 * Y26 + 1) / 4));
  return bY || band || tail;
}
function cand26(z, x, R) {
  if (R <= 0) return 0;
  if (inT26(z, x, R)) return 2;
  if (inP26(z, x, R)) return 1;
  return 0;
}

// ---------- cand27: odd-y body Y=27 (this item) ----------
const Y = 27;
function inT27(z, x, R) {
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
function inP27(z, x, R) {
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
function cand27(z, x, R) {
  if (R <= 0) return 0;
  if (inT27(z, x, R)) return 2;
  if (inP27(z, x, R)) return 1;
  return 0;
}

// ---------- option set (recursion identity) ----------
function opts27(z, x, R) {
  const A = (x === 27) ? cand26(z, 27, R - 1) : cand27(z, x - 1, R - 1);
  const out = [A, cand26(z, x, R - 1)];
  if (z >= 1) out.push(1 ^ cand27(z - 1, x, R - 1));
  return out;
}
function mexOf(arr) {
  const s = [false, false, false, false, false];
  for (let i = 0; i < arr.length; i++) s[arr[i]] = true;
  let m = 0; while (s[m]) m++; return m;
}

// ---------- raw engine ----------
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

// ---------- battery ----------
function main() {
  const res = {};
  // box1: z=0..14, x=27..40, R<=x+z+50 (engine + identity + tail)
  {
    const H = makeEngine(41, 28, 20, 110);
    let n = 0, eBad = 0, iBad = 0, tailN = 0, tailBad = 0;
    for (let z = 0; z <= 14; z++) for (let x = 27; x <= 40; x++) {
      const Rmax = x + z + 50;
      for (let R = 0; R <= Rmax; R++) {
        n++;
        const cv = cand27(z, x, R);
        if (H(x, 27, z, R) !== cv) eBad++;
        if (R >= 1 && mexOf(opts27(z, x, R)) !== cv) iBad++;
        if (R >= x + z + Y + 1) { tailN++; if (cv !== (x + Y) % 2) tailBad++; }
      }
    }
    res.box1 = { points: n, engine_bad: eBad, identity_bad: iBad, tail_points: tailN, tail_bad: tailBad };
  }
  // box2: z=15..30, x=27..46, R<=x+z+40 (engine only)
  {
    const H = makeEngine(47, 28, 34, 118);
    let n = 0, bad = 0;
    for (let z = 15; z <= 30; z++) for (let x = 27; x <= 46; x++) {
      const Rmax = x + z + 40;
      for (let R = 0; R <= Rmax; R++) { n++; if (H(x, 27, z, R) !== cand27(z, x, R)) bad++; }
    }
    res.box2 = { points: n, bad: bad };
  }
  // box3: z=52..63, x=27..35, R<=x+z+30 (engine + merge single_token)
  {
    const H = makeEngine(63, 28, 66, 130);
    let n = 0, bad = 0, mg = 0, mgBad = 0;
    for (let z = 52; z <= 63; z++) for (let x = 27; x <= 35; x++) {
      const Rmax = x + z + 30;
      for (let R = 0; R <= Rmax; R++) {
        n++;
        const cv = cand27(z, x, R);
        if (H(x, 27, z, R) !== cv) bad++;
        if (x <= z - Y - 1) { mg++; if (H(x + Y, 0, z, R) !== cv) mgBad++; }
      }
    }
    res.box3 = { points: n, bad: bad, merge_points: mg, merge_bad: mgBad };
  }
  // far LCG (two runs: seed 20261236 2000 draws, seed 20261237 2500 draws)
  for (const sd of [20261236, 20261237]) {
    const H = makeEngine(54, 28, 64, 152);
    let seed = sd;
    const nxt = (mod) => { seed = (seed * 1103515245 + 12345) % 2147483648; return seed % mod; };
    let n = 0, bad = 0, skipped = 0, tailN = 0, tailBad = 0;
    const draws = (sd === 20261236) ? 2000 : 2500;
    for (let i = 0; i < draws; i++) {
      const mode = i % 4;
      const z = nxt(61);
      const x = 27 + nxt(27);
      let R;
      if (mode === 0) R = 1 + nxt(x + z + 26);
      else if (mode === 1) R = x + z + 26 + (nxt(7) - 3);
      else if (mode === 2) R = 1 + nxt(150);
      else R = x + z + 26 + nxt(50);
      if (R > 150) { skipped++; continue; }
      n++;
      const cv = cand27(z, x, R);
      if (H(x, 27, z, R) !== cv) bad++;
      if (R >= x + z + Y + 1) { tailN++; if (cv !== (x + Y) % 2) tailBad++; }
    }
    res['far_lcg_' + sd] = { seed: sd, points: n, bad: bad, skipped_R_gt_150: skipped, tail_points: tailN, tail_bad: tailBad };
  }
  console.log(JSON.stringify(res, null, 2));
}
main();
