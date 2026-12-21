// sumpack_lib.js — shared library extracted verbatim from sumpack_refine.js
// (profilesFor / packingSearch / verifyPacking). Model: 2b rows, each a
// multiset of z-values in [0,m-1] of size <= 3; all pair sums across rows
// distinct, contained in [1, 2m-3] (K1755 conditions).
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


module.exports = { profilesFor, packingSearch, verifyPacking };
