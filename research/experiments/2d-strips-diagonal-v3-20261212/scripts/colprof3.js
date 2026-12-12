// colprof3.js — profile-structured exhaustive search for level T on a x b grid
// (q=4 curve game), v3 sound masks. Complete for level T: any safe T-set has
// column counts k_x <= 3 (4 in a column = collinear) summing to T, so
// enumerating all column-size assignments and all per-column subsets is a
// complete enumeration of candidate T-sets. Sequential trigger check within a
// column handles quads with 2-3 points inside the newly added subset.
'use strict';
const fs = require('fs');
const { genQuads2d } = require('./twod_capacity3.js');
const { forbidden4, forbidden4_rat } = require('./ablib.js');

const bitOf = (i) => i < 32 ? [1 << i, 0] : [0, 1 << (i - 32)];

function verify3d(a, b, idxs) {
  const W = idxs.map(i => [Math.floor(i / b), i % b, 0]);
  const N = W.length;
  for (let i = 0; i < N; i++) for (let j = i+1; j < N; j++) for (let k = j+1; k < N; k++) for (let l = k+1; l < N; l++)
    if (forbidden4(W[i], W[j], W[k], W[l]) || forbidden4_rat(W[i], W[j], W[k], W[l])) return false;
  return true;
}

function colProf(a, b, T, deadlineMs) {
  const { quads, nCol, nCirc } = genQuads2d(a, b);
  const n = a * b;
  const trig = Array.from({ length: n }, () => []);
  for (const [i, j, k, l] of quads) {
    const bi = bitOf(i), bj = bitOf(j), bk = bitOf(k), bl = bitOf(l);
    trig[i].push([bj[0]|bk[0]|bl[0], bj[1]|bk[1]|bl[1]]);
    trig[j].push([bi[0]|bk[0]|bl[0], bi[1]|bk[1]|bl[1]]);
    trig[k].push([bi[0]|bj[0]|bl[0], bi[1]|bj[1]|bl[1]]);
    trig[l].push([bi[0]|bj[0]|bk[0], bi[1]|bj[1]|bk[1]]);
  }
  // per column x: subsets of size k (k=0..3) as arrays of point indices
  const subsets = [];
  for (let x = 0; x < a; x++) {
    const byK = [[[]]];
    for (let k = 1; k <= 3; k++) {
      const t = [];
      for (let i = 0; i < b; i++) for (let j = i+1; j < b; j++) {
        if (k === 1) { t.push([x*b+i]); continue; }
        if (k === 2) { t.push([x*b+i, x*b+j]); continue; }
        for (let m = j+1; m < b; m++) t.push([x*b+i, x*b+j, x*b+m]);
      }
      byK.push(t);
    }
    subsets.push(byK);
  }
  let nodes = 0, checks = 0, witness = null, profiles = 0;
  const cur = [];
  function okPoint(p, m0, m1) {
    const tl = trig[p];
    for (let i = 0; i < tl.length; i++) { checks++; const t = tl[i]; if ((t[0] & m0) === t[0] && (t[1] & m1) === t[1]) return false; }
    return true;
  }
  function dfs(x, rem, m0, m1) {
    if (witness !== null) return;
    if (x === a) { if (rem === 0) { profiles++; witness = cur.slice(); } return; }
    nodes++;
    if ((nodes & 0xFFF) === 0 && Date.now() > deadlineMs) throw new Error('TIMEOUT');
    const maxK = Math.min(3, rem, rem <= 3 * (a - 1 - x) ? 3 : rem - 3 * (a - 1 - x));
    // try k = 0..min(3, rem) but must leave feasible remainder: rem-k <= 3*(a-1-x)
    for (let k = 0; k <= Math.min(3, rem); k++) {
      if (rem - k > 3 * (a - 1 - x)) continue;
      if (rem - k < 0) continue;
      for (const sub of subsets[x][k]) {
        let nm0 = m0, nm1 = m1, ok = true;
        for (const p of sub) {
          if (!okPoint(p, nm0, nm1)) { ok = false; break; }
          const bp = bitOf(p); nm0 |= bp[0]; nm1 |= bp[1];
        }
        if (!ok) continue;
        for (const p of sub) cur.push(p);
        dfs(x + 1, rem - k, nm0, nm1);
        cur.length -= sub.length;
        if (witness !== null) return;
      }
    }
  }
  const t0 = Date.now();
  let status;
  try { dfs(0, T, 0, 0); status = witness !== null ? 'SAT' : 'UNSAT'; }
  catch (e) { if (e.message !== 'TIMEOUT') throw e; status = 'TIMEOUT'; }
  return { a, b, T, status, nodes, checks, profilesCompleted: status === 'UNSAT' ? profiles : null,
    ms: Date.now() - t0, witness, witnessVerified: witness ? verify3d(a, b, witness) : null, nCol, nCirc };
}

if (require.main === module) {
  const a = +process.argv[2], b = +process.argv[3], T = +process.argv[4];
  const maxsec = +(process.argv[5] || 280);
  const out = process.argv[6] || null;
  const res = colProf(a, b, T, Date.now() + maxsec * 1000);
  console.log(`(${a},${b}) colprof3 T=${T}: ${res.status} nodes=${res.nodes} checks=${res.checks} ms=${res.ms} quads=${res.nCol + res.nCirc} verified=${res.witnessVerified}`);
  if (out) fs.writeFileSync(out, JSON.stringify(res, null, 1));
}
module.exports = { colProf };
