#!/usr/bin/env node
// sumpack_universal3.js — universal constructive engine (round18 follow-up).
//
// Upgrades K1849 (semi-universal, b,m <= 182) to ALL 1 <= b <= m by replacing
// the randomized-search regime-3 bases (L5, b <= 60) with a PARAMETRIC
// construction of bases (b, 3b+2) for every b >= 1:
//
//   Theorem (parametric base). For every b >= 1 there is a packing for
//   (b, 3b+2) with N = 6b whose pair sums are exactly [1, 6b+1] minus one value:
//     P2(b): missing 2 (odd b),  P5(b): missing 5 (even b).
//   Proof (induction, pure set algebra):
//     P2(1) = [[0,1,3],[2,3,4]]  (sums {1,3,4} u {5,6,7} = [1,7] \ {2}).
//     shift3: points +3  =>  sums +6, points stay in [0, 3b+1].
//     P5(b) = shift3(P2(b-1)) + rows [0,1,2],[1,3,5]
//        filler sums {1,2,3} u {4,6,8}; shifted sums [7,6b+1]\{8};
//        union = [1,6b+1] \ {5}.          (b even, b >= 2)
//     P2(b) = shift3(P5(b-1)) + rows [0,1,3],[0,5,6]
//        filler sums {1,3,4} u {5,6,11}; shifted sums [7,6b+1]\{11};
//        union = [1,6b+1] \ {2}.          (b odd, b >= 3)
//   Corroboration: sumpack_r3param.js verifies b=1..500 (JS) and
//   sumpack_r3param_verify.py re-verifies independently (Python).
//
// With bases for all b, the K1849 moves L1-L4 cover every cell:
//   L1 regime 1 (m <= b+1): explicit, all m.
//   L2 regime 3 (m >= 3b+2): base verbatim (sums <= 6b+1 <= 2m-3).
//   L3 regime 2 bases (m in {3b-1, 3b, 3b+1}): from base(b-1).
//   L4 regime 2 (b+2 <= m <= 3b-2): b-induction.
//
// Modes:
//   node sumpack_universal3.js sweep M_MAX [B_MAX]   (default B_MAX = M_MAX)
//   node sumpack_universal3.js cell B M             (single cell)
//   node sumpack_universal3.js bases B_MAX           (dump bases JSON b=0..B_MAX)
"use strict";

function pairSums(row) {
  const s = [];
  for (let i = 0; i < row.length; i++)
    for (let j = i + 1; j < row.length; j++) s.push(row[i] + row[j]);
  return s;
}

// ---- parametric regime-3 base (iterative; no recursion depth issues) ----
const baseCache = new Map(); // b -> rows
function paramBase(b) {
  if (b === 0) return [];
  if (baseCache.has(b)) return baseCache.get(b);
  // build up from the largest cached b below
  let start = 0;
  for (let k = b - 1; k >= 0; k--) { if (baseCache.has(k)) { start = k; break; } }
  let rows = baseCache.get(start) || (start === 1 ? [[0, 1, 3], [2, 3, 4]] : undefined);
  if (start === 0) rows = [];
  const CACHE_CAP = 400; // do not retain every intermediate base for huge b
  for (let bi = start + 1; bi <= b; bi++) {
    if (bi === 1) rows = [[0, 1, 3], [2, 3, 4]];
    else {
      const shifted = rows.map((r) => r.map((z) => z + 3));
      rows = bi % 2 === 0
        ? shifted.concat([[0, 1, 2], [1, 3, 5]])
        : shifted.concat([[0, 1, 3], [0, 5, 6]]);
    }
    if (bi === b || bi <= CACHE_CAP) baseCache.set(bi, rows);
  }
  return rows;
}
function baseMissing(b) { return b % 2 === 1 ? 2 : 5; }

// ---- budget + independent verifier (same checks as sumpack_construct.js) ----
function budgetOf(b, m) {
  if (m <= b + 1) return 2 * b + 2 * m - 3;
  if (m <= 3 * b + 1) return m + 3 * b - 2;
  return 6 * b;
}
function verifyFull(b, m, N, rows) {
  const slots = 2 * m - 3;
  if (rows.length > 2 * b) return "too-many-rows";
  const seen = new Set();
  let pts = 0;
  for (const r of rows) {
    if (r.length < 1 || r.length > 3) return "row-size";
    pts += r.length;
    for (const z of r) if (!Number.isInteger(z) || z < 0 || z > m - 1) return "point-range";
    for (const s of pairSums(r)) {
      if (s < 1 || s > slots) return "sum-range";
      if (seen.has(s)) return "sum-dup";
      seen.add(s);
    }
  }
  if (pts !== N) return "point-count";
  return "OK";
}

// ---- moves L1-L4 (identical semantics to sumpack_construct.js) ----
function skipOf(m, rows) {
  const used = new Set();
  for (const r of rows) for (const s of pairSums(r)) used.add(s);
  const skips = [];
  for (let v = 1; v <= 2 * m - 3; v++) if (!used.has(v)) skips.push(v);
  return skips;
}
function pairFor(sum, m) {
  // a pair {x,y} with x+y=sum, 0<=x<y<=m-1
  let x = Math.max(0, sum - (m - 1));
  let y = sum - x;
  while (x < y && y > m - 1) { x++; y = sum - x; }
  if (x >= y) { x = Math.floor(sum / 2); if (x === sum - x) x--; y = sum - x; } // fallback: shouldn't happen
  if (x + y !== sum || x < 0 || y > m - 1 || x >= y) throw new Error("pairFor failed sum=" + sum + " m=" + m);
  return [x, y];
}

const cache = new Map();
function construct(b, m) {
  const key = b + "," + m;
  if (cache.has(key)) return cache.get(key);
  let rows, profile, how, source;
  if (m <= b + 1) {
    rows = [];
    for (let s = 1; s <= m - 1; s++) rows.push([0, s]);
    for (let a = 1; a <= m - 2; a++) rows.push([a, m - 1]);
    const k1 = 2 * b - (2 * m - 3);
    for (let i = 0; i < k1; i++) rows.push([0]);
    profile = "R1"; how = "L1-R1-explicit"; source = null;
  } else if (m >= 3 * b + 2) {
    rows = paramBase(b).map((r) => r.slice());
    profile = "R3"; how = "L2-R3-embed"; source = [b, 3 * b + 2];
  } else if (m === 3 * b - 1) {
    const src = paramBase(b - 1);
    const w = skipOf(3 * (b - 1) + 2, src)[0];
    rows = src.map((r) => r.slice());
    rows.push(pairFor(w, m)); rows.push([0]);
    profile = "A"; how = "L3-base-3b-1"; source = [b - 1, 3 * b - 1];
  } else if (m === 3 * b) {
    const src = paramBase(b - 1);
    const unc = skipOf(3 * (b - 1) + 2, src).concat([2 * m - 4, 2 * m - 3]);
    rows = src.map((r) => r.slice());
    rows.push(pairFor(unc[0], m)); rows.push(pairFor(unc[1], m));
    profile = "B"; how = "L3-base-3b"; source = [b - 1, 3 * b];
  } else if (m === 3 * b + 1) {
    const src = paramBase(b - 1);
    rows = src.map((r) => r.slice());
    rows.push([3 * b - 3, 3 * b - 1, 3 * b]);
    rows.push([3 * b - 2, 3 * b]);
    profile = "B"; how = "L3-base-3b+1"; source = [b - 1, 3 * b - 1];
  } else {
    const src = construct(b - 1, m);
    if (src.profile === "A" || src.profile === "R1") {
      const idx = src.rows.findIndex((r) => r.length === 3);
      if (idx < 0) throw new Error("no triple to replace at " + key);
      const t = src.rows[idx];
      const s1 = t[0] + t[1], s2 = t[0] + t[2], s3 = t[1] + t[2];
      rows = src.rows.slice();
      rows.splice(idx, 1, pairFor(s1, m), pairFor(s2, m), pairFor(s3, m));
      profile = "A"; how = "L4-breduce-A"; source = [b - 1, m];
    } else {
      const w = skipOf(m, src.rows)[0];
      rows = src.rows.slice(); rows.push(pairFor(w, m)); rows.push([0]);
      profile = "A"; how = "L4-breduce-BtoA"; source = [b - 1, m];
    }
  }
  const res = { rows, profile, how, source };
  cache.set(key, res);
  return res;
}

// ---- self-check of parametric bases (exhaustive for b <= 500; for larger b
// check the target and its neighbour — the step is uniform and b <= 500 is
// exhaustively verified by sumpack_r3param.js / the Python verifier) ----
function selfCheckBases(bMax) {
  const full = Math.min(bMax, 500);
  for (let b = 1; b <= full; b++) {
    const rows = paramBase(b);
    const chk = verifyFull(b, 3 * b + 2, 6 * b, rows);
    if (chk !== "OK") throw new Error("paramBase self-check FAIL b=" + b + ": " + chk);
    const used = new Set();
    for (const r of rows) for (const s of pairSums(r)) used.add(s);
    const miss = [];
    for (let v = 1; v <= 6 * b + 1; v++) if (!used.has(v)) miss.push(v);
    if (miss.length !== 1 || miss[0] !== baseMissing(b)) throw new Error("missing pattern FAIL b=" + b + ": " + JSON.stringify(miss));
  }
  for (const b of [bMax, bMax - 1]) {
    if (b <= full || b <= 0) continue;
    const rows = paramBase(b);
    const chk = verifyFull(b, 3 * b + 2, 6 * b, rows);
    if (chk !== "OK") throw new Error("paramBase self-check FAIL b=" + b + ": " + chk);
  }
}

const mode = process.argv[2];
if (mode === "bases") {
  const B = parseInt(process.argv[3], 10);
  const out = {};
  for (let b = 0; b <= B; b++) out[b] = paramBase(b);
  process.stdout.write(JSON.stringify(out));
} else if (mode === "cell") {
  const b = parseInt(process.argv[3], 10), m = parseInt(process.argv[4], 10);
  selfCheckBases(b);
  const N = budgetOf(b, m);
  const t0 = Date.now();
  const c = construct(b, m);
  const chk = verifyFull(b, m, N, c.rows);
  process.stdout.write(JSON.stringify({ b, m, N, profile: c.profile, how: c.how, rows: c.rows.length, verify: chk, ms: Date.now() - t0 }) + "\n");
} else { // sweep
  const M_MAX = parseInt(process.argv[3], 10);
  const B_MAX = parseInt(process.argv[4] || process.argv[3], 10);
  selfCheckBases(Math.min(B_MAX, 3 * B_MAX + 2));
  let ok = 0, fail = 0; const failures = [];
  for (let m = 2; m <= M_MAX; m++) {
    for (let b = 1; b <= Math.min(m, B_MAX); b++) {
      const N = budgetOf(b, m);
      let c;
      try { c = construct(b, m); } catch (e) { failures.push({ b, m, error: String(e.message) }); fail++; continue; }
      const chk = verifyFull(b, m, N, c.rows);
      if (chk === "OK") ok++;
      else { fail++; failures.push({ b, m, N, chk, how: c.how }); }
    }
    cache.clear(); // L4 chains only reuse entries within one m column
  }
  process.stderr.write(JSON.stringify({ mode: "sweep", M_MAX, B_MAX, cells: ok + fail, ok, fail, failures: failures.slice(0, 20) }) + "\n");
}
