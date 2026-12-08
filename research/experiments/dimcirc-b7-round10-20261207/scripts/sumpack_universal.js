#!/usr/bin/env node
// sumpack_universal.js — universal scan: is the Sum2 packing ALWAYS feasible at N = budget?
// Budget = counting bound of K1755 conditions (3 branches):
//   m <= b+1:     N = 2b + 2m - 3
//   b+2 <= m <= 3b+1: N = m + 3b - 2
//   m >= 3b+2:    N = 6b
// Modes:
//   count bLo bHi mMult   — arithmetic only: assert profilesFor(b,m,budget+1) is empty
//                           (counting bound == budget) for m in [b, mMult*b]
//   scan bLo bHi mLo mHi nodeCap  — DFS packing at N=budget, JSONL per cell to stdout
// NOTE: regime 3 (m>=3b+2) is reduced to m=3b+2 by the monotone witness-embedding
// argument (same rows remain valid as m grows), so scan mode covers m in [mLo,mHi]
// per b as absolute values.
"use strict";
const { profilesFor, packingSearch } = require("./sumpack_lib.js");

function budgetOf(b, m) {
  if (m <= b + 1) return 2 * b + 2 * m - 3;
  if (m <= 3 * b + 1) return m + 3 * b - 2;
  return 6 * b;
}

const mode = process.argv[2];
if (mode === "count") {
  const bLo = parseInt(process.argv[3], 10), bHi = parseInt(process.argv[4], 10), mMult = parseInt(process.argv[5], 10);
  let checked = 0, bad = 0;
  for (let b = bLo; b <= bHi; b++) {
    for (let m = b; m <= mMult * b; m++) {
      const N = budgetOf(b, m);
      const profsPlus = profilesFor(b, m, N + 1);
      const profs = profilesFor(b, m, N);
      checked++;
      if (profsPlus.length !== 0 || profs.length === 0) {
        bad++;
        console.log(JSON.stringify({ b, m, N, profs: profs.length, profsPlus: profsPlus.length, BAD: true }));
      }
    }
  }
  console.log(JSON.stringify({ mode: "count", checked, bad }));
} else if (mode === "scan") {
  const bLo = parseInt(process.argv[3], 10), bHi = parseInt(process.argv[4], 10);
  const mLo = parseInt(process.argv[5], 10), mHi = parseInt(process.argv[6], 10);
  const nodeCap = parseInt(process.argv[7] || "8000000", 10);
  for (let b = bLo; b <= bHi; b++) {
    for (let m = Math.max(mLo, b); m <= Math.min(mHi, 3 * b + 2); m++) {
      const N = budgetOf(b, m);
      const profs = profilesFor(b, m, N);
      let verdict = "count-infeasible", witness = null, profile = null, capHit = false;
      for (const p of profs) {
        let r;
        try { r = packingSearch(m, p.k3, p.k2, nodeCap); }
        catch (e) { r = { infeasible: null, cap: true, nodes: nodeCap }; }
        if (r.cap) { capHit = true; continue; }
        if (r.infeasible === false) { verdict = "packing-feasible"; witness = r.rows; profile = { k3: p.k3, k2: p.k2, k1: p.k1, slack: p.slack }; break; }
      }
      if (verdict !== "packing-feasible" && capHit) verdict = "cap-exceeded";
      console.log(JSON.stringify({ b, m, N, verdict, profile, witness }));
    }
  }
} else {
  console.error("usage: node sumpack_universal.js count bLo bHi mMult | scan bLo bHi mLo mHi [nodeCap]");
  process.exit(1);
}
