#!/usr/bin/env node
'use strict';
// inv4.js — K2731 follow-up: constructive enumeration of achieving subsets.
//
// K2731 established (k=8..15, both windows, raw enumeration): every achieving
// 5-subset S of a swap form F satisfies a branch identity
//   su(th) = formTrig(F, th)  (u-side)  or  sv(th) = formTrig(F, th)  (v-side),
// i.e. the identity branch's expression is  (argmax-branch atom) - (argmin-branch
// atom) == form expression as signed-atom Fourier coefficient vectors, and S
// achieves exactly where the identity branch dominates (core: whole window,
// contaminated: boundary-adjacent sub-interval).
//
// CONSTRUCTIVE INVERSE (this experiment): enumerate ALL 5-subsets that
//   (1) contain a point pair (iMax, iMin) realizing the form expression on the
//       u-axis or v-axis (identity pair),
//   (2) keep argmax/argmin fixed on the whole window (remaining 3 points have
//       branch coordinate strictly inside (min, max) — order is constant inside
//       the window by the K2729 degeneracy lemma, so checking at the mid spot
//       suffices),
//   (3) have the identity branch dominate on the WHOLE window (other spread
//       <= identity spread at every theta of a 1201-point grid).
// Claim to verify: this constructive set equals EXACTLY the raw-enumerated
// achieving subsets at the mid spot (the core family), for every k=8..15,
// both windows, all 7 swap forms per window. If it matches, the core counts
// 6/2/34/4/4/8/4 (=62) are *derived* constructively, and their k-invariance
// is explained by the rung-pattern of identity pairs and candidate points.
//
// Output: inv4-results.json, plus console summary. Deterministic.
const fs = require('fs');
const path = require('path');
const { model_points } = require('./model.js');
const PI = Math.PI;

// ---- helpers (verbatim from inv2/inv3) ----
function cipow(z, n) { let x = 1n, y = 0n; for (let i = 0; i < n; i++) { const nx = x * z[0] - y * z[1], ny = x * z[1] + y * z[0]; x = nx; y = ny; } return [x, y]; }
function atomNames(K) { const ns = []; for (let r = 1; r <= K; r++) { ns.push('f' + (2 * r), 'g' + (2 * r)); } ns.push('1'); return ns; }
function atoms(K, A, B) {
  const N = BigInt(A * A + B * B); const z = [BigInt(A), BigInt(B)]; const vals = [];
  for (let r = 1; r <= K; r++) { const w = cipow(z, 2 * r); let nk = 1n; for (let i = 0; i < K - r; i++) nk *= N; vals.push(nk * (w[1] - w[0])); vals.push(nk * (w[1] + w[0])); }
  let nk = 1n; for (let i = 0; i < K; i++) nk *= N; vals.push(nk); return vals;
}
function universeForms(NATOM) {
  const forms = [];
  for (let i = 0; i < NATOM; i++) for (const si of [1, -1]) { forms.push({ i, j: -1, si, sj: 0, coef: 1 }); forms.push({ i, j: -1, si: 2 * si, sj: 0, coef: 2 }); }
  for (let i = 0; i < NATOM; i++) for (let j = i + 1; j < NATOM; j++) for (const si of [1, -1]) for (const sj of [1, -1]) forms.push({ i, j, si, sj, coef: 1 });
  return forms;
}
function formName(f, names) { const sgn = v => v < 0 ? '-' : '+'; if (f.j < 0) { const c = f.coef === 2 ? '2' : ''; return (f.si < 0 ? '-' : '+') + c + names[f.i]; } return sgn(f.si) + names[f.i] + sgn(f.sj) + names[f.j]; }
function formValue(f, vals) { let val = vals[f.i] * BigInt(f.si); if (f.j >= 0) val += vals[f.j] * BigInt(f.sj); return val; }
const cot = x => 1 / Math.tan(x);
function windowsFor(k) {
  return {
    'ep-': { lo: cot(PI / (4 * k - 4)), hi: cot(PI / (4 * k - 3)) },
    'ep+': { lo: cot(PI / (4 * k - 5)), hi: cot(PI / (4 * k - 4)) },
  };
}
function pickSpots(lo, hi, maxSpots) {
  const out = [];
  for (let B = 1; B <= 20; B++) {
    const alo = Math.floor(lo * B), ahi = Math.ceil(hi * B);
    for (let A = alo + 1; A < ahi; A++) {
      const t = A / B; if (t <= lo + 1e-9 || t >= hi - 1e-9) continue;
      let g = A, h = B; while (h) { const r = g % h; g = h; h = r; }
      if (g !== 1) continue; out.push([A, B]);
    }
  }
  out.sort((a, b) => a[0] / a[1] - b[0] / b[1]); return out.slice(0, maxSpots);
}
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
function atomTrig(K, idx, theta) { if (idx === 2 * K) return Math.SQRT1_2; const r = (idx >> 1) + 1; const a = 2 * r; return (idx & 1) === 0 ? Math.sin(a * theta - PI / 4) : Math.sin(a * theta + PI / 4); }
function rungExpected(K) {
  const X = 2 * K;
  const r = (s) => s.replace(/\{X-10\}/g, String(X - 10)).replace(/\{X-6\}/g, String(X - 6)).replace(/\{X-4\}/g, String(X - 4)).replace(/\{X-2\}/g, String(X - 2)).replace(/\{X\}/g, String(X));
  const onlyM = ['+2g{X-2}', '+g{X-4}+g{X}', '-f{X-10}+g{X}', '-f{X-6}+g{X-2}', '-f{X-4}+f{X}', '-f{X-4}+g{X-4}', '+f{X-4}+g{X-4}'].map(r).sort();
  const onlyP = ['+2f{X-2}', '+f{X-4}+f{X}', '-f{X-10}+f{X-4}', '-f{X-6}+f{X-2}', '+f{X}-g{X}', '+g{X-4}-g{X}', '+f{X}+g{X}'].map(r).sort();
  return { onlyM, onlyP };
}
// ---- exact expression machinery (from inv3) ----
function exprCoefs(K, terms) {
  const m = new Map();
  for (const [idx, sign] of terms) {
    let freq, s, c;
    if (idx === 2 * K) { freq = 0; s = 0; c = sign; }
    else { freq = 2 * ((idx >> 1) + 1); if ((idx & 1) === 0) { s = sign; c = -sign; } else { s = sign; c = sign; } }
    const e = m.get(freq) || [0, 0]; e[0] += s; e[1] += c; m.set(freq, e);
  }
  for (const [freq, e] of m) if (e[0] === 0 && e[1] === 0) m.delete(freq);
  return m;
}
function exprKey(m) { return [...m.entries()].map(([f, e]) => f + ':' + e[0] + ',' + e[1]).join(';'); }
function exprEqual(a, b) {
  if (a.size !== b.size) return false;
  for (const [f, e] of a) { const g = b.get(f); if (!g || g[0] !== e[0] || g[1] !== e[1]) return false; }
  return true;
}

// ---- raw light enumeration at one spot (from inv2) ----
function achieveLight(K, A, B, targets, cap) {
  const pts = model_points(K, A, B); const NP = pts.length;
  const names = atomNames(K); const forms = universeForms(2 * K + 1); const vals = atoms(K, A, B);
  const vmap = new Map();
  for (const f of forms) { const nm = formName(f, names); const v = formValue(f, vals); const arr = vmap.get(v); if (arr) arr.push(nm); else vmap.set(v, [nm]); }
  const rec = new Map();
  for (const v of targets) rec.set(v, { count: 0, subs: [] });
  const U = new Array(5), V = new Array(5); const idx = [0, 0, 0, 0, 0];
  const visit = (val) => {
    const r = rec.get(val);
    if (r) { r.count++; if (r.subs.length < cap) r.subs.push(idx.slice()); }
  };
  for (idx[0] = 0; idx[0] < NP - 4; idx[0]++) {
    U[0] = pts[idx[0]][0] - pts[idx[0]][1]; V[0] = pts[idx[0]][0] + pts[idx[0]][1];
    let ulo0 = U[0], uhi0 = U[0], vlo0 = V[0], vhi0 = V[0];
    for (idx[1] = idx[0] + 1; idx[1] < NP - 3; idx[1]++) {
      U[1] = pts[idx[1]][0] - pts[idx[1]][1]; V[1] = pts[idx[1]][0] + pts[idx[1]][1];
      let ulo = ulo0, uhi = uhi0, vlo = vlo0, vhi = vhi0;
      if (U[1] < ulo) ulo = U[1]; if (U[1] > uhi) uhi = U[1]; if (V[1] < vlo) vlo = V[1]; if (V[1] > vhi) vhi = V[1];
      const ulo1 = ulo, uhi1 = uhi, vlo1 = vlo, vhi1 = vhi;
      for (idx[2] = idx[1] + 1; idx[2] < NP - 2; idx[2]++) {
        U[2] = pts[idx[2]][0] - pts[idx[2]][1]; V[2] = pts[idx[2]][0] + pts[idx[2]][1];
        ulo = ulo1; uhi = uhi1; vlo = vlo1; vhi = vhi1;
        if (U[2] < ulo) ulo = U[2]; if (U[2] > uhi) uhi = U[2]; if (V[2] < vlo) vlo = V[2]; if (V[2] > vhi) vhi = V[2];
        const ulo2 = ulo, uhi2 = uhi, vlo2 = vlo, vhi2 = vhi;
        for (idx[3] = idx[2] + 1; idx[3] < NP - 1; idx[3]++) {
          U[3] = pts[idx[3]][0] - pts[idx[3]][1]; V[3] = pts[idx[3]][0] + pts[idx[3]][1];
          ulo = ulo2; uhi = uhi2; vlo = vlo2; vhi = vhi2;
          if (U[3] < ulo) ulo = U[3]; if (U[3] > uhi) uhi = U[3]; if (V[3] < vlo) vlo = V[3]; if (V[3] > vhi) vhi = V[3];
          const ulo3 = ulo, uhi3 = uhi, vlo3 = vlo, vhi3 = vhi;
          for (idx[4] = idx[3] + 1; idx[4] < NP; idx[4]++) {
            U[4] = pts[idx[4]][0] - pts[idx[4]][1]; V[4] = pts[idx[4]][0] + pts[idx[4]][1];
            let ulo4 = ulo3, uhi4 = uhi3, vlo4 = vlo3, vhi4 = vhi3;
            if (U[4] < ulo4) ulo4 = U[4]; if (U[4] > uhi4) uhi4 = U[4]; if (V[4] < vlo4) vlo4 = V[4]; if (V[4] > vhi4) vhi4 = V[4];
            const us = uhi4 - ulo4, vs = vhi4 - vlo4; const val = us > vs ? us : vs;
            visit(val);
          }
        }
      }
    }
  }
  return { pts, vmap, rec, spot: [A, B] };
}

// ---- constructive enumeration ----
function partG(K) {
  const t0 = Date.now();
  const expected = rungExpected(K);
  const names = atomNames(K);
  const forms = universeForms(2 * K + 1);
  const formByName = new Map();
  for (const f of forms) { const nm = formName(f, names); if (!formByName.has(nm)) formByName.set(nm, f); }
  const out = { k: K, windows: {} };
  for (const wn of ['ep-', 'ep+']) {
    const w = windowsFor(K)[wn];
    const spots = pickSpots(w.lo, w.hi, 999);
    const mid = spots[(spots.length - 1) >> 1];
    const th0 = PI / (4 * K - 4);
    const thOuter = wn === 'ep-' ? PI / (4 * K - 3) : PI / (4 * K - 5);
    const thLo = Math.min(th0, thOuter), thHi = Math.max(th0, thOuter);
    const pts = model_points(K, mid[0], mid[1]); const NP = pts.length;
    const U = pts.map(p => p[0] - p[1]), V = pts.map(p => p[0] + p[1]);
    const forms14 = wn === 'ep-' ? expected.onlyM : expected.onlyP;
    const vals = atoms(K, mid[0], mid[1]);
    const byName = new Map();
    for (const f of forms) { const nm = formName(f, names); const v = formValue(f, vals); if (!byName.has(nm)) byName.set(nm, v); }
    // raw observed achieving subsets at mid spot
    const targets = new Set(forms14.map(nm => byName.get(nm)).filter(v => v !== undefined));
    const raw = achieveLight(K, mid[0], mid[1], targets, 4096);
    const wres = { spots: { mid }, forms: {} };
    // grid memo for dominance: key = (suExprKey, svExprKey) -> min gap
    const gapMemo = new Map();
    const NGRID = 1201;
    const gridTh = new Float64Array(NGRID + 1);
    for (let g = 0; g <= NGRID; g++) gridTh[g] = thLo + (thHi - thLo) * g / NGRID;
    function minGap(suTerms, svTerms) {
      const key = exprKey(suTerms) + '##' + exprKey(svTerms);
      let v = gapMemo.get(key);
      if (v !== undefined) return v;
      let mn = Infinity;
      // OPEN window: exclude both endpoints. At th0 the R-family degeneracy
      // (g{X-2} = '1' etc.) makes the two spread branches coincide exactly
      // (gap = 0) for core subsets; dominance is strict on the open window.
      for (let g = 1; g < NGRID; g++) {
        const th = gridTh[g];
        let su = 0, sv = 0;
        for (const [idx, sign] of suTerms) su += sign * atomTrig(K, idx, th);
        for (const [idx, sign] of svTerms) sv += sign * atomTrig(K, idx, th);
        const d = su - sv;
        if (d < mn) mn = d;
      }
      gapMemo.set(key, mn);
      return mn;
    }
    let allMatch = true;
    for (const nm of forms14) {
      const form = formByName.get(nm);
      const fExpr = exprCoefs(K, form.j >= 0 ? [[form.i, form.si], [form.j, form.sj]] : [[form.i, form.si]]);
      // identity pairs: (iMax, iMin) with u-atom(iMax) - u-atom(iMin) == fExpr (u-side),
      // or v-atom(iMax) - v-atom(iMin) == fExpr (v-side)
      const pairs = [];
      for (let a = 0; a < NP; a++) for (let b = 0; b < NP; b++) {
        if (a === b) continue;
        // u-side: argmax = a, argmin = b  =>  su expr terms = uAtom(a,+sa) + uAtom(b,-sb)
        const [ua, sa] = pointUV(K, a), [ub, sb] = pointUV(K, b);
        if (exprEqual(exprCoefs(K, [[ua, sa], [ub, -sb]]), fExpr)) pairs.push({ branch: 'u', a, b });
        const [, , va2, vsa2] = pointUV(K, a), [, , vb2, vsb2] = pointUV(K, b);
        if (exprEqual(exprCoefs(K, [[va2, vsa2], [vb2, -vsb2]]), fExpr)) pairs.push({ branch: 'v', a, b });
      }
      // constructive enumeration over each identity pair
      const constructed = new Set();
      const pairInfo = [];
      for (const p of pairs) {
        const coord = p.branch === 'u' ? U : V;
        const aVal = coord[p.a], bVal = coord[p.b];
        if (!(aVal > bVal)) continue; // argmax must exceed argmin at mid (order constant in window)
        const cands = [];
        for (let c = 0; c < NP; c++) {
          if (c === p.a || c === p.b) continue;
          const cv = coord[c];
          if (cv > bVal && cv < aVal) cands.push(c);
        }
        let nTried = 0, nPass = 0, nUV = 0;
        const m = cands.length;
        for (let x = 0; x < m - 2; x++) for (let y = x + 1; y < m - 1; y++) for (let z = y + 1; z < m; z++) {
          nTried++;
          const S = [p.a, p.b, cands[x], cands[y], cands[z]].sort((q, r) => q - r);
          // other-branch spread at mid: determine v-argmax/argmin (or u-) among all 5
          const other = p.branch === 'u' ? V : U;
          let omax = null, omin = null;
          for (const i of S) { const ov = other[i]; if (omax === null || ov > other[omax]) omax = i; if (omin === null || ov < other[omin]) omin = i; }
          // spread expressions (order constant in window)
          const idTerms = p.branch === 'u'
            ? [[pointUV(K, p.a)[0], pointUV(K, p.a)[1]], [pointUV(K, p.b)[0], -pointUV(K, p.b)[1]]]
            : [[pointUV(K, p.a)[2], pointUV(K, p.a)[3]], [pointUV(K, p.b)[2], -pointUV(K, p.b)[3]]];
          const oTerms = p.branch === 'u'
            ? [[pointUV(K, omax)[2], pointUV(K, omax)[3]], [pointUV(K, omin)[2], -pointUV(K, omin)[3]]]
            : [[pointUV(K, omax)[0], pointUV(K, omax)[1]], [pointUV(K, omin)[0], -pointUV(K, omin)[1]]];
          const gap = minGap(idTerms, oTerms);
          // uv-identity case: if the OTHER branch is also an identity for F,
          // box = max(su,sv) = fv everywhere -> achieves on the whole window
          // (the two spreads coincide identically; gap ~ 0 everywhere).
          const oIsId = exprEqual(exprCoefs(K, oTerms), fExpr);
          if (gap > 1e-9 || oIsId) { nPass++; if (oIsId) nUV++; constructed.add(S.join(',')); }
        }
        pairInfo.push({ branch: p.branch, a: p.a, b: p.b, nCand: m, nTried, nPass, nUV });
      }
      // observed
      const obs = raw.rec.get(byName.get(nm));
      const obsSet = new Set((obs ? obs.subs : []).map(s => s.join(',')));
      const consArr = [...constructed];
      const missing = [...obsSet].filter(s => !constructed.has(s));
      const extra = consArr.filter(s => !obsSet.has(s));
      const match = missing.length === 0 && extra.length === 0 && obsSet.size === constructed.size;
      if (!match) allMatch = false;
      wres.forms[nm] = {
        nPairs: pairs.length, pairInfo, nConstructed: constructed.size, nObserved: obsSet.size,
        observedCount: obs ? obs.count : 0, match, missing, extra
      };
    }
    wres.allMatch = allMatch;
    out.windows[wn] = wres;
    const totC = Object.values(wres.forms).reduce((a, f) => a + f.nConstructed, 0);
    const totO = Object.values(wres.forms).reduce((a, f) => a + f.nObserved, 0);
    console.log(`partG k=${K} ${wn}: mid=${mid} constructed=${totC} observed=${totO} allMatch=${allMatch} (${Date.now() - t0}ms)`);
    for (const nm of forms14) {
      const f = wres.forms[nm];
      console.log(`  ${nm}: pairs=${f.nPairs} constructed=${f.nConstructed} observed=${f.nObserved} match=${f.match}` + (f.match ? '' : ` MISSING=${JSON.stringify(f.missing.slice(0, 3))} EXTRA=${JSON.stringify(f.extra.slice(0, 3))}`));
    }
  }
  return out;
}

async function main() {
  const ks = (process.env.INV4_KS || '8,9,10,11,12,13,14,15').split(',').map(Number);
  const result = { F: ks.map(k => partG(k)) };
  fs.writeFileSync(path.join(__dirname, 'inv4-results.json'), JSON.stringify(result, null, 1));
  console.log('wrote inv4-results.json');
}
main().catch(e => { console.error(e); process.exit(1); });
