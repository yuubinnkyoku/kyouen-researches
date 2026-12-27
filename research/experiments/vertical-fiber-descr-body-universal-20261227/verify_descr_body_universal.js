#!/usr/bin/env node
// verify_descr_body_universal.js - descrFam=body universal machine audit (K3507)
// Native node verifier. All definitions below are verbatim slices of the published
// repo verifiers: par/mexOf and descrFam/descrChildren (verify_family1_bridge.js,
// carrying them verbatim from verify_ladder_rows.js), bk/odd/qOdd/makeOdd/makeEven/
// bodyFor/makeEngine (verify_all_y_census.js; bodies identical to
// verify_identity_cases.js, engine identical to the published cand26.js makeEngine).
// Checks (deterministic; expected values fixed from the recorded audit run):
//   U1: descrFam(f,par(z),d,R-z,x) === bodyFor(f)(z,x,R), dense sweep, f=1..60,
//       all rows d in [-f,f+1], z = zmin..zmin+13 (zmin = max(0,1-d)), R = 0..x+z+60.
//   U2: sparse wide sweep, f=1..60, all rows, z = zmin+7i (i=0..40), R step 5 to x+z+80.
//   U3: raw-engine end-to-end, f=2..10, all rows, z = max(0,f-d)..+10, R = 0..x+z+50:
//       engine vs descrFam and engine vs bodyFor (x >= f domain).
//   U4: pin-range lemma arithmetic check, f=1..200, both zp.
//   U5: large-f sampled sweep, f in {100,200,500,1000,2000,5000,10000}, all rows, sparse z/R.
'use strict';

// ---------- helpers (verbatim, verify_family1_bridge.js) ----------
const par = (n) => ((n % 2) + 2) % 2;
const mexOf = (vals) => {
  const s = new Set(vals.filter((v) => v !== null));
  let m = 0;
  while (s.has(m)) m++;
  return m; // set semantics: mex{0,0,0}=1
};

// ---------- unified row descriptor (verbatim, verify_family1_bridge.js <- verify_ladder_rows.js) ----------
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

// ---------- bodies + engine (verbatim, verify_all_y_census.js) ----------
function qOdd(k) { return (k % 2 === 1) ? k : k - 1; }
function odd(n) { return n % 2 !== 0; }
function bk(off, k) { return 1 <= off && off <= 2 * k - 1 && odd(off); }

// ---------- odd-y body (cand21/23/25 lineage), Y-parametric ----------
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

// ---------- even-y body (cand22/24/26 lineage), Y-parametric ----------
// (published d-range restrictions kept; vacuous for even Y per K3492)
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

// ---------- checks (expected values fixed from the recorded audit run) ----------
const EXPECTED = {
  U1: { points: 5054420, bad: 0 },
  U2: { points: 33601530, bad: 0 },
  U3: { points: 103323, descr_bad: 0, body_bad: 0 },
  U4: { cases: 400, bad: 0 },
  U5: { points: 157640721, bad: 0 },
  U6: { points: 169245, bad: 0 },
};
const results = {};
let bad = 0, pts = 0;

// U1: dense sweep descrFam vs bodyFor, f=1..60, all rows d in [-f, f+1]
{
  let n = 0, b = 0;
  for (let f = 1; f <= 60; f++) {
    const body = bodyFor(f);
    for (let d = -f; d <= f + 1; d++) {
      const zmin = Math.max(0, 1 - d);
      for (let i = 0; i <= 13; i++) {
        const z = zmin + i, x = z + d;
        const Rmax = x + z + 60;
        for (let R = 0; R <= Rmax; R++) {
          n++;
          const D = descrFam(f, par(z), d, R - z, x);
          const B = body(z, x, R);
          if (D !== B) { if (b < 5) console.log("U1 DIFF", f, d, z, R, D, B); b++; }
        }
      }
    }
  }
  results.U1 = { points: n, bad: b };
  console.log("U1", n, "bad", b);
}

// U2: sparse wide sweep, f=1..100
{
  let n = 0, b = 0;
  for (let f = 1; f <= 100; f++) {
    const body = bodyFor(f);
    for (let d = -f; d <= f + 1; d++) {
      const zmin = Math.max(0, 1 - d);
      for (let i = 0; i <= 40; i++) {
        const z = zmin + 7 * i, x = z + d;
        const Rmax = x + z + 80;
        for (let R = 0; R <= Rmax; R += 5) {
          n++;
          const D = descrFam(f, par(z), d, R - z, x);
          const B = body(z, x, R);
          if (D !== B) { if (b < 5) console.log("U2 DIFF", f, d, z, R, D, B); b++; }
        }
      }
    }
  }
  results.U2 = { points: n, bad: b };
  console.log("U2", n, "bad", b);
}

// U3: raw-engine end-to-end, f=2..10, all rows, x >= f domain
{
  let n = 0, bD = 0, bB = 0;
  for (let f = 2; f <= 10; f++) {
    const body = bodyFor(f);
    let zmax = 0, xmax = 0;
    for (let d = -f; d <= f + 1; d++) {
      const z0 = Math.max(0, f - d);
      zmax = Math.max(zmax, z0 + 10);
      xmax = Math.max(xmax, z0 + 10 + d);
    }
    const Rmax = xmax + zmax + 50;
    const H = makeEngine(xmax + 1, f + 1, zmax + 2, Rmax + 1);
    for (let d = -f; d <= f + 1; d++) {
      const z0 = Math.max(0, f - d);
      for (let i = 0; i <= 10; i++) {
        const z = z0 + i, x = z + d;
        for (let R = 0; R <= x + z + 50; R++) {
          n++;
          const E = H(x, f, z, R);
          const D = descrFam(f, par(z), d, R - z, x);
          const B = body(z, x, R);
          if (E !== D) { if (bD < 5) console.log("U3 descr DIFF", f, d, z, R, E, D); bD++; }
          if (E !== B) { if (bB < 5) console.log("U3 body DIFF", f, d, z, R, E, B); bB++; }
        }
      }
    }
  }
  results.U3 = { points: n, descr_bad: bD, body_bad: bB };
  console.log("U3", n, "descr_bad", bD, "body_bad", bB);
}

// U4: pin-range lemma, f=1..200, both zp
// descr gate: d ≡ f+2(1-zp) (mod 4), op=(d+3f)/2 in [f+1,2f]
// body gate: makeOdd (f odd): zp=1 (d+3f)%4===0, op in [f+1,2f]; zp=0 (d+3f)%4===2, op in [f+1,2f]
//            makeEven (f even): zp=1 (d+3f)%4===0, -f+4<=d<=f;  zp=0 (d+3f)%4===2, -f+2<=d<=f-2
{
  let n = 0, b = 0;
  const norm4 = (v) => ((v % 4) + 4) % 4;
  for (let f = 1; f <= 200; f++) {
    for (const zp of [0, 1]) {
      const descrSet = new Set(), bodySet = new Set();
      for (let d = -f - 4; d <= f + 4; d++) {
        const m = d + 3 * f;
        if (norm4(d - f - 2 * (1 - zp)) === 0) {
          const op = m / 2;
          if (Number.isInteger(op) && f + 1 <= op && op <= 2 * f) descrSet.add(d);
        }
        if (f % 2 === 1) { // makeOdd
          if (zp === 1 && norm4(m) === 0) { const op = m / 2; if (f + 1 <= op && op <= 2 * f) bodySet.add(d); }
          if (zp === 0 && norm4(m) === 2) { const op = m / 2; if (f + 1 <= op && op <= 2 * f) bodySet.add(d); }
        } else { // makeEven
          if (zp === 1 && norm4(m) === 0 && -f + 4 <= d && d <= f) bodySet.add(d);
          if (zp === 0 && norm4(m) === 2 && -f + 2 <= d && d <= f - 2) bodySet.add(d);
        }
      }
      n++;
      const same = descrSet.size === bodySet.size && [...descrSet].every((v) => bodySet.has(v));
      if (!same) { if (b < 5) console.log("U4 MISMATCH", f, zp, [...descrSet], [...bodySet]); b++; }
    }
  }
  results.U4 = { cases: n, bad: b };
  console.log("U4", n, "bad", b);
}

// U5: large-f sampled sweep
{
  let n = 0, b = 0;
  for (const f of [100, 200, 500, 1000, 2000, 5000, 10000]) {
    const body = bodyFor(f);
    for (let d = -f; d <= f + 1; d++) {
      const zmin = Math.max(0, 1 - d);
      for (let i = 0; i <= 7; i++) {
        const z = zmin + 11 * i, x = z + d;
        for (let R = 0; R <= x + z + 120; R += 7) {
          n++;
          const D = descrFam(f, par(z), d, R - z, x);
          const B = body(z, x, R);
          if (D !== B) { if (b < 5) console.log("U5 DIFF", f, d, z, R, D, B); b++; }
        }
      }
    }
  }
  results.U5 = { points: n, bad: b };
  console.log("U5", n, "bad", b);
}

// U6: descriptor-identity re-anchor on ladder rows (verbatim descrChildren), y=2..16
{
  let n = 0, b = 0;
  for (let y = 2; y <= 16; y++) {
    const body = bodyFor(y);
    for (let d = -y + 1; d <= y; d++) {
      const zmin = Math.max(0, y - d);
      for (let i = 0; i <= 8; i++) {
        const z = zmin + i, x = z + d;
        for (let R = 1; R <= x + z + 40; R++) {
          n++;
          const kids = descrChildren(y, par(z), d, R - z, x, z);
          const M = mexOf(kids);
          const B = body(z, x, R);
          if (M !== B) { if (b < 5) console.log("U6 DIFF", y, d, z, R, M, B); b++; }
        }
      }
    }
  }
  results.U6 = { points: n, bad: b };
  console.log("U6", n, "bad", b);
}

const anyBad = Object.entries(results).some(([k, v]) =>
  Object.entries(v).some(([kk, x]) => kk.endsWith("bad") && typeof x === "number" && x > 0));
const allOk = Object.entries(results).every(([k, v]) => {
  if (EXPECTED[k] === undefined) return true;
  return JSON.stringify(v) === JSON.stringify(EXPECTED[k]);
});
console.log("verify_descr_body_universal:", (!anyBad && allOk) ? "PASS" : "FAIL");
console.log(JSON.stringify(results));
process.exit(!anyBad && allOk ? 0 : 1);
