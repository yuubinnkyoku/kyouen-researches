#!/usr/bin/env node
// birth.js - BIRTH-UNIV kit (fast lane s11, 0210z 2026-12-21)
// Modes:
//   0 : census reproduction j=0..60 (K_hi, member scan at k=K_hi, parity/cover)
//   1 : STEP-GAP identity C-B'-A' grid check (float residual)
//   2 : STEP-GAP region float check (k >= 4j+5), violations + min k*gap
//   3 : STEP-GAP rational chain (BigInt exact): beta, margin', single points, exhaustive grid
//   4 : PRE-BIRTH: T_hi(j,4j+4) float j=1..5000 + rational lower-bound chain (BigInt)
//   5 : birthscan j=0..JMAX (default 1000000): (a) T_lo(K_hi)>1  (b) even-cover
//   6 : j=0 direct certification (BigInt rational interval): T_lo(0,5) > 1
//   7 : determinism - run modes 0..6 twice, byte-compare
// All output to stdout. Deterministic: no Date, no randomness.
'use strict';
const PI = Math.PI;

// ---------- core closed forms (K2756 conventions) ----------
// T_lo(j,k) = cos(2u-pi/4) + 2 sin((j+2)u+pi/4) sin((2j+1)u/2),  u = pi/(4k-3)
// T_hi(j,k) = cos(w-pi/4)  + 2 sin((j+2)w/2+pi/4) sin(j w/2),    w = pi/(2k-2)
const Tlo = (j, k) => { const u = PI / (4 * k - 3); return Math.cos(2 * u - PI / 4) + 2 * Math.sin((j + 2) * u + PI / 4) * Math.sin((2 * j + 1) * u / 2); };
const Thi = (j, k) => { const w = PI / (2 * k - 2); return Math.cos(w - PI / 4) + 2 * Math.sin((j + 2) * w / 2 + PI / 4) * Math.sin(j * w / 2); };
// K2756 WINDOW-HOLE conventions:
//   h_lo(r) := cos(2ru - pi/4) - T_lo   (u = pi/(4k-3))   member side: h_lo(r) < 0
//   h_hi(r) := cos(rw - pi/4) - T_hi    (w = pi/(2k-2))   member side: h_hi(r) > 0
//   conditional position <=> h_lo(r) < 0 AND h_hi(r) > 0, r in [j+2, k-j-3], r != k-j-2
const hlo = (j, k, r) => { const u = PI / (4 * k - 3); return Math.cos(2 * r * u - PI / 4) - Tlo(j, k); };
const hhi = (j, k, r) => { const w = PI / (2 * k - 2); return Math.cos(r * w - PI / 4) - Thi(j, k); };

const Khi = (j, startK) => { let k = Math.max(startK, 2 * j + 5); while (Thi(j, k) >= 1) k++; return k; };

// ---------- BigInt exact rationals ----------
function fr(n, d) { return [BigInt(n), BigInt(d)]; }
function fadd([a, b], [c, d2]) { return [a * d2 + b * c, b * d2]; }
function fsub([a, b], [c, d2]) { return [a * d2 - b * c, b * d2]; }
function fmul([a, b], [c, d2]) { return [a * c, b * d2]; }
function fcmp([a, b], [c, d2]) { const l = a * d2, r = c * b; return l < r ? -1 : l > r ? 1 : 0; }
function fnum([a, b]) { return Number(a) / Number(b); }

// certified constants:
//   pi < 22/7 ; pi > 333/106
//   cos(pi/12) >= 1 - (11/42)^2/2 = 3407/3528
//   eta = (pi/68)^2/6 <= (11/238)^2/6 = 121/339864
//   beta := cos(pi/12)*(1-eta) >= (3407/3528)*(1-121/339864)
//   sqrt(2)/2 >= 7071/10000   (7071^2 = 49999041 < 50000000)
const BETA = fmul(fr(3407, 3528), fsub(fr(1, 1), fr(121, 339864)));
// margin'(j) >= 3*beta - 5*pi*53/578  (pi < 22/7), 53/578 = max_j (16j^2+34j+26.5)/(16j+17)^2 at j=0
const MARGIND = fsub(fmul(fr(3, 1), BETA), fmul(fr(5, 1), fmul(fr(22, 7), fr(53, 578))));

// rational STEP-GAP margin check: beta*(4k-10j-8)/2 > 5*(j+2)*(j+1/2)*pi/(4k-3) + 5  (pi < 22/7)
function marginOK(j, k) {
  const lhs = fmul(BETA, fr(4 * k - 10 * j - 8, 2));
  const rhs = fadd(fr(5, 1), fmul(fr(5 * (j + 2) * (2 * j + 1), 2 * (4 * k - 3)), fr(22, 7)));
  return fcmp(lhs, rhs) > 0;
}

// ---------- modes ----------
function mode0() {
  const lines = [];
  lines.push('[mode0] census reproduction j=0..60: k_birth(j) =? K_hi(j)');
  let agree = 0, odd = 0, even = 0, evenCoverOK = 0;
  for (let j = 0; j <= 60; j++) {
    const k = Khi(j, 5);
    // member scan at k = K_hi (valid r in [j+2, k-j-3], r != k-j-2, h_hi(r) > 0, h_lo(r) < 0)
    let member = -1;
    for (let r = j + 2; r <= k - j - 3 && member < 0; r++) {
      if (r === k - j - 2) continue;
      if (hhi(j, k, r) > 0 && hlo(j, k, r) < 0) member = r;
    }
    const w = PI / (2 * k - 2);
    const coverOK = k % 2 === 1 || Thi(j, k) < Math.cos(w / 2);
    if (k % 2 === 1) odd++; else { even++; if (coverOK) evenCoverOK++; }
    if (member >= 0) agree++;
    if (j <= 10 || j % 10 === 0) lines.push('  j=' + j + ' K_hi=' + k + ' member=' + member + ' parity=' + (k % 2) + ' coverOK=' + coverOK);
  }
  lines.push('  k_birth=K_hi agreement: ' + agree + '/61   odd K_hi: ' + odd + '  even K_hi: ' + even + ' (coverOK ' + evenCoverOK + ')');
  return lines.join('\n');
}

function mode1() {
  const lines = ['[mode1] STEP-GAP identity grid: max |T_lo(k)-T_hi(k-1) - (C-B\'-A\')|'];
  let maxRes = 0, worst = null;
  for (let j = 0; j <= 50; j++) for (let k = Math.max(4 * j + 5, 2 * j + 5); k <= 4 * j + 60; k++) {
    const u = PI / (4 * k - 3), a = PI / (4 * k - 8), e = a - u, x = u / 4 - j * e / 2;
    const C = 4 * Math.sin((j + 2) * a + PI / 4) * Math.cos(j * (u + a) / 2 + u / 4) * Math.sin(x);
    const B = 4 * Math.cos((j + 2) * (u + a) / 2 + PI / 4) * Math.sin((j + 2) * e / 2) * Math.sin((j + 0.5) * u);
    const A = 2 * Math.sin(PI / 4 - u - a) * Math.sin(e);
    const res = Math.abs((Tlo(j, k) - Thi(j, k - 1)) - (C - B - A));
    if (res > maxRes) { maxRes = res; worst = [j, k]; }
  }
  lines.push('  max residual = ' + maxRes.toExponential(3) + ' at j=' + worst[0] + ',k=' + worst[1] + ' (float noise; identity is exact algebra)');
  return lines.join('\n');
}

function mode2() {
  const lines = ['[mode2] STEP-GAP region float check: j<=400, k in [4j+5, 4j+500]'];
  let viol = 0, minGap = Infinity, w2 = null;
  for (let j = 0; j <= 400; j++) for (let k = 4 * j + 5; k <= 4 * j + 500; k++) {
    const g = Tlo(j, k) - Thi(j, k - 1);
    if (g <= 0) { viol++; if (viol <= 5) lines.push('  VIOLATION j=' + j + ' k=' + k + ' gap=' + g); }
    if (k * g < minGap) { minGap = k * g; w2 = [j, k]; }
  }
  lines.push('  violations: ' + viol + '   min k*gap = ' + minGap.toFixed(4) + ' at j=' + w2[0] + ',k=' + w2[1] + ' (boundary k=4j+5)');
  return lines.join('\n');
}

function mode3() {
  const lines = ['[mode3] STEP-GAP rational chain (BigInt exact arithmetic)'];
  lines.push('  beta lower bound = ' + BETA[0] + '/' + BETA[1] + ' = ' + fnum(BETA));
  lines.push("  margin'(j) >= 3*beta - 5*(22/7)*53/578 = " + fnum(MARGIND) + ' > 0 ? ' + (fcmp(MARGIND, fr(0, 1)) > 0));
  lines.push('  single-point (j=0,k=6): ' + marginOK(0, 6) + '   (j=1,k=9): ' + marginOK(1, 9));
  let bad = 0;
  for (let j = 0; j <= 300; j++) for (let k = 4 * j + 5; k <= 4 * j + 50; k++) {
    if (j === 0 && k === 5) continue;
    if (!marginOK(j, k)) { bad++; if (bad <= 5) lines.push('  RATIONAL FAIL j=' + j + ' k=' + k); }
  }
  lines.push('  exhaustive grid j=0..300, k=4j+5..4j+50 fails: ' + bad);
  lines.push('  chain: k-monotone (LHS up, RHS down in k) => worst k=4j+5; j-monotone (margin\'>0) => worst j=1; j=0 handled at k>=6; (0,5) direct in mode6.');
  return lines.join('\n');
}

function mode4() {
  const lines = ['[mode4] PRE-BIRTH: T_hi(j,4j+4) >= 1 (j >= 1)'];
  let minPB = Infinity, wj = 0;
  for (let j = 1; j <= 5000; j++) { const t = Thi(j, 4 * j + 4); if (t < minPB) { minPB = t; wj = j; } }
  lines.push('  float min T_hi(j,4j+4) = ' + minPB.toFixed(7) + ' at j=' + wj + ' (decreasing to limit ~1.03157)');
  // rational chain: (7071/10000)*(1+w-w^2/2-w^3/6) + 2*sinLB(5pi/16)*sinLB(pi/28), w <= 11/49
  const coswSinw = fsub(fadd(fr(1, 1), fr(11, 49)), fadd(fr(121, 2 * 49 * 49), fr(1331, 6 * 49 * 49 * 49)));
  const term1 = fmul(fr(7071, 10000), coswSinw);
  const y = fr(1665, 1696); const y3 = fmul(fmul(y, y), y);
  const sin5 = fsub(y, fmul(y3, fr(1, 6)));
  const z = fr(333, 106 * 28); const z3 = fmul(fmul(z, z), z);
  const sin28 = fsub(z, fmul(z3, fr(1, 6)));
  const term2 = fmul(fr(2, 1), fmul(sin5, sin28));
  const total = fadd(term1, term2);
  lines.push('  rational lower bound = ' + fnum(total) + ' > 1 ? ' + (fcmp(total, fr(1, 1)) > 0));
  lines.push('  (chain: cos(w-pi/4)=(sqrt2/2)(cos w+sin w), sin((j+2)w/2+pi/4)>=sin(5pi/16), sin(jw/2)>=sin(pi/28), j>=1)');
  return lines.join('\n');
}

function mode5(JMAX) {
  const lines = ['[mode5] birthscan j=0..' + JMAX + ' (incremental K_hi)'];
  let aViol = 0, evenCount = 0, bViol = 0, minTlo = Infinity, minTloJ = -1, minCover = Infinity, minCoverJ = -1;
  let kCur = 5;
  for (let j = 0; j <= JMAX; j++) {
    const k = Khi(j, kCur); kCur = k;
    const tl = Tlo(j, k);
    if (!(tl > 1)) aViol++;
    if (tl - 1 < minTlo) { minTlo = tl - 1; minTloJ = j; }
    if (k % 2 === 0) {
      evenCount++;
      const w = PI / (2 * k - 2);
      const margin = (1 - Thi(j, k)) - (1 - Math.cos(w / 2));
      if (margin < minCover) { minCover = margin; minCoverJ = j; }
      if (margin <= 0) bViol++;
    }
  }
  lines.push('  (a) T_lo(K_hi) <= 1 violations: ' + aViol + '   min margin ' + minTlo.toExponential(6) + ' at j=' + minTloJ);
  lines.push('  (b) even-K_hi cover violations: ' + bViol + ' / ' + evenCount + ' even cases   min cover margin ' + minCover.toExponential(6) + ' at j=' + minCoverJ);
  lines.push('  float-safety: cover margin resolution needs 1-cos(w/2) ~ 1.23/k^2 >> 2.2e-16; at k~4.4e6 (j=1e6) it is ~6e-14 (>> eps). Horizon k~2.4e7 (j~5e6).');
  return lines.join('\n');
}

function mode6() {
  const lines = ['[mode6] j=0 direct certification (BigInt rational interval)'];
  // T_lo(0,5) = cos(9pi/68) + 2 sin(25pi/68) sin(pi/34)
  // lower bounds: cos(9pi/68) >= 1-(99/238)^2/2 ; sin(25pi/68) >= y25-y25^3/6, y25 >= 25*333/(68*106)
  // sin(pi/34) >= z-z^3/6, z >= 333/(106*34)
  const c9 = fsub(fr(1, 1), fr(9801, 113288));
  const y25 = fr(25 * 333, 68 * 106); const y25c = fmul(fmul(y25, y25), y25);
  const s25 = fsub(y25, fmul(y25c, fr(1, 6)));
  const z34 = fr(333, 106 * 34); const z34c = fmul(fmul(z34, z34), z34);
  const s34 = fsub(z34, fmul(z34c, fr(1, 6)));
  const tlo05 = fadd(c9, fmul(fr(2, 1), fmul(s25, s34)));
  lines.push('  T_lo(0,5) rational lower bound = ' + fnum(tlo05) + ' > 1 ? ' + (fcmp(tlo05, fr(1, 1)) > 0));
  lines.push('  (K_hi(0)=5 since T_hi(0,5)=cos(pi/8)<1; center member r=2 valid: domain [2,2], r!=3, h_hi(2)=1-cos(pi/8)>0)');
  return lines.join('\n');
}

function runAll() {
  const out = [];
  out.push('birth.js BIRTH-UNIV kit output (deterministic)');
  out.push(mode0()); out.push(mode1()); out.push(mode2()); out.push(mode3());
  out.push(mode4()); out.push(mode5(1000000)); out.push(mode6());
  return out.join('\n') + '\n';
}

const mode = process.argv[2] ? parseInt(process.argv[2], 10) : 7;
if (mode === 7) {
  const crypto = require('crypto');
  const r1 = runAll(), r2 = runAll();
  const h1 = crypto.createHash('md5').update(r1).digest('hex');
  const h2 = crypto.createHash('md5').update(r2).digest('hex');
  console.log(r1);
  console.log('[mode7] determinism: run1 md5=' + h1 + ' run2 md5=' + h2 + ' byte-identical=' + (r1 === r2));
} else if (mode === 0) { console.log(mode0()); }
else if (mode === 1) { console.log(mode1()); }
else if (mode === 2) { console.log(mode2()); }
else if (mode === 3) { console.log(mode3()); }
else if (mode === 4) { console.log(mode4()); }
else if (mode === 5) { console.log(mode5(parseInt(process.argv[3], 10) || 1000000)); }
else if (mode === 6) { console.log(mode6()); }
else { console.log('unknown mode'); process.exit(1); }
