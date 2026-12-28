'use strict';
// verify_s10.js <kappa>... : verify S10 vs engine per kappa, SMAX env (default 24).
const { H } = require('./engine.js');
const { s10, partitions, par, parp } = require('./shape_d10.js');
const kaps = process.argv.slice(2).map(Number).filter(k => k >= 1);
const SMAX = parseInt(process.env.SMAX || '24', 10);
let coreBad = 0, coreTot = 0;
for (const kap of kaps) {
  const P = kap % 2 === 1 ? par : parp;
  const smin = 10 + kap;
  let tot = 0, bad = 0; const bads = [];
  for (let s = smin; s <= SMAX; s++) {
    for (const X of partitions(s)) {
      tot++;
      const v = H(s - kap, X, s - kap - 10);
      if (v !== s10(s, X, P)) { bad++; if (bads.length < 10) bads.push(`s=${s} X=[${X}] v=${v} s10=${s10(s, X, P)}`); }
    }
  }
  console.log(`S10 DEF${kap}-D10 (P=${kap % 2 === 1 ? 'par' : 'parp'}): s=${smin}..${SMAX} fams=${tot} bad=${bad}`);
  bads.forEach(b => console.log('  ' + b));
  coreBad += bad; coreTot += tot;
}
console.log(`TOTAL fams=${coreTot} bad=${coreBad}`);
process.exit(coreBad === 0 ? 0 : 1);
