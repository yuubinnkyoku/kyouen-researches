#!/usr/bin/env node
// sumpack_refine.js — Sum-packing refinement of the row pair-sum budget theorem (K1755).
//
// Budget theorem (K1755, proved): in B(2,b,m), the 2b row pair-sum sets
// Sum2(A_y), Sum2(B_y) are pairwise disjoint and contained in [1, 2m-3].
// Hence for a safe set with row sizes s_i <= 3:  sum C(s_i,2) <= 2m-3,
// AND the multiset of pair sums must admit a disjoint packing into [1,2m-3].
//
// This tool decides, for a target size N, whether ANY row-size profile
// (k3 rows of size 3, k2 of size 2, k1 of size 1) with 3k3+2k2+k1 = N,
// k3+k2+k1 <= 2b, 3k3+k2 <= 2m-3 admits such a packing (complete DFS).
// If no profile does, then no N-point safe set exists => K_circ(2,b,m) <= N-1
// (a rigorous refinement of the budget upper bound, conditional only on K1755).
//
// Packing DFS: process values s = 1..2m-3 in increasing order. When s is the
// smallest not-yet-used value, either it is skipped (consumes slack) or it is
// covered as the SMALLEST sum of a new row: a pair {a, s-a} (sum s) or a
// triple {a, s-a, c} (sums s, a+c, s-a+c). Non-smallest coverage is impossible
// because all values < s are already used. Memoized on failures.
//
// Output: JSON verdict per (b,m,N): profiles, per-profile packing verdict,
// and for feasible profiles one witness packing (rows as z-triples/pairs).

"use strict";

function profilesFor(b, m, N) {
  const rows = 2 * b, slots = 2 * m - 3, out = [];
  for (let k3 = 0; k3 <= rows; k3++) {
    for (let k2 = 0; k3 + k2 <= rows; k2++) {
      const rem = N - 3 * k3 - 2 * k2;
      if (rem < 0) break;
      const k1 = rem;
      if (k3 + k2 + k1 > rows) continue;
      if (3 * k3 + k2 > slots) continue;
      out.push({ k3, k2, k1, sums: 3 * k3 + k2, slack: slots - (3 * k3 + k2) });
    }
  }
  return out;
}

// Complete DFS: can we pick k3 triples and k2 pairs from [0, m-1] with all
// pair sums distinct inside [1, 2m-3]? Returns null if infeasible, else a list
// of rows (each an array of z-values).
function packingSearch(m, k3, k2, nodeCap) {
  const slots = 2 * m - 3;
  const slack = slots - (3 * k3 + k2);
  if (slack < 0) return { infeasible: true, reason: "count" };
  const used = new Uint8Array(slots + 1); // 1..slots
  const memo = new Map();
  let nodes = 0;
  const rows = [];

  function dfs(s, k3l, k2l, slackL) {
    nodes++;
    if (nodeCap && nodes > nodeCap) throw new Error("NODE_CAP");
    while (s <= slots && used[s]) s++;
    if (s > slots) return k3l === 0 && k2l === 0 && slackL === 0;
    // memo key: future-relevant state only
    let mask = 0;
    for (let t = s; t <= slots; t++) if (used[t]) mask |= 1 << (t - s);
    const key = s + "," + k3l + "," + k2l + "," + slackL + "," + mask;
    const hit = memo.get(key);
    if (hit === false) return false;
    // prune: remaining unused values must cover needed sums + slack
    let unc = 0;
    for (let t = s; t <= slots; t++) if (!used[t]) unc++;
    if (k3l === 0 && k2l === 0) {
      const ok = unc === slackL;
      if (!ok) memo.set(key, false);
      return ok;
    }
    if (unc < 3 * k3l + k2l + slackL) { memo.set(key, false); return false; }
    // option 1: skip s
    if (slackL > 0) {
      used[s] = 1;
      if (dfs(s + 1, k3l, k2l, slackL - 1)) return true;
      used[s] = 0;
    }
    // option 2: pair {a, s-a}
    if (k2l > 0) {
      const alo = Math.max(0, s - (m - 1));
      const ahi = Math.floor((s - 1) / 2);
      for (let a = alo; a <= ahi; a++) {
        const bb = s - a; // a < bb <= m-1
        used[s] = 1;
        rows.push([a, bb]);
        if (dfs(s + 1, k3l, k2l - 1, slackL)) return true;
        rows.pop();
        used[s] = 0;
      }
    }
    // option 3: triple {a, s-a, c}, s = a+b is its smallest sum
    if (k3l > 0) {
      const alo = Math.max(0, s - (m - 1));
      const ahi = Math.floor((s - 1) / 2);
      for (let a = alo; a <= ahi; a++) {
        const bb = s - a;
        for (let c = bb + 1; c <= m - 1; c++) {
          const s2 = a + c, s3 = bb + c;
          if (used[s2] || used[s3]) continue;
          used[s] = 1; used[s2] = 1; used[s3] = 1;
          rows.push([a, bb, c]);
          if (dfs(s + 1, k3l - 1, k2l, slackL)) return true;
          rows.pop();
          used[s] = 0; used[s2] = 0; used[s3] = 0;
        }
      }
    }
    memo.set(key, false);
    return false;
  }

  const ok = dfs(1, k3, k2, slack);
  return { infeasible: !ok, nodes, rows: ok ? rows.slice() : null };
}

// verify a packing: all rows within [0,m-1], sizes match, all pair sums
// distinct and within [1, 2m-3], count matches.
function verifyPacking(m, rows, k3, k2) {
  const slots = 2 * m - 3;
  const seen = new Set();
  let t = 0, p = 0;
  for (const r of rows) {
    if (r.length === 3) t++; else if (r.length === 2) p++; else return "bad-size";
    for (const z of r) if (z < 0 || z > m - 1) return "z-range";
    for (let i = 0; i < r.length; i++)
      for (let j = i + 1; j < r.length; j++) {
        const s = r[i] + r[j];
        if (s < 1 || s > slots) return "sum-range";
        if (seen.has(s)) return "dup-sum";
        seen.add(s);
      }
  }
  if (t !== k3 || p !== k2) return "count";
  if (seen.size !== 3 * k3 + k2) return "sum-count";
  return "OK";
}

function refine(b, m, N, nodeCap) {
  const profs = profilesFor(b, m, N);
  const result = { b, m, N, budget_slots: 2 * m - 3, rows: 2 * b,
    count_feasible_profiles: profs.length, profiles: [], verdict: null };
  if (profs.length === 0) {
    result.verdict = "count-infeasible"; // budget count alone forbids N
    return result;
  }
  for (const pr of profs) {
    let r;
    try { r = packingSearch(m, pr.k3, pr.k2, nodeCap); }
    catch (e) { r = { infeasible: null, error: String(e) }; }
    const entry = { ...pr, packing_infeasible: r.infeasible, nodes: r.nodes || null };
    if (r.infeasible === false) {
      entry.witness_rows = r.rows;
      entry.witness_check = verifyPacking(m, r.rows, pr.k3, pr.k2);
    }
    if (r.error) entry.error = r.error;
    result.profiles.push(entry);
    if (r.infeasible === false) {
      result.verdict = "packing-feasible"; // no refinement; N not excluded
      return result;
    }
  }
  result.verdict = "packing-infeasible"; // K_circ(2,b,m) <= N-1 (given K1755)
  return result;
}

// ---- CLI ----
const args = process.argv.slice(2);
if (args[0] === "scan") {
  const cells = [
    // calibration cells with known exact values
    [3, 5, 13], [3, 9, 17], [4, 6, 17], [4, 7, 18],
    [5, 7, 20], [5, 8, 22], [5, 9, 23], [5, 12, 26],
    [6, 9, 26], [7, 7, 26],
    // b=5 band (budget-equality candidates)
    [5, 13, 26], [5, 14, 27], [5, 15, 28], [5, 16, 29], [5, 17, 30], [5, 18, 30],
    // b=6 band
    [6, 10, 26], [6, 11, 27], [6, 12, 28], [6, 13, 29], [6, 14, 30],
    [6, 15, 31], [6, 16, 32], [6, 17, 33], [6, 18, 34], [6, 19, 35], [6, 20, 36],
    // b=7 exception-band candidates
    [7, 8, 27], [7, 9, 28], [7, 10, 29],
  ];
  const cap = parseInt(args[1] || "0", 10) || null;
  const out = { generated_at: new Date().toISOString(), node_cap: cap, cells: [] };
  for (const [b, m, N] of cells) {
    const t0 = Date.now();
    let r;
    try { r = refine(b, m, N, cap); }
    catch (e) { r = { b, m, N, error: String(e) }; }
    r.wall_ms = Date.now() - t0;
    out.cells.push(r);
    console.error(`(2,${b},${m}) N=${N}: ${r.verdict || r.error} (${r.wall_ms}ms)`);
  }
  console.log(JSON.stringify(out, null, 1));
} else if (args.length >= 3) {
  const b = parseInt(args[0], 10), m = parseInt(args[1], 10), N = parseInt(args[2], 10);
  const cap = parseInt(args[3] || "0", 10) || null;
  const t0 = Date.now();
  const r = refine(b, m, N, cap);
  r.wall_ms = Date.now() - t0;
  console.log(JSON.stringify(r, null, 1));
} else {
  console.error("usage: node sumpack_refine.js b m N [nodeCap] | node sumpack_refine.js scan [nodeCap]");
  process.exit(1);
}
