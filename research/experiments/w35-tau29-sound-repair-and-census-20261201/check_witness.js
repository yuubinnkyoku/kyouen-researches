// Verify that the K1477-published 29-point witness is a blocking set of the
// PUBLISHED board labeling (research/experiments/w35-tau29-.../board.txt of
// the main branch), and print its line-count histogram.
// usage: node check_witness.js <published_board.txt>
const fs = require('fs');
const W = [1,7,14,19,20,24,35,39,44,47,49,57,62,67,69,72,73,85,90,95,99,103,108,112,113,123,125,131,141];
const toks = fs.readFileSync(process.argv[2], 'utf8').trim().split(/\s+/).map(Number);
const NP = toks[0], NL = toks[1], SPL = (toks.length - 2) / NL;
const linePt = new Int32Array(NL * SPL);
for (let i = 0; i < NL * SPL; i++) linePt[i] = toks[2 + i];
const inW = new Uint8Array(NP);
for (const p of W) { if (p < 0 || p >= NP) throw new Error('witness point out of range: ' + p); inW[p] = 1; }
const hist = new Map();
let uncovered = 0;
for (let i = 0; i < NL; i++) {
  let c = 0;
  for (let j = 0; j < SPL; j++) if (inW[linePt[i * SPL + j]]) c++;
  if (c === 0) uncovered++;
  hist.set(c, (hist.get(c) || 0) + 1);
}
console.log('NP=' + NP + ' NL=' + NL + ' witness_size=' + W.length);
console.log('uncovered_lines=' + uncovered);
const h = [...hist.entries()].sort((a, b) => a[0] - b[0]);
console.log('histogram=' + h.map(([k, v]) => k + ':' + v).join(' '));
let s1 = 0, s2 = 0;
for (const [c, n] of h) { s1 += (c - 1) * n; s2 += c * (c - 1) / 2 * n; }
console.log('sum(c-1)=' + s1 + '  sum(C(c,2))=' + s2 + '  budget 6K-NL=' + (6 * W.length - NL));
if (uncovered === 0) console.log('WITNESS BLOCKING: yes'); else console.log('WITNESS BLOCKING: NO');
