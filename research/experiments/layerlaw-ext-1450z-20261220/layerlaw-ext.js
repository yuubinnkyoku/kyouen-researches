#!/usr/bin/env node
'use strict';
// layerlaw.js — companion-form crossing equations of contamination layers.
//
// K2733 established (inv5) that contamination layers have subset-independent
// boundaries. This script makes the law precise:
//
// For every contamination layer (group of achieving subsets sharing the same
// grid achievement interval, from outputs/inv3-ext-results.json), the achievement
// region boundary is where the identity-branch spread (= the form value) is
// crossed by the OTHER branch's spread. That other-branch spread is a signed
// two-atom expression ("companion form" C). Empirically all subsets of a layer
// share ONE companion C, so the layer boundary is the in-window root of
//        F(theta) = C(theta)
// — a form-level equation, independent of the subset.
//
// Checks per layer:
//   (a) companion consistency: every subset's non-identity branch spread
//       expression equals the same companion C (canonical term order);
//   (b) root sharing: per-subset bisection of su-sv (per-theta extremes)
//       finds the SAME root for every subset (agreement 1e-9);
//   (c) k-universality: the crossing equation in ABSOLUTE atom indices
//       (f_2r/g_2r subscript = frequency) is compared across k for the same
//       (window, form, layer width rank).
//
// Output: outputs/layerlaw-results.json + console summary. Deterministic.
const fs = require('fs');
const path = require('path');
const PI = Math.PI;

function atomTrig(K, idx, theta) { if (idx === 2 * K) return Math.SQRT1_2; const r = (idx >> 1) + 1; const a = 2 * r; return (idx & 1) === 0 ? Math.sin(a * theta - PI / 4) : Math.sin(a * theta + PI / 4); }
function pointUV(K, i) {
  if (i === 0) return [2 * K, -1, 2 * K, 1];
  if (i === 1) return [2 * K, 1, 2 * K, -1];
  const t = i - 2, r = (t >> 2) + 1, p = t & 3;
  const fIdx = 2 * (r - 1), gIdx = 2 * (r - 1) + 1;
  if (p === 0) return [gIdx, -1, fIdx, -1];
  if (p === 1) return [fIdx, -1, gIdx, -1];
  if (p === 2) return [fIdx, 1, gIdx, 1];
  return [gIdx, 1, fIdx, 1];
}
// canonical expression: terms sorted by atom index
function canon(terms) { return [...terms].sort((a, b) => a[0] - b[0]); }
function exprKey(terms) { return canon(terms).map(([i, s]) => i + ':' + s).join(';'); }
function exprEval(K, terms, th) { let s = 0; for (const [idx, sg] of terms) s += sg * atomTrig(K, idx, th); return s; }
function atomAbsName(K, idx) { if (idx === 2 * K) return '1'; const freq = 2 * ((idx >> 1) + 1); return ((idx & 1) === 0 ? 'f' : 'g') + freq; }
function exprAbsStr(K, terms) {
  const t = canon(terms);
  let s = '';
  for (let i = 0; i < t.length; i++) s += (t[i][1] < 0 ? '-' : (i === 0 ? '+' : '+')) + atomAbsName(K, t[i][0]);
  return s.startsWith('+') ? s.slice(1) : s;
}
// spread expression of branch b given extreme points
function spreadExpr(K, pmax, pmin, branch) {
  if (branch === 'u') {
    const [ua, sa] = pointUV(K, pmax), [ub, sb] = pointUV(K, pmin);
    return [[ua, sa], [ub, -sb]];
  }
  const [, , va, sa] = pointUV(K, pmax), [, , vb, sb] = pointUV(K, pmin);
  return [[va, sa], [vb, -sb]];
}

const r3 = JSON.parse(fs.readFileSync(path.join(__dirname, 'outputs', 'inv3-ext-results.json'), 'utf8'));

function analyzeLayer(K, wn, formNm, intervalKey) {
  const F = r3.F.find(f => f.k === K);
  const w = F.windows[wn];
  const f = w.forms[formNm];
  const entries = f.entries.filter(e => !e.isCore && JSON.stringify(e.intervals) === intervalKey);
  if (!entries.length) return null;
  const th0 = PI / (4 * K - 4);
  const thOuter = wn === 'ep-' ? PI / (4 * K - 3) : PI / (4 * K - 5);
  const thLo = Math.min(th0, thOuter), thHi = Math.max(th0, thOuter);
  const [wLo, wHi] = entries[0].intervals[0];
  // probe theta: middle of the layer interval
  const probe = thLo + (wLo + wHi) / 2 * (thHi - thLo);
  // per-subset: identity branch (from entry.branch), other-branch extremes at probe
  let companionKey = null, companionTerms = null, idTerms0 = null, companionOk = true;
  const classKeys = new Set();
  for (const e of entries) {
    const S = e.sub;
    let pum = null, pumin = null, pvm = null, pvmn = null, umax = -1e9, umin = 1e9, vmax = -1e9, vmin = 1e9;
    for (const i of S) {
      const [ui, si, vi, sv] = pointUV(K, i);
      const u = si * atomTrig(K, ui, probe), v = sv * atomTrig(K, vi, probe);
      if (u > umax) { umax = u; pum = i; } if (u < umin) { umin = u; pumin = i; }
      if (v > vmax) { vmax = v; pvm = i; } if (v < vmin) { vmin = v; pvmn = i; }
    }
    // identity branch spread expression (must equal the form by K2731)
    const idT = e.branch === 'u' ? spreadExpr(K, pum, pumin, 'u') : spreadExpr(K, pvm, pvmn, 'v');
    const oT = e.branch === 'u' ? spreadExpr(K, pvm, pvmn, 'v') : spreadExpr(K, pum, pumin, 'u');
    classKeys.add(exprKey(idT) + '#' + exprKey(oT));
    if (idTerms0 === null) idTerms0 = idT;
    if (companionKey === null) { companionKey = exprKey(oT); companionTerms = oT; }
    else if (exprKey(oT) !== companionKey) companionOk = false;
  }
  // precise common root of F = C inside/around the layer interval
  // (F is the identity-branch spread of any entry; use entry 0's idT)
  const e0 = entries[0];
  const S0 = e0.sub;
  const dForm = th => {
    let umax = -1e9, umin = 1e9, vmax = -1e9, vmin = 1e9;
    for (const i of S0) { const [ui, si, vi, sv] = pointUV(K, i); const u = si * atomTrig(K, ui, th), v = sv * atomTrig(K, vi, th); if (u > umax) umax = u; if (u < umin) umin = u; if (v > vmax) vmax = v; if (v < vmin) vmin = v; }
    return (umax - umin) - (vmax - vmin);
  };
  const a0 = thLo + Math.max(0, wLo - 0.01) * (thHi - thLo);
  const b0 = thLo + Math.min(1, wHi + 0.01) * (thHi - thLo);
  let prev = null, br = null;
  const NG = 24000;
  for (let g = 0; g <= NG; g++) {
    const th = a0 + (b0 - a0) * g / NG;
    const v = dForm(th);
    // skip near-zero values: at the theta0 endpoint dForm degenerates to 0
    // (K2732 theta0 degeneracy) and must not be mistaken for a crossing
    if (Math.abs(v) > 1e-12) {
      if (prev !== null && ((prev.v > 0 && v <= 0) || (prev.v <= 0 && v > 0))) { br = [prev.th, th]; break; }
      prev = { th, v };
    }
  }
  let root = null;
  if (br) {
    let a = br[0], b = br[1];
    for (let i = 0; i < 100; i++) { const m = (a + b) / 2; if (dForm(a) * dForm(m) <= 0) b = m; else a = m; }
    root = (a + b) / 2;
  }
  // per-subset root sharing check (independent bisection per subset)
  let rootShared = true, maxRootDiff = 0;
  if (root !== null) {
    for (const e of entries) {
      const S = e.sub;
      const dd = th => {
        let umax = -1e9, umin = 1e9, vmax = -1e9, vmin = 1e9;
        for (const i of S) { const [ui, si, vi, sv] = pointUV(K, i); const u = si * atomTrig(K, ui, th), v = sv * atomTrig(K, vi, th); if (u > umax) umax = u; if (u < umin) umin = u; if (v > vmax) vmax = v; if (v < vmin) vmin = v; }
        return (umax - umin) - (vmax - vmin);
      };
      let a = root - 1e-6, b = root + 1e-6, it = 0;
      while (dd(a) * dd(b) > 0 && it < 40) { a -= 1e-6; b += 1e-6; it++; }
      if (dd(a) * dd(b) > 0) { rootShared = false; continue; }
      for (let i = 0; i < 80; i++) { const m = (a + b) / 2; if (dd(a) * dd(m) <= 0) b = m; else a = m; }
      const diff = Math.abs((a + b) / 2 - root);
      if (diff > maxRootDiff) maxRootDiff = diff;
      if (diff > 1e-9) rootShared = false;
    }
  }
  // form expression (absolute) from the form name
  const X = 2 * K;
  const formAbs = formNm.replace(/([fg])(\d+)/g, (m0, l, d) => l + d).replace(/-/g, '-').replace(/\+/g, '+');
  return {
    k: K, window: wn, form: formNm, interval: entries[0].intervals[0],
    nSubs: entries.length, nClasses: classKeys.size,
    companionAbs: exprAbsStr(K, companionTerms),
    companionHybrid: hybridToken(K, companionTerms),
    companionOk, root, wStar: root !== null ? (root - thLo) / (thHi - thLo) : null,
    rootShared, maxRootDiff,
    // direct check: at the shared root, the form value equals the companion
    // atom expression evaluated directly (no subset involved)
    eqAtRoot: root !== null && idTerms0 !== null ? Math.abs(exprEval(K, idTerms0, root) - exprEval(K, companionTerms, root)) < 1e-9 : null
  };
}

// ---- enumerate all contamination layers in inv3 ----
const layers = [];
for (const F of r3.F) {
  const K = F.k;
  for (const wn of ['ep-', 'ep+']) {
    const w = F.windows[wn];
    for (const [nm, f] of Object.entries(w.forms)) {
      const ivs = new Map();
      for (const e of f.entries) {
        if (e.isCore) continue;
        const key = JSON.stringify(e.intervals);
        if (!ivs.has(key)) ivs.set(key, e.intervals);
      }
      // rank layers by width (widest first)
      const sorted = [...ivs.entries()].sort((a, b) => ((b[1][0][1] - b[1][0][0]) - (a[1][0][1] - a[1][0][0])));
      let li = 0;
      for (const [key, intervals] of sorted) {
        li++;
        const res = analyzeLayer(K, wn, nm, key);
        if (res) { res.layerRank = li; layers.push(res); }
      }
    }
  }
}
// ---- k-universality: hybrid token classification ----
// An atom is ABSOLUTE if its frequency is 4 (the only k-independent atom in
// the layer law); every other atom is written X-relative as {X-d}.
function hybridToken(K, terms) {
  const X = 2 * K;
  return canon(terms).map(([idx, s]) => {
    const freq = idx === 2 * K ? X : 2 * ((idx >> 1) + 1);
    const letter = (idx & 1) === 0 ? 'f' : 'g';
    const tok = freq === 4 ? '4' : freq === X ? '{X}' : '{X-' + (X - freq) + '}';
    return (s < 0 ? '-' : '+') + letter + tok;
  }).join('');
}
function hybridFormToken(K, absNm) {
  // form names are absolute, e.g. "+g12+g16" or "+2g14"
  const X = 2 * K;
  return absNm.replace(/([fg])(\d+)/g, (m0, l, d) => {
    const j = parseInt(d, 10);
    return l + (j === 4 ? '4' : (j === X ? '{X}' : '{X-' + (X - j) + '}'));
  });
}
const uni = new Map();
for (const L of layers) {
  const relF = hybridFormToken(L.k, L.form);
  const key = L.window + '|' + relF + '|L' + L.layerRank;
  if (!uni.has(key)) uni.set(key, []);
  uni.get(key).push(L);
}
console.log('==== per-layer analysis ====');
let allCompanionOk = true, allRootShared = true;
for (const L of layers) {
  if (!L.companionOk) allCompanionOk = false;
  if (!L.rootShared) allRootShared = false;
  console.log(`k=${L.k} ${L.window} ${L.form} L${L.layerRank} [${L.interval.map(v => v.toFixed(6))}]: subs=${L.nSubs} classes=${L.nClasses} companion=${L.companionHybrid} companionOk=${L.companionOk} w*=${L.wStar === null ? 'null' : L.wStar.toFixed(12)} rootShared=${L.rootShared} (maxDiff=${L.maxRootDiff.toExponential(2)}) eqAtRoot=${L.eqAtRoot}`);
}
console.log('\n==== k-universality of companion equations (hybrid: g4 absolute, rest X-relative) ====');
let nUniGroups = 0, nUniOk = 0;
for (const [key, lst] of [...uni.entries()].sort()) {
  nUniGroups++;
  const companions = new Set(lst.map(L => L.companionHybrid));
  const ok = companions.size === 1;
  if (ok) nUniOk++;
  console.log(`${key}: ${ok ? 'UNIVERSAL ' + [...companions][0] : 'DIFFERS: ' + [...companions].join(' | ')} across k=${lst.map(L => L.k).join(',')}`);
}
console.log(`\nsummary: layers=${layers.length} companionOkAll=${allCompanionOk} rootSharedAll=${allRootShared} eqAtRootAll=${layers.every(L => L.eqAtRoot === true)} universalityGroups=${nUniGroups} universal=${nUniOk}`);

// ---- save ----
const out = {
  layers,
  universality: [...uni.entries()].map(([key, lst]) => ({
    key, ks: lst.map(L => L.k), companionHybrid: [...new Set(lst.map(L => L.companionHybrid))],
    wStars: lst.map(L => ({ k: L.k, wStar: L.wStar }))
  })),
  summary: { nLayers: layers.length, companionOkAll: allCompanionOk, rootSharedAll: allRootShared, eqAtRootAll: layers.every(L => L.eqAtRoot === true), universalityGroups: nUniGroups, universalGroups: nUniOk }
};
fs.writeFileSync(path.join(__dirname, 'outputs', 'layerlaw-ext-results.json'), JSON.stringify(out, null, 1));
console.log('wrote outputs/layerlaw-results.json');
