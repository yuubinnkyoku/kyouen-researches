#!/usr/bin/env node
// xcheck_compare.js — compare 2300z per-case (1,417-case, non-symmetry-reduced)
// complement-side enumeration against the K2545 published per-subcase values
// (2150z+2305z symmetry-reduced engine).
//
// Usage: node xcheck_compare.js <results-s0.jsonl> <results-s1.jsonl> <k2545-reference.json>
//
// Semantics being compared:
//   - K2545 "enum"   = canonical-assignment enumeration count (orbit representative).
//     2300z "enumerated" is per-assignment; by dihedral symmetry every assignment in
//     a class has the same count, so K2545.enum must equal each 2300z per-case
//     "enumerated" (checked on the first case of each class).
//   - K2545 "closed" = orbit-summed closed count. 2300z sums "closed" over all
//     assignments of the class; the sums must agree exactly.
//   - "cyclic" must be 0 on both sides for every class.

'use strict';
const fs = require('fs');

function classOfExtras(extras) {
  return extras.map(e => e[0] + '@' + (e[1] * e[1] + e[2] * e[2]))
    .sort((a, b) => a.localeCompare(b, undefined, { numeric: true }))
    .join('+');
}

function classOfLabel(label) {
  if (label === 't1') return '';
  return label.split('+').map(part => {
    let m = part.match(/^([udq])(\d)$/);
    if (m) {
      const len2 = m[1] === 'u' ? 1 : m[1] === 'd' ? 2 : 5;
      return (parseInt(m[2], 10) - 1) + '@' + len2;
    }
    m = part.match(/^L(\d+)x(\d+)$/);
    if (m) return (parseInt(m[2], 10) - 1) + '@' + m[1];
    throw new Error('unparsed label part: ' + part);
  }).sort((a, b) => a.localeCompare(b, undefined, { numeric: true }))
    .join('+');
}

function main() {
  const [s0path, s1path, refPath] = process.argv.slice(2);
  const mine = {};
  let nCases = 0;
  for (const p of [s0path, s1path]) {
    for (const line of fs.readFileSync(p, 'utf8').trim().split('\n')) {
      if (!line) continue;
      const o = JSON.parse(line);
      const key = o.k + '|' + classOfExtras(o.extras);
      if (!mine[key]) mine[key] = { k: o.k, assigns: 0, enum1: o.enumerated, enumAllSame: true, enumSum: 0, closedSum: 0, cycSum: 0 };
      const c = mine[key];
      c.assigns++;
      if (o.enumerated !== c.enum1) c.enumAllSame = false;
      c.enumSum += o.enumerated;
      c.closedSum += o.closed;
      c.cycSum += o.cyclic;
      nCases++;
    }
  }
  const ref = JSON.parse(fs.readFileSync(refPath, 'utf8'));
  const theirs = {};
  for (const r of ref.data) theirs[r.k + '|' + classOfLabel(r.label)] = r;

  const keys = [...new Set([...Object.keys(mine), ...Object.keys(theirs)])].sort();
  let nPass = 0, nFail = 0;
  const rows = [];
  for (const key of keys) {
    const m = mine[key], t = theirs[key];
    if (!t) { rows.push({ key, verdict: 'MISSING-IN-K2545' }); nFail++; continue; }
    if (!m) { rows.push({ key, verdict: 'MISSING-IN-2300Z' }); nFail++; continue; }
    const enumOK = m.enumAllSame && m.enum1 === t.enum;
    const closedOK = m.closedSum === t.closed;
    const cycOK = m.cycSum === 0 && t.cyclic === 0;
    const ok = enumOK && closedOK && cycOK;
    if (ok) nPass++; else nFail++;
    rows.push({ key, k: m.k, assigns: m.assigns,
      mineEnum1: m.enum1, k2545Enum: t.enum, enumOK,
      mineClosedSum: m.closedSum, k2545Closed: t.closed, closedOK,
      mineCyc: m.cycSum, k2545Cyc: t.cyclic, cycOK, verdict: ok ? 'PASS' : 'FAIL' });
  }
  // per-k and grand totals of closed (must be orbit-complete on both sides)
  const tot = { mine: 0, k2545: 0 };
  for (const k of [4, 3, 2]) {
    let mc = 0, tc = 0;
    for (const key of keys) {
      if (mine[key] && mine[key].k === k) mc += mine[key].closedSum;
      if (theirs[key] && theirs[key].k === k) tc += theirs[key].closed;
    }
    tot.mine += mc; tot.k2545 += tc;
    rows.push({ key: 'TOTAL k=' + k, mineClosedSum: mc, k2545Closed: tc, verdict: mc === tc ? 'PASS' : 'FAIL' });
  }
  rows.push({ key: 'GRAND', mineClosedSum: tot.mine, k2545Closed: tot.k2545, verdict: tot.mine === tot.k2545 ? 'PASS' : 'FAIL' });
  console.log(JSON.stringify({ nCases, nClasses: Object.keys(mine).length, nRefClasses: Object.keys(theirs).length, nPass, nFail, rows }, null, 1));
  process.exit(nFail === 0 && tot.mine === tot.k2545 ? 0 : 1);
}
main();
