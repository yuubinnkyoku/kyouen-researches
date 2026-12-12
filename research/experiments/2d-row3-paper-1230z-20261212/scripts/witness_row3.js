'use strict';
// witness_row3.js — lower-bound witnesses for the a=3 row, ablib-verified.
const { forbidden4, forbidden4_rat } = require('./ablib.js');
function valid(S) {
  const n = S.length;
  for (let i = 0; i < n; i++) for (let j = i+1; j < n; j++) for (let k = j+1; k < n; k++) for (let l = k+1; l < n; l++) {
    const q = [S[i], S[j], S[k], S[l]].map(p => [p[0], p[1], 0]);
    if (forbidden4(q[0], q[1], q[2], q[3]) || forbidden4_rat(q[0], q[1], q[2], q[3])) return false;
  }
  return true;
}
function findWitness(a, b, T) {
  // deterministic DFS over cells in index order
  const cells = [];
  for (let x = 0; x < a; x++) for (let y = 0; y < b; y++) cells.push([x, y]);
  const S = [];
  function dfs(start) {
    if (S.length === T) return true;
    for (let i = start; i < cells.length; i++) {
      S.push(cells[i]);
      if (valid(S) && dfs(i + 1)) return true;
      S.pop();
    }
    return false;
  }
  if (dfs(0)) return S.map(p => p.join(','));
  return null;
}
const out = {};
for (const [a, b, T] of [[3,3,5],[3,4,6],[3,5,7],[3,6,8],[3,7,9]]) {
  const w = findWitness(a, b, T);
  out[`${a}x${b}`] = { T, witness: w, valid: w ? valid(w.map(s => s.split(',').map(Number))) : false };
  console.log(`(${a},${b})@${T}: ${w ? 'witness ' + JSON.stringify(w) : 'NONE'} valid=${out[`${a}x${b}`].valid}`);
}
require('fs').writeFileSync(__dirname + '/../output/output_witnesses.json', JSON.stringify(out, null, 1));
