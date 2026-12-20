#!/usr/bin/env node
'use strict';
// inv2.js — K2729 follow-up: spot dependence (D) and successor-map ladder extension (E).
//
//  D (K2729 open question 3): in-window SPOT DEPENDENCE.
//     The famdebut atlas and the K2729 successor map used 1 spot per window
//     (midSpot). Here: up to 5 spots per window (first / q1 / mid / q3 / last of
//     the reduced-fraction spot list), full C(4k+2,5) enumeration at each.
//     Checks:
//       (a) achieved form-name sets identical across spots within a window?
//       (b) onlyM / onlyP sets identical across all spot combinations and
//           equal to the k-universal rung patterns?
//       (c) per-spot achieving-subset counts for each of the 14 only-forms
//           (true counts, uncapped);
//       (d) achieving-subset families across spots: equal / nested / other;
//       (e) successor tallies for all spot combinations: core partner counts
//           stable? extra subsets (contamination) exit to both-window forms?
//     k=8 finding (diag2.js): achieved sets spot-invariant; counts inflate
//     near the OUTER window boundary (away from theta0): +2g{X-2} 6->10,
//     +g{X-4}+g{X} 34->98; the extra subsets' cross-window images are
//     both-window forms; the core counts (6, 34) survive at every spot.
//
//  E (K2729 open question 1): successor map at k=16..20 by full enumeration
//     (S1..S9 were subset-verified only for k=8..15; theta0-equality is
//     verified to k=30). Single pass per midSpot with light recording.
//
// Memory note: unlike inv1.js achieveSubsets (records subsets for EVERY
// value), this uses a light single pass: a small Set of achieved form values
// plus subset recording ONLY for the 14 target only-form values. True counts
// are tracked separately from the stored (capped) lists.
const fs = require('fs');
const path = require('path');
const { model_points, box5 } = require('./model.js');
const PI = Math.PI;

// ---- helpers (verbatim from inv1.js) ----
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
    'ep-': { lo: cot(PI / (4 * k - 4)), hi: cot(PI / (4 * k - 3)), pin: { i: 1, j: 2 * k - 1, si: 1, sj: 1 } },
    'ep+': { lo: cot(PI / (4 * k - 5)), hi: cot(PI / (4 * k - 4)), pin: { i: 2 * k - 2, j: 2 * k - 1, si: 1, sj: 1 } },
  };
}
function midSpot(k, wn) { const w = windowsFor(k)[wn]; const spots = pickSpots(w.lo, w.hi, 999); return spots[(spots.length - 1) >> 1]; }

// ---- light achievement enumeration ----
// targets: Set of BigInt form-values whose achieving subsets are recorded.
// Returns achieved form names + per-target {count, subs (capped)}.
function achieveLight(K, A, B, targets, cap) {
  const pts = model_points(K, A, B); const NP = pts.length;
  const names = atomNames(K); const forms = universeForms(2 * K + 1); const vals = atoms(K, A, B);
  const vmap = new Map();
  for (const f of forms) { const nm = formName(f, names); const v = formValue(f, vals); const arr = vmap.get(v); if (arr) arr.push(nm); else vmap.set(v, [nm]); }
  const achievedVals = new Set();
  const rec = new Map(); // value -> {count, subs}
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

// ---- k-universal rung patterns (K2729 successor table) ----
function rungExpected(K) {
  const X = 2 * K;
  const r = (s) => s.replace(/\{X-10\}/g, String(X - 10)).replace(/\{X-6\}/g, String(X - 6)).replace(/\{X-4\}/g, String(X - 4)).replace(/\{X-2\}/g, String(X - 2)).replace(/\{X\}/g, String(X));
  const onlyM = ['+2g{X-2}', '+g{X-4}+g{X}', '-f{X-10}+g{X}', '-f{X-6}+g{X-2}', '-f{X-4}+f{X}', '-f{X-4}+g{X-4}', '+f{X-4}+g{X-4}'].map(r).sort();
  const onlyP = ['+2f{X-2}', '+f{X-4}+f{X}', '-f{X-10}+f{X-4}', '-f{X-6}+f{X-2}', '+f{X}-g{X}', '+g{X-4}-g{X}', '+f{X}+g{X}'].map(r).sort();
  return { onlyM, onlyP };
}
// expected successor links: form -> "target:count[|target:count...]" (counts sum = nSubs)
function expLinksFor(K) {
  const X = 2 * K;
  const s = (n) => String(n);
  return {
    ['+2g' + s(X - 2)]: '+2f' + s(X - 2) + ':6',
    ['+g' + s(X - 4) + '+g' + s(X)]: '+f' + s(X - 4) + '+f' + s(X) + ':34',
    ['-f' + s(X - 10) + '+g' + s(X)]: '-f' + s(X - 10) + '+f' + s(X - 4) + ':4',
    ['-f' + s(X - 6) + '+g' + s(X - 2)]: '-f' + s(X - 6) + '+f' + s(X - 2) + ':4',
    ['-f' + s(X - 4) + '+f' + s(X)]: '+f' + s(X) + '-g' + s(X) + ':4',
    ['-f' + s(X - 4) + '+g' + s(X - 4)]: '+g' + s(X - 4) + '-g' + s(X) + ':4|+f' + s(X) + '-g' + s(X) + ':4',
    ['+f' + s(X - 4) + '+g' + s(X - 4)]: '+g2+f' + s(X - 4) + ':2',
    ['+2f' + s(X - 2)]: '+2g' + s(X - 2) + ':6',
    ['+f' + s(X - 4) + '+f' + s(X)]: '+g' + s(X - 4) + '+g' + s(X) + ':34',
    ['-f' + s(X - 10) + '+f' + s(X - 4)]: '-f' + s(X - 10) + '+g' + s(X) + ':4',
    ['-f' + s(X - 6) + '+f' + s(X - 2)]: '-f' + s(X - 6) + '+g' + s(X - 2) + ':4',
    ['+f' + s(X) + '-g' + s(X)]: '-f' + s(X - 4) + '+f' + s(X) + ':4|-f' + s(X - 4) + '+g' + s(X - 4) + ':4',
    ['+g' + s(X - 4) + '-g' + s(X)]: '-f' + s(X - 4) + '+g' + s(X - 4) + ':4',
    ['+f' + s(X) + '+g' + s(X)]: '+g2+g' + s(X) + ':2',
  };
}

// value of a named form at a given spot's vmap
function valueOfForm(res, nm) { for (const [v, nms] of res.vmap) if (nms.includes(nm)) return v; return undefined; }

// successor tallies from recorded subsets
function succFromRec(resFrom, resTo, onlyFrom) {
  const out = [];
  for (const nm of onlyFrom) {
    const v = valueOfForm(resFrom, nm);
    const r = resFrom.rec.get(v);
    const subs = r ? r.subs : [];
    const tally = new Map();
    for (const S of subs) { const v2 = box5(resTo.pts, S); const nms2 = resTo.vmap.get(v2); const key = nms2 ? nms2.join('|') : 'MISS'; tally.set(key, (tally.get(key) || 0) + 1); }
    const t = [...tally.entries()].sort((a, b) => b[1] - a[1] || (a[0] < b[0] ? -1 : 1));
    out.push({ form: nm, nSubs: r ? r.count : 0, capped: r ? r.subs.length : 0, successors: t });
  }
  return out;
}

// ---- Part D ----
function partD(K) {
  const t0 = Date.now();
  const expected = rungExpected(K);
  const spotsPer = {};
  for (const wn of ['ep-', 'ep+']) {
    const w = windowsFor(K)[wn];
    const all = pickSpots(w.lo, w.hi, 999);
    const n = all.length;
    const cand = [all[0], all[Math.floor((n - 1) / 4)], all[(n - 1) >> 1], all[Math.floor(3 * (n - 1) / 4)], all[n - 1]];
    spotsPer[wn] = cand.filter((s, i, a) => a.findIndex(t => t[0] === s[0] && t[1] === s[1]) === i);
  }
  const res = { 'ep-': [], 'ep+': [] };
  for (const wn of ['ep-', 'ep+']) {
    const targets0 = new Set();
    // provisional targets from expected rung patterns; achieved sets computed in the same pass
    const names = atomNames(K); const forms = universeForms(2 * K + 1);
    // build name->value per spot inside loop; here just enumerate spots
    for (const [A, B] of spotsPer[wn]) {
      const vals = atoms(K, A, B);
      const byName = new Map();
      for (const f of forms) { const nm = formName(f, names); const v = formValue(f, vals); if (!byName.has(nm)) byName.set(nm, v); }
      const targets = new Set((wn === 'ep-' ? expected.onlyM : expected.onlyP).map(nm => byName.get(nm)).filter(v => v !== undefined));
      const r = achieveLight(K, A, B, targets, 4096);
      console.log(`  partD k=${K} ${wn} spot ${A}/${B}: |ach|=${r.achieved.length} (${Date.now() - t0}ms)`);
      res[wn].push(r);
    }
  }
  // (a) within-window achieved identity
  const within = {};
  for (const wn of ['ep-', 'ep+']) {
    const sets = res[wn].map(r => r.achieved);
    let ident = true; const diffs = [];
    for (let i = 1; i < sets.length; i++) {
      if (JSON.stringify(sets[i]) !== JSON.stringify(sets[0])) {
        ident = false;
        const a = new Set(sets[0]), b = new Set(sets[i]);
        diffs.push({ spot0: res[wn][0].spot, spotI: res[wn][i].spot, onlyInFirst: sets[0].filter(x => !b.has(x)), onlyInI: sets[i].filter(x => !a.has(x)) });
      }
    }
    within[wn] = { identical: ident, diffs };
  }
  // (b) only-sets across combos
  let onlyStable = true; let refOnly = null; const onlyRef = { onlyM: null, onlyP: null };
  for (let i = 0; i < res['ep-'].length; i++) for (let j = 0; j < res['ep+'].length; j++) {
    const achM = new Set(res['ep-'][i].achieved), achP = new Set(res['ep+'][j].achieved);
    const onlyM = res['ep-'][i].achieved.filter(nm => !achP.has(nm)).sort();
    const onlyP = res['ep+'][j].achieved.filter(nm => !achM.has(nm)).sort();
    const key = JSON.stringify([onlyM, onlyP]);
    if (refOnly === null) { refOnly = key; onlyRef.onlyM = onlyM; onlyRef.onlyP = onlyP; }
    else if (key !== refOnly) onlyStable = false;
  }
  const matchExpected = JSON.stringify(onlyRef.onlyM) === JSON.stringify(expected.onlyM) && JSON.stringify(onlyRef.onlyP) === JSON.stringify(expected.onlyP);
  // (c) per-spot true counts for the 14 only-forms
  const perSpotCounts = { 'ep-': [], 'ep+': [] };
  for (const wn of ['ep-', 'ep+']) {
    const forms14 = wn === 'ep-' ? onlyRef.onlyM : onlyRef.onlyP;
    for (const r of res[wn]) {
      const c = {};
      for (const nm of forms14) { const v = valueOfForm(r, nm); const rec = r.rec.get(v); c[nm] = rec ? rec.count : 0; }
      perSpotCounts[wn].push({ spot: r.spot, counts: c });
    }
  }
  // (d) family comparison across spots (subset index tuples)
  const family = { 'ep-': [], 'ep+': [] };
  for (const wn of ['ep-', 'ep+']) {
    const forms14 = wn === 'ep-' ? onlyRef.onlyM : onlyRef.onlyP;
    for (const nm of forms14) {
      const sets = res[wn].map(r => { const v = valueOfForm(r, nm); const rec = r.rec.get(v); return new Set((rec ? rec.subs : []).map(S => S.join(','))); });
      const rel = [];
      for (let i = 0; i < sets.length; i++) for (let j = i + 1; j < sets.length; j++) {
        let bij = true, bji = true;
        for (const s of sets[i]) if (!sets[j].has(s)) { bij = false; break; }
        for (const s of sets[j]) if (!sets[i].has(s)) { bji = false; break; }
        rel.push({ i, j, rel: bij && bji ? 'equal' : (bij ? 'j-sup-i' : (bji ? 'i-sup-j' : 'other')) });
      }
      family[wn].push({ form: nm, rel });
    }
  }
  // (e) successor tallies per combo
  const succCombos = [];
  let coreStable = true;
  const expLinks = expLinksFor(K);
  for (let i = 0; i < res['ep-'].length; i++) for (let j = 0; j < res['ep+'].length; j++) {
    const achM = new Set(res['ep-'][i].achieved), achP = new Set(res['ep+'][j].achieved);
    const onlyM = res['ep-'][i].achieved.filter(nm => !achP.has(nm));
    const onlyP = res['ep+'][j].achieved.filter(nm => !achM.has(nm));
    const sM = succFromRec(res['ep-'][i], res['ep+'][j], onlyM);
    const sP = succFromRec(res['ep+'][j], res['ep-'][i], onlyP);
    // core check: expected partner counts present at every combo (extras = contamination, reported)
    const core = [];
    for (const s of [...sM, ...sP]) {
      const exp = expLinks[s.form];
      if (!exp) { core.push({ form: s.form, partnerCountsOk: false, why: 'no-expected' }); coreStable = false; continue; }
      const expEntries = exp.split('|').map(p => { const ix = p.lastIndexOf(':'); return [p.slice(0, ix), Number(p.slice(ix + 1))]; });
      let ok = true;
      const detail = [];
      for (const [tgt, cnt] of expEntries) {
        const got = s.successors.find(x => x[0] === tgt);
        const g = got ? got[1] : 0;
        detail.push({ tgt, exp: cnt, got: g });
        if (g !== cnt) ok = false;
      }
      const extra = s.successors.filter(x => !expEntries.some(e => e[0] === x[0])).map(x => x[0] + ':' + x[1]);
      if (!ok) coreStable = false;
      core.push({ form: s.form, partnerCountsOk: ok, detail, extra });
    }
    succCombos.push({ i, j, sM, sP, core, partnerCountsOk: core.every(c => c.partnerCountsOk) });
  }
  const coreAll = succCombos.every(c => c.partnerCountsOk);
  console.log(`partD k=${K}: withinIdentical=${within['ep-'].identical}/${within['ep+'].identical} onlyStable=${onlyStable} matchExpected=${matchExpected} coreStable=${coreAll} (${Date.now() - t0}ms)`);
  for (const wn of ['ep-', 'ep+']) for (const p of perSpotCounts[wn]) console.log(`  counts ${wn} ${p.spot}: ${JSON.stringify(p.counts)}`);
  for (const wn of ['ep-', 'ep+']) for (const f of family[wn]) { const rels = f.rel.map(r => `${r.i}${r.rel === 'equal' ? '=' : r.rel === 'j-sup-i' ? '<' : r.rel === 'i-sup-j' ? '>' : '!='}${r.j}`).join(' '); console.log(`  family ${wn} ${f.form}: ${rels}`); }
  if (!coreAll) for (const c of succCombos) if (!c.partnerCountsOk) console.log(`  core-diff combo i=${c.i} j=${c.j}: ${JSON.stringify(c.core.filter(x => !x.partnerCountsOk)).slice(0, 500)}`);
  return { k: K, spots: spotsPer, within, onlyStable, onlyRef, matchExpected, perSpotCounts, family, coreStable: coreAll, succCombos };
}

// ---- Part E ----
function partE(K) {
  const t0 = Date.now();
  const expected = rungExpected(K);
  const [Am, Bm] = midSpot(K, 'ep-'), [Ap, Bp] = midSpot(K, 'ep+');
  const names = atomNames(K); const forms = universeForms(2 * K + 1);
  const mk = (A, B, wn) => {
    const vals = atoms(K, A, B);
    const byName = new Map();
    for (const f of forms) { const nm = formName(f, names); const v = formValue(f, vals); if (!byName.has(nm)) byName.set(nm, v); }
    const targets = new Set((wn === 'ep-' ? expected.onlyM : expected.onlyP).map(nm => byName.get(nm)).filter(v => v !== undefined));
    return achieveLight(K, A, B, targets, 4096);
  };
  const resM = mk(Am, Bm, 'ep-');
  const resP = mk(Ap, Bp, 'ep+');
  const achievedM = new Set(resM.achieved), achievedP = new Set(resP.achieved);
  const onlyM = resM.achieved.filter(nm => !achievedP.has(nm)).sort();
  const onlyP = resP.achieved.filter(nm => !achievedM.has(nm)).sort();
  const onlyOk = JSON.stringify(onlyM) === JSON.stringify(expected.onlyM) && JSON.stringify(onlyP) === JSON.stringify(expected.onlyP);
  const sM = succFromRec(resM, resP, onlyM);
  const sP = succFromRec(resP, resM, onlyP);
  const expLinks = expLinksFor(K);
  let linksOk = true;
  const linkReport = [];
  for (const s of [...sM, ...sP]) {
    const exp = expLinks[s.form];
    if (!exp) { linksOk = false; linkReport.push({ form: s.form, ok: false, why: 'no-expected' }); continue; }
    const expEntries = exp.split('|').map(p => { const ix = p.lastIndexOf(':'); return [p.slice(0, ix), Number(p.slice(ix + 1))]; });
    const expTotal = expEntries.reduce((a, e) => a + e[1], 0);
    const detail = expEntries.map(([tgt, cnt]) => { const got = s.successors.find(x => x[0] === tgt); return { tgt, exp: cnt, got: got ? got[1] : 0 }; });
    const extra = s.successors.filter(x => !expEntries.some(e => e[0] === x[0])).map(x => x[0] + ':' + x[1]);
    const ok = s.nSubs === expTotal && detail.every(d => d.got === d.exp) && extra.length === 0;
    if (!ok) linksOk = false;
    linkReport.push({ form: s.form, nSubs: s.nSubs, ok, detail, extra });
  }
  console.log(`partE k=${K} spots ep-=${Am}/${Bm} ep+=${Ap}/${Bp} onlyOk=${onlyOk} linksOk=${linksOk} (${Date.now() - t0}ms)`);
  for (const s of [...sM, ...sP]) console.log(`  ${s.form}(${s.nSubs}) -> ${s.successors.map(x => x[0] + ':' + x[1]).join(', ')}`);
  for (const l of linkReport) if (!l.ok) console.log(`  LINK-DIFF ${JSON.stringify(l)}`);
  return { k: K, spots: { epM: [Am, Bm], epP: [Ap, Bp] }, onlyM, onlyP, onlyOk, sM, sP, linksOk, linkReport };
}

async function main() {
  const mode = process.argv[2] || 'all';
  const result = { mode };
  const outPath = path.join(__dirname, 'inv2-results.json');
  const save = () => fs.writeFileSync(outPath, JSON.stringify(result, null, 1));
  if (mode === 'D' || mode === 'all' || mode === 'pub') {
    const ks = (process.env.INV2_KS_D || '8,9,10,11,12,13,14,15').split(',').map(Number);
    result.D = [];
    for (const k of ks) { result.D.push(partD(k)); save(); }
  }
  if (mode === 'E' || mode === 'all' || mode === 'pub') {
    const ks = (process.env.INV2_KS_E || '16,17,18,19,20,21,22').split(',').map(Number);
    result.E = [];
    for (const k of ks) { result.E.push(partE(k)); save(); }
  }
  save();
  console.log('\nwrote inv2-results.json');
}
main().catch(e => { console.error(e); process.exit(1); });
