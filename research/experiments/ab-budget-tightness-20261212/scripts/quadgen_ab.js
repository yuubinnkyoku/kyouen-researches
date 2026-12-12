// quadgen_ab.js — forbidden-quad counting/generation for B(a,b,m).
// count <a> <b> <m1> <m2> : all forbidden 4-subsets (calibration vs K1936)
// feas  <a> <b> <m> <out>: feasible-mode quads (skips 4-in-column, 3+1) as JSON
'use strict';
const fs = require('fs');
const { genQuads, forbidden4 } = require('./ablib.js');
const mode = process.argv[2];
if (mode === 'count') {
  const a = +process.argv[3], b = +process.argv[4], m1 = +process.argv[5], m2 = +process.argv[6];
  for (let m = m1; m <= m2; m++) {
    const t0 = Date.now();
    const g = genQuads(a, b, m, forbidden4, 'countall');
    console.log(`B(${a},${b},${m}): ${g.count} quads (${((Date.now() - t0) / 1000).toFixed(1)}s)`);
  }
} else if (mode === 'feas') {
  const a = +process.argv[3], b = +process.argv[4], m = +process.argv[5], out = process.argv[6];
  const g = genQuads(a, b, m, forbidden4, 'feas');
  fs.writeFileSync(out, JSON.stringify({ a, b, m, count: g.count, quads: g.quads }));
  console.log(`B(${a},${b},${m}): ${g.count} feas quads -> ${out}`);
} else { console.error('usage: count <a> <b> <m1> <m2> | feas <a> <b> <m> <out>'); process.exit(1); }
