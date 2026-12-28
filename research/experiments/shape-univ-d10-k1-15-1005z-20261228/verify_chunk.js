'use strict';
// verify_chunk.js <kappa> <smin> <smax>: verify S10 vs engine on an s-chunk.
const { H } = require('./engine.js');
const { s10, partitions, par, parp } = require('./shape_d10.js');
const kap = parseInt(process.argv[2], 10);
const SMIN = parseInt(process.argv[3], 10);
const SMAX = parseInt(process.argv[4], 10);
const P = kap % 2 === 1 ? par : parp;
let tot = 0, bad = 0; const bads = [];
for (let s = SMIN; s <= SMAX; s++) {
  for (const X of partitions(s)) {
    tot++;
    const v = H(s - kap, X, s - kap - 10);
    if (v !== s10(s, X, P)) { bad++; if (bads.length < 10) bads.push(`s=${s} X=[${X}] v=${v} s10=${s10(s, X, P)}`); }
  }
}
console.log(`DEF${kap}-D10 s=${SMIN}..${SMAX} fams=${tot} bad=${bad}`);
bads.forEach(b => console.log('  ' + b));
process.exit(bad === 0 ? 0 : 1);
