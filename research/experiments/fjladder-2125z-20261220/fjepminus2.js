// fjepminus2.js — verification of the ep- lifetime theory (open problem 3).
//
// NEW RESULTS being verified:
// (A) ep- theta_lo identity (u = pi/(4k-3)):
//   h_r(theta_lo) = cos(2ru)+sin(2ru)+cos((4j+5)u/2)-sin((4j+5)u/2)
//                   -cos(2u)-sin(2u)+sin(3u/2)-cos(3u/2)
//   For r=j+2: ~ u - (4j^2+13j+8)u^2  =>  death crossing
//   k_death(j) ~ pi*(4j^2+13j+8)/4 + 3/4.
// (B) ep- linger member r=j+2 episode = [k_start, k_death] with
//   k_start = (ep+ s=2 episode end) + 1  (root transits the SHARED
//   boundary pi/(4k-4) from the ep+ window into the ep- window).
// (C) F_j ep- DIES (unlike ep+ r=j+1 which is eternal, PROVED).
'use strict';
const g = x => Math.cos(x) + Math.sin(x);
const f = x => Math.sin(x) - Math.cos(x);
const out = [];
const log = s => { out.push(s); console.log(s); };

// direct h at ep- window ends
function hEpMinus(k, j, r, end) {
  const fi = 2*k - 4 - 2*j;
  const th = end === 'lo' ? Math.PI/(4*k-3) : Math.PI/(4*k-4);
  const box = th => g(2*th) + g(2*k*th);
  return g(2*r*th) + f(fi*th) - box(th);
}
// identity form for theta_lo
function hLoIdentity(k, j, r) {
  const u = Math.PI/(4*k-3);
  return Math.cos(2*r*u)+Math.sin(2*r*u)
       + Math.cos((4*j+5)*u/2)-Math.sin((4*j+5)*u/2)
       - Math.cos(2*u)-Math.sin(2*u)+Math.sin(3*u/2)-Math.cos(3*u/2);
}
// [1] identity check
let m1 = 0;
for (let j = 0; j <= 15; j++) for (let k = j+3; k <= 400; k++) for (const r of [j+1, j+2, Math.floor(k/2), k-3]) {
  if (r < 1 || r > k || 2*r === 2*k-4-2*j) continue;
  m1 = Math.max(m1, Math.abs(hEpMinus(k,j,r,'lo') - hLoIdentity(k,j,r)));
}
log(`[1] ep- theta_lo identity: max|direct-identity| = ${m1.toExponential(3)} (expect ~1e-15)`);

// shared-boundary check: ep- theta_hi value == ep+ theta_lo value
function hEpPlusLo(k, j, r) {
  const fi = 2*k - 4 - 2*j;
  const th = Math.PI/(4*k-4);
  const box = th => f(2*k*th) + g(2*k*th);
  return g(2*r*th) + f(fi*th) - box(th);
}
let m2 = 0;
for (let j = 0; j <= 15; j++) for (let k = j+3; k <= 400; k++) for (const r of [j+1, j+2, Math.floor(k/2)]) {
  if (r < 1 || r > k || 2*r === 2*k-4-2*j) continue;
  m2 = Math.max(m2, Math.abs(hEpMinus(k,j,r,'hi') - hEpPlusLo(k,j,r)));
}
log(`[2] shared boundary: max|ep-_theta_hi - ep+_theta_lo| = ${m2.toExponential(3)} (expect ~1e-15; same point pi/(4k-4))`);

// [3] death verification: scan j=1..12 to k=700, find last k with r=j+2 conditional (ep-)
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
log('[3] ep- linger death: last k with r=j+2 conditional, vs k_death asym = pi(4j^2+13j+8)/4+3/4:');
const kdeathAsym = j => Math.PI*(4*j*j+13*j+8)/4 + 3/4;
let allOK = true;
for (let j = 1; j <= 12; j++) {
  let last = 0;
  for (let k = j+3; k <= 700; k++) if (condEpMinus(k, j, j+2)) last = k;
  const asym = kdeathAsym(j);
  const d = last - asym;
  if (Math.abs(d) > 1.5) allOK = false;
  log(`    j=${j}: last conditional k=${last}, asym=${asym.toFixed(1)} (${d>=0?'+':''}${d.toFixed(1)}) ${Math.abs(d)<=1.5?'OK':'CHECK'}`);
}
log(`    all within +-1.5: ${allOK}`);

// [4] contiguity: ep+ s=2 episode end vs ep- linger start (r=j+2)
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
log('[4] transit through shared boundary: ep+ s=2 episode end vs ep- linger start:');
let allContig = true;
for (let j = 1; j <= 12; j++) {
  let epPlusEnd = 0, epMinusStart = 0;
  for (let k = j+3; k <= 700; k++) {
    if (condEpPlus(k, j, j+2)) epPlusEnd = k;
    if (epMinusStart === 0 && condEpMinus(k, j, j+2)) epMinusStart = k;
  }
  const contig = epMinusStart === epPlusEnd + 1;
  if (!contig) allContig = false;
  log(`    j=${j}: ep+ [.., ${epPlusEnd}] -> ep- [${epMinusStart}, ..] ${contig ? 'CONTIGUOUS (transit through shared boundary)' : 'gap/overlap: ' + (epMinusStart - epPlusEnd - 1)}`);
}
log(`    all contiguous: ${allContig}`);

// [5] after death: no conditional member AT ALL for F_j ep- (whole family scan) for j=3, k>66..300
log('[5] whole-family ep- emptiness after death (j=3: k=67..300, j=5: k=138..300):');
for (const [j, k0] of [[3, 67], [5, 138]]) {
  let hits = 0;
  for (let k = k0; k <= 300; k++) {
    const fi = 2*k - 4 - 2*j;
    for (let r = 1; r <= k; r++) if (condEpMinus(k, j, r)) { hits++; break; }
  }
  log(`    j=${j}: k=${k0}..300 whole-family conditional hits: ${hits}`);
}
require('fs').writeFileSync('outputs/fjepminus2-results.txt', out.join('\n') + '\n');
console.log('[wrote outputs/fjepminus2-results.txt]');
