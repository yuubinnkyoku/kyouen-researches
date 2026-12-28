'use strict';
// Sanity re-verification of the three bridged D10 laws vs the pinned engine.
const { H } = require('./engine.js');
const { def1d10claim } = require('./claims_def1d10.js');
const { def2d10claim } = require('./claims_def2d10.js');
const { def3d10claim } = require('./claims_def3d10.js');
function partitions(s) {
  const fams = [];
  (function rec(rem, max, cur) {
    if (rem === 0) { fams.push(cur.slice()); return; }
    for (let x = Math.min(max, rem); x >= 1; x--) { cur.push(x); rec(rem - x, x, cur); cur.pop(); }
  })(s, s, []);
  return fams;
}
function check(kap, claim, smin, smax, label) {
  let tot = 0, bad = 0; const bads = [];
  for (let s = smin; s <= smax; s++) for (const X of partitions(s)) {
    tot++;
    const v = H(s - kap, X, s - kap - 10);
    const p = claim(s, X);
    if (v !== p) { bad++; if (bads.length < 5) bads.push(`s=${s} X=[${X}] v=${v} claim=${p}`); }
  }
  console.log(`${label}: s=${smin}..${smax} fams=${tot} bad=${bad}`);
  bads.forEach(b => console.log('  ' + b));
  return bad;
}
let b = 0;
b += check(1, def1d10claim, 11, 24, 'DEF1-D10');
b += check(2, def2d10claim, 12, 24, 'DEF2-D10');
b += check(3, def3d10claim, 13, 24, 'DEF3-D10');
process.exit(b === 0 ? 0 : 1);
