#!/usr/bin/env node
// sumpack_rand.js — randomized restart search for Sum2 packings (regime-3-style
// k3-only cells and general profiles). Tries to FIND a witness (feasibility only;
// infeasibility is not provable here). Usage:
//   node sumpack_rand.js m k3 k2 [seedBase] [restarts] [nodeCapPerRestart]
// Rows: k3 triples + k2 pairs from [0,m-1], all pair sums distinct in [1,2m-3].
"use strict";
const m = parseInt(process.argv[2], 10);
const k3 = parseInt(process.argv[3], 10);
const k2 = parseInt(process.argv[4], 0 + "0") || 0;
const seedBase = parseInt(process.argv[5] || "1", 10);
const restarts = parseInt(process.argv[6] || "20000", 10);
const cap = parseInt(process.argv[7] || "30000", 10);
const slots = 2 * m - 3;
const totalSums = 3 * k3 + k2;
const slack = slots - totalSums;

function mulberry32(a) {
  return function () {
    a |= 0; a = a + 0x6D2B79F5 | 0;
    let t = Math.imul(a ^ a >>> 15, 1 | a);
    t = t + Math.imul(t ^ t >>> 7, 61 | t) ^ t;
    return ((t ^ t >>> 14) >>> 0) / 4294967296;
  };
}

function attempt(rnd) {
  const used = new Uint8Array(slots + 1);
  const rows = [];
  let k3l = k3, k2l = k2, slackL = slack, nodes = 0;
  function rec() {
    nodes++;
    if (nodes > cap) return false;
    if (k3l === 0 && k2l === 0) return true;
    // pick the smallest uncovered value s (deterministic coverage rule)
    let s = 1;
    while (s <= slots && used[s]) s++;
    if (s > slots) return false;
    // options: skip s (if slack), pair with smallest sum s, triple with smallest sum s
    // randomized order + randomized parameter order
    const opts = [];
    if (slackL > 0) opts.push("skip");
    if (k2l > 0) opts.push("pair");
    if (k3l > 0) opts.push("triple");
    // shuffle
    for (let i = opts.length - 1; i > 0; i--) {
      const j = Math.floor(rnd() * (i + 1));
      [opts[i], opts[j]] = [opts[j], opts[i]];
    }
    for (const o of opts) {
      if (o === "skip") {
        used[s] = 1; slackL--;
        if (rec()) return true;
        used[s] = 0; slackL++;
      } else if (o === "pair") {
        const lo = Math.max(0, s - (m - 1)), hi = Math.floor((s - 1) / 2);
        const as = [];
        for (let a = lo; a <= hi; a++) as.push(a);
        for (let i = as.length - 1; i > 0; i--) {
          const j = Math.floor(rnd() * (i + 1));
          [as[i], as[j]] = [as[j], as[i]];
        }
        for (const a of as) {
          const bb = s - a;
          used[s] = 1; k2l--; rows.push([a, bb]);
          if (rec()) return true;
          used[s] = 0; k2l++; rows.pop();
        }
      } else {
        const lo = Math.max(0, s - (m - 1)), hi = Math.floor((s - 1) / 2);
        const as = [];
        for (let a = lo; a <= hi; a++) as.push(a);
        for (let i = as.length - 1; i > 0; i--) {
          const j = Math.floor(rnd() * (i + 1));
          [as[i], as[j]] = [as[j], as[i]];
        }
        for (const a of as) {
          const bb = s - a;
          const cs = [];
          for (let c = bb + 1; c <= m - 1; c++) cs.push(c);
          for (let i = cs.length - 1; i > 0; i--) {
            const j = Math.floor(rnd() * (i + 1));
            [cs[i], cs[j]] = [cs[j], cs[i]];
          }
          for (const c of cs) {
            const s2 = a + c, s3 = bb + c;
            if (used[s2] || used[s3]) continue;
            used[s] = 1; used[s2] = 1; used[s3] = 1; k3l--; rows.push([a, bb, c]);
            if (rec()) return true;
            used[s] = 0; used[s2] = 0; used[s3] = 0; k3l++; rows.pop();
          }
        }
      }
    }
    return false;
  }
  const ok = rec();
  return ok ? { rows: rows.slice(), nodes } : null;
}

for (let r = 0; r < restarts; r++) {
  const rnd = mulberry32(seedBase + r * 7919);
  const res = attempt(rnd);
  if (res) {
    // verify
    const seen = new Set(); let t = 0, p = 0, ok = true;
    for (const row of res.rows) {
      if (row.length === 3) t++; else p++;
      for (const z of row) if (z < 0 || z > m - 1) ok = false;
      for (let i = 0; i < row.length; i++)
        for (let j = i + 1; j < row.length; j++) {
          const s = row[i] + row[j];
          if (s < 1 || s > slots || seen.has(s)) ok = false;
          seen.add(s);
        }
    }
    if (ok && t === k3 && p === k2 && seen.size === totalSums) {
      console.log(JSON.stringify({ m, k3, k2, found: true, restarts: r + 1, nodes: res.nodes, rows: res.rows }));
      process.exit(0);
    } else {
      console.error("BUG: invalid witness", JSON.stringify(res.rows));
      process.exit(2);
    }
  }
}
console.log(JSON.stringify({ m, k3, k2, found: false, restarts }));
