// lssearch_ab.js — local search (simulated annealing) for SAT witness discovery
// on B(a,b,m) with a FIXED column profile k. Search over height assignments.
// Objective: 10 * (#forbidden quads fully present) + (#pair-sum collisions).
// Pair-sum collisions are necessary conditions for violations (K2150 Thm A),
// included to smooth the landscape. NOT a complete search: any witness found
// must be verified by verify_witness_ab.js (both predicates). UNSAT claims
// cannot be made from this tool.
// Usage: node lssearch_ab.js <a> <b> <m> <k1,k2,...,kC> <maxsec> <outJson> [seed]
'use strict';
const fs = require('fs');
const { genQuadsFlat } = require('./quadgen_ab.js');

function popcount(x) { let c = 0; while (x) { c++; x &= x - 1; } return c; }

function run(a, b, m, k, maxsec, outFile, seed) {
  const C = a * b;
  const N = k.reduce((s, v) => s + v, 0);
  const { flat, count } = genQuadsFlat(a, b, m, 'ptolemy');
  // feasible quads wrt profile
  const quads = [];
  for (let qi = 0; qi < count; qi++) {
    const ent = new Map();
    for (let t = 0; t < 4; t++) {
      const pid = flat[qi * 4 + t];
      const c = Math.floor(pid / m);
      ent.set(c, (ent.get(c) || 0) | (1 << (pid % m)));
    }
    let feas = true;
    for (const [c, msk] of ent) if (popcount(msk) > k[c]) { feas = false; break; }
    if (feas) quads.push([flat[qi*4], flat[qi*4+1], flat[qi*4+2], flat[qi*4+3]]);
  }
  const ptQuads = Array.from({ length: C * m }, () => []);
  for (let qi = 0; qi < quads.length; qi++)
    for (const pid of quads[qi]) ptQuads[pid].push(qi);

  let rngState = (seed || 12345) >>> 0;
  const rnd = () => { rngState = (Math.imul(rngState, 1664525) + 1013904223) >>> 0; return rngState / 4294967296; };

  const heights = k.map((kk) => {
    const hs = []; while (hs.length < kk) { const h = Math.floor(rnd() * m); if (!hs.includes(h)) hs.push(h); }
    return hs.sort((x, y) => x - y);
  });
  const o = new Uint8Array(C * m);
  const occSync = () => { o.fill(0); for (let c = 0; c < C; c++) for (const h of heights[c]) o[c * m + h] = 1; };
  occSync();

  const sumCnt = new Map();
  let collisions = 0;
  function addSum(s, d) {
    const c0 = sumCnt.get(s) || 0, c1 = c0 + d;
    if (c0 > 1) collisions -= c0 * (c0 - 1) / 2;
    if (c1 > 1) collisions += c1 * (c1 - 1) / 2;
    if (c1 === 0) sumCnt.delete(s); else sumCnt.set(s, c1);
  }
  const colSums = (hs, excl) => { const out = [];
    for (let i = 0; i < hs.length; i++) { if (i === excl) continue;
      for (let j = i + 1; j < hs.length; j++) { if (j === excl) continue; out.push(hs[i] + hs[j]); } }
    return out; };
  for (let c = 0; c < C; c++) for (const s of colSums(heights[c], -1)) addSum(s, 1);

  const quadFull = new Uint8Array(quads.length);
  let viol = 0;
  for (let qi = 0; qi < quads.length; qi++) {
    let f = 1; for (const pid of quads[qi]) if (!o[pid]) { f = 0; break; }
    quadFull[qi] = f; viol += f;
  }
  let obj = 10 * viol + collisions;
  let bestObj = obj, best = heights.map(hs => hs.slice());
  const deadline = Date.now() + maxsec * 1000;
  let moves = 0, restarts = 0, T = 2.0;

  function tryMove() {
    const c = Math.floor(rnd() * C);
    const kk = heights[c].length;
    if (kk === 0 || kk === m) return;
    const i = Math.floor(rnd() * kk);
    const h2 = Math.floor(rnd() * m);
    if (heights[c].includes(h2)) return;
    const h1 = heights[c][i];
    const p1 = c * m + h1, p2 = c * m + h2;
    const affected = [];
    const seen = new Set();
    for (const qi of ptQuads[p1]) if (!seen.has(qi)) { seen.add(qi); affected.push(qi); }
    for (const qi of ptQuads[p2]) if (!seen.has(qi)) { seen.add(qi); affected.push(qi); }
    o[p1] = 0; o[p2] = 1;
    let dviol = 0;
    for (const qi of affected) {
      let f = 1; for (const pid of quads[qi]) if (!o[pid]) { f = 0; break; }
      if (f !== quadFull[qi]) dviol += f - quadFull[qi];
    }
    const oldS = colSums(heights[c], i);
    const newH = heights[c].slice(); newH.splice(i, 1); newH.push(h2); newH.sort((x, y) => x - y);
    const newS = colSums(newH, -1);
    for (const s of oldS) addSum(s, -1);
    for (const s of newS) addSum(s, 1);
    const objNew = 10 * (viol + dviol) + collisions;
    if (objNew <= obj || rnd() < Math.exp((obj - objNew) / T)) {
      heights[c] = newH; viol += dviol; obj = objNew;
      for (const qi of affected) { let f = 1; for (const pid of quads[qi]) if (!o[pid]) { f = 0; break; } quadFull[qi] = f; }
      if (obj < bestObj) { bestObj = obj; best = heights.map(hs => hs.slice()); }
    } else {
      o[p1] = 1; o[p2] = 0;
      for (const s of newS) addSum(s, -1);
      for (const s of oldS) addSum(s, 1);
    }
  }

  while (Date.now() < deadline) {
    for (let s = 0; s < 200; s++) { moves++; tryMove(); }
    T = Math.max(0.25, T * 0.9995);
    if (bestObj === 0) break;
    if (obj > 60 && rnd() < 0.03) { // random restart from best or random
      restarts++;
      const fromBest = rnd() < 0.5;
      for (let c = 0; c < C; c++) for (const s of colSums(heights[c], -1)) addSum(s, -1);
      for (let c = 0; c < C; c++) {
        const hs = fromBest ? best[c].slice() : [];
        if (!fromBest) while (hs.length < k[c]) { const h = Math.floor(rnd() * m); if (!hs.includes(h)) hs.push(h); }
        heights[c] = hs.sort((x, y) => x - y);
        for (const s of colSums(hs, -1)) addSum(s, 1);
      }
      occSync();
      viol = 0;
      for (let qi = 0; qi < quads.length; qi++) { let f = 1; for (const pid of quads[qi]) if (!o[pid]) { f = 0; break; } quadFull[qi] = f; viol += f; }
      obj = 10 * viol + collisions;
      T = 2.0;
    }
  }
  const found = bestObj === 0;
  const hs = found ? best : best;
  const cols = new Array(C).fill(0);
  for (let c = 0; c < C; c++) for (const h of hs[c]) cols[c] |= (1 << h);
  const res = { a, b, m, N, found, profile: k, objective: bestObj, moves, restarts, witnessCols: cols };
  if (found && outFile) {
    fs.writeFileSync(outFile, JSON.stringify({ a, b, m, witness: { k: k.slice(), cols } }) + '\n');
  }
  return res;
}

if (require.main === module) {
  const [a, b, m, kstr, maxsec, outFile, seed] = process.argv.slice(2);
  const k = kstr.split(',').map(Number);
  console.log(JSON.stringify(run(+a, +b, +m, k, +(maxsec || 60), outFile, +(seed || 12345))));
}
module.exports = { run };
