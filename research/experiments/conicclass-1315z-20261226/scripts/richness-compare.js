#!/usr/bin/env node
// richness-compare.js — Gaussian split-prime richness: failures vs witnesses.
// For every pre-ladder candidate (h,t,b) with h <= HMAX, h === 3 mod 4:
//   M = (t^2+h^2)(b^2+h^2), split primes p === 1 (mod 4) of M.
//   richness   R = prod_{p split} (e_p + 1)
//   sharedN    = #{p split : e_t > 0 and e_b > 0}
//   sharedFrac = sharedN / #{p split}
//   ic = CLASS-CONIC oracle class size (conic-class.js).
// Aggregates mean/median/max of R and mean sharedFrac for ic=3 (witness)
// vs ic>3 (failure). Usage: node richness-compare.js HMAX OUT.json
'use strict';
const fs = require('fs');
const { factorBig } = require('./lib-extra.js');
const { famBand, classPointsConic } = require('./conic-class.js');

const HMAX = Number(process.argv[2]);
const OUT = process.argv[3];

const recs = [];
for (let h = 3; h <= HMAX; h += 4) {
  for (const cand of famBand(h)) {
    const { t, b } = cand;
    const facT = factorBig(BigInt(t) * BigInt(t) + BigInt(h * h));
    const facB = factorBig(BigInt(b) * BigInt(b) + BigInt(h * h));
    const facM = new Map();
    for (const [p, e] of facT) facM.set(p, (facM.get(p) || 0) + e);
    for (const [p, e] of facB) facM.set(p, (facM.get(p) || 0) + e);
    let R = 1, nSplit = 0, sharedN = 0;
    for (const [p, e] of facM) {
      if (Number(p % 4n) === 1) {
        R *= (e + 1);
        nSplit++;
        const e_t = facT.get(p) || 0, e_b = facB.get(p) || 0;
        if (e_t > 0 && e_b > 0) sharedN++;
      }
    }
    const ic = classPointsConic(h, t, b).pts.length;
    recs.push({ h, F: cand.F, t, b, ic, nSplit, R, sharedN, sharedFrac: nSplit ? sharedN / nSplit : 0 });
  }
}
function stats(rs) {
  const Rs = rs.map(r => r.R).sort((a, b) => a - b);
  const mean = arr => (arr.length ? arr.reduce((x, y) => x + y, 0) / arr.length : null);
  return {
    n: rs.length,
    R_mean: mean(Rs),
    R_median: Rs.length ? Rs[Math.floor(Rs.length / 2)] : null,
    R_max: Rs.length ? Rs[Rs.length - 1] : null,
    sharedFrac_mean: mean(rs.map(r => r.sharedFrac)),
    nSplit_mean: mean(rs.map(r => r.nSplit)),
  };
}
const wit = recs.filter(r => r.ic === 3);
const fail = recs.filter(r => r.ic > 3);
const out = {
  HMAX, nCand: recs.length,
  witness: stats(wit),
  failure: stats(fail),
  topFailuresByR: [...fail].sort((a, b) => b.R - a.R).slice(0, 10),
  records: recs,
};
fs.writeFileSync(OUT, JSON.stringify(out, null, 1) + '\n');
console.error('done: ' + recs.length + ' candidates, ' + wit.length + ' witnesses, ' + fail.length + ' failures');
