// fpepisode.js — general-s EPISODE INTERVAL theory (open problem 2, asymptotic level).
//
// Member r = j+s of F_j is ep+-conditional iff h_lo < 0 < h_hi (edge-sign change).
// Both window ends are explicit (K2748 addendum-3 identities):
//   h_{j+s}(theta_hi) = 2*sqrt2*cos((8j+4s+3)a/4)*cos((4s-3)a/4 - pi/4) - 2cos(5a/2)
//   h_{j+s}(theta_lo) = cos((j+s)w)+sin((j+s)w)+cos((j+1)w)-sin((j+1)w)-2cos(w)
// Second-order crossings:
//   k_on(j,s)  ~ pi*[(8j+4s+3)^2+(4s-3)^2-100]/(32*(4s-3)) + 5/4   (theta_hi; s=1 -> known)
//   k_off(j,s) ~ pi*[(j+s)^2+(j+1)^2-2]/(4*(s-1)) + 1              (theta_lo; s=1 -> infinity)
// Episode = [k_on, k_off]. Ladder: k_on and k_off both decrease in s,
// episodes ordered s-descending in k with gaps between them.
'use strict';
const g = x => Math.cos(x) + Math.sin(x);
const f = x => Math.sin(x) - Math.cos(x);
const out = [];
const log = s => { out.push(s); console.log(s); };

function hEnds(k, j, s) {
  const fi = 2*k - 4 - 2*j, r = j + s;
  const thLo = Math.PI/(4*k-4), thHi = Math.PI/(4*k-5);
  const box = th => f(2*k*th) + g(2*k*th);
  return {
    lo: g(2*r*thLo) + f(fi*thLo) - box(thLo),
    hi: g(2*r*thHi) + f(fi*thHi) - box(thHi)
  };
}
const memberValid = (k, j, s) => k >= j+3 && k >= j+s && 2*(j+s) !== 2*k-4-2*j;

const konAsym = (j, s) => Math.PI*((8*j+4*s+3)**2 + (4*s-3)**2 - 100)/(32*(4*s-3)) + 5/4;
const koffAsym = (j, s) => Math.PI*((j+s)**2 + (j+1)**2 - 2)/(4*(s-1)) + 1;

// ==== 1. actual episodes by direct scan vs asymptotics ====
log('[1] episode intervals: direct scan (k<=4000) vs asymptotics');
log('    j : s : [k_start, k_end] (scan) : k_on asym (off) : k_off asym (off)');
let maxOnOff = 0, maxOffOff = 0, n = 0;
for (let j = 1; j <= 12; j++) {
  const row = [];
  for (let s = 2; s <= 10; s++) {
    let ks = 0, ke = 0;
    for (let k = j+3; k <= 4000; k++) {
      if (!memberValid(k, j, s)) continue;
      const { lo, hi } = hEnds(k, j, s);
      const cond = lo < 0 && hi > 0;
      if (cond) { if (ks === 0) ks = k; ke = k; }
      else if (ks > 0 && ke > 0 && k > ke + 5) break; // episode over (allow tiny holes <=5)
    }
    if (ks === 0) { row.push(`s=${s}: none`); continue; }
    const ka = konAsym(j, s), kb = koffAsym(j, s);
    const d1 = ks - ka, d2 = ke - kb;
    maxOnOff = Math.max(maxOnOff, Math.abs(d1)); maxOffOff = Math.max(maxOffOff, Math.abs(d2)); n++;
    row.push(`s=${s}: [${ks},${ke}] (${d1>=0?'+':''}${d1.toFixed(1)}, ${d2>=0?'+':''}${d2.toFixed(1)})`);
  }
  log(`    j=${j}: ${row.join('  ')}`);
}
log(`    max |scan-asym|: k_on ${maxOnOff.toFixed(1)}, k_off ${maxOffOff.toFixed(1)} over ${n} episodes`);

// ==== 2. k_off formula vs addendum-2 k_last data (j=13..20, s=2) ====
log('[2] k_off(j,2) vs addendum-2 last-episode-end k_last (j=13..20):');
const klast = [330, 377, 428, 481, 538, 597, 660, 726];
let ok2 = true;
for (let i = 0; i < 8; i++) {
  const j = 13 + i;
  const pred = koffAsym(j, 2);
  const d = klast[i] - pred;
  if (Math.abs(d) > 1.5) ok2 = false;
  log(`    j=${j}: k_last=${klast[i]}, k_off asym=${pred.toFixed(1)} (${d>=0?'+':''}${d.toFixed(1)})`);
}
log(`    all within +-1.5: ${ok2}`);

// ==== 3. ladder ordering + gaps (predicted vs scanned) ====
log('[3] ladder structure j=5 (predicted intervals vs scan):');
{
  const j = 5;
  for (let s = 8; s >= 1; s--) {
    let ks = 0, ke = 0;
    if (s === 1) {
      for (let k = j+3; k <= 4000; k++) { if (!memberValid(k,j,s)) continue; const {lo,hi}=hEnds(k,j,s); if (lo<0&&hi>0){ks=k;break;} }
      ke = Infinity;
    } else {
      for (let k = j+3; k <= 4000; k++) {
        if (!memberValid(k, j, s)) continue;
        const { lo, hi } = hEnds(k, j, s);
        if (lo < 0 && hi > 0) { if (ks === 0) ks = k; ke = k; }
        else if (ks > 0 && ke > 0 && k > ke + 5) break;
      }
    }
    if (ks === 0) { log(`    s=${s}: no episode (scan); asym [${konAsym(j,s).toFixed(0)}, ${s>1?koffAsym(j,s).toFixed(0):'inf'}]`); continue; }
    log(`    s=${s}: scan [${ks}, ${ke===Infinity?'inf':ke}]  asym [${konAsym(j,s).toFixed(1)}, ${s>1?koffAsym(j,s).toFixed(1):'inf'}]`);
  }
}

// ==== 4. s=1 collapse check of the k_on formula ====
log('[4] k_on(j,s) formula collapses at s=1 to the K2748 asymptotic:');
for (const j of [1, 6, 12, 20]) {
  const a = konAsym(j, 1), b = Math.PI*(32*j*j+56*j-25)/16 + 5/4;
  log(`    j=${j}: general-s ${a.toFixed(3)} vs K2748 ${b.toFixed(3)} (diff ${(a-b).toExponential(2)})`);
}
require('fs').writeFileSync('outputs/fpepisode-results.txt', out.join('\n') + '\n');
console.log('[wrote outputs/fpepisode-results.txt]');
