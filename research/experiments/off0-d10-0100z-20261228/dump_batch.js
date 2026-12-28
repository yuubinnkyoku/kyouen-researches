'use strict';
// Batched dump for large s (single-process OOM at s=35): each invocation dumps
// families [i0, i1) of partition(s) into part files; concatenate + sort by
// original order via the manifest. Usage: node dump_batch.js S I0 I1 OUTFILE
const { H } = require('./engine.js');
function parts(n, max) {
  if (n === 0) return [[]];
  const out = [];
  for (let x = Math.min(n, max || n); x >= 1; x--)
    for (const p of parts(n - x, x)) out.push([x].concat(p));
  return out;
}
const S = parseInt(process.argv[2]);
const i0 = parseInt(process.argv[3]);
const i1 = parseInt(process.argv[4]);
const all = parts(S);
const out = [];
for (let i = i0; i < i1 && i < all.length; i++) {
  const X = all[i];
  out.push(S + ' ' + X.join(',') + ' ' + H(S, X, S - 10));
}
require('fs').writeFileSync(process.argv[5], out.join('\n') + (out.length ? '\n' : ''));
console.log('rows:', out.length);
