'use strict';
// Independent validation of the 5 published witnesses (w_*.json):
// - every C(T,4) quad checked with ablib's forbidden4 + forbidden4_rat (authority)
// - within-column pair sums globally distinct (2+2 cocircular <=> equal pair sums
//   across two columns; the correct Lemma-S quantity)
// - profile matches column occupancy
const fs = require('fs');
const { forbidden4, forbidden4_rat } = require('./scripts/ablib.js');
const files = ['w_4x4_at7','w_4x5_at9','w_4x6_at9','w_4x7_at10','w_4x8_at11'];
let allOk = true;
for (const f of files) {
  const j = JSON.parse(fs.readFileSync(`published/${f}.json`, 'utf8'));
  const pts = j.witness.map(p => [p[0], p[1], 0]);
  const T = pts.length;
  let bad = 0, badRat = 0;
  for (let i = 0; i < T; i++) for (let k = i+1; k < T; k++) for (let m = k+1; m < T; m++) for (let q = m+1; q < T; q++) {
    if (forbidden4(pts[i], pts[k], pts[m], pts[q])) bad++;
    if (forbidden4_rat(pts[i], pts[k], pts[m], pts[q])) badRat++;
  }
  // within-column pair sums, global distinctness
  const byCol = {};
  for (const p of pts) (byCol[p[0]] = byCol[p[0]] || []).push(p[1]);
  const seen = new Set(); let dup = 0; let nSums = 0;
  for (const c in byCol) {
    const ys = byCol[c];
    for (let i = 0; i < ys.length; i++) for (let k = i+1; k < ys.length; k++) {
      const s = ys[i] + ys[k]; nSums++;
      if (seen.has(s)) dup++; else seen.add(s);
    }
  }
  const occ = {};
  for (const p of pts) occ[p[0]] = (occ[p[0]] || 0) + 1;
  const prof = Object.values(occ).sort((a,b)=>b-a).join('+');
  const ok = bad === 0 && badRat === 0 && dup === 0 && prof === j.profile && pts.length === j.T;
  if (!ok) allOk = false;
  console.log(`${f}: T=${T} quadsForbidden=${bad} quadsForbiddenRat=${badRat} withinColPairSums=${nSums} dup=${dup} profile=${prof}==${j.profile} SC=${j.SC} -> ${ok ? 'OK' : 'BAD'}`);
}
console.log(`WITNESS_VALIDATE ${allOk ? 'OK' : 'BAD'}`);
