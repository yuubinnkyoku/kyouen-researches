#!/usr/bin/env node
// mono.js — mono-edgesign-2245z kit: monotonicity (M-/M+), edge-sign equivalence,
// ordering, MIRROR, and Taylor/asymptotics for the F_j ladder ep± windows.
//
// Definitions (fjepminus2.js convention):
//   g(x) = cos x + sin x,  f(x) = sin x - cos x   (f' = g, g' = -f)
//   fi   = 2k - 4 - 2j
//   member(theta) = g(2r*theta) + f(fi*theta)
//   ep- box = g(2*theta) + g(2k*theta), window (pi/(4k-3), pi/(4k-4))
//   ep+ box = f(2k*theta) + g(2k*theta), window (pi/(4k-4), pi/(4k-5))
//   h = member - box; "conditional" iff h has a root inside the open window.
//
// Modes [0]..[10] are described in README.md. All computation is pure
// double-precision arithmetic; no randomness, no Date, so output is
// byte-deterministic across runs on the same platform.
//
// Optional file output: when run under Node (typeof require === 'function'),
// writes outputs/mono-results.txt next to this file.

'use strict';

const g = (x) => Math.cos(x) + Math.sin(x);
const f = (x) => Math.sin(x) - Math.cos(x);
const fiOf = (k, j) => 2 * k - 4 - 2 * j;

function hMinus(k, j, r, th) {
  const fi = fiOf(k, j);
  return g(2 * r * th) + f(fi * th) - (g(2 * th) + g(2 * k * th));
}
function hPlus(k, j, r, th) {
  const fi = fiOf(k, j);
  return g(2 * r * th) + f(fi * th) - (f(2 * k * th) + g(2 * k * th));
}
// h' = -2r*f(2r*th) + fi*g(fi*th) + 2*f(2*th) + 2k*f(2k*th)   (ep-)
// h' = -2r*f(2r*th) + fi*g(fi*th) + 2k*(f(2k*th) - g(2k*th))   (ep+)
function hMinusPrime(k, j, r, th) {
  const fi = fiOf(k, j);
  return -2 * r * f(2 * r * th) + fi * g(fi * th) + 2 * f(2 * th) + 2 * k * f(2 * k * th);
}
function hPlusPrime(k, j, r, th) {
  const fi = fiOf(k, j);
  return -2 * r * f(2 * r * th) + fi * g(fi * th) + 2 * k * (f(2 * k * th) - g(2 * k * th));
}

// Root-scan conditional test: sign change or exact zero on a uniform grid.
function cond(k, j, r, win, N) {
  N = N || 48;
  const fi = fiOf(k, j);
  if (fi < 2 || r < 1 || r > k || 2 * r === fi) return false;
  const thLo = win === 'm' ? Math.PI / (4 * k - 3) : Math.PI / (4 * k - 4);
  const thHi = win === 'm' ? Math.PI / (4 * k - 4) : Math.PI / (4 * k - 5);
  const h = win === 'm' ? hMinus : hPlus;
  let prev = h(k, j, r, thLo);
  if (prev === 0) return true;
  for (let i = 1; i <= N; i++) {
    const th = thLo + ((thHi - thLo) * i) / N;
    const cur = h(k, j, r, th);
    if (cur === 0 || prev * cur < 0) return true;
    prev = cur;
  }
  return false;
}

const out = [];
function log(s) { out.push(s); }

// representative r-sensor set (dedup, excludes 2r == fi)
function rs(k, j) {
  const cand = [1, 2, j + 1, j + 2, j + 3, Math.floor(k / 2), k - j - 3, k - 3, k - 2, k - 1];
  const seen = new Set();
  const res = [];
  for (const r of cand) {
    if (r >= 1 && r <= k - 1 && 2 * r !== fiOf(k, j) && !seen.has(r)) { seen.add(r); res.push(r); }
  }
  return res;
}

function main() {
  // [0] derivative cross-check: finite differences vs analytic h'
  let m0m = 0, m0p = 0;
  for (const [j, k, r] of [[3, 30, 6], [5, 50, 7], [5, 50, 45], [2, 12, 11], [8, 100, 9]]) {
    for (const win of ['m', 'p']) {
      for (const end of ['lo', 'hi']) {
        const th = win === 'm'
          ? (end === 'lo' ? Math.PI / (4 * k - 3) : Math.PI / (4 * k - 4))
          : (end === 'lo' ? Math.PI / (4 * k - 4) : Math.PI / (4 * k - 5));
        const h = win === 'm' ? hMinus : hPlus;
        const hp = win === 'm' ? hMinusPrime : hPlusPrime;
        const d = 1e-7;
        const fd = (h(k, j, r, th + d) - h(k, j, r, th - d)) / (2 * d);
        const err = Math.abs(fd - hp(k, j, r, th));
        if (win === 'm') m0m = Math.max(m0m, err); else m0p = Math.max(m0p, err);
      }
    }
  }
  log('[0] derivative FD cross-check: max|FD-analytic| ep- = ' + m0m.toExponential(2) + ', ep+ = ' + m0p.toExponential(2));

  // [1] Lemma M- numeric: min h' over the ep- window grid
  let minM = Infinity, argM = '';
  for (let j = 0; j <= 12; j++) {
    const ks = [];
    for (let k = j + 3; k <= Math.min(j + 40, 120); k++) ks.push(k);
    for (const k of [150, 300, 1000]) if (k >= j + 3) ks.push(k);
    for (const k of ks) {
      const thLo = Math.PI / (4 * k - 3), thHi = Math.PI / (4 * k - 4);
      for (const r of rs(k, j)) {
        for (let i = 0; i <= 32; i++) {
          const th = thLo + ((thHi - thLo) * i) / 32;
          const v = hMinusPrime(k, j, r, th);
          if (v < minM) { minM = v; argM = 'j=' + j + ',k=' + k + ',r=' + r; }
        }
      }
    }
  }
  log('[1] M- numeric: min h_prime over ep- window grid = ' + minM.toFixed(4) + ' at ' + argM + ' (bound: 2k-2j-4 >= 2)');

  // [2] Lemma M- bound tightness and component inequality census
  let minSlack = Infinity, argS = '', compBad = 0;
  for (let j = 0; j <= 12; j++) {
    for (let k = j + 3; k <= Math.min(j + 40, 120); k++) {
      const thLo = Math.PI / (4 * k - 3), thHi = Math.PI / (4 * k - 4);
      const fi = fiOf(k, j);
      for (const r of rs(k, j)) {
        for (let i = 0; i <= 16; i++) {
          const th = thLo + ((thHi - thLo) * i) / 16;
          const slack = hMinusPrime(k, j, r, th) - (2 * k - 2 * j - 4);
          if (slack < minSlack) { minSlack = slack; argS = 'j=' + j + ',k=' + k + ',r=' + r; }
          if (2 * k * f(2 * k * th) < 2 * k - 1e-9) compBad++;
          if (fi * g(fi * th) < fi - 1e-9) compBad++;
          if (2 * f(2 * th) < -2 - 1e-9) compBad++;
          if (-2 * r * f(2 * r * th) < -2 * r - 1e-9) compBad++;
        }
      }
    }
  }
  log('[2] M- bound: min(h_prime-(2k-2j-4)) = ' + minSlack.toFixed(4) + ' at ' + argS + '; component violations: ' + compBad + ' (expect 0)');

  // [3] Lemma M+ caseA / caseB / band census over the ep+ window
  let minA = Infinity, argA = '', minB = Infinity, argB = '', minBand = Infinity, argBand = '', bandNeg = 0;
  for (let j = 0; j <= 12; j++) {
    const ks = [];
    for (let k = j + 3; k <= Math.min(j + 40, 120); k++) ks.push(k);
    for (const k of [150, 300, 1000]) if (k >= j + 3) ks.push(k);
    for (const k of ks) {
      const thLo = Math.PI / (4 * k - 4), thHi = Math.PI / (4 * k - 5);
      for (const r of rs(k, j)) {
        const caseA = r <= k - j - 3, caseB = 2 * r * thHi <= Math.PI / 4;
        for (let i = 0; i <= 32; i++) {
          const th = thLo + ((thHi - thLo) * i) / 32;
          const v = hPlusPrime(k, j, r, th);
          if (caseA) { if (v < minA) { minA = v; argA = 'j=' + j + ',k=' + k + ',r=' + r; } }
          else if (caseB) { if (v < minB) { minB = v; argB = 'j=' + j + ',k=' + k + ',r=' + r; } }
          else { if (v < minBand) { minBand = v; argBand = 'j=' + j + ',k=' + k + ',r=' + r; } if (v <= 0) bandNeg++; }
        }
      }
    }
  }
  log('[3] M+ numeric: min caseA(r<=k-j-3) = ' + minA.toFixed(4) + ' at ' + argA);
  log('    min caseB(2r*thHi<=pi/4) = ' + minB.toFixed(4) + ' at ' + argB);
  log('    min band(other) = ' + minBand.toFixed(4) + ' at ' + argBand + '; grid pts h_prime<=0 in band: ' + bandNeg);

  // [4] Corollary E-: edge-sign test vs root-scan, full (j,k,r) census both windows
  let mism = 0, mismJ0 = 0, mismJpos = 0, condCnt = 0, bandCond = 0;
  const bandExamples = [];
  for (let j = 0; j <= 6; j++) {
    for (let k = j + 3; k <= 120; k++) {
      for (let r = 1; r <= k - 1; r++) {
        if (2 * r === fiOf(k, j)) continue;
        for (const win of ['m', 'p']) {
          const thLo = win === 'm' ? Math.PI / (4 * k - 3) : Math.PI / (4 * k - 4);
          const thHi = win === 'm' ? Math.PI / (4 * k - 4) : Math.PI / (4 * k - 5);
          const h = (th) => (win === 'm' ? hMinus(k, j, r, th) : hPlus(k, j, r, th));
          const es = h(thLo) < 0 && h(thHi) > 0;
          const cs = cond(k, j, r, win);
          if (cs) condCnt++;
          if (es !== cs) { mism++; if (j === 0) mismJ0++; else mismJpos++; }
          if (win === 'p' && cs) {
            const cA = r <= k - j - 3, cB = 2 * r * thHi <= Math.PI / 4;
            if (!cA && !cB) { bandCond++; if (bandExamples.length < 12) bandExamples.push('(j=' + j + ',r=' + r + ',k=' + k + ')'); }
          }
        }
      }
    }
  }
  log('[4] edge-sign vs root-scan (j=0..6, k<=120, all r, both windows): conditionals=' + condCnt + ', mismatches=' + mism + ' (j=0: ' + mismJ0 + ', j>=1: ' + mismJpos + ' expect 0)');
  log('    ep+ band conditionals: ' + bandCond + '; examples: ' + (bandExamples.join(' ') || 'none'));

  // [5] Corollary O: k*_off < k*_death (bisection on shared/lo endpoints), floor structure
  const shared = (k, j) => hMinus(k, j, j + 2, Math.PI / (4 * k - 4));
  const hlo = (k, j) => hMinus(k, j, j + 2, Math.PI / (4 * k - 3));
  function bisect(fn, lo, hi) {
    if (fn(lo) > 0 || fn(hi) < 0) return null;
    for (let i = 0; i < 200; i++) {
      const mid = (lo + hi) / 2;
      if (fn(mid) < 0) lo = mid; else hi = mid;
    }
    return (lo + hi) / 2;
  }
  const measOff = [10, 19, 32, 47, 66, 88, 113, 142, 173, 208, 245, 286];
  const measDeath = [20, 40, 66, 98, 137, 181, 232, 290, 353, 423, 500, 582];
  let ordOK = 0, floorOffOK = 0, floorDeathOK = 0;
  const ordLines = [];
  for (let j = 1; j <= 30; j++) {
    const koff = bisect((k) => shared(k, j), j + 3, 20000);
    const kdea = bisect((k) => hlo(k, j), j + 3, 200000);
    if (koff === null || kdea === null) continue;
    if (koff < kdea) ordOK++;
    if (j <= 12) {
      if (Math.floor(koff) === measOff[j - 1]) floorOffOK++;
      if (Math.floor(kdea) === measDeath[j - 1]) floorDeathOK++;
    }
    if (j <= 12) ordLines.push('j=' + j + ': k*_off=' + koff.toFixed(3) + ' k*_death=' + kdea.toFixed(3) + ' ordOK=' + (koff < kdea));
  }
  log('[5] ordering k*_off < k*_death: ' + ordOK + '/30; floor(k*_off)==measured: ' + floorOffOK + '/12; floor(k*_death)==measured: ' + floorDeathOK + '/12');
  for (const l of ordLines) log('    ' + l);

  // [6] k_ra_end Taylor: h_ra(theta_lo) = 1.5u - C2 u^2 - C3 u^3 + O(u^4)
  let maxRel4 = 0;
  for (let j = 1; j <= 8; j++) {
    for (const k of [800, 1600, 3200, 6400]) {
      const u = Math.PI / (4 * k - 3);
      const h = hMinus(k, j, k - j - 3, u);
      const C2 = 4 * j * j + 14 * j + 81 / 8, C3 = 4 * j * j + 14 * j + 189 / 16;
      const rel = Math.abs(h - (1.5 * u - C2 * u * u - C3 * u * u * u)) / (u * u * u * u);
      if (rel > maxRel4) maxRel4 = rel;
    }
  }
  log('[6] k_ra_end Taylor: max|h-(1.5u-C2u^2-C3u^3)|/u^4 = ' + maxRel4.toExponential(3) + ' (C2=4j^2+14j+81/8, C3=4j^2+14j+189/16)');

  // [7] k_ra_end: asymptotic closed form vs direct determination, j=1..20
  const measRa = [16, 29, 47, 69, 95, 126, 160, 199, 242, 289, 340, 396];
  let formOK = 0, detOK = 0;
  const raLines = [];
  for (let j = 1; j <= 20; j++) {
    const C2 = 4 * j * j + 14 * j + 81 / 8;
    const asym = (Math.PI * C2) / 6 + 3 / 4;
    const cap = Math.ceil(asym) + 30;
    let last = 0;
    for (let k = j + 3; k <= cap; k++) {
      const r = k - j - 3;
      if (r < 1) continue;
      const thLo = Math.PI / (4 * k - 3), thHi = Math.PI / (4 * k - 4);
      if (hMinus(k, j, r, thLo) < 0 && hMinus(k, j, r, thHi) > 0) last = k;
    }
    const A = 4 * j * j + 13 * j + 8;
    const kda = (Math.PI * A) / 4 + 3 / 4;
    if (j <= 12) {
      if (Math.abs(asym - measRa[j - 1]) <= 2.5) formOK++;
      if (last === measRa[j - 1]) detOK++;
    }
    raLines.push('j=' + j + ': asym=' + asym.toFixed(2) + ' det=' + last + ' ratio_asym=' + (asym / kda).toFixed(4) + (j <= 12 ? (' meas=' + measRa[j - 1] + ' measRatio=' + (measRa[j - 1] / measDeath[j - 1]).toFixed(3)) : ''));
  }
  log('[7] k_ra_end: asym within +-2.5: ' + formOK + '/12; determination == measured: ' + detOK + '/12; ratio -> 2/3 (j=12: 0.6798 = observed 0.680)');
  for (const l of raLines) log('    ' + l);

  // [8] k_death Taylor: h(theta_lo) = u - A u^2 - D u^3 + O(u^4); u^3 correction size
  let maxRel4d = 0;
  for (let j = 1; j <= 8; j++) {
    for (const k of [800, 1600, 3200, 6400]) {
      const u = Math.PI / (4 * k - 3);
      const h = hMinus(k, j, j + 2, u);
      const A = 4 * j * j + 13 * j + 8, D = 3 * j * j + 39 * j / 4 + 175 / 24;
      const rel = Math.abs(h - (u - A * u * u - D * u * u * u)) / (u * u * u * u);
      if (rel > maxRel4d) maxRel4d = rel;
    }
  }
  let d3max = 0;
  for (let j = 1; j <= 12; j++) {
    const A = 4 * j * j + 13 * j + 8, D = 3 * j * j + 39 * j / 4 + 175 / 24;
    const corr = (Math.PI * D) / (4 * A * A);
    if (corr > d3max) d3max = corr;
  }
  log('[8] k_death Taylor: max|h-(u-Au^2-Du^3)|/u^4 = ' + maxRel4d.toExponential(3) + '; u^3 correction pi*D/(4A^2) max j=1..12 = ' + d3max.toFixed(4) + ' (tiny)');

  // [9] extended band census: conditional instances with r = k-c, c <= j+2, outside caseA/B
  let bandCond2 = 0;
  const bandEx2 = [];
  for (let j = 0; j <= 8; j++) {
    for (let k = j + 3; k <= 600; k++) {
      const thHi = Math.PI / (4 * k - 5);
      for (let c = 1; c <= j + 2; c++) {
        const r = k - c;
        if (r < 1 || r > k - 1) continue;
        if (2 * r * thHi <= Math.PI / 4) continue;
        if (2 * r === fiOf(k, j)) continue;
        if (cond(k, j, r, 'p')) {
          bandCond2++;
          if (bandEx2.length < 10) bandEx2.push('(j=' + j + ',r=' + r + ',k=' + k + ',c=' + c + ')');
        }
      }
    }
  }
  log('[9] extended band census (j=0..8, k<=600, r=k-c, c<=j+2): ' + bandCond2 + '; examples: ' + (bandEx2.join(' ') || 'none'));

  // [10] MIRROR lemma: h_shared(k-c) == h_shared(c-1) at theta = pi/(4k-4)
  let mir = 0;
  for (let j = 0; j <= 10; j++) {
    for (let k = j + 4; k <= 200; k++) {
      const th = Math.PI / (4 * k - 4);
      for (let c = 1; c <= Math.min(j + 4, k - 1); c++) {
        if (k - c < 1 || 2 * (k - c) === fiOf(k, j) || 2 * (c - 1) === fiOf(k, j)) continue;
        const d = Math.abs(hMinus(k, j, k - c, th) - hMinus(k, j, c - 1, th));
        if (d > mir) mir = d;
      }
    }
  }
  log('[10] MIRROR lemma max|h_shared(k-c) - h_shared(c-1)| = ' + mir.toExponential(3) + ' (expect ~1e-15)');

  const text = out.join('\n') + '\n';
  if (typeof require === 'function') {
    try {
      const fs = require('fs');
      const path = require('path');
      const dir = path.join(__dirname, 'outputs');
      fs.mkdirSync(dir, { recursive: true });
      fs.writeFileSync(path.join(dir, 'mono-results.txt'), text, 'utf8');
      process.stdout.write(text);
      process.stdout.write('[fs] wrote outputs/mono-results.txt (' + text.length + ' bytes)\n');
    } catch (e) {
      process.stdout.write(text);
      process.stdout.write('[fs] write failed: ' + e.message + '\n');
    }
  } else {
    return text;
  }
}

main();
