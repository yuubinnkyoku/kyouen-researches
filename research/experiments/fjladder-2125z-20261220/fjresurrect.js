// fjresurrect.js — addendum to the fjladder kit: (1) direct verification of
// the j=7..12 resurrection predictions (k_on(j,1) = 382, 487, 605, 735, 878,
// 1034), (2) the general-s onset criterion and asymptotic formula, (3) the
// general-r theta_lo identity.
//
// General facts (derived in the kit README, session 2125z):
//   h_r(theta_lo) = cos(rw) + sin(rw) + cos((j+1)w) - sin((j+1)w) - 2*cos(w)
//     (w = pi/(2k-2); from 2r*theta_lo = r*w, fi*theta_lo = pi/2-(j+1)w,
//      box(theta_lo) = 2*cos(w); for r = j+1 this collapses to the
//      K2748 identity 2*cos((j+1)w) - 2*cos(w).)
//   Transit onset of member r = j+s:
//     k_on(j,s) = 1 + max{ k : h_{j+s}(theta_hi) <= 0 }   (single upward
//     crossing pattern, same shape as s=1), with two-term asymptotic
//     k_on(j,s) ~ [ pi*((4j+4s)^2 + (4j+3)^2 - 50) / (4*(4s-3)) + 5 ] / 4.
'use strict';
const g = x => Math.cos(x) + Math.sin(x);
const f = x => Math.sin(x) - Math.cos(x);
function condMembers(k, j) {
  const fi = 2*k - 4 - 2*j;
  if (fi < 2) return [];
  const thLo = Math.PI/(4*k-4), thHi = Math.PI/(4*k-5);
  const box = th => f(2*k*th) + g(2*k*th);
  const res = [];
  for (let r = 1; r <= k; r++) {
    if (2*r === fi) continue;
    if ((g(2*r*thLo)+f(fi*thLo)-box(thLo)) * (g(2*r*thHi)+f(fi*thHi)-box(thHi)) < 0) res.push(r);
  }
  return res;
}
const out = [];
const log = s => { out.push(s); console.log(s); };

log('=== (1) resurrection verification: j=7..12, full-member scan ===');
const pred = {7:382, 8:487, 9:605, 10:735, 11:878, 12:1034};
let allOK = true;
for (const j of [7,8,9,10,11,12]) {
  const kon = pred[j];
  const at = condMembers(kon, j);
  const before = condMembers(kon-1, j);
  let surprises = [];
  for (let k = 301; k < kon; k++) if (condMembers(k, j).length > 0) surprises.push(k);
  const afterOK = [kon+1, kon+10, kon+50].every(k => condMembers(Math.min(k,1100), j).includes(j+1));
  log(`F_${j}: k_on=${kon} members@kon=${JSON.stringify(at)} (carrier r=${j+1}: ${at.includes(j+1)})`);
  log(`   k=${kon-1} empty=${before.length===0}  gap 301..${kon-1} surprises=${surprises.length===0?'NONE':surprises.join(',')}  persists after=${afterOK}`);
  if (!at.includes(j+1) || before.length || surprises.length || !afterOK) allOK = false;
}
log(allOK ? 'ALL 6 RESURRECTION PREDICTIONS VERIFIED (gap clean, carrier r=j+1, onset exact, persists)'
          : 'ISSUES FOUND');

log('\n=== (2) general-r theta_lo identity (machine check) ===');
const hLoGen = (k, j, r) => { const w = Math.PI/(2*k-2);
  return Math.cos(r*w)+Math.sin(r*w)+Math.cos((j+1)*w)-Math.sin((j+1)*w)-2*Math.cos(w); };
let maxErr = 0;
for (const [k, j, r] of [[300,12,13],[250,5,6],[142,4,5],[87,3,4],[1000,7,8]]) {
  const fi = 2*k-4-2*j, thLo = Math.PI/(4*k-4);
  const box = f(2*k*thLo) + g(2*k*thLo);
  const direct = g(2*r*thLo) + f(fi*thLo) - box;
  maxErr = Math.max(maxErr, Math.abs(hLoGen(k,j,r) - direct));
}
log(`|general identity - h_r(thLo)| max err = ${maxErr.toExponential(2)} (r = j+1 case = K2748 identity)`);

log('\n=== (3) general-s onset asymptotic vs observed (s=2,3) ===');
const asym = (j, s) => (Math.PI*((4*j+4*s)**2 + (4*j+3)**2 - 50) / (4*(4*s-3)) + 5) / 4;
const obsS2 = {3:25, 4:37, 5:52, 6:69, 7:89, 8:112, 9:136, 10:164, 11:194, 12:226};
const obsS3 = {4:27, 5:36, 6:46, 7:58, 8:71, 9:86, 10:101, 11:119, 12:137};
for (const s of [2, 3]) {
  const obs = s === 2 ? obsS2 : obsS3;
  const row = Object.keys(obs).map(j => `j=${j}:${obs[j]} vs asym ${asym(Number(j), s).toFixed(1)} (${(obs[Number(j)]-asym(Number(j),s)).toFixed(1)})`);
  log(`s=${s} onsets: ` + row.join('  '));
}
log('systematic offset +0.9..+1.9 (higher-order terms; exact criterion is a point evaluation)');
require('fs').writeFileSync('outputs/fjresurrect-results.txt', out.join('\n') + '\n');
console.log('[wrote outputs/fjresurrect-results.txt]');
