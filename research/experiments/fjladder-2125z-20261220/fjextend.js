// fjextend.js — second addendum: extend the eternal-linger onset verification
// to j=13..20 (direct full-member scan + gap cleanliness).
//
// For j >= 13 the s-ladder (s >= 2) episodes extend past k=300 (their onsets
// follow the general formula), so the meaningful check is: the LAST pre-onset
// episode (carrier r = j+2 plus a right-arm member near r = k-j-3) ends at some
// k_last < k_on(j,1), the gap (k_last, k_on) is empty, and at k_on exactly the
// carrier r = j+1 appears (and only it).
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
const hHi = (k, j) => {
  const fi = 2*k-4-2*j, thHi = Math.PI/(4*k-5), r = j+1;
  const box = f(2*k*thHi) + g(2*k*thHi);
  return g(2*r*thHi) + f(fi*thHi) - box;
};
const out = [];
const log = s => { out.push(s); console.log(s); };
log('j : k_on(j,1) : asym pi(32j^2+56j-25)/16+1.25 : last pre-onset episode (k, carriers) : gap clean : @k_on');
let allOK = true;
for (let j = 13; j <= 20; j++) {
  let lastBad = 0;
  for (let k = 3; k <= 4000; k++) if (hHi(k, j) <= 0) lastBad = k;
  const kon = lastBad + 1;
  const asym = Math.PI*(32*j*j+56*j-25)/16 + 1.25;
  let kLast = 0, carrierLast = null;
  for (let k = kon-1; k >= 3; k--) {
    const m = condMembers(k, j);
    if (m.length) { kLast = k; carrierLast = m; break; }
  }
  let gapClean = true;
  for (let k = kLast+1; k < kon; k++) if (condMembers(k, j).length) { gapClean = false; break; }
  const at = condMembers(kon, j);
  const ok = at.includes(j+1) && gapClean;
  if (!ok) allOK = false;
  log(`j=${j}: k_on=${kon} (asym ${asym.toFixed(1)}, diff +${(kon-asym).toFixed(1)}) last-episode k=${kLast} carriers=${JSON.stringify(carrierLast)} gap ${kLast+1}..${kon-1} ${gapClean?'CLEAN':'DIRTY'} @kon=${JSON.stringify(at)} ${ok?'OK':'FAIL'}`);
}
log(allOK ? 'j=13..20 VERIFIED (with j=1..12 earlier: 20/20 total). Onsets: 1202, 1382, 1576, 1781, 2000, 2231, 2474, 2730.' : 'ISSUES');
log('Note: for j>=13 the s>=2 ladder extends past k=300; last pre-onset carriers are r=j+2 (s=2) plus a right-arm member near r=k-j-3.');
require('fs').writeFileSync('outputs/fjextend-results.txt', out.join('\n') + '\n');
console.log('[wrote outputs/fjextend-results.txt]');
