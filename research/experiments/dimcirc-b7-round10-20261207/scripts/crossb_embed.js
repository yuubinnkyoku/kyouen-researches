// crossb_embed.js — id-preserving embedding B(2,b,m) -> B(2,b',m) (b' >= b, same m).
// id = x + 2*(y + b*z) in source; target id = x + 2*(y + b'*z).
'use strict';
const fs = require('fs');
const [inp, outp, b2] = process.argv.slice(2);
const w = JSON.parse(fs.readFileSync(inp, 'utf8'));
const [a, b, m] = w.box;
const B2 = parseInt(b2, 10);
const src = w.witness ?? w;
const ids = src.map(p => {
  const x = p % 2, t = (p - x) / 2, y = t % b, z = (t - y) / b;
  return x + 2 * (y + B2 * z);
}).sort((p, q) => p - q);
if (new Set(ids).size !== ids.length) throw new Error('collision');
fs.writeFileSync(outp, JSON.stringify({ box: [2, B2, m], target: w.target ?? ids.length, witness: ids,
  source: 'cross-b embedding of ' + inp.split('/').pop() + ' (K1857 monotonicity)' }, null, 1));
console.log(JSON.stringify({ in_box: [2, b, m], out_box: [2, B2, m], size: ids.length }));
