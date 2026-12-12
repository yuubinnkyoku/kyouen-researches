// colfull3.js — colfull with the v3 bitOf fix (v2 aliasing false fires).
// Column-structured exhaustive search for T=3a on a x b 2D grid
// (q=4 curve game). At T=3a every column (vertical line) must hold exactly 3
// points (4 in a column = 4 collinear = forbidden), so enumerating C(b,3)
// triples per column is COMPLETE for this level. Sequential trigger check
// within a triple handles quads with 2 or 3 points inside the triple.
'use strict';
const fs = require('fs');
const { genQuads2d } = require('./twod_capacity3.js');
const { forbidden4, forbidden4_rat } = require('./ablib.js');

const bitOf = (i) => [1 << (i & 31), i < 32 ? 0 : 1 << (i - 32)];

function verify3d(a, b, idxs) {
  const W = idxs.map(i => [Math.floor(i / b), i % b, 0]);
  const N = W.length;
  for (let i = 0; i < N; i++) for (let j = i+1; j < N; j++) for (let k = j+1; k < N; k++) for (let l = k+1; l < N; l++)
    if (forbidden4(W[i], W[j], W[k], W[l]) || forbidden4_rat(W[i], W[j], W[k], W[l])) return false;
  return true;
}

function colFull(a, b, deadlineMs) {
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
  const triples = [];
  for (let x = 0; x < a; x++) {
    const t = [];
    for (let i = 0; i < b; i++) for (let j = i+1; j < b; j++) for (let k = j+1; k < b; k++)
      t.push([x*b+i, x*b+j, x*b+k]);
    triples.push(t);
  }
  let nodes = 0, checks = 0, witness = null;
  const cur = [];
  function okPoint(p, m0, m1) {
    const tl = trig[p];
    for (let i = 0; i < tl.length; i++) { checks++; const t = tl[i]; if ((t[0] & m0) === t[0] && (t[1] & m1) === t[1]) return false; }
    return true;
  }
  function dfs(x, m0, m1) {
    if (witness !== null) return;
    if (x === a) { witness = cur.slice(); return; }
    nodes++;
    if ((nodes & 0xFFF) === 0 && Date.now() > deadlineMs) throw new Error('TIMEOUT');
    const tl = triples[x];
    for (let c = 0; c < tl.length; c++) {
      const [p, q, r] = tl[c];
      if (!okPoint(p, m0, m1)) continue;
      const bp = bitOf(p), m0p = m0 | bp[0], m1p = m1 | bp[1];
      if (!okPoint(q, m0p, m1p)) continue;
      const bq = bitOf(q), m0q = m0p | bq[0], m1q = m1p | bq[1];
      if (!okPoint(r, m0q, m1q)) continue;
      const br = bitOf(r);
      cur.push(p, q, r);
      dfs(x + 1, m0q | br[0], m1q | br[1]);
      cur.length -= 3;
      if (witness !== null) return;
    }
  }
  const t0 = Date.now();
  let status;
  try { dfs(0, 0, 0); status = witness !== null ? 'SAT' : 'UNSAT'; }
  catch (e) { if (e.message !== 'TIMEOUT') throw e; status = 'TIMEOUT'; }
  return { a, b, T: 3*a, status, nodes, checks, ms: Date.now() - t0,
    witness, witnessVerified: witness ? verify3d(a, b, witness) : null, nCol, nCirc };
}

if (require.main === module) {
  const a = +process.argv[2], b = +process.argv[3];
  const maxsec = +(process.argv[4] || 280);
  const out = process.argv[5] || null;
  const res = colFull(a, b, Date.now() + maxsec * 1000);
  console.log(`(${a},${b}) colfull T=${res.T}: ${res.status} nodes=${res.nodes} checks=${res.checks} ms=${res.ms} quads=${res.nCol + res.nCirc} verified=${res.witnessVerified}`);
  if (out) fs.writeFileSync(out, JSON.stringify(res, null, 1));
}
module.exports = { colFull };
