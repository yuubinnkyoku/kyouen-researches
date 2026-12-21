#!/usr/bin/env node
'use strict';
// inv5.js — K2732 follow-up: constructive derivation of CONTAMINATED subsets.
//
// K2732 (inv4) derived the CORE achieving subsets constructively: identity pair
// + in-range candidates + identity-branch dominance on the WHOLE open window
// (or uv-identity) reproduced the raw enumeration at the mid spot exactly
// (constructed = observed = 62, all 16 (k,window), k=8..15).
//
// This experiment extends the constructive rule to CONTAMINATION: replace the
// whole-window dominance with SPOT-LEVEL dominance, evaluated EXACTLY in
// integers at each spot:
//   a 5-subset S achieves form F at spot s  <=>
//     (1) S contains an identity pair (a,b) for F (expression identity,
//         spot-independent), with a,b the argmax/argmin of the identity
//         branch AT s (remaining 3 points strictly in between AT s, integer
//         comparison), and
//     (2) identity spread >= other spread AT s (exact BigInt), or the other
//         branch is also an identity for F (uv case).
// Claim to verify: constructed(s) == observed(s) (exact set equality against
// raw C(4k+2,5) enumeration) for ALL 5 canonical spots (first/q1/mid/q3/last
// of the reduced-fraction spot list, same selection as inv2 partD), every
// k=8..15, both windows, all 7 swap forms per window. If it matches, the
// constructive theory covers core AND contamination, and the +4/+24/+40
// boundary quantization is derived, not just observed.
//
// Additionally: each constructed subset (union over the 5 spots) is grid-
// classified (inv3's classifySubset, 1200 intervals, achievement intervals
// where box = fv), giving the core/contamination split and the interval
// shapes; and each spot's normalized position is checked to lie inside one of
// its form's achievement intervals for every subset constructed at that spot
// (spotPosOk, grid-tolerance 1/1200).
//
// Output: inv5-results.json (incremental save after each k). Deterministic.
const fs = require('fs');
const path = require('path');
const { model_points } = require('./model.js');
const PI = Math.PI;

// ---- helpers (verbatim from inv2/inv3/inv4) ----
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
function formTrig(f, K, theta) { return f.si * atomTrig(K, f.i, theta) + (f.j >= 0 ? f.sj * atomTrig(K, f.j, theta) : 0); }
function rungExpected(K) {
  const X = 2 * K;
  const r = (s) => s.replace(/\{X-10\}/g, String(X - 10)).replace(/\{X-6\}/g, String(X - 6)).replace(/\{X-4\}/g, String(X - 4)).replace(/\{X-2\}/g, String(X - 2)).replace(/\{X\}/g, String(X));
  const onlyM = ['+2g{X-2}', '+g{X-4}+g{X}', '-f{X-10}+g{X}', '-f{X-6}+g{X-2}', '-f{X-4}+f{X}', '-f{X-4}+g{X-4}', '+f{X-4}+g{X-4}'].map(r).sort();
  const onlyP = ['+2f{X-2}', '+f{X-4}+f{X}', '-f{X-10}+f{X-4}', '-f{X-6}+f{X-2}', '+f{X}-g{X}', '+g{X-4}-g{X}', '+f{X}+g{X}'].map(r).sort();
  return { onlyM, onlyP };
}
// ---- exact expression machinery (from inv3/inv4) ----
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
// ---- raw light enumeration at one spot (from inv2/inv4) ----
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
// ---- grid classification (verbatim from inv3) ----
function classifySubset(K, S, form, thLo, thHi, nGrid) {
  const uv = S.map(i => pointUV(K, i));
  let maxDu = 0, maxDv = 0;
  const suArr = new Float64Array(nGrid + 1), svArr = new Float64Array(nGrid + 1), fvArr = new Float64Array(nGrid + 1);
  for (let g = 0; g <= nGrid; g++) {
    const th = thLo + (thHi - thLo) * g / nGrid;
    let umax = -1e9, umin = 1e9, vmax = -1e9, vmin = 1e9;
    for (const [ui, si, vi, sv] of uv) {
      const u = si * atomTrig(K, ui, th), v = sv * atomTrig(K, vi, th);
      if (u > umax) umax = u; if (u < umin) umin = u; if (v > vmax) vmax = v; if (v < vmin) vmin = v;
    }
    const su = umax - umin, sv = vmax - vmin, fv = formTrig(form, K, th);
    suArr[g] = su; svArr[g] = sv; fvArr[g] = fv;
    const du = Math.abs(su - fv), dv = Math.abs(sv - fv);
    if (du > maxDu) maxDu = du; if (dv > maxDv) maxDv = dv;
  }
  const uIdG = maxDu < 1e-9, vIdG = maxDv < 1e-9;
  const intervals = [];
  let inInt = false, startW = 0;
  for (let g = 0; g <= nGrid; g++) {
    const box = Math.max(suArr[g], svArr[g]);
    const ach = Math.abs(box - fvArr[g]) < 1e-9;
    if (ach && !inInt) { inInt = true; startW = g / nGrid; }
    if (!ach && inInt) { inInt = false; intervals.push([startW, (g - 1) / nGrid]); }
  }
  if (inInt) intervals.push([startW, 1]);
  return { uIdG, vIdG, maxDu, maxDv, intervals };
}

// ---- part H: constructive derivation at spot level (core + contamination) ----
function partH(K) {
  const t0 = Date.now();
  const expected = rungExpected(K);
  const names = atomNames(K);
  const forms = universeForms(2 * K + 1);
  const formByName = new Map();
  for (const f of forms) { const nm = formName(f, names); if (!formByName.has(nm)) formByName.set(nm, f); }
  const out = { k: K, windows: {} };
  for (const wn of ['ep-', 'ep+']) {
    const w = windowsFor(K)[wn];
    const all = pickSpots(w.lo, w.hi, 999);
    const n = all.length;
    // same 5-spot selection as inv2 partD
    const sel = [all[0], all[Math.floor((n - 1) / 4)], all[(n - 1) >> 1], all[Math.floor(3 * (n - 1) / 4)], all[n - 1]];
    const th0 = PI / (4 * K - 4);
    const thOuter = wn === 'ep-' ? PI / (4 * K - 3) : PI / (4 * K - 5);
    const thLo = Math.min(th0, thOuter), thHi = Math.max(th0, thOuter);
    const forms14 = wn === 'ep-' ? expected.onlyM : expected.onlyP;
    // NOTE: point count NP = 4k+2 is spot-independent; use the mid spot to
    // define the point-index universe
    const mid = sel[2];
    const ptsMid = model_points(K, mid[0], mid[1]); const NPmid = ptsMid.length;
    const pairSets = new Map(); // formName -> [{branch,a,b}]
    for (const nm of forms14) {
      const form = formByName.get(nm);
      const fExpr = exprCoefs(K, form.j >= 0 ? [[form.i, form.si], [form.j, form.sj]] : [[form.i, form.si]]);
      const pairs = [];
      for (let a = 0; a < NPmid; a++) for (let b = 0; b < NPmid; b++) {
        if (a === b) continue;
        const [ua, sa] = pointUV(K, a), [ub, sb] = pointUV(K, b);
        if (exprEqual(exprCoefs(K, [[ua, sa], [ub, -sb]]), fExpr)) pairs.push({ branch: 'u', a, b });
        const [, , va2, vsa2] = pointUV(K, a), [, , vb2, vsb2] = pointUV(K, b);
        if (exprEqual(exprCoefs(K, [[va2, vsa2], [vb2, -vsb2]]), fExpr)) pairs.push({ branch: 'v', a, b });
      }
      pairSets.set(nm, pairs);
    }
    const wres = { spots: sel, nAllSpots: n, forms: {} };
    let allMatch = true;
    // per-form results
    const formRes = {};
    for (const nm of forms14) {
      formRes[nm] = { perSpot: [], union: new Set() }; // union of constructed subset keys across spots
    }
    // spot-level constructive + raw comparison, per spot
    for (let si = 0; si < 5; si++) {
      const [A, B] = sel[si];
      const pts = model_points(K, A, B); const NP = pts.length;
      const U = pts.map(p => p[0] - p[1]), V = pts.map(p => p[0] + p[1]);
      const vals = atoms(K, A, B);
      const byName = new Map();
      for (const f of forms) { const nm2 = formName(f, names); const v = formValue(f, vals); if (!byName.has(nm2)) byName.set(nm2, v); }
      const targets = new Set(forms14.map(nm => byName.get(nm)).filter(v => v !== undefined));
      const raw = achieveLight(K, A, B, targets, 4096);
      for (const nm of forms14) {
        const form = formByName.get(nm);
        const fvSpot = byName.get(nm);
        const obs = raw.rec.get(fvSpot);
        const obsSet = new Set((obs ? obs.subs : []).map(s => s.join(',')));
        const pairs = pairSets.get(nm);
        const constructed = new Set();
        let idMismatch = 0; // sanity: identity spread at spot must equal fvSpot
        const oIdMemo = new Map(); // (omax*NP+omin)*2+branchIsV -> bool
        for (const p of pairs) {
          const coord = p.branch === 'u' ? U : V;
          const aVal = coord[p.a], bVal = coord[p.b];
          if (!(aVal > bVal)) continue; // (a,b) must be argmax/argmin AT THIS SPOT
          if (aVal - bVal !== fvSpot) { idMismatch++; continue; } // expression identity => exact integer equality
          const cands = [];
          for (let c = 0; c < NP; c++) {
            if (c === p.a || c === p.b) continue;
            const cv = coord[c];
            if (cv > bVal && cv < aVal) cands.push(c);
          }
          const other = p.branch === 'u' ? V : U;
          const m = cands.length;
          for (let x = 0; x < m - 2; x++) for (let y = x + 1; y < m - 1; y++) for (let z = y + 1; z < m; z++) {
            const S = [p.a, p.b, cands[x], cands[y], cands[z]].sort((q, r) => q - r);
            let omax = null, omin = null;
            for (const i of S) { const ov = other[i]; if (omax === null || ov > other[omax]) omax = i; if (omin === null || ov < other[omin]) omin = i; }
            const oSpread = other[omax] - other[omin];
            const idSpread = aVal - bVal;
            let oIsId;
            const mk = (omax * NP + omin) * 2 + (p.branch === 'v' ? 1 : 0);
            oIsId = oIdMemo.get(mk);
            if (oIsId === undefined) {
              const fExpr = exprCoefs(K, form.j >= 0 ? [[form.i, form.si], [form.j, form.sj]] : [[form.i, form.si]]);
              const oTerms = p.branch === 'u'
                ? [[pointUV(K, omax)[2], pointUV(K, omax)[3]], [pointUV(K, omin)[2], -pointUV(K, omin)[3]]]
                : [[pointUV(K, omax)[0], pointUV(K, omax)[1]], [pointUV(K, omin)[0], -pointUV(K, omin)[1]]];
              oIsId = exprEqual(exprCoefs(K, oTerms), fExpr);
              oIdMemo.set(mk, oIsId);
            }
            if (oIsId || idSpread >= oSpread) constructed.add(S.join(','));
          }
        }
        const consArr = [...constructed];
        const missing = [...obsSet].filter(s => !constructed.has(s));
        const extra = consArr.filter(s => !obsSet.has(s));
        const match = missing.length === 0 && extra.length === 0 && obsSet.size === constructed.size;
        if (!match) allMatch = false;
        formRes[nm].perSpot.push({
          spot: [A, B], nConstructed: constructed.size, nObserved: obsSet.size,
          observedCount: obs ? obs.count : 0, match, idMismatch,
          missing: missing.slice(0, 5), extra: extra.slice(0, 5)
        });
        for (const s of constructed) formRes[nm].union.add(s);
      }
      console.log(`partH k=${K} ${wn} spot ${A}/${B}: allFormsMatch=${forms14.every(nm => formRes[nm].perSpot[si].match)} (${Date.now() - t0}ms)`);
    }
    // grid classification of the union per form + spot-position consistency
    // precompute per-spot integer data once (points, U/V, form values)
    const spotData = sel.map(([A, B]) => {
      const ptsS = model_points(K, A, B);
      const Us = ptsS.map(p => p[0] - p[1]), Vs = ptsS.map(p => p[0] + p[1]);
      const valSpot = atoms(K, A, B);
      const fvByForm = new Map();
      for (const nm of forms14) {
        const form = formByName.get(nm);
        let fvS = valSpot[form.i] * BigInt(form.si); if (form.j >= 0) fvS += valSpot[form.j] * BigInt(form.sj);
        fvByForm.set(nm, fvS);
      }
      const th = Math.atan2(B, A);
      return { Us, Vs, fvByForm, w: (th - thLo) / (thHi - thLo) };
    });
    for (const nm of forms14) {
      const form = formByName.get(nm);
      const subs = [...formRes[nm].union].map(s => s.split(',').map(Number));
      const intervalGroups = new Map();
      let nCore = 0, nContam = 0, spotPosOk = true, spotPosBad = 0;
      for (const S of subs) {
        const c = classifySubset(K, S, form, thLo, thHi, 1200);
        const whole = c.intervals.length === 1 && c.intervals[0][0] === 0 && c.intervals[0][1] === 1;
        if (whole) nCore++; else nContam++;
        const key = c.intervals.map(iv => iv.map(v => Number(v.toFixed(6))).join('-')).join('|');
        intervalGroups.set(key, (intervalGroups.get(key) || 0) + 1);
        // spot-position consistency: exact integer achievement at each of the 5
        // spots must agree with grid-interval containment (tolerance half grid cell)
        const tol = 0.5 / 1200 + 1e-9;
        for (let si = 0; si < 5; si++) {
          const sd = spotData[si];
          const fvS = sd.fvByForm.get(nm);
          let umax = null, umin = null, vmax = null, vmin = null;
          for (const i of S) {
            if (umax === null || sd.Us[i] > sd.Us[umax]) umax = i;
            if (umin === null || sd.Us[i] < sd.Us[umin]) umin = i;
            if (vmax === null || sd.Vs[i] > sd.Vs[vmax]) vmax = i;
            if (vmin === null || sd.Vs[i] < sd.Vs[vmin]) vmin = i;
          }
          const usS = sd.Us[umax] - sd.Us[umin], vsS = sd.Vs[vmax] - sd.Vs[vmin];
          const boxS = usS > vsS ? usS : vsS;
          const achExact = boxS === fvS;
          const inInterval = c.intervals.some(iv => sd.w >= iv[0] - tol && sd.w <= iv[1] + tol);
          if (achExact !== inInterval) { spotPosBad++; spotPosOk = false; }
        }
      }
      formRes[nm].classification = {
        nUnion: subs.length, nCore, nContam,
        intervalGroups: Object.fromEntries([...intervalGroups.entries()].sort()),
        spotPosOk, spotPosBad
      };
    }
    // assemble window result
    const formsOut = {};
    for (const nm of forms14) {
      const r = formRes[nm];
      formsOut[nm] = { perSpot: r.perSpot, classification: r.classification };
    }
    wres.forms = formsOut;
    wres.allMatch = allMatch;
    out.windows[wn] = wres;
    const totC = sel.map((_, si) => forms14.reduce((a, nm) => a + formRes[nm].perSpot[si].nConstructed, 0));
    const totO = sel.map((_, si) => forms14.reduce((a, nm) => a + formRes[nm].perSpot[si].nObserved, 0));
    console.log(`partH k=${K} ${wn}: constructed per spot=${totC.join(',')} observed per spot=${totO.join(',')} allMatch=${allMatch} (${Date.now() - t0}ms)`);
    for (const nm of forms14) {
      const f = formsOut[nm];
      const mm = f.perSpot.map(p => p.nConstructed).join('/');
      const oo = f.perSpot.map(p => p.nObserved).join('/');
      const ok = f.perSpot.every(p => p.match);
      console.log(`  ${nm}: cons=${mm} obs=${oo} allSpotMatch=${ok} core=${f.classification.nCore} contam=${f.classification.nContam} spotPosOk=${f.classification.spotPosOk}` +
        (ok && f.classification.spotPosOk ? '' : ` DETAIL=${JSON.stringify(f.perSpot.filter(p => !p.match).slice(0, 2))}`));
    }
  }
  return out;
}

async function main() {
  const ks = (process.env.INV5_KS || '8,9,10,11,12,13,14,15').split(',').map(Number);
  const outPath = path.join(__dirname, 'inv5-results.json');
  let result = { F: [] };
  if (fs.existsSync(outPath) && process.env.INV5_RESUME === '1') {
    try { result = JSON.parse(fs.readFileSync(outPath, 'utf8')); } catch (e) { result = { F: [] }; }
  }
  const done = new Set(result.F.map(f => f.k));
  for (const k of ks) {
    if (done.has(k)) { console.log(`skip k=${k} (already done)`); continue; }
    result.F.push(partH(k));
    result.F.sort((a, b) => a.k - b.k);
    fs.writeFileSync(outPath, JSON.stringify(result, null, 1));
    console.log(`saved inv5-results.json (k done: ${result.F.map(f => f.k).join(',')})`);
  }
  console.log('wrote inv5-results.json');
}
main().catch(e => { console.error(e); process.exit(1); });
