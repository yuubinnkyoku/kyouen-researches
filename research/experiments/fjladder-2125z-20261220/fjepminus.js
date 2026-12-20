// fjepminus.js — open problem 3: F_j ep- structure probe.
// ep- window (famdrift convention): theta in (pi/(4k-3), pi/(4k-4)),
// box = g(2*theta) + g(2k*theta).  F_j = {+g_{2r}+f_{2k-4-2j}}, 2r != fi.
// Conditional member: root of h_r(theta) = g(2r*theta)+f(fi*theta)-box(theta)
// strictly inside the window (edge-sign change; h checked on a fine grid
// for robustness against non-monotonicity).
'use strict';
const g = x => Math.cos(x) + Math.sin(x);
const f = x => Math.sin(x) - Math.cos(x);
const out = [];
const log = s => { out.push(s); console.log(s); };

function condMembers(k, j, N = 256) {
  const fi = 2*k - 4 - 2*j;
  if (fi < 2) return [];
  const thLo = Math.PI/(4*k-3), thHi = Math.PI/(4*k-4);
  const box = th => g(2*th) + g(2*k*th);
  const res = [];
  for (let r = 1; r <= k; r++) {
    if (2*r === fi) continue;
    const h = th => g(2*r*th) + f(fi*th) - box(th);
    // root strictly inside: sign change on grid or zero at grid point
    let inside = false;
    let prev = h(thLo + 1e-12);
    for (let i = 1; i <= N; i++) {
      const th = thLo + (thHi - thLo) * i / N;
      const cur = h(th);
      if (prev === 0 || prev * cur < 0) { inside = true; break; }
      prev = cur;
    }
    if (inside) res.push(r);
  }
  return res;
}

log('[1] F_j ep- conditional members, j=0..12, k=7..300 (scan):');
const hits = {};
let total = 0;
for (let j = 0; j <= 12; j++) {
  const row = [];
  for (let k = Math.max(7, j+3); k <= 300; k++) {
    const m = condMembers(k, j);
    if (m.length) { row.push(`k=${k}:r=${m.join(',')}`); total++; hits[j] = hits[j] || []; hits[j].push([k, m]); }
  }
  log(`  j=${j}: ${row.length ? row.join('  ') : 'NONE'}`);
}
log(`  total (j,k) hits: ${total}`);

// [2] extend j=13..20 to k=200 (cheap)
log('[2] j=13..20 to k=200:');
for (let j = 13; j <= 20; j++) {
  const row = [];
  for (let k = j+3; k <= 200; k++) {
    const m = condMembers(k, j);
    if (m.length) row.push(`k=${k}:r=${m.join(',')}`);
  }
  log(`  j=${j}: ${row.length ? row.join('  ') : 'NONE'}`);
}

// [3] h_r window-end values at ep- ends (structure note): for the boundary
// member r=j+1 and the resonance band r ~ k/2, print h at both ends for j=3.
log('[3] window-end values (j=3, k=40, ep-): member r, h(theta_lo), h(theta_hi):');
{
  const j = 3, k = 40, fi = 2*k-4-2*j;
  const thLo = Math.PI/(4*k-3), thHi = Math.PI/(4*k-4);
  const box = th => g(2*th) + g(2*k*th);
  for (const r of [j+1, j+2, Math.floor(k/2)-1, Math.floor(k/2), Math.floor(k/2)+1, k-5, k-2]) {
    if (2*r === fi || r > k) continue;
    const h = th => g(2*r*th) + f(fi*th) - box(th);
    log(`  r=${r}: h_lo=${h(thLo).toFixed(4)}, h_hi=${h(thHi).toFixed(4)}`);
  }
  log(`  box(theta_lo)=${box(thLo).toFixed(4)}, box(theta_hi)=${box(thHi).toFixed(4)}`);
}
require('fs').writeFileSync('outputs/fjepminus-results.txt', out.join('\n') + '\n');
console.log('[wrote outputs/fjepminus-results.txt]');
