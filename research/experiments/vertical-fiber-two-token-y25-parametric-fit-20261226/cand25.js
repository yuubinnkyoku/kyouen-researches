#!/usr/bin/env node
// cand25.js - 2-token residual game H(R; (x,25); z) closed-form candidate (odd-y body, Y=25)
// Fit-level verifier (K3488). Node port of the TS-sandbox logic executed 2026-12-26.
// NOT natively executed at publication time; measured values are in output/audit.json.
// Depends on cand24 (K3487, even-y body Y=24): the B-child of (x,25) is cand24(z,x,R-1)
// and the x=25 A-child confluences to cand24(z,25,R-1) via sort(24,25)=(25,24).
// Usage: node cand25.js   -> full battery (box1 identity / box2 / box3 merge / far LCG)
'use strict';

function qOdd(k) { return (k % 2 === 1) ? k : k - 1; }
function odd(n) { return n % 2 !== 0; }
function bk(off, k) { return 1 <= off && off <= 2 * k - 1 && odd(off); }

// ---------- cand24: even-y body Y=24 (K3487 fit, dependency) ----------
const Y24 = 24;
function inT24(z, x, R) {
  if (R <= 0) return false;
  if (x <= z - Y24 - 1) { const S = x + Y24; return odd(R) && R <= qOdd(S); }
  const d = x - z, o = R - z;
  if (d === -Y24) {
    if (odd(R) && R <= (odd(z) ? z : z - 1)) return true;
    if (odd(z)) return o % 2 === 0 && 2 <= o && o <= Y24;
    return odd(o) && 1 <= o && o <= Y24 - 1;
  }
  if (odd(z)) {
    const ladder = odd(R) && R <= z;
    if ((d + 3 * Y24) % 4 === 0 && -Y24 + 4 <= d && d <= Y24) { if (R === z + (d + 3 * Y24) / 2) return true; }
    if (d === Y24 + 1) return ladder || (o % 2 === 0 && 2 * Y24 <= o && o <= x + Y24);
    if (d >= Y24 + 2) return ladder || R === z + 2 * Y24;
    return ladder;
  }
  const ladder = odd(R) && R <= z - 1;
  if ((d + 3 * Y24) % 4 === 2 && -Y24 + 2 <= d && d <= Y24 - 2) { if (R === z + (d + 3 * Y24) / 2) return true; }
  if (d === Y24 + 1) return ladder || (odd(o) && 2 * Y24 + 1 <= o && o <= x + Y24);
  if (d >= Y24 + 2) return ladder || R === z + 2 * Y24 + 1;
  return ladder;
}
function inP24(z, x, R) {
  if (R <= 0) return false;
  if (x <= z - Y24 - 1) { const S = x + Y24; return odd(S) && R >= qOdd(S) + 1; }
  const d = x - z, off = R - z;
  const bY = bk(off, Y24);
  const band = off % 2 === 0 && 2 * Y24 + 2 <= off && off <= x + Y24;
  const tail = odd(x) && R >= x + z + Y24 + 1;
  if (odd(z)) {
    if (-Y24 <= d && d <= Y24 && d % 2 === 0) {
      const k = Math.floor((d + 3 * Y24 + 2) / 4);
      const th = 2 * k + (((d + 3 * Y24) % 4 === 0) ? 1 : 0);
      return bk(off, k) || off >= th;
    }
    if (-Y24 + 1 <= d && d <= Y24 - 1 && odd(d)) return bk(off, Math.floor((d + 3 * Y24 + 1) / 4));
    if (d === Y24 + 1) return bY;
    return bY || band || tail;
  }
  if (d === -Y24) return false;
  if (-Y24 + 1 <= d && d <= Y24 - 1 && odd(d)) { const k = Math.floor((d + 3 * Y24 - 1) / 4); return bk(off, k) || off >= 2 * k + 1; }
  if (-Y24 + 2 <= d && d <= Y24 && d % 2 === 0) return bk(off, Math.floor((d + 3 * Y24 + 1) / 4));
  return bY || band || tail;
}
function cand24(z, x, R) {
  if (R <= 0) return 0;
  if (inT24(z, x, R)) return 2;
  if (inP24(z, x, R)) return 1;
  return 0;
}

// ---------- cand25: odd-y body Y=25 (this item) ----------
const Y = 25;
function inT25(z, x, R) {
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
function inP25(z, x, R) {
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
function cand25(z, x, R) {
  if (R <= 0) return 0;
  if (inT25(z, x, R)) return 2;
  if (inP25(z, x, R)) return 1;
  return 0;
}

// ---------- option set (recursion identity) ----------
// A: lower token x-1 (x==25 confluences to cand24(z,25,R-1) via sort(24,25))
// B: upper token 25 -> 24, i.e. the y=24 family at x: cand24(z,x,R-1)
// C: z-1 with xor
function opts25(z, x, R) {
  const A = (x === 25) ? cand24(z, 25, R - 1) : cand25(z, x - 1, R - 1);
  const out = [A, cand24(z, x, R - 1)];
  if (z >= 1) out.push(1 ^ cand25(z - 1, x, R - 1));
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
  // box1: z=0..14, x=25..40, R<=x+z+50 (engine + identity + tail)
  {
    const H = makeEngine(41, 26, 20, 106);
    let n = 0, eBad = 0, iBad = 0, tailN = 0, tailBad = 0;
    for (let z = 0; z <= 14; z++) for (let x = 25; x <= 40; x++) {
      const Rmax = x + z + 50;
      for (let R = 0; R <= Rmax; R++) {
        n++;
        const cv = cand25(z, x, R);
        if (H(x, 25, z, R) !== cv) eBad++;
        if (R >= 1 && mexOf(opts25(z, x, R)) !== cv) iBad++;
        if (R >= x + z + Y + 1) { tailN++; if (cv !== (x + Y) % 2) tailBad++; }
      }
    }
    res.box1 = { points: n, engine_bad: eBad, identity_bad: iBad, tail_points: tailN, tail_bad: tailBad };
  }
  // box2: z=15..30, x=25..46, R<=x+z+40 (engine only)
  {
    const H = makeEngine(47, 26, 34, 122);
    let n = 0, bad = 0;
    for (let z = 15; z <= 30; z++) for (let x = 25; x <= 46; x++) {
      const Rmax = x + z + 40;
      for (let R = 0; R <= Rmax; R++) { n++; if (H(x, 25, z, R) !== cand25(z, x, R)) bad++; }
    }
    res.box2 = { points: n, bad: bad };
  }
  // box3: z=50..61, x=25..35, R<=x+z+30 (engine + merge single_token)
  {
    const H = makeEngine(61, 26, 64, 130);
    let n = 0, bad = 0, mg = 0, mgBad = 0;
    for (let z = 50; z <= 61; z++) for (let x = 25; x <= 35; x++) {
      const Rmax = x + z + 30;
      for (let R = 0; R <= Rmax; R++) {
        n++;
        const cv = cand25(z, x, R);
        if (H(x, 25, z, R) !== cv) bad++;
        if (x <= z - Y - 1) { mg++; if (H(x + Y, 0, z, R) !== cv) mgBad++; }
      }
    }
    res.box3 = { points: n, bad: bad, merge_points: mg, merge_bad: mgBad };
  }
  // far LCG seed 20261234 (4 modes)
  {
    const H = makeEngine(52, 26, 64, 152);
    let seed = 20261234;
    const nxt = (mod) => { seed = (seed * 1103515245 + 12345) % 2147483648; return seed % mod; };
    let n = 0, bad = 0, skipped = 0, tailN = 0, tailBad = 0;
    for (let i = 0; i < 10000; i++) {
      const mode = i % 4;
      const z = nxt(61);
      const x = 25 + nxt(27);
      let R;
      if (mode === 0) R = 1 + nxt(x + z + 26);
      else if (mode === 1) R = x + z + 26 + (nxt(7) - 3);
      else if (mode === 2) R = 1 + nxt(150);
      else R = x + z + 26 + nxt(50);
      if (R > 150) { skipped++; continue; }
      n++;
      const cv = cand25(z, x, R);
      if (H(x, 25, z, R) !== cv) bad++;
      if (R >= x + z + Y + 1) { tailN++; if (cv !== (x + Y) % 2) tailBad++; }
    }
    res.far_lcg = { seed: 20261234, points: n, bad: bad, skipped_R_gt_150: skipped, tail_points: tailN, tail_bad: tailBad };
  }
  console.log(JSON.stringify(res, null, 2));
}
main();
