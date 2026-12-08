#!/usr/bin/env node
// sumpack_universal2.js — universal feasibility scan via randomized search.
// Theorem target: for EVERY (b,m), the Sum2 packing EXISTS at N = budget.
// Since the claim is existential, a found+verified witness is a rigorous proof
// per cell; "not-found" is non-conclusive (never claims infeasibility).
// Usage: node sumpack_universal2.js bLo bHi mMode [seedBase]
//   mMode "full": m in [b, 3b+2]  |  "bases": m in {3b-1,3b,3b,3b+1,3b+2}
"use strict";
const { profilesFor, verifyPacking } = require("./sumpack_lib.js");
const { execFileSync } = require("child_process");

function budgetOf(b, m) {
  if (m <= b + 1) return 2 * b + 2 * m - 3;
  if (m <= 3 * b + 1) return m + 3 * b - 2;
  return 6 * b;
}

const bLo = parseInt(process.argv[2], 10), bHi = parseInt(process.argv[3], 10);
const mMode = process.argv[4] || "full";
const seedBase = parseInt(process.argv[5] || "20261208", 10);

for (let b = bLo; b <= bHi; b++) {
  const ms = [];
  if (mMode === "full") for (let m = b; m <= 3 * b + 2; m++) ms.push(m);
  else for (const d of [-1, 0, 1, 2]) ms.push(3 * b + d);
  for (const m of ms) {
    const N = budgetOf(b, m);
    const profs = profilesFor(b, m, N);
    let found = false, witness = null, profile = null, restartsUsed = 0;
    for (const p of profs) {
      try {
        const out = execFileSync("node", ["scripts/sumpack_rand.js", String(m), String(p.k3), String(p.k2), String(seedBase), "4000", "50000"], { timeout: 60000, encoding: "utf8" });
        const r = JSON.parse(out.trim().split("\n").pop());
        if (r.found) {
          const chk = verifyPacking(m, r.rows, p.k3, p.k2);
          if (chk === "OK") { found = true; witness = r.rows; profile = p; restartsUsed = r.restarts; break; }
          else console.error(`VERIFY-FAIL (${b},${m}) profile ${JSON.stringify(p)}: ${chk}`);
        }
      } catch (e) { /* timeout or not found */ }
    }
    console.log(JSON.stringify({ b, m, N, verdict: found ? "packing-feasible" : "NOT-FOUND", profile: profile ? { k3: profile.k3, k2: profile.k2, k1: profile.k1, slack: profile.slack } : null, restarts: restartsUsed, witness }));
  }
}
