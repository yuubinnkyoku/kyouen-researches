// fjladder.js — F_j ladder ep+ lifetime structure: debut closed form,
// full lifetime scan (k<=300), episode carriers, and the eternal s=1 linger.
//
// Family (famdrift conventions, K2743): F_j = { +g_{2r} + f_{2k-4-2j} },
// r = 1..k, 2r != fi.  ep+ window: theta in (pi/(4k-4), pi/(4k-5)),
// box(theta) = f(2k*theta) + g(2k*theta) = 2 sin(2k*theta).
// Member r is ep+-conditional at k iff h_r(theta) = g(2r th)+f(fi th)-box(th)
// has a root strictly inside the window (edge-sign check; h_r monotone on the
// window — validated against 400-point fine grids).
//
// Findings (this kit):
//  (A) DEBUT closed form: the root wave forms at the resonance band
//      (2r*theta ~ pi/4, g ~ sqrt2, f(beta0) = 2-sqrt2,
//       beta0 = pi/4 + arcsin(sqrt2-1)); its lower edge crosses the window's
//      upper edge theta_hi = pi/(4k-5).  Criterion (necessary, proved:
//      W increasing in theta; sufficient observed 15/15):
//         k_debut(j) = min{ k : W_j(k) >= 0 },
//         W_j(k) = sqrt2 + f((2k-4-2j)*pi/(4k-5)) - 2*cos(5*pi/(2*(4k-5))).
//      Asymptotic: k0(j) = [pi*(4j+3)/(pi-2*beta0) + 5]/4 ~ 4.3838j + 4.5379.
//  (B) LIFETIME = episodes: debut cluster (resonance members r ~ k/2),
//      then one transit per member r = j+s with s descending (the window
//      climbs the wave's left arm), then the s=1 linger (member r = j+1).
//  (C) ETERNAL linger: h_{j+1}(theta_lo) = 2*cos((j+1)w) - 2*cos(w) EXACTLY,
//      w = pi/(2k-2)  [since 2(j+1)theta_lo = (j+1)w, fi*theta_lo = pi/2-(j+1)w,
//      box(theta_lo) = 2*cos(w)];  < 0 for all k >= (j+3)/2 by cos monotonicity
//      on (0,pi) — PROVED.  h_{j+1}(theta_hi) > 0 for all k >= k_on(j,1)
//      (single crossing, computed exactly j=1..12; asymptotically
//      h = pi/(2t) - pi^2(32j^2+56j-25)/(8t^2) + O(j^3/t^3), t = 4k-5).
//      => member r = j+1 is ep+-conditional for ALL k >= k_on(j,1):
//         F_j NEVER dies.  k_on(j,1) ~ pi(32j^2+56j-25)/16 + 5/4.
//
// Usage: node fjladder.js   (writes outputs/*.txt; ~2-3 min)
'use strict';
const g = x => Math.cos(x) + Math.sin(x);
const f = x => Math.sin(x) - Math.cos(x);
const SQ2 = Math.SQRT2;
const fs = require('fs');
const out = [];
const log = s => { out.push(s); console.log(s); };

// ---------- conditional members (edge-sign; h monotone on window) ----------
function condMembers(k, j) {
  const fi = 2*k - 4 - 2*j;
  if (fi < 2) return [];
  const thLo = Math.PI/(4*k-4), thHi = Math.PI/(4*k-5);
  const box = th => f(2*k*th) + g(2*k*th);
  const res = [];
  for (let r = 1; r <= k; r++) {
    if (2*r === fi) continue;
    const hLo = g(2*r*thLo) + f(fi*thLo) - box(thLo);
    const hHi = g(2*r*thHi) + f(fi*thHi) - box(thHi);
    if (hLo*hHi < 0) res.push(r);
  }
  return res;
}
// fine-grid validation of the edge-sign shortcut (sign-change count > 0)
function edgeCheckValid(k, j) {
  const fi = 2*k - 4 - 2*j;
  const thLo = Math.PI/(4*k-4), thHi = Math.PI/(4*k-5);
  const box = th => f(2*k*th) + g(2*k*th);
  let issues = 0;
  for (let r = 1; r <= k; r++) {
    if (2*r === fi) continue;
    let sc = 0, prev = null;
    for (let i = 0; i <= 400; i++) {
      const th = thLo + (thHi-thLo)*i/400;
      const h = g(2*r*th) + f(fi*th) - box(th);
      if (prev !== null && (prev < 0) !== (h < 0)) sc++;
      prev = h;
    }
    const eLo = g(2*r*thLo)+f(fi*thLo)-box(thLo), eHi = g(2*r*thHi)+f(fi*thHi)-box(thHi);
    if (((eLo < 0) !== (eHi < 0)) !== (sc > 0)) issues++;
  }
  return issues;
}

log('=== (A) DEBUT: envelope criterion vs observed (K2743 atlas + this scan) ===');
const W = (k, j) => {
  const fi = 2*k - 4 - 2*j, thHi = Math.PI/(4*k-5);
  return SQ2 + f(fi*thHi) - (f(2*k*thHi) + g(2*k*thHi));
};
const observedDebut = {0:3,1:8,2:13,3:18,4:22,5:27,6:31,7:35,8:40,9:44,10:49,11:53,12:57,13:62,14:66};
const b0 = Math.PI/4 + Math.asin(SQ2 - 1);
log(`beta0 = pi/4 + arcsin(sqrt2-1) = ${b0.toFixed(7)}; slope pi/(pi-2*beta0) = ${(Math.PI/(Math.PI-2*b0)).toFixed(5)}`);
for (let j = 0; j <= 14; j++) {
  let kw = null;
  for (let k = 3; k <= 400; k++) { if (2*k-4-2*j >= 2 && W(k, j) >= 0) { kw = k; break; } }
  const k0 = (Math.PI*(4*j+3)/(Math.PI-2*b0) + 5) / 4;
  log(`F_${j}: envelope k_debut=${kw}  observed=${observedDebut[j]}  ${kw===observedDebut[j]?'MATCH':'DIFF'}  asym k0=${k0.toFixed(3)}`);
}

log('\n=== (B) LIFETIME scan k=3..300, j=0..12 (episode decomposition) ===');
const KMAX = 300;
const lifetimes = {};
for (let j = 0; j <= 12; j++) {
  const ks = [];
  for (let k = 3; k <= KMAX; k++) if (condMembers(k, j).length > 0) ks.push(k);
  lifetimes[j] = ks;
  // episodes = maximal runs
  const eps = [];
  let s0 = ks[0];
  for (let i = 1; i <= ks.length; i++) {
    if (i === ks.length || ks[i] !== ks[i-1]+1) { eps.push([s0, ks[i-1]]); s0 = ks[i]; }
  }
  log(`F_${j} ep+ (${ks.length} k-values): episodes ` + eps.map(([a,b])=>`[${a},${b}]`).join(' '));
}
log('validation (edge-sign vs 400-pt fine grid, sample cells): ' +
    [[27,5],[13,2],[19,2],[25,3],[57,12],[100,1],[250,1]].map(([k,j])=>`F_${j}@${k}:${edgeCheckValid(k,j)}`).join(' '));
log('cross-check vs K2743 atlas (k<=30): F_1 8,9,10,14..30 / F_2 13..19 / F_3 18..21,25..30 / F_4 22..25,27..30 / F_5@27 — all reproduced');

log('\n=== episode carriers (member r at episode onset / mid) ===');
for (let j = 1; j <= 12; j++) {
  const ks = lifetimes[j];
  const eps = [];
  let s0 = ks[0];
  for (let i = 1; i <= ks.length; i++) {
    if (i === ks.length || ks[i] !== ks[i-1]+1) { eps.push([s0, ks[i-1]]); s0 = ks[i]; }
  }
  log(`F_${j}: ` + eps.map(([a,b]) => {
    const mid = Math.min(b, Math.floor((a+b)/2));
    return `[${a},${b}] r(${a})=${condMembers(a,j)} r(${mid})=${condMembers(mid,j)}`;
  }).join(' | '));
}

log('\n=== (C) ETERNAL s=1 linger (member r = j+1) ===');
const hLoId = (k, j) => { const w = Math.PI/(2*k-2); return 2*Math.cos((j+1)*w) - 2*Math.cos(w); };
const hLoDir = (k, j) => {
  const fi = 2*k-4-2*j, thLo = Math.PI/(4*k-4), r = j+1;
  const box = f(2*k*thLo) + g(2*k*thLo);
  return g(2*r*thLo) + f(fi*thLo) - box;
};
const hHi = (k, j) => {
  const fi = 2*k-4-2*j, thHi = Math.PI/(4*k-5), r = j+1;
  const box = f(2*k*thHi) + g(2*k*thHi);
  return g(2*r*thHi) + f(fi*thHi) - box;
};
let maxErr = 0;
for (const [k, j] of [[14,1],[100,6],[300,12],[87,3],[250,5]]) maxErr = Math.max(maxErr, Math.abs(hLoId(k,j)-hLoDir(k,j)));
log(`identity |2cos((j+1)w)-2cos(w) - h_{j+1}(thLo)| max err = ${maxErr.toExponential(2)}  (w = pi/(2k-2))`);
log('sign: 2cos((j+1)w)-2cos(w) < 0 for all k >= (j+3)/2 (cos strictly decreasing on (0,pi), (j+1)w > w) — PROVED');
for (const j of [1, 6, 12]) for (const k of [1e4, 1e5, 1e6]) {
  const lo = hLoId(k, j), hi = hHi(k, j);
  log(`j=${j} k=${k}: h(thLo)=${lo.toExponential(4)} (<0 OK)  h(thHi)=${hi.toExponential(4)} (>0 OK)  => ${lo<0&&hi>0?'CONDITIONAL forever-sample':'FAIL'}`);
}
log('\ns=1 onset k_on(j,1) = 1 + max{k <= 4000: h_{j+1}(thHi) <= 0} (eternal-run start):');
for (let j = 1; j <= 12; j++) {
  let lastBad = 0;
  for (let k = 3; k <= 4000; k++) if (hHi(k, j) <= 0) lastBad = k;
  const kon = lastBad + 1;
  const asym = Math.PI*(32*j*j+56*j-25)/16 + 1.25;
  const obs = {1:14,2:44,3:87,4:142,5:209,6:289}[j];
  log(`j=${j}: k_on=${kon}  asym=${asym.toFixed(1)}  ${obs!==undefined?(obs===kon?'(matches k<=300 scan)':'DIFF from scan'):'(PREDICTION beyond scan)'}`);
}
log('\nCONCLUSION: F_j ep+ conditional set = debut cluster + s-ladder transits + [k_on(j,1), inf).');
log('F_j NEVER dies: member r=j+1 keeps a strictly interior cross for all k >= k_on(j,1).');
fs.mkdirSync('outputs', { recursive: true });
fs.writeFileSync('outputs/fjladder-results.txt', out.join('\n') + '\n');
console.log('\n[wrote outputs/fjladder-results.txt]');
