// transpose_2bm.js — cross-box transpose map for B(2,b,m) witnesses.
//
// Lemma (round25): the reflection tau(x,y,z) = (x,z,y) is an isometry of R^3
// (reflection across the plane y=z), hence preserves collinearity and
// concyclicity of any point set. It maps B(2,b,m) = {0,1} x [0,b) x [0,m)
// bijectively onto B(2,m,b). Safe sets correspond bijectively, therefore
//   K_circ(2,b,m) = K_circ(2,m,b)        (b <-> m transpose symmetry).
// This tool applies tau to a witness JSON {box:[2,b,m], witness:[ids]} and
// emits the image witness in B(2,m,b) for independent catalog-free checking.
//
// id convention (both boxes): id = x + 2*(y + B*z) with B = the box's b.
//
// Usage: node transpose_2bm.js <in.json> <out.json>
'use strict';
const fs = require('fs');
const [inp, outp] = process.argv.slice(2);
const w = JSON.parse(fs.readFileSync(inp, 'utf8'));
const [a, b, m] = w.box;
if (a !== 2) throw new Error('only a=2 boxes');
const src = w.witness ?? w;
const pts = src.map(p => [p % 2, Math.floor(p / 2) % b, Math.floor(p / (2 * b))]);
// tau: (x,y,z) -> (x,z,y); target box B(2,m,b): y' in [0,m), z' in [0,b)
const B2 = m; // target box's b parameter
const ids = pts.map(([x, y, z]) => x + 2 * (z + B2 * y)).sort((p, q) => p - q);
if (new Set(ids).size !== ids.length) throw new Error('collision under tau');
const rec = {
  box: [2, m, b],
  target: w.target ?? ids.length,
  witness: ids,
  source: 'transpose (x,y,z)->(x,z,y) of ' + (inp.split('/').pop()),
  lemma: 'K_circ(2,b,m) = K_circ(2,m,b) via reflection across y=z (round25)'
};
fs.writeFileSync(outp, JSON.stringify(rec, null, 1));
console.log(JSON.stringify({ in_box: [2, b, m], out_box: [2, m, b], size: ids.length, out: outp }));