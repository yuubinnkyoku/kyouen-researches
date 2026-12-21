// verify_witnesses.js — independent re-verification of the 1115z cap2 tall/embedding kit.
// For every output/*.json with status SAT:
//   1. board bounds, no duplicates, <= 2 points per column (cap2 subspace)
//   2. ALL C(n,4) subsets checked with BOTH ablib predicates (forbidden4, forbidden4_rat)
//   3. Lemma S pair-sum distinctness across double columns (necessary condition)
// For UNSAT records: status/meta echo only (completeness rests on the calibrated engines).
// Plus: the FIXED universal witness for cap2(3,b) (b>=4) re-derived from scratch, and the
// cap(4,2)=5 / cap(5,2)=6 witnesses (transpose basis for the K2169 erratum).
// Plus: the 2+1+1 Diophantine criterion for 3-column witnesses, computed independently
// of ablib (integer arithmetic only):
//   double column at x=1 (middle), singles (0,p),(2,q): cocircular <=> 2A^2 = 8 + P^2 + Q^2
//   double column at x=0 (edge),  singles (1,p),(2,q): cocircular <=> 2P^2 - Q^2 = 8 + A^2
//   (A = v-u for the double pair {u,v}; P = 2p-(u+v); Q = 2q-(u+v); reflection for x=2.)
'use strict';
const fs = require('fs');
const path = require('path');
const { forbidden4, forbidden4_rat } = require('./ablib.js');

function checkConfig(a, b, idxs, opts) {
  const opts2 = opts || {};
  const pts = idxs.map(i => [Math.floor(i / b), i % b]);
  const n = pts.length;
  const errs = [];
  for (const [x, y] of pts) {
    if (!(x >= 0 && x < a && y >= 0 && y < b)) errs.push(`out of board (${x},${y})`);
  }
  const seen = new Set();
  for (const [x, y] of pts) { const k = x + ',' + y; if (seen.has(k)) errs.push(`dup (${x},${y})`); seen.add(k); }
  const perCol = new Map();
  for (const [x] of pts) perCol.set(x, (perCol.get(x) || 0) + 1);
  for (const [x, c] of perCol) if (c > 2) errs.push(`column ${x} has ${c} points (k>2)`);
  let badQuads = 0;
  const W = pts.map(([x, y]) => [x, y, 0]);
  for (let i = 0; i < n; i++) for (let j = i + 1; j < n; j++) for (let k = j + 1; k < n; k++) for (let l = k + 1; l < n; l++) {
    if (forbidden4(W[i], W[j], W[k], W[l]) || forbidden4_rat(W[i], W[j], W[k], W[l])) badQuads++;
  }
  if (badQuads) errs.push(`${badQuads} forbidden quads`);
  // Lemma S: pair sums of double columns must be pairwise distinct
  const sumByCol = new Map();
  for (const [x, y] of pts) { if (!sumByCol.has(x)) sumByCol.set(x, []); sumByCol.get(x).push(y); }
  const doubles = [];
  for (const [x, ys] of sumByCol) if (ys.length === 2) doubles.push([x, ys[0] + ys[1]]);
  for (let i = 0; i < doubles.length; i++) for (let j = i + 1; j < doubles.length; j++)
    if (doubles[i][1] === doubles[j][1]) errs.push(`pair-sum collision cols ${doubles[i][0]},${doubles[j][0]} (s=${doubles[i][1]})`);
  // 2+1+1 Diophantine criterion for 3-column witnesses (independent of ablib)
  if (opts2.threeCol && a === 3) {
    const colPts = [0, 1, 2].map(x => pts.filter(p => p[0] === x).map(p => p[1]).sort((u, v) => u - v));
    let diophBad = 0;
    for (let d = 0; d < 3; d++) {
      if (colPts[d].length !== 2) continue;
      const [u, v] = colPts[d], A = v - u, U = u + v;
      const others = [0, 1, 2].filter(x => x !== d);
      for (const p of colPts[others[0]]) for (const q of colPts[others[1]]) {
        const P = 2 * p - U, Q = 2 * q - U;
        let hit = false;
        if (d === 1) hit = (2 * A * A === 8 + P * P + Q * Q); // middle double: singles at x=0 and x=2
        else {
          // edge double at x=d: singles at the other two columns; nearer single is "p" (dist 1), farther "q" (dist 2)
          const near = d === 0 ? colPts[1] : colPts[1]; // x=1 is always the nearer column
          const far = d === 0 ? colPts[2] : colPts[0];
          const Pn = 2 * p - U, Qn = 2 * q - U;
          hit = (2 * Pn * Pn - Qn * Qn === 8 + A * A) || (2 * Qn * Qn - Pn * Pn === 8 + A * A);
        }
        if (hit) diophBad++;
      }
    }
    if (diophBad) errs.push(`${diophBad} 2+1+1 Diophantine cocircular hits`);
  }
  return errs;
}

function main() {
  const cand = [path.join(__dirname, 'output'), path.join(__dirname, '..', 'output')];
  const outDir = cand.find(d => fs.existsSync(d));
  if (!outDir) { console.error('no output dir found'); process.exit(2); }
  const files = fs.readdirSync(outDir).filter(f => f.endsWith('.json')).sort();
  let ok = 0, bad = 0; const lines = [];
  for (const f of files) {
    let r;
    try { r = JSON.parse(fs.readFileSync(path.join(outDir, f), 'utf8')); } catch (e) { lines.push(`SKIP  ${f} (parse)`); continue; }
    if (r.status === 'SAT') {
      const errs = checkConfig(r.a, r.b, r.witness, { threeCol: r.a === 3 });
      if (errs.length === 0 && r.witness && r.witness.length === r.T) { ok++; lines.push(`OK    ${f} (${r.a}x${r.b}@${r.T}) witness valid`); }
      else { bad++; lines.push(`BAD   ${f}: ${errs.join('; ') || 'witness length != T'}`); }
    } else if (r.status === 'UNSAT' || r.status === 'TIMEOUT') {
      lines.push(`NOTE  ${f} (${r.a}x${r.b}@${r.T}) ${r.status} nodes=${r.nodes} (engine completeness, no witness)`);
    } else { lines.push(`SKIP  ${f}`); }
  }
  // Fixed universal witness for cap2(3,b), b >= 4: cols {0,1},{1,2},{1,3} (sums 1,3,4)
  const w3 = [0, 1, 1 * 1 + 1, 1 * 1 + 2, 2 * 1 + 1, 2 * 1 + 3]; // placeholder, replaced below per b
  for (let b = 4; b <= 30; b++) {
    const idx = [0 * b + 0, 0 * b + 1, 1 * b + 1, 1 * b + 2, 2 * b + 1, 2 * b + 3];
    const errs = checkConfig(3, b, idx, { threeCol: true });
    if (errs.length) { bad++; lines.push(`BAD   fixed cap2(3,${b}) witness: ${errs.join('; ')}`); }
    else { ok++; if (b === 4 || b === 30) lines.push(`OK    fixed cap2(3,${b}) universal witness valid (b=4..30 swept)`); }
  }
  // cap(4,2)=5 and cap(5,2)=6 witnesses (K2169 erratum basis, transposed machine SAT records)
  const e42 = checkConfig(4, 2, [0, 1, 2, 5, 6], {});
  if (e42.length) { bad++; lines.push(`BAD   cap(4,2)@5 witness: ${e42.join('; ')}`); } else { ok++; lines.push('OK    cap(4,2)@5 witness valid (=> cap(2,4) >= 5 by transpose)'); }
  const e52 = checkConfig(5, 2, [0, 2, 3, 4, 7, 9], {});
  if (e52.length) { bad++; lines.push(`BAD   cap(5,2)@6 witness: ${e52.join('; ')}`); } else { ok++; lines.push('OK    cap(5,2)@6 witness valid (=> cap(2,5) >= 6, K2153 consistent)'); }
  lines.push(`FINAL verify_ok=${ok} verify_bad=${bad}`);
  console.log(lines.join('\n'));
  process.exit(bad === 0 ? 0 : 1);
}
main();
