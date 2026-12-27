#!/usr/bin/env node
// K3503 addendum 6 (Theorem 8): fit-chain identity for the y=1/y=2 ladder rows
// (y=1: d=0,1; y=2: d=-1,0,1,2), descriptor-level zone analysis.
// Checks A..E with expected point counts (TS sandbox measured values, output/audit.json).
// descrFam / descrChildren are verbatim from verify_ladder_rows.js; the real bodies
// (makeOdd/makeEven) are verbatim from verify_identity_cases.js.
// NOTE: at publication time this file has NOT been run natively (lightweight env);
// the recorded numbers in output/audit.json come from the TS sandbox run.
// Usage: node verify_ladder_y12.js    (prints a JSON summary, exits 1 on any mismatch)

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

// ---------- published zone tables (12 generic + 6 confluence) ----------
const eo = (off) => par(off) === 0;
const tables = {
  '1,0,zp1': { y: 1, d: 0, zp: 1, zstart: 3, zones: [
    [(off) => eo(off) && off <= 0, [0, 0, 1], 2],
    [(off) => !eo(off) && off <= -1, [2, 2, 3], 0],
    [(off) => off === 1, [2, 2, 0], 1],
    [(off) => off >= 2, [1, 1, 1], 0] ] },
  '1,0,zp0': { y: 1, d: 0, zp: 0, zstart: 2, zones: [
    [(off) => !eo(off) && off <= -1, [0, 0, 1], 2],
    [(off) => eo(off) && off <= 0, [2, 2, 3], 0],
    [(off) => off === 1, [0, 0, 0], 1],
    [(off) => off === 2, [2, 0, 3], 1],
    [(off) => off >= 3, [0, 0, 0], 1] ] },
  '1,1,zp1': { y: 1, d: 1, zp: 1, zstart: 1, zones: [
    [(off) => eo(off) && off <= 0, [0, 0, 1], 2],
    [(off) => !eo(off) && off <= -1, [2, 2, 3], 0],
    [(off) => off === 1, [2, 2, 0], 1],
    [(off) => off === 2, [1, 0, 1], 2],
    [(off, x) => !eo(off) && 3 <= off && off <= x + 1, [0, 2, 3], 1],
    [(off, x) => eo(off) && 4 <= off && off <= x, [0, 0, 0], 1],
    [(off, x) => off >= x + 2, [0, 0, 0], 1] ] },
  '1,1,zp0': { y: 1, d: 1, zp: 0, zstart: 2, zones: [
    [(off) => !eo(off) && off <= -1, [0, 0, 1], 2],
    [(off) => eo(off) && off <= 0, [2, 2, 3], 0],
    [(off) => off === 1, [0, 0, 0], 1],
    [(off, x) => eo(off) && 2 <= off && off <= x + 1, [1, 2, 3], 0],
    [(off, x) => !eo(off) && 3 <= off && off <= x, [1, 1, 1], 0],
    [(off, x) => off >= x + 2, [1, 1, 1], 0] ] },
  '2,-1,zp1': { y: 2, d: -1, zp: 1, zstart: 5, zones: [
    [(off) => eo(off) && off <= 0, [0, 0, 1], 2],
    [(off) => !eo(off) && off <= -1, [2, 2, 3], 0],
    [(off) => off === 1, [2, 2, 0], 1],
    [(off) => off === 2, [1, 1, 1], 0],
    [(off) => off === 3, [2, 1, 3], 0],
    [(off) => off >= 4, [1, 1, 1], 0] ] },
  '2,-1,zp0': { y: 2, d: -1, zp: 0, zstart: 4, zones: [
    [(off) => !eo(off) && off <= -1, [0, 0, 1], 2],
    [(off) => eo(off) && off <= 0, [2, 2, 3], 0],
    [(off) => off === 1, [0, 0, 0], 1],
    [(off) => off === 2, [2, 2, 1], 0],
    [(off) => off >= 3, [0, 0, 0], 1] ] },
  '2,0,zp1': { y: 2, d: 0, zp: 1, zstart: 3, zones: [
    [(off) => eo(off) && off <= 0, [0, 0, 1], 2],
    [(off) => !eo(off) && off <= -1, [2, 2, 3], 0],
    [(off) => off === 1, [2, 2, 0], 1],
    [(off) => off === 2, [1, 1, 1], 0],
    [(off) => off >= 3, [0, 0, 0], 1] ] },
  '2,0,zp0': { y: 2, d: 0, zp: 0, zstart: 4, zones: [
    [(off) => !eo(off) && off <= -1, [0, 0, 1], 2],
    [(off) => eo(off) && off <= 0, [2, 2, 3], 0],
    [(off) => off === 1, [0, 0, 0], 1],
    [(off) => off === 2, [1, 1, 1], 0],
    [(off) => off === 3, [0, 1, 0], 2],
    [(off) => off >= 4, [1, 1, 1], 0] ] },
  '2,1,zp1': { y: 2, d: 1, zp: 1, zstart: 3, zones: [
    [(off) => eo(off) && off <= 0, [0, 0, 1], 2],
    [(off) => !eo(off) && off <= -1, [2, 2, 3], 0],
    [(off) => off === 1, [2, 2, 0], 1],
    [(off) => off === 2, [1, 1, 1], 0],
    [(off) => off === 3, [0, 2, 0], 1],
    [(off) => off === 4, [1, 1, 1], 0],
    [(off) => off >= 5, [1, 1, 1], 0] ] },
  '2,1,zp0': { y: 2, d: 1, zp: 0, zstart: 2, zones: [
    [(off) => !eo(off) && off <= -1, [0, 0, 1], 2],
    [(off) => eo(off) && off <= 0, [2, 2, 3], 0],
    [(off) => off === 1, [0, 0, 0], 1],
    [(off) => off === 2, [1, 1, 1], 0],
    [(off) => off === 3, [0, 0, 0], 1],
    [(off) => off === 4, [2, 0, 3], 1],
    [(off) => off >= 5, [0, 0, 0], 1] ] },
  '2,2,zp1': { y: 2, d: 2, zp: 1, zstart: 1, zones: [
    [(off) => eo(off) && off <= 0, [0, 0, 1], 2],
    [(off) => !eo(off) && off <= -1, [2, 2, 3], 0],
    [(off) => off === 1, [2, 2, 0], 1],
    [(off) => off === 2, [1, 1, 1], 0],
    [(off) => off === 3, [0, 2, 0], 1],
    [(off) => off === 4, [1, 0, 1], 2],
    [(off, x) => !eo(off) && 5 <= off && off <= x + 2, [0, 2, 3], 1],
    [(off, x) => eo(off) && 6 <= off && off <= x + 1, [0, 0, 0], 1],
    [(off, x) => off >= x + 3, [0, 0, 0], 1] ] },
  '2,2,zp0': { y: 2, d: 2, zp: 0, zstart: 2, zones: [
    [(off) => !eo(off) && off <= -1, [0, 0, 1], 2],
    [(off) => eo(off) && off <= 0, [2, 2, 3], 0],
    [(off) => off === 1, [0, 0, 0], 1],
    [(off) => off === 2, [1, 1, 1], 0],
    [(off) => off === 3, [0, 0, 0], 1],
    [(off) => off === 4, [1, 2, 3], 0],
    [(off, x) => !eo(off) && 5 <= off && off <= x + 1, [1, 1, 1], 0],
    [(off, x) => eo(off) && 6 <= off && off <= x + 2, [1, 2, 3], 0],
    [(off, x) => off >= x + 3, [1, 1, 1], 0] ] }
};
const mergeTables = {
  '1,0,z1': { y: 1, d: 0, z: 1, x: 1, zones: [
    [(off) => off === 0, [0, 0, 1], 2], [(off) => off === 1, [2, 2, 0], 1], [(off) => off >= 2, [1, 1, 1], 0] ] },
  '1,1,z0': { y: 1, d: 1, z: 0, x: 1, zones: [
    [(off) => off === 1, [0, 0, null], 1], [(off) => off === 2, [2, 2, null], 0], [(off) => off >= 3, [1, 1, null], 0] ] },
  '2,-1,z3': { y: 2, d: -1, z: 3, x: 2, zones: [
    [(off) => off === -2, [0, 0, 1], 2], [(off) => off === -1, [2, 2, 3], 0], [(off) => off === 0, [0, 0, 1], 2],
    [(off) => off === 1, [2, 2, 0], 1], [(off) => off === 2, [1, 1, 1], 0], [(off) => off === 3, [1, 1, 3], 0], [(off) => off >= 4, [1, 1, 1], 0] ] },
  '2,0,z2': { y: 2, d: 0, z: 2, x: 2, zones: [
    [(off) => off === -1, [0, 0, 1], 2], [(off) => off === 0, [2, 2, 3], 0], [(off) => off === 1, [0, 0, 0], 1],
    [(off) => off === 2, [1, 1, 1], 0], [(off) => off === 3, [1, 1, 0], 2], [(off) => off >= 4, [1, 1, 1], 0] ] },
  '2,1,z1': { y: 2, d: 1, z: 1, x: 2, zones: [
    [(off) => off === 0, [0, 0, 1], 2], [(off) => off === 1, [2, 2, 0], 1], [(off) => off === 2, [1, 1, 1], 0],
    [(off) => off === 3, [2, 2, 0], 1], [(off) => off >= 4, [1, 1, 1], 0] ] },
  '2,2,z0': { y: 2, d: 2, z: 0, x: 2, zones: [
    [(off) => off === 1, [0, 0, null], 1], [(off) => off === 2, [1, 1, null], 0], [(off) => off === 3, [0, 0, null], 1],
    [(off) => off === 4, [2, 2, null], 0], [(off) => off >= 5, [1, 1, null], 0] ] }
};

// ---------- checks ----------
const cases = [[1, 0], [1, 1], [2, -1], [2, 0], [2, 1], [2, 2]];

function checkA() {
  let points = 0, bad = 0;
  for (const [y, d] of cases) {
    const zmin = Math.max(0, y - d);
    for (let z = zmin; z <= zmin + 200; z++) {
      const zp = par(z), x = z + d;
      for (let off = 1 - z; off <= x + y + 80; off++) {
        points++;
        const row = descrFam(y, zp, d, off, x);
        const [A, B, C] = descrChildren(y, zp, d, off, x, z);
        if (mexOf([A, B, C]) !== row) bad++;
      }
    }
  }
  return { points, bad };
}

function checkB1() {
  const abRows = { 0: [0, 1], 1: [-1, 0, 1, 2], 2: [-2, -1, 0, 1, 2] };
  let points = 0, bad = 0;
  for (const f of [0, 1, 2]) for (const d of abRows[f]) for (const zp of [0, 1]) {
    for (let i = 0; i <= 30; i++) {
      const z = (zp === 1 ? 1 : 2) + 2 * i;
      for (const x of [f, f + 5, f + 11]) {
        points++;
        if (descrFam(f, zp, d, -z, x) !== 0) bad++;
      }
    }
  }
  return { points, bad };
}

function checkB2() {
  let points = 0, bad = 0;
  for (const [y, d] of cases) {
    for (let z = Math.max(1, y - d); z <= Math.max(1, y - d) + 61; z++) {
      points++;
      const x = z + d;
      if (descrFam(y, 1 - par(z), d + 1, 1 - z, x) !== 0) bad++;
    }
  }
  return { points, bad };
}

function checkC() {
  let points = 0, bad = 0;
  for (const [y, d] of cases) {
    const body = bodyFor(y), prev = bodyFor(y - 1);
    const zmin = Math.max(0, y - d);
    for (let z = zmin; z <= zmin + 80; z++) {
      const x = z + d;
      for (let R = 1; R <= x + z + y + 60; R++) {
        points++;
        const A = (x === y) ? prev(z, y, R - 1) : body(z, x - 1, R - 1);
        const B = prev(z, x, R - 1);
        const C = (z >= 1) ? (1 ^ body(z - 1, x, R - 1)) : null;
        if (mexOf([A, B, C]) !== body(z, x, R)) bad++;
      }
    }
  }
  return { points, bad };
}

function checkD() {
  const famRows = { 0: [0, 1], 1: [-1, 0, 1, 2], 2: [-2, -1, 0, 1, 2, 3] };
  let points = 0, bad = 0;
  for (const f of [0, 1, 2]) {
    const body = bodyFor(f);
    for (const d of famRows[f]) {
      const z0 = Math.max(0, f - d);
      for (let z = z0; z <= z0 + 60; z++) {
        const x = z + d;
        for (let R = 1; R <= x + z + f + 60; R++) {
          points++;
          if (descrFam(f, par(z), d, R - z, x) !== body(z, x, R)) bad++;
        }
      }
    }
  }
  return { points, bad };
}

function checkE() {
  let points = 0, bad = 0;
  for (const T of Object.values(tables)) {
    for (let z = T.zstart; z <= T.zstart + 240; z += 2) {
      const x = z + T.d;
      for (let off = 1 - z; off <= x + T.y + 60; off++) {
        points++;
        const hits = T.zones.filter(([c]) => c(off, x));
        if (hits.length !== 1) { bad++; continue; }
        const [, triple, row] = hits[0];
        const [A, B, C] = descrChildren(T.y, T.zp, T.d, off, x, z);
        if (A !== triple[0] || B !== triple[1] || C !== triple[2]) { bad++; continue; }
        if (mexOf([A, B, C]) !== row || descrFam(T.y, T.zp, T.d, off, x) !== row) bad++;
      }
    }
  }
  for (const T of Object.values(mergeTables)) {
    const zp = par(T.z);
    for (let off = 1 - T.z; off <= T.x + T.y + 60; off++) {
      points++;
      const hits = T.zones.filter(([c]) => c(off, T.x));
      if (hits.length !== 1) { bad++; continue; }
      const [, triple, row] = hits[0];
      const [A, B, C] = descrChildren(T.y, zp, T.d, off, T.x, T.z);
      if (A !== triple[0] || B !== triple[1] || C !== triple[2]) { bad++; continue; }
      if (mexOf([A, B, C]) !== row || descrFam(T.y, zp, T.d, off, T.x) !== row) bad++;
    }
  }
  return { points, bad };
}

const EXPECTED = { A: 343107, B1: 2046, B2: 372, C: 70227, D: 90768, E: 446877 };
const results = { A: checkA(), B1: checkB1(), B2: checkB2(), C: checkC(), D: checkD(), E: checkE() };
let ok = true;
for (const k of Object.keys(results)) {
  if (results[k].points !== EXPECTED[k] || results[k].bad > 0) ok = false;
}
console.log(JSON.stringify({
  check: 'K3503 addendum 6 (Theorem 8): y=1/y=2 ladder rows, descriptor-level zone analysis',
  EXPECTED, results, ok,
  notes: [
    'mex uses set semantics (mex{0,0,0}=1); C is null at z=0 (confluence cases (1,1)/(2,2) only)',
    'zone tables check: every point falls in exactly one zone, stated {A,B,C} matches descrChildren, mex=Row=descrFam',
    'with Theorem 8 the fit-chain identity is proved at descriptor level for ALL y>=1, all rows, all R>=1',
    '11x11 UNKNOWN, verdicts not consumed, adoption-pending',
    'this node port was NOT run natively at publication time (lightweight env); expected values from the TS sandbox run (output/audit.json)'
  ]
}, null, 2));
process.exit(ok ? 0 : 1);
