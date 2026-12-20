#!/usr/bin/env node
'use strict';
// inv3.js — K2731 mechanism check: branch-identity decomposition of swap-form achievement.
//
// Per-point normalized coordinates are single signed atoms:
//   point 0: (u,v) = (-1, +1) [the '1' atom]; point 1: (+1, -1)
//   rung r points p=0..3 ((sx,sy) = (1,1),(1,-1),(-1,1),(-1,-1)):
//     p=0: u=-g_{2r}, v=-f_{2r};  p=1: u=-f_{2r}, v=-g_{2r}
//     p=2: u=+f_{2r}, v=+g_{2r};  p=3: u=+g_{2r}, v=+f_{2r}
// with f_{2r}(th) = sin(2r*th - pi/4), g_{2r}(th) = sin(2r*th + pi/4), '1' = 1/sqrt(2)
// (all normalized by N^K*sqrt(2)). For a 5-subset S:
//   su(th) = max u - min u, sv(th) = max v - min v, box(th) = max(su, sv)
// and form F is achieved by S at spot th_s iff box(th_s) = formTrig(F, th_s).
//
// MECHANISM HYPOTHESIS (from inv2 partD spot-dependence):
//   Every achieving subset satisfies su(th) = formTrig(F, th) identically (u-identity)
//   OR sv(th) = formTrig(F, th) identically (v-identity).
//   Core subsets (spot-invariant family): identity branch dominates (is the max of
//   su, sv) on the WHOLE window -> achieved at every spot.
//   Contaminated subsets (appear only near the outer window boundary): identity
//   branch dominates only on a boundary-adjacent sub-interval (in-window U/V flip).
//
// Identity is verified TWO independent ways:
//   (a) EXACT: the identity branch's signed-atom expression (argmax/argmin atoms at
//       the mid spot, raw BigInt) is compared with the form's signed-atom expression
//       as Fourier-coefficient maps (frequencies x (sin,cos), scaled by sqrt(2) ->
//       integer vectors). No floating point involved.
//   (b) GRID: su/sv/formTrig sampled on a uniform theta grid over the window;
//       max|su - fv| and max|sv - fv| < 1e-9, plus achievement intervals
//       {th : max(su,sv) = fv}.
// Additionally each recorded subset is spot-checked: box_trig(theta_spot) must equal
// formTrig(theta_spot) (validates the normalized pipeline against the raw BigInt
// achievement that recorded it).
//
// Modes: k list via INV3_KS (default 8..15). For each k, window, form:
// record achieving subsets at the mid spot (pure) and the outermost spot
// (boundary-adjacent), merge, classify each.
const fs = require('fs');
const path = require('path');
const { model_points } = require('./model.js');
const PI = Math.PI;
const SQRT1_2 = Math.SQRT1_2;

// ---- helpers (verbatim from inv1.js/inv2.js) ----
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
const cot = x => 1 / Math.tan(x);
function windowsFor(k) {
  return {
    'ep-': { lo: cot(PI / (4 * k - 4)), hi: cot(PI / (4 * k - 3)) },
    'ep+': { lo: cot(PI / (4 * k - 5)), hi: cot(PI / (4 * k - 4)) },
  };
}
// atom trig (FIXED: f_{2r} at idx 2(r-1) has frequency 2r, g_{2r} at idx 2(r-1)+1 too)
function atomTrig(K, idx, theta) { if (idx === 2 * K) return SQRT1_2; const r = (idx >> 1) + 1; const a = 2 * r; return (idx & 1) === 0 ? Math.sin(a * theta - PI / 4) : Math.sin(a * theta + PI / 4); }
function formTrig(f, K, theta) { return f.si * atomTrig(K, f.i, theta) + (f.j >= 0 ? f.sj * atomTrig(K, f.j, theta) : 0); }

// per-point normalized (u, v) trig values: [uAtomIdx, uSign, vAtomIdx, vSign]
// atom idx: f_{2r} = 2(r-1), g_{2r} = 2(r-1)+1, '1' = 2K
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
// cross-check: pointUV must reproduce raw coordinates at any rational spot
function verifyPointUV(K, A, B) {
  const pts = model_points(K, A, B);
  const vals = atoms(K, A, B);
  for (let i = 0; i < pts.length; i++) {
    const [ui, si, vi, sv] = pointUV(K, i);
    const uRaw = pts[i][0] - pts[i][1], vRaw = pts[i][0] + pts[i][1];
    const uAtom = BigInt(si) * vals[ui], vAtom = BigInt(sv) * vals[vi];
    if (uRaw !== uAtom || vRaw !== vAtom) return { ok: false, spot: [A, B], i, uRaw: uRaw.toString(), uAtom: uAtom.toString(), vRaw: vRaw.toString(), vAtom: vAtom.toString() };
  }
  return { ok: true, spot: [A, B], nPoints: pts.length };
}

// ---- exact Fourier-coefficient identity check (integer arithmetic) ----
// atom (idx, sign) contributes (scaled by sqrt(2)): f_{2r}: freq 2r, (sin, cos) = (sign, -sign)
// g_{2r}: freq 2r, (sin, cos) = (sign, +sign); '1': freq 0, cos = sign (constant).
function exprCoefs(K, terms) { // terms: [[idx, sign], ...] -> Map freq -> [sin, cos]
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
function exprEqual(a, b) {
  if (a.size !== b.size) return false;
  for (const [f, e] of a) { const g = b.get(f); if (!g || g[0] !== e[0] || g[1] !== e[1]) return false; }
  return true;
}
// exact identity of a branch, given the subset's raw coordinates at a reference spot.
// Returns {uIdX, vIdX, tie} where uIdX means: the u-branch expression
// (argmax_u atom minus argmin_u atom at the reference spot) equals the form expression.
function exactIdentity(K, S, form, pts) {
  let iMaxU = -1, iMinU = -1, iMaxV = -1, iMinV = -1, tie = false;
  for (const i of S) {
    const u = pts[i][0] - pts[i][1], v = pts[i][0] + pts[i][1];
    if (iMaxU < 0 || u > pts[iMaxU][0] - pts[iMaxU][1]) iMaxU = i;
    else if (u === pts[iMaxU][0] - pts[iMaxU][1]) tie = true;
    if (iMinU < 0 || u < pts[iMinU][0] - pts[iMinU][1]) iMinU = i;
    else if (u === pts[iMinU][0] - pts[iMinU][1]) tie = true;
    if (iMaxV < 0 || v > pts[iMaxV][0] + pts[iMaxV][1]) iMaxV = i;
    else if (v === pts[iMaxV][0] + pts[iMaxV][1]) tie = true;
    if (iMinV < 0 || v < pts[iMinV][0] + pts[iMinV][1]) iMinV = i;
    else if (v === pts[iMinV][0] + pts[iMinV][1]) tie = true;
  }
  const [mu, su] = pointUV(K, iMaxU), [nu, snu] = pointUV(K, iMinU);
  const [, , mv, sv2] = pointUV(K, iMaxV), [, , nv, snv] = pointUV(K, iMinV);
  const uTerms = [[mu, su], [nu, -snu]];
  const vTerms = [[mv, sv2], [nv, -snv]];
  const fTerms = [[form.i, form.si]]; if (form.j >= 0) fTerms.push([form.j, form.sj]);
  const uIdX = exprEqual(exprCoefs(K, uTerms), exprCoefs(K, fTerms));
  const vIdX = exprEqual(exprCoefs(K, vTerms), exprCoefs(K, fTerms));
  return { uIdX, vIdX, tie };
}

// ---- light achievement enumeration (verbatim from inv2.js) ----
function achieveLight2(K, A, B, targets, cap) {
  const pts = model_points(K, A, B); const NP = pts.length;
  const names = atomNames(K); const forms = universeForms(2 * K + 1); const vals = atoms(K, A, B);
  const vmap = new Map();
  for (const f of forms) { const nm = formName(f, names); const v = formValue(f, vals); const arr = vmap.get(v); if (arr) arr.push(nm); else vmap.set(v, [nm]); }
  const achievedVals = new Set();
  const rec = new Map();
  for (const v of targets) rec.set(v, { count: 0, subs: [] });
  const U = new Array(5), V = new Array(5); const idx = [0, 0, 0, 0, 0];
  const visit = (val) => {
    if (vmap.has(val)) achievedVals.add(val);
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
  const achieved = [];
  for (const v of achievedVals) for (const nm of vmap.get(v)) achieved.push(nm);
  achieved.sort();
  return { pts, vmap, achieved, rec, spot: [A, B] };
}
function rungExpected(K) {
  const X = 2 * K;
  const r = (s) => s.replace(/\{X-10\}/g, String(X - 10)).replace(/\{X-6\}/g, String(X - 6)).replace(/\{X-4\}/g, String(X - 4)).replace(/\{X-2\}/g, String(X - 2)).replace(/\{X\}/g, String(X));
  const onlyM = ['+2g{X-2}', '+g{X-4}+g{X}', '-f{X-10}+g{X}', '-f{X-6}+g{X-2}', '-f{X-4}+f{X}', '-f{X-4}+g{X-4}', '+f{X-4}+g{X-4}'].map(r).sort();
  const onlyP = ['+2f{X-2}', '+f{X-4}+f{X}', '-f{X-10}+f{X-4}', '-f{X-6}+f{X-2}', '+f{X}-g{X}', '+g{X-4}-g{X}', '+f{X}+g{X}'].map(r).sort();
  return { onlyM, onlyP };
}

// ---- grid classification (float, with FIXED atomTrig) ----
function classifySubset(K, S, form, thLo, thHi, nGrid) {
  const uv = S.map(i => pointUV(K, i));
  let maxDu = 0, maxDv = 0;
  const suArr = new Float64Array(nGrid + 1), svArr = new Float64Array(nGrid + 1), fvArr = new Float64Array(nGrid + 1);
  for (let g = 0; g <= nGrid; g++) {
    const th = thLo + (thHi - thLo) * g / nGrid;
    let umax = -1e9, umin = 1e9, vmax = -1e9, vmin = 1e9;
    for (const [ui, si, vi, sv] of uv) {
      const u = si * atomTrig(K, ui, th), v = sv * atomTrig(K, vi, th);
      if (u > umax) umax = u; if (u < umin) umin = u;
      if (v > vmax) vmax = v; if (v < vmin) vmin = v;
    }
    const su = umax - umin, sv = vmax - vmin, fv = formTrig(form, K, th);
    suArr[g] = su; svArr[g] = sv; fvArr[g] = fv;
    const du = Math.abs(su - fv), dv = Math.abs(sv - fv);
    if (du > maxDu) maxDu = du;
    if (dv > maxDv) maxDv = dv;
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
// spot check: box_trig(theta_spot) == formTrig(theta_spot)
function spotCheck(K, S, form, A, B) {
  const th = Math.atan2(B, A);
  let umax = -1e9, umin = 1e9, vmax = -1e9, vmin = 1e9;
  for (const i of S) {
    const [ui, si, vi, sv] = pointUV(K, i);
    const u = si * atomTrig(K, ui, th), v = sv * atomTrig(K, vi, th);
    if (u > umax) umax = u; if (u < umin) umin = u;
    if (v > vmax) vmax = v; if (v < vmin) vmin = v;
  }
  const box = Math.max(umax - umin, vmax - vmin);
  const fv = formTrig(form, K, th);
  return { ok: Math.abs(box - fv) < 1e-9, err: Math.abs(box - fv) };
}

// ---- main experiment ----
function partF(K) {
  const t0 = Date.now();
  const expected = rungExpected(K);
  const names = atomNames(K); const forms = universeForms(2 * K + 1);
  const formByName = new Map();
  for (const f of forms) { const nm = formName(f, names); if (!formByName.has(nm)) formByName.set(nm, f); }
  const out = { k: K, windows: {} };
  for (const wn of ['ep-', 'ep+']) {
    const w = windowsFor(K)[wn];
    const spots = pickSpots(w.lo, w.hi, 999);
    const mid = spots[(spots.length - 1) >> 1];
    // outermost spot in THETA sense: ep- window theta in (pi/(4k-3), pi/(4k-4)); cot decreasing,
    // so A/B near hi (=cot(pi/(4k-3))) <-> theta near the outer boundary -> LAST spot.
    // ep+: A/B near lo (=cot(pi/(4k-5))) <-> theta near pi/(4k-5) -> FIRST spot.
    const outer = wn === 'ep-' ? spots[spots.length - 1] : spots[0];
    const forms14 = wn === 'ep-' ? expected.onlyM : expected.onlyP;
    // record subsets at both spots for the 7 forms
    const recSubs = {};
    const spotRes = {};
    for (const [A, B] of [mid, outer]) {
      const vals = atoms(K, A, B);
      const byName = new Map();
      for (const f of forms) { const nm = formName(f, names); const v = formValue(f, vals); if (!byName.has(nm)) byName.set(nm, v); }
      const targets = new Set(forms14.map(nm => byName.get(nm)).filter(v => v !== undefined));
      const r = achieveLight2(K, A, B, targets, 4096);
      spotRes[A + '/' + B] = {};
      for (const nm of forms14) {
        const v = byName.get(nm);
        const rec = r.rec.get(v);
        spotRes[A + '/' + B][nm] = rec ? rec.count : 0;
        if (!recSubs[nm]) recSubs[nm] = {};
        for (const S of (rec ? rec.subs : [])) {
          const key = S.join(',');
          if (!recSubs[nm][key]) recSubs[nm][key] = { sub: S, at: [] };
          recSubs[nm][key].at.push(A + '/' + B);
        }
      }
    }
    // theta window bounds (theta space)
    const th0 = PI / (4 * K - 4);
    const thOuter = wn === 'ep-' ? PI / (4 * K - 3) : PI / (4 * K - 5);
    const thLo = Math.min(th0, thOuter), thHi = Math.max(th0, thOuter);
    const midPts = model_points(K, mid[0], mid[1]); // reference spot for exact identity
    const wres = { spots: { mid, outer, nSpots: spots.length }, counts: spotRes, forms: {} };
    let allId = true; let allSpotOk = true; let nSubsTotal = 0; let nOther = 0; let nTie = 0; let nCore = 0; let nContam = 0;
    let coreWhole = true; let contamBoundary = true;
    for (const nm of forms14) {
      const form = formByName.get(nm);
      const subs = Object.values(recSubs[nm] || {});
      const entries = subs.map(e => {
        const c = classifySubset(K, e.sub, form, thLo, thHi, 1200);
        const x = exactIdentity(K, e.sub, form, midPts);
        const scs = e.at.map(s => { const [A, B] = s.split('/').map(Number); return spotCheck(K, e.sub, form, A, B); });
        const spotOk = scs.every(s => s.ok);
        const branch = x.uIdX && x.vIdX ? 'uv' : (x.uIdX ? 'u' : (x.vIdX ? 'v' : 'other'));
        const isCore = e.at.includes(mid[0] + '/' + mid[1]);
        const whole = c.intervals.length === 1 && c.intervals[0][0] === 0 && c.intervals[0][1] === 1;
        // boundary-adjacent: interval touches the outer boundary (w=0 for ep-, w=1 for ep+) and is proper
        const touchesOuter = wn === 'ep-' ? (c.intervals.length >= 1 && c.intervals[0][0] === 0 && !(whole)) : (c.intervals.length >= 1 && c.intervals[c.intervals.length - 1][1] === 1 && !(whole));
        return { sub: e.sub, at: e.at, branch, uIdX: x.uIdX, vIdX: x.vIdX, tie: x.tie, uIdG: c.uIdG, vIdG: c.vIdG, maxDu: c.maxDu, maxDv: c.maxDv, intervals: c.intervals, spotOk, isCore, whole, touchesOuter };
      });
      const other = entries.filter(e => e.branch === 'other').length;
      const ties = entries.filter(e => e.tie).length;
      const badSpot = entries.filter(e => !e.spotOk).length;
      const cores = entries.filter(e => e.isCore), contams = entries.filter(e => !e.isCore);
      const coresWhole = cores.every(e => e.whole);
      const contamsBoundary = contams.every(e => e.touchesOuter);
      nSubsTotal += entries.length; nOther += other; nTie += ties; nCore += cores.length; nContam += contams.length;
      if (other > 0) allId = false;
      if (badSpot > 0) allSpotOk = false;
      if (!coresWhole) coreWhole = false;
      if (contams.length > 0 && !contamsBoundary) contamBoundary = false;
      // grid/exact consistency: exact identity iff grid identity
      const mism = entries.filter(e => (e.uIdX !== e.uIdG) || (e.vIdX !== e.vIdG)).length;
      wres.forms[nm] = {
        nSubs: entries.length, midCount: spotRes[mid[0] + '/' + mid[1]][nm], outerCount: spotRes[outer[0] + '/' + outer[1]][nm],
        other, ties, badSpot, gridExactMismatch: mism, coresWhole, contamsBoundary,
        entries
      };
    }
    wres.summary = { nSubsTotal, nOther, nTie, nCore, nContam, allIdentity: allId, allSpotOk, coreWhole, contamBoundary };
    out.windows[wn] = wres;
    console.log(`partF k=${K} ${wn}: mid=${mid} outer=${outer} subs=${nSubsTotal} (core=${nCore} contam=${nContam}) other=${nOther} tie=${nTie} allIdentity=${allId} allSpotOk=${allSpotOk} coreWhole=${coreWhole} contamBoundary=${contamBoundary} (${Date.now() - t0}ms)`);
    for (const nm of forms14) {
      const f = wres.forms[nm];
      const ivs = new Map();
      for (const e of f.entries) { const key = JSON.stringify(e.intervals); ivs.set(key, (ivs.get(key) || 0) + 1); }
      console.log(`  ${nm}: mid=${f.midCount} outer=${f.outerCount} subs=${f.nSubs} other=${f.other} mism=${f.gridExactMismatch} ivs=${[...ivs.entries()].map(([s, n]) => n + 'x' + s).join(' | ')}`);
    }
  }
  return out;
}

async function main() {
  const ks = (process.env.INV3_KS || '8,9,10,11,12,13,14,15').split(',').map(Number);
  // verification of the point->atom coordinate identity at several spots
  const verSpots = [[8, 145, 16], [8, 61, 7], [9, 143, 14], [10, 173, 15], [11, 187, 16]];
  const vers = [];
  for (const [k, A, B] of verSpots) { const v = verifyPointUV(k, A, B); if (!v.ok) { console.error('pointUV verification FAILED', v); process.exit(1); } vers.push(v); }
  console.log('pointUV verification OK at', vers.length, 'spots');
  const result = { pointUVVerified: vers, F: ks.map(k => partF(k)) };
  fs.writeFileSync(path.join(__dirname, 'inv3-results.json'), JSON.stringify(result, null, 1));
  console.log('wrote inv3-results.json');
}
main().catch(e => { console.error(e); process.exit(1); });
