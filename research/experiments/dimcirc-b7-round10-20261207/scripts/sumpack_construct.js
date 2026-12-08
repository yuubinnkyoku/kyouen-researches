#!/usr/bin/env node
// sumpack_construct.js — constructive proof engine for the semi-universal theorem:
//   For every 1 <= b <= m <= M_MAX, the K1755 pair-sum conditions admit a row
//   configuration with N = budget(b,m) points. Every constructed witness is
//   verified by an INDEPENDENT checker (this file's verifyFull, not sumpack_lib).
// Moves (lemmas L1-L5):
//   L1 R1-explicit (regime m<=b+1, works for ALL m): pairs [0,s] s=1..m-1,
//      [a,m-1] a=1..m-2, plus 2b-(2m-3) singletons.
//   L2 R3-embed (regime m>=3b+2): the verified (b,3b+2) base witness used verbatim.
//   L3 base moves (regime 2, minimal b):
//      m=3b-1: R3base(b-1) + pair(skip w) + singleton            [profile A]
//      m=3b:   R3base(b-1) + 2 pairs covering 2 of {w,6b-4,6b-3}  [profile B]
//      m=3b+1: R3base(b-1) + triple [3b-3,3b-1,3b] + pair [3b-2,3b] [profile B]
//   L4 b-reduction (regime 2, b+2 <= m <= 3b-2):
//      source (b-1,m) profile A: replace one triple by 3 pairs with the same sums.
//      source (b-1,m) profile B: add pair(skip) + singleton.       [profile A]
//   (L5: regime-3 bases (b,3b+2) themselves are randomized-search witnesses,
//    verified here again; b=0 is the empty witness.)
// Usage: node sumpack_construct.js bases.json M_MAX
"use strict";
const fs = require("fs");

const basesFile = process.argv[2];
const M_MAX = parseInt(process.argv[3], 10);
const bases = JSON.parse(fs.readFileSync(basesFile, "utf8"));
const R3base = {};
for (const k of Object.keys(bases)) R3base[parseInt(k, 10)] = bases[k];

function budgetOf(b, m) {
  if (m <= b + 1) return 2 * b + 2 * m - 3;
  if (m <= 3 * b + 1) return m + 3 * b - 2;
  return 6 * b;
}
// independent verifier: sizes 1..3, values in [0,m-1], pair sums distinct in
// [1,2m-3], points == N, rows <= 2b.
function verifyFull(b, m, N, rows) {
  const slots = 2 * m - 3;
  if (rows.length > 2 * b) return "too-many-rows";
  const seen = new Set();
  let pts = 0;
  for (const r of rows) {
    if (r.length < 1 || r.length > 3) return "bad-size";
    const u = new Set(r);
    if (u.size !== r.length) return "dup-in-row";
    for (const z of r) if (z < 0 || z > m - 1) return "z-range";
    pts += r.length;
    for (let i = 0; i < r.length; i++)
      for (let j = i + 1; j < r.length; j++) {
        const s = r[i] + r[j];
        if (s < 1 || s > slots) return "sum-range";
        if (seen.has(s)) return "dup-sum";
        seen.add(s);
      }
  }
  if (pts !== N) return "points(" + pts + "!=" + N + ")";
  return "OK";
}
function sumsOf(rows) {
  const s = new Set();
  for (const r of rows) for (let i = 0; i < r.length; i++) for (let j = i + 1; j < r.length; j++) s.add(r[i] + r[j]);
  return s;
}
function skipOf(m, rows) {
  const slots = 2 * m - 3, s = sumsOf(rows), missing = [];
  for (let v = 1; v <= slots; v++) if (!s.has(v)) missing.push(v);
  return missing;
}
function pairFor(s, m) {
  if (s <= m - 1) return [0, s];
  return [s - (m - 1), m - 1];
}

const cache = {};
function construct(b, m) {
  const key = b + "," + m;
  if (cache[key]) return cache[key];
  let rows, profile, how, source = null;
  if (m <= b + 1) {
    rows = [];
    for (let s = 1; s <= m - 1; s++) rows.push([0, s]);
    for (let a = 1; a <= m - 2; a++) rows.push([a, m - 1]);
    const k1 = 2 * b - (2 * m - 3);
    for (let i = 0; i < k1; i++) rows.push([0]);
    profile = "R1"; how = "L1-R1-explicit";
  } else if (m >= 3 * b + 2) {
    rows = R3base[b].slice();
    profile = "R3"; how = "L2-R3-embed"; source = [b, 3 * b + 2];
  } else if (m === 3 * b - 1) {
    const src = R3base[b - 1];
    const w = skipOf(3 * (b - 1) + 2, src)[0];
    rows = src.map(r => r.slice());
    rows.push(pairFor(w, m)); rows.push([0]);
    profile = "A"; how = "L3-base-3b-1"; source = [b - 1, 3 * b - 1];
  } else if (m === 3 * b) {
    const src = R3base[b - 1];
    const unc = skipOf(3 * (b - 1) + 2, src).concat([2 * m - 4, 2 * m - 3]);
    rows = src.map(r => r.slice());
    rows.push(pairFor(unc[0], m)); rows.push(pairFor(unc[1], m));
    profile = "B"; how = "L3-base-3b"; source = [b - 1, 3 * b];
  } else if (m === 3 * b + 1) {
    const src = R3base[b - 1];
    rows = src.map(r => r.slice());
    rows.push([3 * b - 3, 3 * b - 1, 3 * b]);
    rows.push([3 * b - 2, 3 * b]);
    profile = "B"; how = "L3-base-3b+1"; source = [b - 1, 3 * b - 1];
  } else {
    const src = construct(b - 1, m);
    if (src.profile === "A" || src.profile === "R1") {
      const idx = src.rows.findIndex(r => r.length === 3);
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
  cache[key] = res;
  return res;
}

let ok = 0, fail = 0; const failures = [];
const out = [];
for (let m = 2; m <= M_MAX; m++) {
  for (let b = 1; b <= m; b++) {
    const N = budgetOf(b, m);
    let c;
    try { c = construct(b, m); } catch (e) { failures.push({ b, m, error: String(e.message) }); fail++; continue; }
    const chk = verifyFull(b, m, N, c.rows);
    if (chk === "OK") ok++;
    else { fail++; failures.push({ b, m, N, chk, how: c.how }); }
    out.push(JSON.stringify({ b, m, N, profile: c.profile, how: c.how, source: c.source, verify: chk }));
  }
}
process.stdout.write(out.join("\n") + "\n");
process.stderr.write(JSON.stringify({ M_MAX, cells: ok + fail, ok, fail, failures: failures.slice(0, 30) }) + "\n");
