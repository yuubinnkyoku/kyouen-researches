// augment_search.js — SAT witness by base + augmentation.
// Given a valid base config S in B(a,b,m') (heights < m'), search for r extra
// stones at free positions so that S ∪ T is valid (no forbidden quad) and
// |S ∪ T| = target. Only quads containing >= 1 new stone are checked (others
// are safe since S is valid). DFS over free positions with incremental check.
// Usage: node augment_search.js <baseJson> <mPrime> <target> [maxsec] [outJson]
'use strict';
const fs = require('fs');
const { forbidden4, forbidden4_rat } = require('./quadgen_ab.js');
const { verify } = require('./verify_witness_ab.js');

function run(baseFile, mPrime, target, maxsec, outFile) {
  const data = JSON.parse(fs.readFileSync(baseFile, 'utf8'));
  const a = data.a, b = data.b;
  const C = a * b;
  const baseCols = data.witness.cols.map(v => v & ((1 << mPrime) - 1));
  const basePts = [];
  for (let c = 0; c < C; c++) for (let h = 0; h < mPrime; h++)
    if (baseCols[c] & (1 << h)) basePts.push([Math.floor(c / b), c % b, h]);
  const r = target - basePts.length;
  if (r <= 0) throw new Error('base already >= target');
  const free = [];
  for (let c = 0; c < C; c++) for (let h = 0; h < mPrime; h++)
    if (!(baseCols[c] & (1 << h))) free.push([Math.floor(c / b), c % b, h]);
  const deadline = Date.now() + maxsec * 1000;
  let nodes = 0, found = null;
  const cur = basePts.slice();

  function safeWith(p) { // check p against all triples of cur
    const n = cur.length;
    for (let i = 0; i < n; i++) for (let j = i + 1; j < n; j++) for (let k = j + 1; k < n; k++) {
      if (forbidden4(p, cur[i], cur[j], cur[k])) return false;
      if (forbidden4_rat(p, cur[i], cur[j], cur[k])) return false;
    }
    return true;
  }

  function dfs(start, depth) {
    if (found) return true;
    if (depth === r) {
      found = cur.slice(); return true;
    }
    if (Date.now() > deadline) return false;
    for (let idx = start; idx < free.length; idx++) {
      nodes++;
      const p = free[idx];
      if (!safeWith(p)) continue;
      cur.push(p);
      // column cap 3
      const cid = p[0] * b + p[1];
      let cnt = 0; for (const q of cur) if (q[0] * b + q[1] === cid) cnt++;
      if (cnt <= 3) dfs(idx + 1, depth + 1);
      cur.pop();
      if (found) return true;
      if (Date.now() > deadline) return false;
    }
    return false;
  }
  dfs(0, 0);
  const timedOut = Date.now() > deadline && !found;
  if (found) {
    const cols = new Array(C).fill(0);
    for (const p of found) cols[p[0] * b + p[1]] |= (1 << p[2]);
    const k = cols.map(v => { let c = 0, x = v; while (x) { c++; x &= x - 1; } return c; });
    const res = { a, b, m: mPrime, witness: { k, cols } };
    const v = verify(a, b, mPrime, res.witness);
    if (outFile) fs.writeFileSync(outFile, JSON.stringify(res) + '\n');
    return { found: true, nodes, size: found.length, verify: v };
  }
  return { found: false, nodes, timedOut, base: basePts.length, r, free: free.length };
}

if (require.main === module) {
  const [baseFile, mPrime, target, maxsec, outFile] = process.argv.slice(2);
  console.log(JSON.stringify(run(baseFile, +mPrime, +target, +(maxsec || 60), outFile)));
}
module.exports = { run };
