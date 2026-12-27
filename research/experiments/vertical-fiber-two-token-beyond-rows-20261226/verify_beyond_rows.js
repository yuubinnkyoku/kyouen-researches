#!/usr/bin/env node
// K3503 addendum 5: fit-chain identity beyond rows d>=y+2 (Theorem 7).
// Self-contained node port: descrBeyondGen (universal beyond closed form) checks.
// NOTE: at publication time this file has NOT been run natively (lightweight env);
// the recorded numbers in output/audit.json come from the TS sandbox run.
// Usage: node verify_beyond_rows.js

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
// check 1: descrBeyondGen vs real bodies, all d >= f+2 (universality)
function checkForm() {
  let points = 0, bad = 0;
  for (let f = 0; f <= 16; f++) {
    const body = bodyFor(f);
    for (let d = f + 2; d <= f + 14; d++) {
      for (let z = 0; z <= 60; z++) {
        const x = z + d;
        for (let R = 0; R <= x + z + f + 60; R++) {
          points++;
          if (descrBeyondGen(f, z % 2, R - z, x) !== body(z, x, R)) bad++;
        }
      }
    }
  }
  return { points, bad };
}
// check 2: beyond-row identity, descriptor level, y=1..25, d=y+2..y+12
function checkIdentityDescr() {
  let points = 0, bad = 0;
  for (let y = 1; y <= 25; y++) {
    for (let d = y + 2; d <= y + 12; d++) {
      for (const zp of [0, 1]) {
        for (const z0 of [0, 1, 10, 11, 30, 31, 60, 61, 100, 101]) {
          let z = z0; if (par(z) !== zp) z += 1;
          const x = z + d;
          for (let off = 1 - z; off <= x + y + 60; off++) {
            points++;
            const row = descrBeyondGen(y, zp, off, x);
            const A = (d === y + 2)
              ? descrBand(y, zp, off - 1, x - 1)
              : descrBeyondGen(y, zp, off - 1, x - 1);
            const B = descrBeyondGen(y - 1, zp, off - 1, x);
            const C = (z >= 1) ? (1 ^ descrBeyondGen(y, 1 - zp, off, x)) : null;
            if (mexOf([A, B, C]) !== row) bad++;
          }
        }
      }
    }
  }
  return { points, bad };
}
// check 3: beyond-row identity, end-to-end with real bodies, y=1..12, d=y+2..y+6
function checkIdentityReal() {
  let points = 0, bad = 0;
  for (let y = 1; y <= 12; y++) {
    const body = bodyFor(y), prev = bodyFor(y - 1);
    for (let d = y + 2; d <= y + 6; d++) {
      for (let z = 0; z <= 40; z++) {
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
  }
  return { points, bad };
}
// check 4: R'=0 lemma for descrBeyondGen
function checkR0() {
  let points = 0, bad = 0;
  for (let f = 0; f <= 10; f++) {
    for (const zp of [0, 1]) {
      for (let z = zp; z <= 41; z += 2) {
        points++;
        if (descrBeyondGen(f, zp, -z, z + f + 2) !== 0) bad++;
      }
    }
  }
  return { points, bad };
}

const EXPECTED = {
  beyond_form_vs_body: { points: 1954745, bad: 0 },
  beyond_identity_descriptor: { points: 962500, bad: 0 },
  beyond_identity_real: { points: 287820, bad: 0 },
  r0_lemma: { points: 462, bad: 0 },
};

const results = {
  beyond_form_vs_body: checkForm(),
  beyond_identity_descriptor: checkIdentityDescr(),
  beyond_identity_real: checkIdentityReal(),
  r0_lemma: checkR0(),
};

let ok = true;
for (const kk of Object.keys(EXPECTED)) {
  const exp = EXPECTED[kk], got = results[kk];
  const pass = exp.points === got.points && exp.bad === got.bad && got.bad === 0;
  ok = ok && pass;
  console.log(kk + ': points=' + got.points + ' bad=' + got.bad +
    ' expected(points=' + exp.points + ', bad=' + exp.bad + ') ' + (pass ? 'PASS' : 'FAIL'));
}
console.log(ok ? 'ALL PASS' : 'FAIL');
process.exit(ok ? 0 : 1);
