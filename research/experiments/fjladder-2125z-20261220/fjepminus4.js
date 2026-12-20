// fjepminus4.js — addendum 7: the THREE-RATIO theory of the F_j ladder.
//
// Every window end of every member r = j+s is 2*sqrt2*(P - Q) with P,Q > 0
// in the clean regime, and its sign is governed by a ratio R with
// log R strictly concave, R(0) = 1, and slope at 0:
//   ep+ theta_hi (a = pi/(4k-5)):   R3 = sqrt2*cos((8j+4s+3)a/4)*cos((4s-3)a/4-pi/4)/cos(5a/2)
//                                   (log R3)'(0) = (4s-3)/4
//   shared boundary (w = pi/(2k-2)): R2 = sqrt2*cos((2j+s+1)w/2)*cos((s-1)w/2-pi/4)/cos(w)
//                                   (log R2)'(0) = (s-1)/2
//   ep- theta_lo (u = pi/(4k-3)):   R1 = cos((8j+4s+5)u/4)*cos((4s-5)u/4-pi/4)/[cos(7u/4)cos(u/4-pi/4)]
//                                   (log R1)'(0) = (2s-3)/2
// Slopes: s=1 -> 1/4, 0, -1/2 (onset / permanence / never-ep-); s>=2 -> all > 0
// (at most one crossing each, existence by endpoint checks).
//
// Concavity bounds (clean regimes):
//   (log R3)'' <= -(8j+4s+3)^2/16 - (4s-3)^2/16 + (25/4)(98/73)^2 < 0
//   (log R2)'' <= -(2j+s+1)^2/4 - (s-1)^2/4 + sec^2(pi/6)          < 0
//   (log R1)'' <= -(8j+4s+5)^2/16 + 49(1352/1231)^2/16 - (4s-5)^2/16 - 7/16 < 0 (s=2: -23.87-7/16)
//
// [4] tests the EDGE-SIGN criterion itself: member conditional <=> window-end
// values have opposite signs (h_lo < 0 < h_hi), against the grid scan.
'use strict';
const g = x => Math.cos(x) + Math.sin(x);
const f = x => Math.sin(x) - Math.cos(x);
const out = [];
const log = s => { out.push(s); console.log(s); };

// explicit end values
function hEpPlusHi(k, j, s) { // theta_hi of ep+ window: pi/(4k-5)
  const a = Math.PI/(4*k-5);
  return 2*Math.SQRT2*Math.cos((8*j+4*s+3)*a/4)*Math.cos((4*s-3)*a/4 - Math.PI/4) - 2*Math.cos(5*a/2);
}
function hShared(k, j, s) { // shared boundary pi/(4k-4): ep- theta_hi = ep+ theta_lo
  const w = Math.PI/(2*k-2);
  return 2*Math.SQRT2*Math.cos((2*j+s+1)*w/2)*Math.cos((s-1)*w/2 - Math.PI/4) - 2*Math.cos(w);
}
function hEpMinusLo(k, j, s) { // theta_lo of ep- window: pi/(4k-3)
  const u = Math.PI/(4*k-3);
  return 2*Math.SQRT2*( Math.cos((8*j+4*s+5)*u/4)*Math.cos((4*s-5)*u/4 - Math.PI/4)
                        - Math.cos(7*u/4)*Math.cos(u/4 - Math.PI/4) );
}
// direct end values (independent computation)
function hEpPlusHiDirect(k, j, s) {
  const fi = 2*k - 4 - 2*j, r = j + s;
  const th = Math.PI/(4*k-5);
  return g(2*r*th) + f(fi*th) - (f(2*k*th) + g(2*k*th));
}
function hSharedDirect(k, j, s) {
  const fi = 2*k - 4 - 2*j, r = j + s;
  const th = Math.PI/(4*k-4);
  return g(2*r*th) + f(fi*th) - (f(2*k*th) + g(2*k*th));
}
function hEpMinusLoDirect(k, j, s) {
  const fi = 2*k - 4 - 2*j, r = j + s;
  const th = Math.PI/(4*k-3);
  return g(2*r*th) + f(fi*th) - (g(2*th) + g(2*k*th));
}

// [1] product-form machine checks (all three ends, general s)
let m1 = 0, m2 = 0, m3 = 0;
for (let j = 0; j <= 15; j++) for (let s = 1; s <= 8; s++) for (let k = j+3; k <= 300; k++) {
  if (j+s > k || 2*(j+s) === 2*k-4-2*j) continue;
  m1 = Math.max(m1, Math.abs(hEpPlusHi(k,j,s) - hEpPlusHiDirect(k,j,s)));
  m2 = Math.max(m2, Math.abs(hShared(k,j,s) - hSharedDirect(k,j,s)));
  m3 = Math.max(m3, Math.abs(hEpMinusLo(k,j,s) - hEpMinusLoDirect(k,j,s)));
}
log(`[1] product forms: ep+theta_hi ${m1.toExponential(2)}, shared ${m2.toExponential(2)}, ep-theta_lo ${m3.toExponential(2)} (expect ~1e-15)`);

// [2] R3 concavity (clean regime: a < 2*pi/(8j+4s+3) and (4s-3)a/4 <= pi/2)
log('[2] R3 (ep+ theta_hi) concavity, clean regime, j=1..30, s=1..6:');
{
  let allOK = true, worst = 0;
  for (let j = 1; j <= 30; j++) for (let s = 1; s <= 6; s++) {
    const A = (8*j+4*s+3)/4, C = (4*s-3)/4;
    const aMax = Math.min(Math.PI/(4*j+7), 0.99*Math.PI/(2*A), 0.99*(Math.PI/2)/C);
    const logR = a => Math.log(Math.SQRT2) + Math.log(Math.cos(A*a)) + Math.log(Math.cos(C*a - Math.PI/4)) - Math.log(Math.cos(5*a/2));
    let mn = Infinity;
    const n = 1500, da = aMax/n;
    for (let i = 1; i < n; i++) {
      const a = i*da;
      mn = Math.min(mn, (logR(a+da) - 2*logR(a) + logR(a-da))/(da*da));
    }
    worst = Math.min(worst, mn);
    if (!(mn < 0)) { allOK = false; log(`    j=${j} s=${s}: min = ${mn} CHECK`); }
  }
  log(`    min (log R3)'' over j=1..30, s=1..6 (clean regime): ${worst.toFixed(2)} (all < 0: ${allOK})`);
  const bound = (-(8*1+4*2+3)*(8*1+4*2+3) - 25 + 25*((98/73)**2))/16;
  log(`    rigorous: (log R3)'' <= -(8j+4s+3)^2/16 - (4s-3)^2/16 + (25/4)(98/73)^2 <= ${bound} at j=1,s=2 < 0 (and -225/16-1/16+(25/4)(98/73)^2 = ${(-225/16 - 1/16 + 25*((98/73)**2)/4)} at j=1,s=1 — K2748's s=1 bound, now with the extra -(4s-3)^2/16 term)`);
}

// [3] slopes at 0 (finite difference on tiny intervals)
log("[3] slopes (log R)'(0) for the three ends (finite diff, a=1e-6):");
{
  const eps = 1e-6;
  for (const s of [1, 2, 3, 5]) {
    const j = 3;
    const dR3 = (Math.log(Math.abs(hEpPlusHi(0,0,0)))*0); // placeholder
    // R3 slope: use log of ratio directly
    const A = (8*j+4*s+3)/4, C = (4*s-3)/4;
    const logR3 = a => Math.log(Math.SQRT2) + Math.log(Math.cos(A*a)) + Math.log(Math.cos(C*a - Math.PI/4)) - Math.log(Math.cos(5*a/2));
    const A2 = (2*j+s+1)/2, C2 = (s-1)/2;
    const logR2 = w => Math.log(Math.SQRT2) + Math.log(Math.cos(A2*w)) + Math.log(Math.cos(C2*w - Math.PI/4)) - Math.log(Math.cos(w));
    const A1 = (8*j+4*s+5)/4, C1 = (4*s-5)/4;
    const logR1 = u => Math.log(Math.cos(A1*u)) + Math.log(Math.cos(C1*u - Math.PI/4)) - Math.log(Math.cos(7*u/4)) - Math.log(Math.cos(u/4 - Math.PI/4));
    const sl3 = (logR3(eps) - logR3(0))/eps;
    const sl2 = (logR2(eps) - logR2(0))/eps;
    const sl1 = (logR1(eps) - logR1(0))/eps;
    log(`    s=${s}: theta_hi ${(4*s-3)/4} (measured ${sl3.toFixed(4)}), shared ${(s-1)/2} (measured ${sl2.toFixed(4)}), ep-theta_lo ${(2*s-3)/2} (measured ${sl1.toFixed(4)})`);
  }
  log('    s=1: slopes 1/4 (K2748 onset), 0 (permanence), -1/2 (never ep-) — the trichotomy of the s=1 member');
}

// [4] edge-sign criterion test: conditional <=> h_lo < 0 < h_hi (window ends)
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
log('[4] edge-sign criterion vs grid scan (j=1..12, s=2..6, k<=600):');
{
  let agree = 0, dis = 0;
  const disList = [];
  for (let j = 1; j <= 12; j++) for (let s = 2; s <= 6; s++) {
    for (let k = j+3; k <= 600; k++) {
      if (j+s > k || 2*(j+s) === 2*k-4-2*j) continue;
      // ep+ : window ends = shared (lo) and theta_hi (hi)
      const predP = hShared(k,j,s) < 0 && hEpPlusHi(k,j,s) > 0;
      const actP = condEpPlus(k, j, j+s);
      if (predP === actP) agree++; else { dis++; if (disList.length < 12) disList.push(`ep+ j=${j} s=${s} k=${k} pred=${predP} act=${actP}`); }
      // ep- : window ends = theta_lo (lo) and shared (hi)
      const predM = hEpMinusLo(k,j,s) < 0 && hShared(k,j,s) > 0;
      const actM = condEpMinus(k, j, j+s);
      if (predM === actM) agree++; else { dis++; if (disList.length < 12) disList.push(`ep- j=${j} s=${s} k=${k} pred=${predM} act=${actM}`); }
    }
  }
  log(`    agree ${agree}, disagree ${dis} (${(100*agree/(agree+dis)).toFixed(2)}%)`);
  for (const d of disList) log(`    DIS: ${d}`);
}

require('fs').writeFileSync('outputs/fjepminus4-results.txt', out.join('\n') + '\n');
console.log('[wrote outputs/fjepminus4-results.txt]');
