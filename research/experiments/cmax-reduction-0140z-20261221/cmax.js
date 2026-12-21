#!/usr/bin/env node
// cmax.js - K2753 next-task 4: mechanism of the right-side confinement curve c_max(j)
// PHASE-EXACT (K2753): member (j,k,r) ep- conditional <=> cos(2ru-Pi/4) < T_lo && cos(rw-Pi/4) > T_hi
// u = PI/(4k-3), w = PI/(2k-2)
// T_lo = cos(2u-Pi/4)+2 sin((j+2)u+Pi/4) sin((2j+1)u/2)
// T_hi = cos(w-Pi/4)+2 sin((j+2)w/2+Pi/4) sin(jw/2)
// valid: j>=0, k>=2j+5, r in [j+2, k-j-3]  (r=k-j-2 excluded: 2r=fi)
'use strict';
const PI = Math.PI;

function thr(j, k) {
  const u = PI / (4 * k - 3), w = PI / (2 * k - 2);
  const Tlo = Math.cos(2 * u - PI / 4) + 2 * Math.sin((j + 2) * u + PI / 4) * Math.sin((2 * j + 1) * u / 2);
  const Thi = Math.cos(w - PI / 4) + 2 * Math.sin((j + 2) * w / 2 + PI / 4) * Math.sin(j * w / 2);
  return { u, w, Tlo, Thi };
}
function isCond(j, k, r) {
  const { u, w, Tlo, Thi } = thr(j, k);
  return Math.cos(2 * r * u - PI / 4) < Tlo && Math.cos(r * w - PI / 4) > Thi;
}

const KMAX = 600;
const mode = process.argv[2] || '0';

if (mode === '0') {
  // census: s_max / c_max over left (r<=k/2) / right (r>k/2), birth k, argmax
  console.log('j  k_birth  s_max(k,r)  formula_s  c_max(k,r)  formula_c  match');
  let sOK = 0, cOK = 0, n = 0;
  for (let j = 0; j <= 30; j++) {
    let cmax = -1, carg = null, smax = -1, sarg = null, kb = -1;
    for (let k = 2 * j + 5; k <= KMAX; k++) {
      const conds = [];
      for (let r = j + 2; r <= k - j - 3; r++) if (isCond(j, k, r)) conds.push(r);
      if (conds.length && kb < 0) kb = k;
      for (const r of conds) {
        const c = k - r, s = r - j;
        if (r > k / 2 && c > cmax) { cmax = c; carg = [k, r]; }
        if (r <= k / 2 && s > smax) { smax = s; sarg = [k, r]; }
      }
    }
    const fs = j + 3 + Math.round(j / 5);
    const fc = j >= 1 ? 2 * j + 3 + Math.floor((j - 1) / 5) : -1;
    n++;
    if (smax === fs) sOK++;
    if (j >= 1 && cmax === fc) cOK++;
    console.log(`${String(j).padStart(2)}  ${String(kb).padStart(3)}  s=${smax}(${sarg ? sarg.join(',') : '-'})  f=${fs}  c=${cmax}(${carg ? carg.join(',') : '-'})  f=${fc}  ${smax === fs ? 'sOK' : 'sXX'} ${j >= 1 && cmax === fc ? 'cOK' : 'cXX'}`);
  }
  console.log(`s formula match ${sOK}/31, c formula match ${cOK}/30 (j=1..30)`);
}

if (mode === '1') {
  // birth structure: conditional sets at k_birth..k_birth+6 for j=1..12
  for (let j = 1; j <= 12; j++) {
    let kb = -1;
    for (let k = 2 * j + 5; k <= KMAX && kb < 0; k++) {
      for (let r = j + 2; r <= k - j - 3; r++) if (isCond(j, k, r)) { kb = k; break; }
    }
    console.log(`j=${j} k_birth=${kb}`);
    for (let k = kb; k <= kb + 6; k++) {
      const conds = [];
      for (let r = j + 2; r <= k - j - 3; r++) if (isCond(j, k, r)) conds.push(r);
      const cc = conds.map(r => `r${r}(s${r - j},c${k - r})`);
      console.log(`  k=${k}: ${cc.join(' ') || '(none)'}`);
    }
  }
}

if (mode === '2') {
  // band-edge diagnostics: real-valued hole and h_hi window vs integer conditional set
  // hole (h_lo-positive positions): |2ru-Pi/4| <= eps_lo ; edges r in [(PI/4-eps_lo)/(2u), (PI/4+eps_lo)/(2u)]
  // h_hi window (h_hi>0 positions): |rw-Pi/4| < eps_hi ; edges r in ((PI/4-eps_hi)/w, (PI/4+eps_hi)/w)
  const j = parseInt(process.argv[3]), k1 = parseInt(process.argv[4]), k2 = parseInt(process.argv[5]);
  for (let k = k1; k <= k2; k++) {
    const { u, w, Tlo, Thi } = thr(j, k);
    const epsLo = Math.acos(Math.min(1, Tlo)), epsHi = Math.acos(Math.min(1, Thi));
    const holeL = (PI / 4 - epsLo) / (2 * u), holeR = (PI / 4 + epsLo) / (2 * u);
    const hiB = (PI / 4 - epsHi) / w, hiT = (PI / 4 + epsHi) / w;
    const conds = [];
    for (let r = j + 2; r <= k - j - 3; r++) if (isCond(j, k, r)) conds.push(r);
    console.log(`k=${k} Tlo=${Tlo.toFixed(6)} Thi=${Thi.toFixed(6)} hole=(${holeL.toFixed(3)},${holeR.toFixed(3)}) hiWin=(${hiB.toFixed(3)},${hiT.toFixed(3)}) cond=[${conds.join(',')}]`);
  }
}

if (mode === '3') {
  // crossing thresholds and the REDUCTION check:
  // K_hi(j)  = min{k>=2j+5: T_hi<1}   (birth candidate)
  // K_lo'(j) = max{k in [2j+5,KMAX2]: T_lo>1}  (hole-empty regime end)
  // claims: k_birth = K_hi (or K_hi+1); c_max = ceil(K_lo'/2)-1; s_max = floor(K_lo'/2)-j;
  //         c_max = 2j+3+floor((j-1)/5); K_lo' - (4j+7+2floor((j-1)/5)) in {0,1}
  const JMAX = parseInt(process.argv[3] || '60');
  const KMAX2 = parseInt(process.argv[4] || '700');
  console.log('j  K_hi  k_birth  K_lo`  e=K_lo`-4j-7-2f  c_red  c_dir  c_form  s_red  s_dir  s_form  OK');
  let allOK = true;
  for (let j = 0; j <= JMAX; j++) {
    let Khi = -1, Klo = -1, kb = -1;
    for (let k = 2 * j + 5; k <= KMAX2; k++) {
      const { Tlo, Thi } = thr(j, k);
      if (Thi < 1 && Khi < 0) Khi = k;
      if (Tlo > 1) Klo = k;
      if (kb < 0) { for (let r = j + 2; r <= k - j - 3; r++) if (isCond(j, k, r)) { kb = k; break; } }
    }
    // direct census over k<=KMAX2
    let cdir = -1, sdir = -1;
    for (let k = 2 * j + 5; k <= KMAX2; k++) {
      for (let r = j + 2; r <= k - j - 3; r++) if (isCond(j, k, r)) {
        if (r > k / 2 && k - r > cdir) cdir = k - r;
        if (r <= k / 2 && r - j > sdir) sdir = r - j;
      }
    }
    const f = j >= 1 ? Math.floor((j - 1) / 5) : 0;
    const cred = Klo >= 0 ? Math.ceil(Klo / 2) - 1 : -1;
    const sred = Klo >= 0 ? Math.floor(Klo / 2) - j : -1;
    const cform = 2 * j + 3 + f;
    const e = Klo >= 0 ? Klo - (4 * j + 7 + 2 * f) : -99;
    const okBirth = kb === Khi || kb === Khi + 1;
    const okC = cred === cdir && cdir === cform;
    const okS = sred === sdir;
    const okE = e === 0 || e === 1;
    if (!okBirth || !okC || !okS || !okE) allOK = false;
    console.log(`${String(j).padStart(2)}  ${String(Khi).padStart(4)}  ${String(kb).padStart(4)}  ${String(Klo).padStart(4)}  ${String(e).padStart(3)}  ${String(cred).padStart(4)} ${String(cdir).padStart(4)} ${String(cform).padStart(4)}  ${String(sred).padStart(3)} ${String(sdir).padStart(3)}  ${okBirth ? 'B' : 'b'}${okC ? 'C' : 'c'}${okS ? 'S' : 's'}${okE ? 'E' : 'e'}`);
  }
  console.log(allOK ? 'ALL OK' : 'MISMATCH FOUND');
}

if (mode === '4') {
  // margins at birth: D(k)=T_lo-T_hi vs per-k drops; window-cover margin at K_lo'
  const JMAX = parseInt(process.argv[3] || '60');
  console.log('j  K_hi  Tlo(Khi)  Thi(Khi)  D  dropHi  D/drop  Thi(Klo`)<cos(3w/2)?  Tlo(Klo`)  Tlo(Klo`+1)');
  let ok = true;
  for (let j = 1; j <= JMAX; j++) {
    let Khi = -1, Klo = -1;
    for (let k = 2 * j + 5; k <= 700; k++) {
      const { Tlo, Thi } = thr(j, k);
      if (Thi < 1 && Khi < 0) Khi = k;
      if (Tlo > 1) Klo = k;
    }
    const a = thr(j, Khi), b = thr(j, Klo), b2 = thr(j, Klo + 1), prev = thr(j, Khi - 1);
    const D = a.Tlo - a.Thi;
    const dropHi = prev.Thi - a.Thi; // >= 1-T_hi(Khi)
    // window-cover at Klo: need T_hi < cos(3w/2) (k even) / cos(w) (k odd)
    const phase = Klo % 2 === 0 ? 3 * b.w / 2 : b.w;
    const cover = b.Thi < Math.cos(phase);
    const margin = Math.cos(phase) - b.Thi;
    if (!(D > dropHi) || !cover) ok = false;
    console.log(`${String(j).padStart(2)}  ${Khi}  ${a.Tlo.toFixed(6)}  ${a.Thi.toFixed(6)}  D=${D.toExponential(3)}  drop=${dropHi.toExponential(3)}  r=${(D / dropHi).toFixed(2)}  cover=${cover ? 'Y' : 'N'}(+${margin.toExponential(2)})  Tlo(K)=${b.Tlo.toFixed(6)} Tlo(K+1)=${b2.Tlo.toFixed(6)}`);
  }
  console.log(ok ? 'ALL MARGINS OK (D>drop, cover)' : 'MARGIN ISSUE');
}

if (mode === '5') {
  // GLOBAL check over the FULL life window (k up to kmax_full): reduction vs direct census
  // k_death(j) ~ pi(2j+3)^2/4; use kmax_full = ceil(pi*(2j+3)^2/4)+50
  const jList = process.argv[3] ? process.argv[3].split(',').map(Number) : [25,30,35];
  for (const j of jList) {
    const kf = Math.ceil(PI * Math.pow(2 * j + 3, 2) / 4) + 50;
    let Klo = -1, cdir = -1, sdir = -1, cdirK = -1, sdirK = -1;
    for (let k = 2 * j + 5; k <= kf; k++) {
      const { Tlo } = thr(j, k);
      if (Tlo > 1) Klo = k;
      for (let r = j + 2; r <= k - j - 3; r++) if (isCond(j, k, r)) {
        if (r > k / 2 && k - r > cdir) { cdir = k - r; cdirK = k; }
        if (r <= k / 2 && r - j > sdir) { sdir = r - j; sdirK = k; }
      }
    }
    const cred = Math.ceil(Klo / 2) - 1, sred = Math.floor(Klo / 2) - j;
    console.log(`j=${j} kfull=${kf} K_lo=${Klo} c_red=${cred} c_dir=${cdir}(k=${cdirK}) s_red=${sred} s_dir=${sdir}(k=${sdirK}) ${cred === cdir && sred === sdir ? 'GLOBAL-OK' : 'GLOBAL-MISMATCH'}`);
  }
}
