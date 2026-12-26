#!/usr/bin/env node
// verify_all_y_census.js - all-y body census verifier (K3501/K3502 supporting battery)
// Originating session: 2026-12-26 fastlane, TS sandbox (lightweight env, chunked execution).
// This file is the single-file node port of the same logic; native re-run is expected to
// reproduce all counts deterministically (no randomness except the fixed LCG seeds below).
// Bodies: Y-parametric generalization of published cand25.js (odd-y body, K3488) and
// cand26.js (even-y body, K3489). Engine: identical to makeEngine in cand26.js.
// Positive controls: y=26 box1 (published K3489 spec) and y=27 box1 (published K3490
// prediction-test spec) must reproduce 20,475 / 19,215 points with 0 bad.
'use strict';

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

// ---------- raw engine (identical to published cand26.js makeEngine) ----------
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

function mexArr(arr) {
  const s0 = [false, false, false, false, false];
  for (let i = 0; i < arr.length; i++) s0[arr[i]] = true;
  let m = 0; while (s0[m]) m++; return m;
}

// fit-chain identity: options of family y at (z,x,R)
// A: x-1 within family y (confluence to family y-1 at x==y), B: family y-1, C: 1 ^ family y at z-1
function identityBad(body, prev, y, z, x, R) {
  const cv = body(z, x, R);
  const A = (x === y) ? prev(z, y, R - 1) : body(z, x - 1, R - 1);
  const opts = [A, prev(z, x, R - 1)];
  if (z >= 1) opts.push(1 ^ body(z - 1, x, R - 1));
  return mexArr(opts) === cv ? 0 : 1;
}

function main() {
  const res = { validation: {}, engine_census: {}, y1_engine_base: {}, y1_identity: {}, identity_v2: {}, deep_boxes: {}, large_y_samples: {}, random_sweep: {} };

  // positive control 1: y=26 box1 (published K3489 spec)
  {
    const Y = 26; const body = makeEven(Y), prev = makeOdd(Y - 1);
    const H = makeEngine(41, 27, 20, 108);
    let n = 0, eBad = 0, iBad = 0, tailN = 0, tailBad = 0;
    for (let z = 0; z <= 14; z++) for (let x = Y; x <= 40; x++) {
      const Rmax = x + z + 50;
      for (let R = 0; R <= Rmax; R++) {
        n++;
        const cv = body(z, x, R);
        if (H(x, Y, z, R) !== cv) eBad++;
        if (R >= 1 && identityBad(body, prev, Y, z, x, R) === 1) iBad++;
        if (R >= x + z + Y + 1) { tailN++; if (cv !== (x + Y) % 2) tailBad++; }
      }
    }
    res.validation.y26_box1 = { points: n, engine_bad: eBad, identity_bad: iBad, tail_points: tailN, tail_bad: tailBad };
  }
  // positive control 2: y=27 box1 (published K3490 prediction-test spec)
  {
    const Y = 27; const body = makeOdd(Y), prev = makeEven(Y - 1);
    const H = makeEngine(41, 28, 20, 108);
    let n = 0, eBad = 0, iBad = 0, tailN = 0, tailBad = 0;
    for (let z = 0; z <= 14; z++) for (let x = Y; x <= 40; x++) {
      const Rmax = x + z + 50;
      for (let R = 0; R <= Rmax; R++) {
        n++;
        const cv = body(z, x, R);
        if (H(x, Y, z, R) !== cv) eBad++;
        if (R >= 1 && identityBad(body, prev, Y, z, x, R) === 1) iBad++;
        if (R >= x + z + Y + 1) { tailN++; if (cv !== (x + Y) % 2) tailBad++; }
      }
    }
    res.validation.y27_box1 = { points: n, engine_bad: eBad, identity_bad: iBad, tail_points: tailN, tail_bad: tailBad };
  }

  // engine census y=1..24 (boxA + boxB) with tail rule check
  for (let y = 1; y <= 24; y++) {
    const body = bodyFor(y);
    const xmaxA = y + 14, xmaxB = y + 20;
    const H = makeEngine(xmaxB + 1, y + 1, 33, y + 84);
    let n = 0, bad = 0, tailN = 0, tailBad = 0;
    for (let z = 0; z <= 14; z++) for (let x = y; x <= xmaxA; x++) {
      const Rmax = x + z + 40;
      for (let R = 0; R <= Rmax; R++) {
        n++;
        const cv = body(z, x, R);
        if (H(x, y, z, R) !== cv) bad++;
        if (R >= x + z + y + 1) { tailN++; if (cv !== (x + y) % 2) tailBad++; }
      }
    }
    for (let z = 15; z <= 30; z++) for (let x = y; x <= xmaxB; x++) {
      const Rmax = x + z + 30;
      for (let R = 0; R <= Rmax; R++) {
        n++;
        const cv = body(z, x, R);
        if (H(x, y, z, R) !== cv) bad++;
        if (R >= x + z + y + 1) { tailN++; if (cv !== (x + y) % 2) tailBad++; }
      }
    }
    res.engine_census['y' + y] = { points: n, engine_bad: bad, tail_points: tailN, tail_bad: tailBad };
  }

  // y=1 engine base on the chain domain (z<=40, x<=45, R<=x+z+60)
  {
    const body = bodyFor(1);
    const H = makeEngine(46, 2, 43, 147);
    let n = 0, bad = 0;
    for (let z = 0; z <= 40; z++) for (let x = 1; x <= 45; x++) {
      const Rmax = x + z + 60;
      for (let R = 0; R <= Rmax; R++) { n++; if (H(x, 1, z, R) !== body(z, x, R)) bad++; }
    }
    res.y1_engine_base = { points: n, bad: bad };
  }

  // y=1 identity with engine-provided single-token B child (z<=40, x=1..41, R<=x+z+60)
  {
    const body = bodyFor(1);
    const H = makeEngine(44, 1, 44, 145);
    let n = 0, bad = 0;
    for (let z = 0; z <= 40; z++) for (let x = 1; x <= 41; x++) {
      const Rmax = x + z + 60;
      for (let R = 1; R <= Rmax; R++) {
        n++;
        const cv = body(z, x, R);
        const A = (x === 1) ? H(1, 0, z + 1, R - 1) : body(z, x - 1, R - 1);
        const opts = [A, H(x, 0, z + 1, R - 1)];
        if (z >= 1) opts.push(1 ^ body(z - 1, x, R - 1));
        if (mexArr(opts) !== cv) bad++;
      }
    }
    res.y1_identity = { points: n, bad: bad };
  }

  // identity v2: y=2..60, z=0..40, x=y..y+42, R=1..x+z+60 (per-y points = 1763y+178063)
  {
    let total = 0, totalBad = 0;
    for (let y = 2; y <= 60; y++) {
      const body = bodyFor(y), prev = bodyFor(y - 1);
      let n = 0, bad = 0;
      for (let z = 0; z <= 40; z++) for (let x = y; x <= y + 42; x++) {
        const Rmax = x + z + 60;
        for (let R = 1; R <= Rmax; R++) { n++; bad += identityBad(body, prev, y, z, x, R); }
      }
      total += n; totalBad += bad;
      res.identity_v2['y' + y] = { points: n, bad: bad };
    }
    res.identity_v2.total = { points: total, bad: totalBad };
  }

  // deep boxes: y in {3,25,40,60}, z=0..80, x=y..y+80, R=1..x+z+100
  for (const y of [3, 25, 40, 60]) {
    const body = bodyFor(y), prev = bodyFor(y - 1);
    let n = 0, bad = 0;
    for (let z = 0; z <= 80; z++) for (let x = y; x <= y + 80; x++) {
      const Rmax = x + z + 100;
      for (let R = 1; R <= Rmax; R++) { n++; bad += identityBad(body, prev, y, z, x, R); }
    }
    res.deep_boxes['y' + y] = { points: n, bad: bad };
  }

  // large-y sampled identity (LCG seed 20261227, 20k samples each) then random sweep y in [2,200]
  {
    let seed = 20261227;
    const nxt = (mod) => { seed = (seed * 1103515245 + 12345) % 2147483648; return seed % mod; };
    for (const y of [100, 200, 500, 1000, 5000, 10000]) {
      const body = bodyFor(y), prev = bodyFor(y - 1);
      let n = 0, bad = 0;
      for (let i = 0; i < 20000; i++) {
        const z = nxt(201);
        const x = y + nxt(201);
        const mode = i % 4;
        let R;
        if (mode === 0) R = 1 + nxt(x + z + 300);
        else if (mode === 1) R = x + z + y + 1 + nxt(50) - 25;
        else if (mode === 2) R = 1 + nxt(2 * y + 100);
        else R = z + 1 + nxt(4 * y);
        if (R < 1) R = 1;
        n++; bad += identityBad(body, prev, y, z, x, R);
      }
      res.large_y_samples['y' + y] = { points: n, bad: bad };
    }
    let n = 0, bad = 0;
    for (let i = 0; i < 50000; i++) {
      const y = 2 + nxt(199);
      const z = nxt(151);
      const x = y + nxt(151);
      const mode = i % 4;
      let R;
      if (mode === 0) R = 1 + nxt(x + z + 250);
      else if (mode === 1) R = x + z + y + 1 + nxt(30) - 15;
      else if (mode === 2) R = 1 + nxt(2 * y + 80);
      else R = z + 1 + nxt(3 * y);
      if (R < 1) R = 1;
      n++; bad += identityBad(bodyFor(y), bodyFor(y - 1), y, z, x, R);
    }
    res.random_sweep = { points: n, bad: bad };
  }

  // expected values from the originating sandbox session (audit.json)
  const exp = {
    y26_box1: [20475, 0, 0, 5400, 0],
    y27_box1: [19215, 0, 0, 4830, 0],
    y1_engine_base: [191880, 0],
    y1_identity: [169781, 0],
    identity_total: [13730244, 0],
    deep_y3: [1200663, 0], deep_y25: [1345005, 0], deep_y40: [1443420, 0], deep_y60: [1574640, 0],
    sweep: [50000, 0]
  };
  const got = {
    y26_box1: [res.validation.y26_box1.points, res.validation.y26_box1.engine_bad, res.validation.y26_box1.identity_bad, res.validation.y26_box1.tail_points, res.validation.y26_box1.tail_bad],
    y27_box1: [res.validation.y27_box1.points, res.validation.y27_box1.engine_bad, res.validation.y27_box1.identity_bad, res.validation.y27_box1.tail_points, res.validation.y27_box1.tail_bad],
    y1_engine_base: [res.y1_engine_base.points, res.y1_engine_base.bad],
    y1_identity: [res.y1_identity.points, res.y1_identity.bad],
    identity_total: [res.identity_v2.total.points, res.identity_v2.total.bad],
    deep_y3: [res.deep_boxes.y3.points, res.deep_boxes.y3.bad],
    deep_y25: [res.deep_boxes.y25.points, res.deep_boxes.y25.bad],
    deep_y40: [res.deep_boxes.y40.points, res.deep_boxes.y40.bad],
    deep_y60: [res.deep_boxes.y60.points, res.deep_boxes.y60.bad],
    sweep: [res.random_sweep.points, res.random_sweep.bad]
  };
  let allMatch = true;
  const match = {};
  for (const k of Object.keys(exp)) { match[k] = JSON.stringify(exp[k]) === JSON.stringify(got[k]); if (!match[k]) allMatch = false; }
  let censusTotal = 0, censusBad = 0, tailTotal = 0, tailBad = 0;
  for (let y = 1; y <= 24; y++) { censusTotal += res.engine_census['y' + y].points; censusBad += res.engine_census['y' + y].engine_bad; tailTotal += res.engine_census['y' + y].tail_points; tailBad += res.engine_census['y' + y].tail_bad; }
  match.engine_census_total = (censusTotal === 977364 && censusBad === 0);
  match.engine_census_tail = (tailTotal === 289620 && tailBad === 0);
  if (!match.engine_census_total || !match.engine_census_tail) allMatch = false;
  let sampleTotal = 0, sampleBad = 0;
  for (const y of [100, 200, 500, 1000, 5000, 10000]) { sampleTotal += res.large_y_samples['y' + y].points; sampleBad += res.large_y_samples['y' + y].bad; }
  match.large_y_samples = (sampleTotal === 120000 && sampleBad === 0);
  if (!match.large_y_samples) allMatch = false;
  console.log(JSON.stringify({ results: res, expected_match: match, ALL_MATCH: allMatch }, null, 1));
}
main();
