#!/usr/bin/env node
// mutations.js — mutation tests for the doubling-dichotomy verification.
// Each mutation must be KILLED (cause verifyClass to throw on at least one
// class) on the witness set; the unmutated code must pass on the same set.
'use strict';
const fs = require('fs');
const V = require('./verify_doubling.js');

const dataDir = __dirname + '/../data/';
const outDir = __dirname + '/../outputs/';
const firstTable = JSON.parse(fs.readFileSync(dataDir + 'first-table-merged.json', 'utf8'));
const firstMap = {};
for (const row of firstTable.rows) firstMap[row.q0] = row.first;
const nodeOut = JSON.parse(fs.readFileSync(outDir + 'outputs-verify.json', 'utf8'));

// test set: witness classes for odd q0=3..31 (from the verified Node output)
function buildTestSet() {
  const set = [];
  for (const w of nodeOut.witnesses) {
    if (w.q0 > 31) continue;
    const M = Array.isArray(w.witnessM) ? w.witnessM[0] : w.witnessM;
    for (const c of V.classesOf(M, w.q0)) {
      if (c.pts.length >= 5) set.push({ M, q0: w.q0, w0: c.w0, pts: c.pts });
    }
  }
  return set;
}

function runAll(set, mut) {
  let throws = 0, passes = 0;
  const errs = new Set();
  for (const s of set) {
    try { V.verifyClass(s.M, s.q0, s.w0, s.pts, { firstQ0: firstMap[s.q0] }); passes++; }
    catch (e) { throws++; errs.add(e.message.split(':')[0]); }
  }
  return { throws, passes, kinds: [...errs] };
}

function main() {
  const set = buildTestSet();
  console.log('test set classes:', set.length);
  // baseline: no mutation, must fully pass
  const base = runAll(set, {});
  if (base.throws !== 0) throw new Error('baseline failed: ' + base.throws);
  const results = { testSetClasses: set.length, baseline: 'PASS', mutations: [] };
  const muts = {
    flipParity: 'MUT-1: wrong parity branch for the doubling map',
    dropShift: 'MUT-2: drop the -(1/2,1/2) shift for O classes',
    noPlusOne: 'MUT-3: L3 formula ndiag/2 without +1',
    swapWpp: 'MUT-4: w0\'\' components swapped',
  };
  for (const [flag, desc] of Object.entries(muts)) {
    for (const k of Object.keys(V.MUT)) V.MUT[k] = false;
    V.MUT[flag] = true;
    const r = runAll(set, V.MUT);
    const killed = r.throws > 0;
    results.mutations.push({ flag, desc, throws: r.throws, passes: r.passes, killed, errorKinds: r.kinds });
    console.log(flag, 'throws=' + r.throws, 'killed=' + killed, r.kinds.join('|'));
    if (!killed) throw new Error('MUTATION SURVIVED: ' + desc);
    for (const k of Object.keys(V.MUT)) V.MUT[k] = false;
  }
  results.allKilled = true;
  fs.writeFileSync(outDir + 'outputs-mutations.json', JSON.stringify(results, null, 1));
  console.log('ALL MUTATIONS KILLED');
}
main();