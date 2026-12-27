#!/usr/bin/env node
// K3503 addendum 4: fit-chain identity band rows d=y+1 (Theorem 6).
// Self-contained node port: descriptor-level check + real-body (makeOdd/makeEven) checks.
// NOTE: at publication time this file has NOT been run natively (lightweight env);
// the recorded numbers in output/audit.json come from the TS sandbox run.
// Usage: node verify_band_rows.js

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
// band row d = f+1 of family f (from descrFam, K3503 addendum 3)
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
// top ladder row d = f of family f (T1/T2, K3503 addendum 3, from descrFam)
function descrTop(f, zp, off, x) {
  const m = f + 3 * f; // = 4f
  if (off <= zp - 1 && par(off + zp) === 1) return 2;
  if (((f - f - 2 * (1 - zp)) % 4 + 4) % 4 === 0) {
    const op = (f + 3 * f) / 2;
    if (f + 1 <= op && op <= 2 * f && off === op) return 2;
  }
  let k, th = null, ext;
  if (zp === 1) {
    ext = par(f - f) === 0; // true
    k = m / 4; th = 2 * k + 1;
  } else {
    ext = par(f - f) === 1; // false
    k = Math.floor((m + 1) / 4);
  }
  if (bk(off, k)) return 1;
  if (ext && th !== null && off >= th) return 1;
  return 0;
}
// first beyond-band row d = f+2 (descrBeyond, K3503 addendum 4)
function descrBeyond(f, zp, off, x) {
  if (off <= zp - 1 && par(off + zp) === 1) return 2;
  if (off === 2 * f + (1 - zp)) return 2;
  if (bk(off, f)) return 1;
  const up = (par(f) === 1 && zp === 1) ? x + f - 1 : x + f;
  if (par(off) === 0 && 2 * f + 2 <= off && off <= up) return 1;
  if (zp === 1 && off >= x + f + 1) return 1;
  return 0;
}

// ---------- checks (expected values from the TS sandbox run, audit.json) ----------
// check 1: descrBeyond vs real body, f=0..14, d=f+2
function checkBeyond() {
  let points = 0, bad = 0;
  for (let f = 0; f <= 14; f++) {
    const body = bodyFor(f);
    for (let z = 0; z <= 100; z++) {
      const x = z + f + 2;
      for (let R = 0; R <= x + z + f + 60; R++) {
        points++;
        if (descrBeyond(f, z % 2, R - z, x) !== body(z, x, R)) bad++;
      }
    }
  }
  return { points, bad };
}
// check 2: band descriptor vs real body, f=1..15, d=f+1
function checkBandForm() {
  let points = 0, bad = 0;
  for (let f = 1; f <= 15; f++) {
    const body = bodyFor(f);
    for (let z = 0; z <= 80; z++) {
      const x = z + f + 1;
      for (let R = 0; R <= x + z + f + 60; R++) {
        points++;
        if (descrBand(f, z % 2, R - z, x) !== body(z, x, R)) bad++;
      }
    }
  }
  return { points, bad };
}
// check 3: band-row identity, descriptor level, y=1..40
function checkBandIdentityDescr() {
  let points = 0, bad = 0;
  for (let y = 1; y <= 40; y++) {
    for (const zp of [0, 1]) {
      for (const z0 of [0, 1, 30, 31, 60, 61, 100, 101]) {
        let z = z0;
        if (par(z) !== zp) z += 1;
        const x = z + y + 1;
        for (let off = 1 - z; off <= x + y + 60; off++) {
          points++;
          const body = descrBand(y, zp, off, x);
          const A = descrTop(y, zp, off - 1, x - 1);
          const B = descrBeyond(y - 1, zp, off - 1, x);
          const C = (z >= 1) ? (1 ^ descrBeyond(y, 1 - zp, off, x)) : null;
          if (mexOf([A, B, C]) !== body) bad++;
        }
      }
    }
  }
  return { points, bad };
}
// check 4: band-row identity, end-to-end with real bodies, y=1..25
function checkBandIdentityReal() {
  let points = 0, bad = 0;
  for (let y = 1; y <= 25; y++) {
    const body = bodyFor(y), prev = bodyFor(y - 1);
    const d = y + 1;
    for (let z = 0; z <= 60; z++) {
      const x = z + d;
      for (let R = 1; R <= x + z + y + 60; R++) {
        points++;
        const A = body(z, x - 1, R - 1);
        const B = prev(z, x, R - 1);
        const opts = [A, B];
        if (z >= 1) opts.push(1 ^ body(z - 1, x, R - 1));
        if (mexOf(opts) !== body(z, x, R)) bad++;
      }
    }
  }
  return { points, bad };
}

const EXPECTED = {
  beyond_form_vs_body: { points: 268155, bad: 0 },
  band_form_vs_body: { points: 191970, bad: 0 },
  band_identity_descriptor: { points: 127360, bad: 0 },
  band_identity_real: { points: 224175, bad: 0 },
};

const results = {
  beyond_form_vs_body: checkBeyond(),
  band_form_vs_body: checkBandForm(),
  band_identity_descriptor: checkBandIdentityDescr(),
  band_identity_real: checkBandIdentityReal(),
};

let ok = true;
for (const k of Object.keys(EXPECTED)) {
  const exp = EXPECTED[k], got = results[k];
  const pass = exp.points === got.points && exp.bad === got.bad && got.bad === 0;
  ok = ok && pass;
  console.log(k + ': points=' + got.points + ' bad=' + got.bad +
    ' expected(points=' + exp.points + ', bad=' + exp.bad + ') ' + (pass ? 'PASS' : 'FAIL'));
}
console.log(ok ? 'ALL PASS' : 'FAIL');
process.exit(ok ? 0 : 1);
