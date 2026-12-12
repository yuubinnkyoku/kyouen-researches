// rr_search.js — remove-and-readd (R&R) witness search.
// Base: valid config S0 in B(a,b,m'). For each subset R of j stones removed,
// DFS-add r stones at free positions so that |S0| - j + r = target and the
// union is safe (both predicates). Only quads involving >= 1 added stone are
// checked (S0 minus R is safe as a subset of a safe set).
// Usage: node rr_search.js <baseJson> <mPrime> <target> <removeJ> <maxsec> [outJson]
'use strict';
const fs = require('fs');
const { forbidden4, forbidden4_rat } = require('./quadgen_ab.js');
const { verify } = require('./verify_witness_ab.js');

function run(baseFile, mPrime, target, j, maxsec, outFile) {
  const data = JSON.parse(fs.readFileSync(baseFile, 'utf8'));
  const a = data.a, b = data.b, C = a * b;
  const cols0 = data.witness.cols.map(v => v & ((1 << mPrime) - 1));
  const pts0 = [];
  for (let c = 0; c < C; c++) for (let h = 0; h < mPrime; h++)
    if (cols0[c] & (1 << h)) pts0.push([Math.floor(c / b), c % b, h]);
  const n0 = pts0.length;
  const r = target - n0 + j;
  if (r <= 0) throw new Error('nothing to add');
  const deadline = Date.now() + maxsec * 1000;
  let nodes = 0, found = null;
  const cur = [];      // current working set (base minus removed plus added so far)
  const free = [];
  for (let c = 0; c < C; c++) for (let h = 0; h < mPrime; h++)
    if (!(cols0[c] & (1 << h))) free.push([Math.floor(c / b), c % b, h]);

  function safeWith(p) {
    const n = cur.length;
    for (let i = 0; i < n; i++) for (let k = i + 1; k < n; k++) for (let l = k + 1; l < n; l++) {
      if (forbidden4(p, cur[i], cur[k], cur[l])) return false;
      if (forbidden4_rat(p, cur[i], cur[k], cur[l])) return false;
    }
    return true;
  }
  function colCount(p) {
    let cc = 0; for (const q of cur) if (q[0] === p[0] && q[1] === p[1]) cc++; return cc;
  }
  function dfsAdd(start, depth) {
    if (found) return true;
    if (depth === r) { found = cur.slice(); return true; }
    if (Date.now() > deadline) return false;
    for (let idx = start; idx < free.length; idx++) {
      nodes++;
      const p = free[idx];
      if (!safeWith(p)) continue;
      if (colCount(p) >= 3) continue;
      cur.push(p);
      dfsAdd(idx + 1, depth + 1);
      cur.pop();
      if (found) return true;
      if (Date.now() > deadline) return false;
    }
    return false;
  }
  // iterate removal subsets of size j
  const removeIdx = [];
  function dfsRemove(start, depth) {
    if (found || Date.now() > deadline) return;
    if (depth === j) {
      cur.length = 0;
      for (let i = 0; i < n0; i++) if (!removeIdx.includes(i)) cur.push(pts0[i]);
      dfsAdd(0, 0);
      return;
    }
    for (let i = start; i < n0; i++) {
      removeIdx.push(i);
      dfsRemove(i + 1, depth + 1);
      removeIdx.pop();
      if (found || Date.now() > deadline) return;
    }
  }
  dfsRemove(0, 0);
  if (found) {
    const cols = new Array(C).fill(0);
    for (const p of found) cols[p[0] * b + p[1]] |= (1 << p[2]);
    const k = cols.map(v => { let c = 0, x = v; while (x) { c++; x &= x - 1; } return c; });
    const res = { a, b, m: mPrime, witness: { k, cols } };
    const v = verify(a, b, mPrime, res.witness);
    if (outFile) fs.writeFileSync(outFile, JSON.stringify(res) + '\n');
    return { found: true, nodes, verify: v };
  }
  return { found: false, nodes, timedOut: Date.now() > deadline, base: n0, j, r, free: free.length };
}

if (require.main === module) {
  const [baseFile, mPrime, target, j, maxsec, outFile] = process.argv.slice(2);
  console.log(JSON.stringify(run(baseFile, +mPrime, +target, +j, +(maxsec || 60), outFile)));
}
module.exports = { run };
