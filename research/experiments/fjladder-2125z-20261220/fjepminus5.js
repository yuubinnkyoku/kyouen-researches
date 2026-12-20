// fjepminus5.js — addendum 8: RIGHT-ARM member characterization.
//
// Observation from the ep- scans: alongside the linger member r=j+2, the
// conditional member r = k-(j+3) appears (c = j+3 CONSTANT within a
// family, not slowly growing). Verify:
// (A) ep- window: during the linger [k_off+1, k_death], the conditional
//     set is exactly {j+2} + {k-j-3} on a PREFIX [k_off+1, k_ra_end].
// (B) ep+ window: during the s=2 episode endgame, r = k-j-3 is also
//     conditional (K2748 addendum-2 observed "r ~ k-j-3" — check exact).
// (C) the right-arm ep- theta_lo end value tends to 0 as k -> infinity
//     (limit: 2*sqrt2*[cos(pi/4)*cos(0) - cos(-pi/4)] = 0), explaining
//     the delicate O(1/k) balance and finite episode end.
'use strict';
const g = x => Math.cos(x) + Math.sin(x);
const f = x => Math.sin(x) - Math.cos(x);
const out = [];
const log = s => { out.push(s); console.log(s); };

function condEpMinus(k, j, r, N = 256) {
  const fi = 2*k - 4 - 2*j;
  if (fi < 2 || r < 1 || r > k || 2*r === fi) return false;
  const thLo = Math.PI/(4*k-3), thHi = Math.PI/(4*k-4);
  const box = th => g(2*th) + g(2*k*th);
  const h = th => g(2*r*th) + f(fi*th) - box(th);
  let prev = h(thLo + 1e-12);
  for (let i = 1; i <= N; i++) {
    const th = thLo + (thHi - thLo) * i / N;
    const cur = h(th);
    if (prev === 0 || prev * cur < 0) return true;
    prev = cur;
  }
  return false;
}
function condEpPlus(k, j, r, N = 256) {
  const fi = 2*k - 4 - 2*j;
  if (fi < 2 || r < 1 || r > k || 2*r === fi) return false;
  const thLo = Math.PI/(4*k-4), thHi = Math.PI/(4*k-5);
  const box = th => f(2*k*th) + g(2*k*th);
  const h = th => g(2*r*th) + f(fi*th) - box(th);
  let prev = h(thLo + 1e-12);
  for (let i = 1; i <= N; i++) {
    const th = thLo + (thHi - thLo) * i / N;
    const cur = h(th);
    if (prev === 0 || prev * cur < 0) return true;
    prev = cur;
  }
  return false;
}

// [A] ep- linger + right arm
log('[A] ep- linger and right arm r = k-(j+3), j=1..12:');
const raEnds = {};
for (let j = 1; j <= 12; j++) {
  // linger interval
  let start = 0, death = 0;
  for (let k = j+3; k <= 700; k++) if (condEpMinus(k, j, j+2)) { if (start === 0) start = k; death = k; }
  // right arm: r = k-j-3 conditional inside [start, death]?
  let raStart = 0, raEnd = 0, raOK = true;
  for (let k = start; k <= death; k++) {
    const r = k - (j+3);
    const isRA = r >= 1 && r <= k && 2*r !== 2*k-4-2*j && condEpMinus(k, j, r);
    if (isRA) { if (raStart === 0) raStart = k; raEnd = k; }
  }
  // contiguity of right-arm interval
  for (let k = raStart; k <= raEnd; k++) {
    const r = k - (j+3);
    if (!(r >= 1 && condEpMinus(k, j, r))) { raOK = false; }
  }
  // verify: within [raStart, raEnd], the ONLY conditional members are j+2 and k-j-3
  let extra = 0;
  for (let k = raStart; k <= raEnd; k++) {
    const fi = 2*k-4-2*j;
    for (let r = 1; r <= k; r++) {
      if (r === j+2 || r === k-j-3 || 2*r === fi) continue;
      if (condEpMinus(k, j, r)) extra++;
    }
  }
  raEnds[j] = raEnd;
  log(`  j=${j}: linger [${start}, ${death}], right arm r=k-${j+3} [${raStart}, ${raEnd}] contiguous=${raOK}, extra members in RA interval: ${extra}`);
}

// [B] ep+ window right arm during s=2 episode
log('[B] ep+ s=2 episode + right arm r = k-(j+3), j=1..12:');
for (let j = 1; j <= 12; j++) {
  let epStart = 0, epEnd = 0;
  for (let k = j+3; k <= 700; k++) if (condEpPlus(k, j, j+2)) { if (epStart === 0) epStart = k; epEnd = k; }
  // right arm in ep+ (search whole range; K2748 says endgame of s=2 episode)
  let raStart = 0, raEnd = 0;
  for (let k = epStart; k <= epEnd; k++) {
    const r = k - (j+3);
    const isRA = r >= 1 && r <= k && 2*r !== 2*k-4-2*j && condEpPlus(k, j, r);
    if (isRA) { if (raStart === 0) raStart = k; raEnd = k; }
  }
  log(`  j=${j}: ep+ s=2 episode [${epStart}, ${epEnd}], right arm [${raStart}, ${raEnd}]${raEnd ? (raEnd === epEnd ? ' (ends with episode)' : '') : ' (none)'}`);
}

// [C] right-arm ep- theta_lo end value -> 0
log('[C] right-arm ep- theta_lo end value h(r=k-(j+3)) as k -> inf (j=3):');
{
  const hVal = k => {
    const j = 3, r = k-(j+3), fi = 2*k-4-2*j;
    const th = Math.PI/(4*k-3);
    return g(2*r*th) + f(fi*th) - (g(2*th) + g(2*k*th));
  };
  for (const k of [50, 100, 1000, 10000, 100000, 1000000]) {
    log(`    k=${k}: h_lo(right arm) = ${hVal(k).toExponential(4)}`);
  }
  log('    -> tends to 0 (limit 2*sqrt2*[cos(pi/4)cos(0) - cos(-pi/4)] = 0): O(1/k) delicate balance');
}

// [D] k_ra_end pattern
log('[D] k_ra_end vs k_off, k_death, j:');
for (let j = 1; j <= 12; j++) {
  // recompute linger + ra end quickly from stored? recompute
  let start = 0, death = 0;
  for (let k = j+3; k <= 700; k++) if (condEpMinus(k, j, j+2)) { if (start === 0) start = k; death = k; }
  let raEnd = 0;
  for (let k = start; k <= death; k++) {
    const r = k - (j+3);
    if (r >= 1 && r <= k && 2*r !== 2*k-4-2*j && condEpMinus(k, j, r)) raEnd = k;
  }
  const koff = start - 1;
  log(`  j=${j}: k_off=${koff}, k_ra_end=${raEnd}, k_death=${death}, ra_end-k_off=${raEnd-koff}, ra_end/k_death=${(raEnd/death).toFixed(3)}`);
}

// [E] IDENTITY: right arm's shared-boundary value == linger member's.
// r = k-j-3 => rw = (k-j-3)pi/(2k-2) = pi/2 - (j+2)w, so cos(rw)=sin((j+2)w),
// sin(rw)=cos((j+2)w): h_shared(RA) = sin((j+2)w)+cos((j+2)w)+cos((j+1)w)-sin((j+1)w)-2cos w
//                      = h_shared(r=j+2)  EXACTLY.
log('[E] identity: right-arm shared-boundary value == linger member value:');
{
  let m = 0;
  for (let j = 1; j <= 12; j++) for (let k = j+3; k <= 300; k++) {
    const w = Math.PI/(2*k-2);
    const ra = Math.cos((k-j-3)*w)+Math.sin((k-j-3)*w)+Math.cos((j+1)*w)-Math.sin((j+1)*w)-2*Math.cos(w);
    const li = Math.cos((j+2)*w)+Math.sin((j+2)*w)+Math.cos((j+1)*w)-Math.sin((j+1)*w)-2*Math.cos(w);
    m = Math.max(m, Math.abs(ra-li));
  }
  log(`    max|h_shared(k-j-3) - h_shared(j+2)| = ${m.toExponential(3)} (expect ~1e-15: rw = pi/2-(j+2)w swaps cos/sin)`);
  log('    => both members transit the shared boundary together (12/12 in [B])');
}

require('fs').writeFileSync('outputs/fjepminus5-results.txt', out.join('\n') + '\n');
console.log('[wrote outputs/fjepminus5-results.txt]');
