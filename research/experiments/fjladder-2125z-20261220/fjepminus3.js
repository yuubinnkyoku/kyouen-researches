// fjepminus3.js — addendum 6: general-s ep- episode structure + universal lemmas.
//
// NEW RESULTS being verified:
// (A) General-r product forms, both ep- window ends (PROVED by elementary trig):
//   h_r(theta_lo)/sqrt2 = cos((4r+4j+5)u/4)cos((4r-4j-5)u/4 - pi/4)
//                        - cos(7u/4)cos(u/4 - pi/4)          (u = pi/(4k-3))
//   h_r(theta_hi) = 2*sqrt2*cos((r+j+1)w/2)cos((r-j-1)w/2 - pi/4) - 2cos(w)
//                                                        (w = pi/(2k-2))
//   (theta_hi value = ep+ theta_lo value, shared boundary).
// (B) General-s ep- episode interval: member r=j+s (s>=2) is ep-conditional
//   (edge-sign) exactly on [k_off(j,s)+1, k_death(j,s)] where k_off is the
//   K2748 addendum-4 formula and
//   k_death(j,s) ~ pi*[16(j+s)^2 + (4j+5)^2 - 25] / (32*(2s-3)) + 3/4
//   (collapses to pi*(4j^2+13j+8)/4+3/4 at s=2).
// (C) Death verification j=13..20 (predicted, then scan to 1500).
// (D) Transit contiguity for all s>=2: ep- episode start = ep+ episode end + 1.
// (E) j=0 anomaly: the s=1 member (r=1) has h_hi == 2cos(w)-2cos(w) == 0
//   IDENTICALLY at the shared boundary -> sporadic conditionality.
// (F) h_lo single crossing (r=j+2): sign sequence over k has exactly one
//   change (- -> +), at k_death; endpoint h(k=j+3) < 0 for j<=200.
// (G) log R concavity: R = cos(Au)cos(Cu-pi/4) / [cos(Bu)cos(Du-pi/4)],
//   A=(8j+13)/4, B=7/4, C=3/4, D=1/4 (s=2 case): (log R)'' < 0 on the whole
//   valid domain (rigorous bound: pair2 <= -C^2+2D^2 = -7/16,
//   pair1 <= [-(8j+13)^2 + 49*(1352/1231)^2]/16 < 0), R(0)=1, R'(0)=1/2>0
//   => at most one crossing; with (F) endpoint => exactly one.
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
function hLoDirect(k, j, r) {
  const fi = 2*k - 4 - 2*j;
  const th = Math.PI/(4*k-3);
  return g(2*r*th) + f(fi*th) - (g(2*th) + g(2*k*th));
}
function hLoProduct(k, j, r) {
  const u = Math.PI/(4*k-3);
  return Math.SQRT2 * 2 * ( Math.cos((4*r+4*j+5)*u/4) * Math.cos((4*r-4*j-5)*u/4 - Math.PI/4)
                          - Math.cos(7*u/4) * Math.cos(u/4 - Math.PI/4) );
}
function hHiDirect(k, j, r) {
  const fi = 2*k - 4 - 2*j;
  const th = Math.PI/(4*k-4);
  return g(2*r*th) + f(fi*th) - (g(2*th) + g(2*k*th));
}
function hHiProduct(k, j, r) {
  const w = Math.PI/(2*k-2);
  return 2*Math.SQRT2*Math.cos((r+j+1)*w/2)*Math.cos((r-j-1)*w/2 - Math.PI/4) - 2*Math.cos(w);
}

// [1] product-form identity checks
let m1 = 0, m2 = 0;
for (let j = 0; j <= 15; j++) for (let k = j+3; k <= 400; k++)
  for (const r of [j+1, j+2, j+3, j+5, Math.floor(k/2), k-3]) {
    if (r < 1 || r > k || 2*r === 2*k-4-2*j) continue;
    m1 = Math.max(m1, Math.abs(hLoDirect(k,j,r) - hLoProduct(k,j,r)));
    m2 = Math.max(m2, Math.abs(hHiDirect(k,j,r) - hHiProduct(k,j,r)));
  }
log(`[1] product forms: max|h_lo direct-product| = ${m1.toExponential(3)}, max|h_hi direct-product| = ${m2.toExponential(3)} (expect ~1e-15)`);

// [2] death verification j=13..20 (predicted first, then scan)
const kdeathAsym = (j,s) => Math.PI*(16*(j+s)*(j+s) + (4*j+5)*(4*j+5) - 25)/(32*(2*s-3)) + 3/4;
log('[2] ep- linger death, j=13..20 (r=j+2, scan to 1500), predicted k_death ~ pi(4j^2+13j+8)/4+3/4:');
let allOK2 = true;
const deathJ = {};
for (let j = 13; j <= 20; j++) {
  const asym = kdeathAsym(j, 2);
  let last = 0, first = 0, gaps = 0;
  for (let k = j+3; k <= 1500; k++) {
    if (condEpMinus(k, j, j+2)) { if (first === 0) first = k; last = k; }
  }
  // contiguity of [first..last]
  for (let k = first; k <= last; k++) if (!condEpMinus(k, j, j+2)) gaps++;
  const d = last - asym;
  if (Math.abs(d) > 1.5 || gaps > 0) allOK2 = false;
  deathJ[j] = { first, last };
  log(`    j=${j}: ep- linger [${first}, ${last}], asym=${asym.toFixed(1)} (${d>=0?'+':''}${d.toFixed(1)}), gaps=${gaps} ${Math.abs(d)<=1.5 && gaps===0 ? 'OK' : 'CHECK'}`);
}
log(`    all OK: ${allOK2}`);

// [3] general-s ep- episodes: j=1..12, s=2..6, k<=600; compare with k_off+1 and k_death
const koffAsym = (j,s) => Math.PI*((j+s)*(j+s) + (j+1)*(j+1) - 2)/(4*(s-1)) + 1;
log('[3] general-s ep- episodes (j=1..12, s=2..6, k<=600): main interval vs theory:');
let nOK = 0, nTot = 0;
for (let j = 1; j <= 12; j++) {
  const row = [];
  for (let s = 2; s <= 6; s++) {
    const r = j+s;
    const kdeathA = kdeathAsym(j, s);
    if (kdeathA > 600) { row.push(`s=${s}:skip`); continue; }
    // scan ep- conditionality
    let intervals = [];
    let cur = null;
    for (let k = j+3; k <= 600; k++) {
      if (condEpMinus(k, j, r)) { if (cur === null) cur = [k, k]; else cur[1] = k; }
      else if (cur !== null) { intervals.push(cur); cur = null; }
    }
    if (cur !== null) intervals.push(cur);
    // main interval = the one containing (or closest to) kdeathA
    let main = null, bestDist = 1e9;
    for (const iv of intervals) {
      const dist = kdeathA >= iv[0] && kdeathA <= iv[1]+1 ? 0 : Math.min(Math.abs(iv[0]-kdeathA), Math.abs(iv[1]-kdeathA));
      if (dist < bestDist) { bestDist = dist; main = iv; }
    }
    // ep+ episode end for contiguity
    let epPlusEnd = 0;
    for (let k = j+3; k <= 600; k++) if (condEpPlus(k, j, r)) epPlusEnd = k;
    nTot++;
    if (main) {
      const contig = main[0] === epPlusEnd + 1;
      const offEnd = main[1] - kdeathA;
      if (contig && Math.abs(offEnd) <= 3) nOK++;
      row.push(`s=${s}: ep- [${main[0]},${main[1]}] ep+end=${epPlusEnd} ${contig?'CONTIG':'GAP:'+ (main[0]-epPlusEnd-1)} k_death_asym=${kdeathA.toFixed(1)} (${offEnd>=0?'+':''}${offEnd.toFixed(1)})`);
    } else row.push(`s=${s}: none`);
  }
  log(`  j=${j}: ${row.join(' | ')}`);
}
log(`    contiguity + k_death(+-3): ${nOK}/${nTot}`);

// [4] j=0 anomaly: h_hi of the s=1 member (r=1) is IDENTICALLY 0 at the shared boundary
let m4 = 0;
for (let k = 4; k <= 2000; k++) m4 = Math.max(m4, Math.abs(hHiDirect(k, 0, 1)));
log(`[4] j=0 anomaly: max|h_hi(r=1)| over k=4..2000 = ${m4.toExponential(3)} (theory: identically 0 = 2cos(w)-2cos(w))`);

// [5] h_lo single crossing for r=j+2: exactly one sign change over k in [j+3, 4000]
log('[5] h_lo(r=j+2) single crossing, j=1..20, k=j+3..4000:');
let allOK5 = true;
for (let j = 1; j <= 20; j++) {
  let changes = 0, prev = 0, firstSign = 0;
  for (let k = j+3; k <= 4000; k++) {
    const v = hLoDirect(k, j, j+2);
    const sgn = v > 0 ? 1 : (v < 0 ? -1 : 0);
    if (sgn !== 0) {
      if (firstSign === 0) firstSign = sgn;
      else if (sgn !== prev) { changes++; }
      prev = sgn;
    }
  }
  const asym = kdeathAsym(j, 2);
  if (!(firstSign === -1 && changes === 1)) allOK5 = false;
  log(`    j=${j}: first sign=${firstSign}, sign changes=${changes} ${firstSign===-1&&changes===1?'OK':'CHECK'} (k_death asym ${asym.toFixed(1)})`);
}
log(`    all single-crossing: ${allOK5}`);
// endpoint h(k=j+3) < 0 for j<=200
let allEp = true;
for (let j = 1; j <= 200; j++) if (hLoDirect(j+3, j, j+2) >= 0) { allEp = false; log(`    endpoint FAIL at j=${j}`); }
log(`    endpoint h(k=j+3) < 0 for j=1..200: ${allEp}`);

// [6] log R concavity (s=2): finite-difference check of (log R)'' < 0 on the domain
log('[6] log R concavity (s=2 case), j=1..30, finite differences on the valid domain:');
let allOK6 = true, worst = 0;
for (let j = 1; j <= 30; j++) {
  const A = (8*j+13)/4, B = 7/4, C = 3/4, D = 1/4;
  const uMax = Math.PI/(4*j+9);
  const logR = u => Math.log(Math.cos(A*u)) + Math.log(Math.cos(C*u - Math.PI/4))
                        - Math.log(Math.cos(B*u)) - Math.log(Math.cos(D*u - Math.PI/4));
  let mn = Infinity;
  const n = 2000, du = uMax/n;
  for (let i = 1; i < n; i++) {
    const u = i*du;
    const d2 = (logR(u+du) - 2*logR(u) + logR(u-du))/(du*du);
    mn = Math.min(mn, d2);
  }
  worst = Math.min(worst, mn);
  if (mn >= 0) { allOK6 = false; log(`    j=${j}: min (log R)'' = ${mn.toFixed(4)} >= 0 CHECK`); }
}
log(`    min over j=1..30 of (log R)'' on domain: ${worst.toFixed(2)} (all < 0: ${allOK6})`);
const pair1BoundJ1 = (-(8*1+13)*(8*1+13) + 49*((1352/1231)**2))/16;
log(`    rigorous bound: pair2 <= -C^2+2D^2 = -7/16; pair1 <= [-(8j+13)^2+49*(1352/1231)^2]/16 = ${pair1BoundJ1} at j=1 (both < 0 => (log R)'' < 0)`);
log(`    R(0)=1, (log R)'(0)=C-D=1/2>0 => at most one crossing; endpoint<0 => exactly one [with [5]]`);

// [7] endpoint bound (k=j+3): P <= sin(5pi/52) < cos(22/52)^2*(sqrt2/2) <= Q for all j>=1
// At k=j+3, u = pi/(4j+9): (8j+13)u/4 = pi/2 - 5pi/(16j+36) so
//   P = sin(5pi/(16j+36))*cos(pi/4-3pi/(16j+36)) <= sin(5pi/52)   (j>=1, cos<=1)
//   Q = cos(7pi/(16j+36))*cos(pi/4-pi/(16j+36))
//     >= (1-(22/52)^2/2)*(sqrt2/2) = (1231/1352)*(sqrt2/2)        (pi<22/7, cos>=1-x^2/2)
// sin(5pi/52) = 0.2974... < 0.6438... = (1231/1352)*(sqrt2/2)  => h_lo(j+3) < 0 ALL j.
log('[7] endpoint bound at k=j+3 (rigorous):');
{
  const Pbound = Math.sin(5*Math.PI/52);
  const Qbound = (1231/1352)*(Math.SQRT2/2);
  let Pmax = 0, Qmin = Infinity;
  for (let j = 1; j <= 200; j++) {
    const u = Math.PI/(4*j+9);
    const P = Math.cos((8*j+13)*u/4)*Math.cos(3*u/4 - Math.PI/4);
    const Q = Math.cos(7*u/4)*Math.cos(u/4 - Math.PI/4);
    Pmax = Math.max(Pmax, P); Qmin = Math.min(Qmin, Q);
  }
  log(`    bound: P <= sin(5pi/52) = ${Pbound.toFixed(4)}, Q >= (1231/1352)(sqrt2/2) = ${Qbound.toFixed(4)}`);
  log(`    actual: max P = ${Pmax.toFixed(4)} (j=1..200), min Q = ${Qmin.toFixed(4)} => P < Q always: ${Pmax < Qmin}`);
  log(`    bound gap positive: ${Pbound < Qbound} => h_lo(k=j+3) < 0 PROVED for all j >= 1 (with [6]: exactly one crossing)`);
}

// [8] h_hi (shared-boundary = ep+ theta_lo) side: product form + log-concavity.
//   h_{j+s}(theta_hi of ep-) = h_{j+s}(theta_lo of ep+)
//     = 2*sqrt2*cos((2j+s+1)w/2)*cos((s-1)w/2 - pi/4) - 2cos(w)
//   R2_s = sqrt2*cos((2j+s+1)w/2)*cos((s-1)w/2-pi/4)/cos(w);
//   (log R2)'' = -((2j+s+1)/2)^2 sec^2(.) - ((s-1)/2)^2 sec^2(.) + sec^2(w)
//     <= -(2j+s+1)^2/4 - (s-1)^2/4 + sec^2(pi/6) = ... < 0   (w <= pi/(2j+4) <= pi/6)
//   R2(0)=1, (log R2)'(0) = (s-1)/2:  s=1 -> 0 (no crossing: PERMANENCE,
//   K2748 re-derived),  s>=2 -> >0 (rises above 1, at most one crossing back).
//   s=2 endpoint at k=j+3: h = 1+sin(w)-3cos(w) < 0 (bound: -2+w+1.5w^2 < 0).
log('[8] h_hi side (shared boundary), product form + concavity:');
{
  // product form machine check (general s)
  let m8 = 0;
  for (let j = 0; j <= 15; j++) for (let s = 1; s <= 8; s++) for (let k = j+3; k <= 300; k++) {
    const w = Math.PI/(2*k-2), r = j+s;
    if (r > k || 2*r === 2*k-4-2*j) continue;
    const direct = Math.cos(r*w)+Math.sin(r*w)+Math.cos((j+1)*w)-Math.sin((j+1)*w)-2*Math.cos(w);
    const prod = 2*Math.SQRT2*Math.cos((2*j+s+1)*w/2)*Math.cos((s-1)*w/2 - Math.PI/4) - 2*Math.cos(w);
    m8 = Math.max(m8, Math.abs(direct - prod));
  }
  log(`    product form: max|direct-product| = ${m8.toExponential(3)} (expect ~1e-15)`);
  // concavity finite differences (clean regime: cos(A2*w) > 0, i.e. k > j+s/2+1.5)
  let allOK8 = true, worst8 = 0;
  for (let j = 1; j <= 30; j++) for (let s = 1; s <= 6; s++) {
    const A2 = (2*j+s+1)/2, C2 = (s-1)/2;
    const uMax = Math.min(Math.PI/(2*j+4), 0.99*Math.PI/(2*A2));
    const logR = w => Math.log(Math.SQRT2) + Math.log(Math.cos(A2*w)) + Math.log(Math.cos(C2*w - Math.PI/4)) - Math.log(Math.cos(w));
    let mn = Infinity;
    const n = 1500, dw = uMax/n;
    for (let i = 1; i < n; i++) {
      const w = i*dw;
      const d2 = (logR(w+dw) - 2*logR(w) + logR(w-dw))/(dw*dw);
      mn = Math.min(mn, d2);
    }
    worst8 = Math.min(worst8, mn);
    if (!(mn < 0)) { allOK8 = false; log(`    j=${j} s=${s}: min (log R2)'' = ${mn} CHECK`); }
  }
  log(`    min (log R2)'' over j=1..30, s=1..6 (clean regime k > j+s/2+1.5): ${worst8.toFixed(2)} (all < 0: ${allOK8})`);
  const worstBound8 = -((2*1+1+1)*(2*1+1+1))/4 - 0 + 4/3;
  log(`    rigorous: (log R2)'' <= -(2j+s+1)^2/4 - (s-1)^2/4 + sec^2(pi/6) <= ${worstBound8} at j=1,s=1 (worst) < 0`);
  // s=2 endpoint: h_hi(k=j+3) = 1+sin(w)-3cos(w) < 0
  let allEp8 = true;
  for (let j = 1; j <= 200; j++) {
    const w = Math.PI/(2*j+4);
    const v = 1 + Math.sin(w) - 3*Math.cos(w);
    const direct = hHiDirect(j+3, j, j+2);
    if (v >= 0 || Math.abs(direct - v) > 1e-12) { allEp8 = false; log(`    j=${j}: endpoint FAIL`); }
  }
  log(`    s=2 endpoint h_hi(k=j+3) = 1+sin(w)-3cos(w) < 0 for j=1..200: ${allEp8} (bound: -2+w+1.5w^2 <= -2+pi/6+1.5(pi/6)^2 = ${(-2+Math.PI/6+1.5*(Math.PI/6)**2).toFixed(3)} < 0)`);
  // s=1 consistency: R2 < 1 on domain => h^{ep+}_lo(j+1) < 0 (K2748 permanence re-derived)
  let allS1 = true;
  for (let j = 1; j <= 30; j++) {
    const A2 = (2*j+2)/2;
    const uMax = Math.PI/(2*j+4);
    const logR = w => Math.log(Math.SQRT2) + Math.log(Math.cos(A2*w)) + Math.log(Math.cos(-Math.PI/4)) - Math.log(Math.cos(w));
    for (let i = 1; i <= 1500; i++) if (logR(uMax*i/1500) >= 0) { allS1 = false; }
  }
  log(`    s=1: log R2 < 0 on whole domain (j=1..30) => h^{ep+}_lo(j+1) < 0 always: ${allS1} [= K2748 permanence 2cos((j+1)w)-2cos(w) < 0, re-derived from slope 0 + concavity]`);
}

require('fs').writeFileSync('outputs/fjepminus3-results.txt', out.join('\n') + '\n');
console.log('[wrote outputs/fjepminus3-results.txt]');
