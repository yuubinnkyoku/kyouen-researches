#!/usr/bin/env node
// second.js - K2756 addendum 2: SECOND-ORDER theory (crossing constants)
// Expansion (k = alpha* j + c, j -> inf, c fixed):
//   T_lo(j,k) = F(t*) + (t*/j) G(c) + O(1/j^2)
//   T_hi(j,k) = F(t*) + (t*/j) Ghi(c) + O(1/j^2)
//   G(c)  = sqrt2 + 2 a1 c45 st + 2 b1 s45 ct,  a1 = 2-(4c-3)/(4a*),  b1 = 1/2-(c-3/4)/a*
//   Ghi(c)= sqrt2 + 2 a1' c45 st + 2 b1' s45 ct, a1'= 2-(c-1)/a*,     b1'= -(c-1)/a*
// Crossing constants solve G(c0)=0, Ghi(chi0)=0:
//   c0   = 3/4 + a*(sqrt2 + 4 c45 st + s45 ct)/(2 S2t) = a* + 3/4 + a* s45 ct/(2 S2t)
//   chi0 = 1 + a*(sqrt2 + 4 c45 st)/(2 S2t) = a* + 1  (EXACT: sqrt2+4c45 st = 2 S2t identity)
// Real gap: c0 - chi0 = a* s45 ct/(2 S2t) - 1/4 ~ 1.697373  (= mode-4 D/dropHi limit)
//   since G - Ghi = s45 ct - S2t/(2a*) is c-independent, D/|slope| = gap exactly at O(1/j).
// Integer gap K_lo'-K_hi in {0,1}: floor/ceil compression of the 1.697 real gap.
'use strict';
const PI = Math.PI, S2 = Math.SQRT2;
const tstar = (PI / 4 + Math.asin(1 - S2)) / 2;
const astar = PI / (4 * tstar);
const c45 = Math.cos(PI / 4 + tstar), s45 = Math.sin(PI / 4 + tstar);
const st = Math.sin(tstar), ct = Math.cos(tstar);
const S2t = Math.sin(PI / 4 + 2 * tstar);
const c0 = 0.75 + astar * (S2 + 4 * c45 * st + s45 * ct) / (2 * S2t);
const chi0 = 1 + astar * (S2 + 4 * c45 * st) / (2 * S2t);
const gapReal = c0 - chi0;
function Tlo(j, k) {
  const u = PI / (4 * k - 3);
  return Math.cos(2 * u - PI / 4) + 2 * Math.sin((j + 2) * u + PI / 4) * Math.sin((2 * j + 1) * u / 2);
}
function Thi(j, k) {
  const w = PI / (2 * k - 2);
  return Math.cos(w - PI / 4) + 2 * Math.sin((j + 2) * w / 2 + PI / 4) * Math.sin(j * w / 2);
}
function fitRoot(T, j) {
  const h = (c) => j * (T(j, astar * j + c) - 1);
  const h0 = h(0), h10 = h(10);
  return -h0 / ((h10 - h0) / 10);
}
const mode = process.argv[2] || '0';

if (mode === '0') {
  console.log(`t* = ${tstar.toFixed(12)}  alpha* = ${astar.toFixed(12)}`);
  console.log(`identity check: sqrt2 + 4cos(pi/4+t*)sin t* - 2sin(pi/4+2t*) = ${(S2 + 4 * c45 * st - 2 * S2t).toExponential(3)} (must be ~0)`);
  console.log(`chi0 = alpha* + 1 EXACT: ${chi0.toFixed(12)} vs ${(astar + 1).toFixed(12)}`);
  console.log(`c0 = alpha* + 3/4 + alpha* sin(pi/4+t*)cos t*/(2 sin(pi/4+2t*)) = ${c0.toFixed(12)}`);
  console.log(`real gap c0 - chi0 = ${gapReal.toFixed(9)}`);
  console.log('');
  console.log('convergence: numeric crossing root vs closed form');
  console.log('j        T_lo root      - c0        T_hi root      - chi0');
  for (const j of [1e5, 1e6, 1e7]) {
    const rl = fitRoot(Tlo, j), rh = fitRoot(Thi, j);
    console.log(`${String(j).padStart(8)}  ${rl.toFixed(9)}  ${(rl - c0).toExponential(3)}  ${rh.toFixed(9)}  ${(rh - chi0).toExponential(3)}`);
  }
  console.log('=> K_hi(j) = alpha*(j+1) + 1 + O(1/j),  K_lo\'(j) = alpha*j + c0 + O(1/j)');
}

if (mode === '1') {
  // D/dropHi at birth -> real-gap constant
  console.log('D/dropHi at birth (mode-4 ratio) -> real-gap constant', gapReal.toFixed(9));
  console.log('j        D/dropHi   err');
  for (const j of [100, 400, 1600, 6400, 25600]) {
    // find K_hi
    let Khi = -1;
    const kcap = Math.ceil(4.6 * j) + 60;
    for (let k = 2 * j + 5; k <= kcap; k++) { if (Thi(j, k) < 1) { Khi = k; break; } }
    const D = Tlo(j, Khi) - Thi(j, Khi);
    const dropHi = Thi(j, Khi - 1) - Thi(j, Khi);
    console.log(`${String(j).padStart(8)}  ${(D / dropHi).toFixed(6)}  ${((D / dropHi) - gapReal).toExponential(2)}`);
  }
  console.log('=> mode-4 stable ratio ~1.70 is the finite-j shadow of c0 - chi0 =', gapReal.toFixed(6));
}

if (mode === '2') {
  // integer gap: direct vs floor/ceil prediction
  let ok = true;
  const dist = {};
  for (let j = 1; j <= 400; j++) {
    const kcap = Math.ceil(4.6 * j) + 60;
    let Khi = -1, Klo = -1;
    for (let k = 2 * j + 5; k <= kcap; k++) {
      if (Thi(j, k) < 1 && Khi < 0) Khi = k;
      if (Tlo(j, k) > 1) Klo = k;
    }
    const g = Klo - Khi;
    dist[g] = (dist[g] || 0) + 1;
    if (g !== 0 && g !== 1) ok = false;
  }
  console.log('integer gap K_lo\'-K_hi distribution j=1..400:', JSON.stringify(dist));
  console.log('floor/ceil compression: real gap', gapReal.toFixed(6), 'in (1,2) => gap in {0,1} for large j');
  console.log(ok ? 'ALL IN {0,1}' : 'VIOLATION');
}
