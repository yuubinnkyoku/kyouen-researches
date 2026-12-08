#!/usr/bin/env node
// fuzz_minicdcl.js - differential test of minicdcl.js against a brute-force
// reference on small random 3-SAT instances, plus SAT-model clause checks.
// Usage: node fuzz_minicdcl.js [numInstances] [numVars] [ratio]
const fs = require("node:fs");
const cp = require("node:child_process");

function mulberry32(a) {
  return function () {
    a |= 0; a = a + 0x6D2B79F5 | 0;
    let t = Math.imul(a ^ a >>> 15, 1 | a);
    t = t + Math.imul(t ^ t >>> 7, 61 | t) ^ t;
    return ((t ^ t >>> 14) >>> 0) / 4294967296;
  };
}

function bruteForce(nVars, clauses) {
  for (let mask = 0; mask < (1 << nVars); mask++) {
    let ok = true;
    for (const cl of clauses) {
      let sat = false;
      for (const l of cl) {
        const v = Math.abs(l) - 1;
        const bit = (mask >> v) & 1;
        if ((l > 0) === (bit === 1)) { sat = true; break; }
      }
      if (!sat) { ok = false; break; }
    }
    if (ok) return "SAT";
  }
  return "UNSAT";
}

const numInst = +(process.argv[2] || 200);
const nVars = +(process.argv[3] || 14);
const ratio = +(process.argv[4] || 4.0);
let fails = 0, sat = 0, unsat = 0;
for (let inst = 0; inst < numInst; inst++) {
  const rng = mulberry32(1234 + inst * 7919);
  const nC = Math.round(ratio * nVars);
  const clauses = [];
  for (let c = 0; c < nC; c++) {
    const cl = [];
    const used = new Set();
    while (cl.length < 3) {
      const v = 1 + Math.floor(rng() * nVars);
      const s = rng() < 0.5 ? 1 : -1;
      const lit = s * v;
      if (used.has(lit) || used.has(-lit)) continue;
      used.add(lit); cl.push(lit);
    }
    clauses.push(cl);
  }
  const path = "/tmp/fuzz.cnf";
  let text = `p cnf ${nVars} ${nC}\n`;
  for (const cl of clauses) text += cl.join(" ") + " 0\n";
  fs.writeFileSync(path, text);
  const expect = bruteForce(nVars, clauses);
  let out = "";
  try {
    out = cp.execFileSync("node", ["minicdcl.js", path], { encoding: "utf8", timeout: 60000 });
  } catch (e) {
    out = (e.stdout || "") + (e.stderr || "");
    if (/Error|error/.test(out) && !/^s (SAT|UNSAT|INDET)/m.test(out)) { console.log("CRASH inst=" + inst + "\n" + out.slice(0, 500)); fails++; continue; }
  }
  const verdict = /^s (SAT|UNSAT|INDET)/m.exec(out)[1];
  if (verdict !== expect) {
    console.log("MISMATCH inst=" + inst + " solver=" + verdict + " brute=" + expect);
    fails++;
    continue;
  }
  if (verdict === "SAT") {
    const m = /^v (.*) 0$/m.exec(out)[1].trim().split(/\s+/).map(Number);
    const val = v => m[v - 1] > 0;
    for (const cl of clauses) {
      let s = false;
      for (const l of cl) if (val(Math.abs(l)) === (l > 0)) { s = true; break; }
      if (!s) { console.log("MODEL VIOLATION inst=" + inst); fails++; break; }
    }
    sat++;
  } else unsat++;
}
console.log(`fuzz done: ${numInst} instances, SAT=${sat} UNSAT=${unsat} fails=${fails}`);
process.exit(fails ? 1 : 0);
