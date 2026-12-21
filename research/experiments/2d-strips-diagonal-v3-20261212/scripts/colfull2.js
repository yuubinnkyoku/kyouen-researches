// colfull2.js — optimized column-structured search for T=3a on a x b grid.
// Completeness argument identical to colfull.js (every column exactly 3; 3+1
// column splits never forbidden: a circle meets a line <=2 times). Optimizations:
//  (1) per-point trigger lists pre-split by column depth: A[p] = quads with the
//      other 3 points in earlier columns; pairTrig[p][mate] = quads with 1 mate
//      in the same column + 2 points in earlier columns (checked when the mate
//      is already placed). No 3-mate case exists (3 collinear + 1 never concyclic,
//      4 collinear needs a full column).
//  (2) y-reflection canonical cut on the first column (T <= reflect(T)): sound
//      because reflecting a full solution yields a full solution.
'use strict';
const fs = require('fs');
const { genQuads2d } = require('./twod_capacity2.js');
const { forbidden4, forbidden4_rat } = require('./ablib.js');

const bitOf = (i) => [1 << (i & 31), i < 32 ? 0 : 1 << (i - 32)];

function verify3d(a, b, idxs) {
  const W = idxs.map(i => [Math.floor(i / b), i % b, 0]);
  const N = W.length;
  for (let i = 0; i < N; i++) for (let j = i+1; j < N; j++) for (let k = j+1; k < N; k++) for (let l = k+1; l < N; l++)
    if (forbidden4(W[i], W[j], W[k], W[l]) || forbidden4_rat(W[i], W[j], W[k], W[l])) return false;
  return true;
}

function colFull2(a, b, deadlineMs) {
  const { quads, nCol, nCirc } = genQuads2d(a, b);
  const n = a * b;
  const colOf = (i) => Math.floor(i / b);
  // A[p]: 3-point masks (earlier cols) ; pairTrig[p]: Map mate -> [2-point masks]
  const A = Array.from({ length: n }, () => []);
  const pairTrig = Array.from({ length: n }, () => new Map());
  for (const [i, j, k, l] of quads) {
    const pts = [i, j, k, l];
    for (let v = 0; v < 4; v++) {
      const p = pts[v], others = pts.filter((_, w) => w !== v);
      const cp = colOf(p), co = others.map(colOf);
      const sameCol = co.filter(c => c === cp).length;
      if (sameCol === 0) {
        const m = others.map(bitOf);
        A[p].push([m[0][0]|m[1][0]|m[2][0], m[0][1]|m[1][1]|m[2][1]]);
      } else if (sameCol === 1) {
        const mate = others.find(q => colOf(q) === cp);
        const rest = others.filter(q => q !== mate);
        const r0 = bitOf(rest[0]), r1 = bitOf(rest[1]);
        const mask = [r0[0]|r1[0], r0[1]|r1[1]];
        if (!pairTrig[p].has(mate)) pairTrig[p].set(mate, []);
        pairTrig[p].get(mate).push(mask);
      }
      // sameCol >= 2 impossible: 2 in col + 2 elsewhere means the quad has 2
      // points on one vertical line and 2 more elsewhere -> handled when the
      // OTHER 2 are placed? NO: quad {p,m} in col cp + {s,t} in earlier col:
      // sameCol counts others in cp = 1 (mate) -> pairTrig. sameCol==2 would
      // mean 3 of the quad in one column +1: never forbidden, and genQuads2d
      // never emits it (3 collinear + 1 cannot be concyclic or collinear).
    }
  }
  const triples = [];
  for (let x = 0; x < a; x++) {
    const t = [];
    for (let i = 0; i < b; i++) for (let j = i+1; j < b; j++) for (let k = j+1; k < b; k++)
      t.push([x*b+i, x*b+j, x*b+k]);
    triples.push(t);
  }
  // y-reflection on first column: triple [p,q,r] -> reflected indices
  const refl = (i) => (Math.floor(i / b)) * b + (b - 1 - (i % b));
  let nodes = 0, checks = 0, witness = null;
  const cur = [];
  function checkA(p, m0, m1) {
    const l = A[p];
    for (let i = 0; i < l.length; i++) { checks++; const t = l[i]; if ((t[0] & m0) === t[0] && (t[1] & m1) === t[1]) return false; }
    return true;
  }
  function checkPair(p, mate, m0, m1) {
    const l = pairTrig[p].get(mate);
    if (!l) return true;
    for (let i = 0; i < l.length; i++) { checks++; const t = l[i]; if ((t[0] & m0) === t[0] && (t[1] & m1) === t[1]) return false; }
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
      if (x === 0) {
        // canonical cut: skip if triple > its y-reflection
        const rp = refl(p), rq = refl(q), rr = refl(r);
        if (p > rp || (p === rp && (q > rq || (q === rq && r > rr)))) continue;
      }
      if (!checkA(p, m0, m1)) continue;
      const bp = bitOf(p), m0p = m0 | bp[0], m1p = m1 | bp[1];
      if (!checkA(q, m0p, m1p) || !checkPair(q, p, m0, m1)) continue;
      const bq = bitOf(q), m0q = m0p | bq[0], m1q = m1p | bq[1];
      if (!checkA(r, m0q, m1q) || !checkPair(r, p, m0, m1) || !checkPair(r, q, m0, m1)) continue;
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
  const res = colFull2(a, b, Date.now() + maxsec * 1000);
  console.log(`(${a},${b}) colfull2 T=${res.T}: ${res.status} nodes=${res.nodes} checks=${res.checks} ms=${res.ms} quads=${res.nCol + res.nCirc} verified=${res.witnessVerified}`);
  if (out) fs.writeFileSync(out, JSON.stringify(res, null, 1));
}
module.exports = { colFull2 };
