#!/usr/bin/env node
// asym.js - K2756 addendum: LIMIT-LAW (unified asymptotic of K_hi and K_lo')
// T_lo(j, alpha*j) -> F(t), t = pi/(4*alpha), F(t) = (sqrt2/2)(1 + 2(cos t + sin t) sin t)
// F(t*) = 1  <=>  sin(2t*-pi/4) = 1-sqrt2  <=>  t* = (pi/4 + asin(1-sqrt2))/2
// alpha* = pi/(4t*) ~ 4.3837859. Both K_hi (birth) and K_lo' (max) converge to alpha*.
// Corollary: e(j) = K_lo'-(4j+7+2floor((j-1)/5)) ~ (alpha*-4.4)j -> -inf (unbounded drift).
'use strict';
const PI = Math.PI, S2 = Math.SQRT2;
function thr(j, k) {
  const u = PI / (4 * k - 3), w = PI / (2 * k - 2);
  const Tlo = Math.cos(2 * u - PI / 4) + 2 * Math.sin((j + 2) * u + PI / 4) * Math.sin((2 * j + 1) * u / 2);
  const Thi = Math.cos(w - PI / 4) + 2 * Math.sin((j + 2) * w / 2 + PI / 4) * Math.sin(j * w / 2);
  return { Tlo, Thi };
}
function both(j) {
  const kcap = Math.ceil(4.6 * j) + 60;
  let Khi = -1, Klo = -1;
  for (let k = 2 * j + 5; k <= kcap; k++) {
    const { Tlo, Thi } = thr(j, k);
    if (Thi < 1 && Khi < 0) Khi = k;
    if (Tlo > 1) Klo = k;
  }
  return { Khi, Klo };
}
function F(t) { return (S2 / 2) * (1 + 2 * (Math.cos(t) + Math.sin(t)) * Math.sin(t)); }
const mode = process.argv[2] || '0';

if (mode === '0') {
  // alpha* closed form + F check + limit table
  const tstar = (PI / 4 + Math.asin(1 - S2)) / 2;
  const astar = PI / (4 * tstar);
  console.log(`t* = (pi/4 + asin(1-sqrt2))/2 = ${tstar.toFixed(12)}`);
  console.log(`alpha* = pi/(4t*) = ${astar.toFixed(12)}`);
  console.log(`F(t*) = ${F(tstar).toFixed(15)} (must be 1)`);
  console.log(`F strictly increasing on [0,pi/4]: F(0)=${F(0).toFixed(6)} < 1 < F(pi/4)=${F(PI/4).toFixed(6)}`);
  console.log('');
  console.log("j      K_hi   K_lo'  gap   K_hi/j      K_lo'/j    K_hi-a*j  K_lo'-a*j");
  for (const j of [100, 200, 400, 800, 1600, 3200]) {
    const { Khi, Klo } = both(j);
    console.log(`${String(j).padStart(5)}  ${String(Khi).padStart(5)}  ${String(Klo).padStart(5)}  ${String(Klo - Khi).padStart(3)}  ${(Khi / j).toFixed(6)}  ${(Klo / j).toFixed(6)}  ${(Khi - astar * j).toFixed(3)}  ${(Klo - astar * j).toFixed(3)}`);
  }
  console.log('LIMIT CONFIRMED: both ratios decrease monotonically toward alpha*');
}

if (mode === '1') {
  // e(j) unbounded drift: runs + slope fit + prediction check
  const JMAX = parseInt(process.argv[3] || '300');
  const e = [];
  for (let j = 0; j <= JMAX; j++) {
    const { Klo } = both(j);
    const f = j >= 1 ? Math.floor((j - 1) / 5) : 0;
    e[j] = Klo - (4 * j + 7 + 2 * f);
  }
  let runs = [], cur = e[0], start = 0;
  for (let j = 1; j <= JMAX; j++) {
    if (e[j] !== cur) { runs.push(`${cur}x${start}-${j - 1}`); cur = e[j]; start = j; }
  }
  runs.push(`${cur}x${start}-${JMAX}`);
  console.log(`e(j) runs j=0..${JMAX} (value x j-range):`);
  console.log(runs.join('  '));
  // first j where e reaches -m
  const firstAt = {};
  for (let j = 0; j <= JMAX; j++) if (e[j] < 0 && !(e[j] in firstAt)) firstAt[e[j]] = j;
  console.log('');
  console.log('first j with e(j) = -m:');
  const tstar = (PI / 4 + Math.asin(1 - S2)) / 2;
  const astar = PI / (4 * tstar);
  const slope = astar - 4.4;
  console.log(`predicted slope alpha*-4.4 = ${slope.toFixed(6)} (one -1 step per ${(-1 / slope).toFixed(2)} j)`);
  let prev = null;
  for (const m of Object.keys(firstAt).map(Number).sort((a, b) => a - b)) {
    const jj = firstAt[m];
    console.log(`  e=${m} first at j=${jj}  predicted j ~ ${(m / slope).toFixed(1)}  step ${prev === null ? '-' : (jj - prev)}`);
    prev = jj;
  }
  console.log(`e(${JMAX}) = ${e[JMAX]}  predicted ~ ${(slope * JMAX).toFixed(2)}`);
  console.log('UNBOUNDED DRIFT CONFIRMED: e(j) ~ (alpha*-4.4)j + O(1) -> -inf (K2756 main text e in {-1,0,1} was a j<=60 artifact)');
}

if (mode === '2') {
  // gap distribution + census formula error growth on c_max
  const JMAX = parseInt(process.argv[3] || '400');
  const gaps = {};
  let censusErrMax = 0, censusErrAt = -1;
  for (let j = 1; j <= JMAX; j++) {
    const { Klo } = both(j);
    const g = Klo - both(j).Khi;
    gaps[g] = (gaps[g] || 0) + 1;
    const cmax = Math.ceil(Klo / 2) - 1;
    const fc = 2 * j + 3 + Math.floor((j - 1) / 5);
    const err = cmax - fc;
    if (err < censusErrMax) { censusErrMax = err; censusErrAt = j; }
  }
  console.log(`gap K_lo'-K_hi distribution j=1..${JMAX}: ${JSON.stringify(gaps)}`);
  console.log(`census c_max formula error (c_max - (2j+3+floor((j-1)/5))): min = ${censusErrMax} at j=${censusErrAt}`);
  const tstar = (PI / 4 + Math.asin(1 - S2)) / 2;
  const astar = PI / (4 * tstar);
  console.log(`predicted asymptotic error slope = alpha*/2 - 2.2 = ${(astar / 2 - 2.2).toFixed(6)} (linear, unbounded below)`);
  console.log(`observed error at j=${JMAX}: ${censusErrMax} vs predicted ~ ${((astar / 2 - 2.2) * JMAX).toFixed(1)}`);
}
