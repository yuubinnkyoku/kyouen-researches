'use strict';
// prescan48.js — s=48 (k=24) q0 rank prescan (fast lane s11, 1625z)
// Windows (K2685 QG pin, all even s [PROVED]):
//   ep-: t in (cot(pi/92), cot(pi/93)), box_q0 = +g2+g48
//   ep+: t in (cot(pi/91), cot(pi/92)), box_q0 = +f48+g48 = 2Im(z^48)
// At each rational spot (B<=20, reduced): full C(98,5)=67,910,864 subset
// enumeration (BigInt exact), classify achieved box5 values vs box_q0,
// identify values in the K2701 finite form universe (49 atoms, support<=2,
// coefficients {±1,±2}: 196 single-atom + 4704 pair = 4900 forms),
// aggregate always/conditional/never-below, verify the K2714 MIN-FAMILY
// (global min = exactly 4 subsets; ep- box = f48-f44 / ep+ box = g44-g48),
// and check the pre-registered k-ladder predictions (20th point):
//   (a) s42 session log next-resume (K2735, subset-enumeration lane);
//   (b) K2728 FAMDEBUT atlas k=24 row (atom-level classification lane,
//       preregistered 12:10Z, method fully independent). Core predictions:
//   achieved total 2k^2-5 = 1147; q0count(ep-) = 4*C(23,3)+2 = 7086;
//   q0count(ep+) = 2; MIN-FAMILY ep- = -f44+f48 / ep+ = +g44-g48 (x4);
//   always-below 20th point: ep- 633 / ep+ 628 (jump +53/+54 vs k=23
//   +50/+50 — first acceleration candidate);
//   famD +f46+1 (ep-, 36/42); famC +g46+1 (ep+, 22/35 NONMONO valley,
//   2nd consecutive non-monotone);
//   famE (f40 = f_{2K-8} at K=24): ep- {+g8+f40 28/42, +g38+f40 21/42},
//     ep+ empty (4th consecutive hollow);
//   famE2 (f38 = f_{2K-10} at K=24): ep- {+g12+f38 27/42, +g34+f38 23/42},
//     ep+ empty;
//   famE3 (f36 = f_{2K-12} at K=24): ep- SIX forms {+g18+f36 35/42,
//     +g20+f36 20/42, +g22+f36 12/42, +g24+f36 12/42, +g26+f36 18/42,
//     +g28+f36 35/42} (k=23 had 3 — big expansion), ep+ {+g16+f36 28/35}
//     (shrunk from 2 at k=23);
//   famF (-f6+gX): ep- -f6+g8 12/42; ep+ EMPTY (k=23 -f10+g24 was the
//     last ep+ member — famF/famH ep+ extinction candidate);
//   famG (-f8+gX): ep- -f8+g12 11/42; ep+ empty (2nd consecutive hollow);
//   famH (-f10+gX, new probe): ep- {-f10+g18 26/42, -f10+g28 20/42};
//   famA: g4 ep+ (+g4+f42 28/35, series f38->f40->f42); g6 no-return;
//   single-atom law (K2736 RUNG-WITNESS, universal): ep- {+2g_2r r<=23,
//   +2f48}, ep+ {+2g_2r r<=22, +2f48, +2f46}, n=24, +2f48 always achieved.
// Execution modes (disclosed in kit README; identical to K2730/K2735 kits):
//   SPOTSLICE=a:b with SPOTJSONL=file (append-only per-spot JSONL),
//   MERGE=1 SPOTJSONL=f1[,f2...] (publication path), WINDOWS filter,
//   default in-window aggregation (compatibility, not used for output).
const fs = require('fs');
const { model_points, cipow } = require('./model.js');
const K = 24;
const NATOM = 2 * K + 1; // 49
function atoms(A, B) {
  const N = BigInt(A * A + B * B);
  const names = [], vals = [];
  for (let r = 1; r <= K; r++) {
    const [re, im] = cipow([BigInt(A), BigInt(B)], 2 * r);
    let np = 1n; for (let i = 0; i < K - r; i++) np *= N;
    names.push('f' + (2 * r)); vals.push(np * (im - re));
    names.push('g' + (2 * r)); vals.push(np * (im + re));
  }
  let nk = 1n; for (let i = 0; i < K; i++) nk *= N;
  names.push('1'); vals.push(nk);
  return { names, vals };
}
function universe() {
  const forms = [];
  for (let i = 0; i < NATOM; i++) {
    for (const s of [1, -1]) {
      forms.push({ i, j: -1, si: s, sj: 0, single: true, coef: 1 });
      forms.push({ i, j: i, si: s, sj: s, single: true, coef: 2 });
    }
  }
  for (let i = 0; i < NATOM; i++) for (let j = i + 1; j < NATOM; j++) {
    for (const [si, sj] of [[1, 1], [1, -1], [-1, 1], [-1, -1]])
      forms.push({ i, j, si, sj, single: false, coef: 0 });
  }
  return forms;
}
function formName(f, names) {
  if (f.single && f.coef === 1) return (f.si > 0 ? '+' : '-') + names[f.i];
  if (f.single && f.coef === 2) return (f.si > 0 ? '+' : '-') + '2' + names[f.i];
  return (f.si > 0 ? '+' : '-') + names[f.i] + (f.sj > 0 ? '+' : '-') + names[f.j];
}
function spotScan(A, B, boxq0Form, minForm) {
  const pts = model_points(K, A, B);
  const at = atoms(A, B);
  const U = pts.map(p => p[0] - p[1]);
  const V = pts.map(p => p[0] + p[1]);
  const boxq0 = at.vals[boxq0Form.i] * BigInt(boxq0Form.si) +
    (boxq0Form.j >= 0 ? at.vals[boxq0Form.j] * BigInt(boxq0Form.sj) : 0n);
  const minFormula = at.vals[minForm.i] * BigInt(minForm.si) +
    at.vals[minForm.j] * BigInt(minForm.sj);
  const forms = universe();
  const vmap = new Map();
  for (const f of forms) {
    const val = at.vals[f.i] * BigInt(f.si) +
      (f.j >= 0 && f.j !== f.i ? at.vals[f.j] * BigInt(f.sj) :
        (f.j === f.i ? at.vals[f.i] * BigInt(f.sj) : 0n));
    const nm = formName(f, at.names);
    if (!vmap.has(val)) vmap.set(val, []);
    vmap.get(val).push({ nm, single: f.single });
  }
  const n = 4 * K + 2; // 98
  const counts = new Map();
  const u = U, v = V;
  for (let a = 0; a < n - 4; a++) { const ua0 = u[a], va0 = v[a];
    for (let b = a + 1; b < n - 3; b++) { const ub = u[b], vb = v[b];
      const ulo1 = ua0 < ub ? ua0 : ub, uhi1 = ua0 > ub ? ua0 : ub;
      const vlo1 = va0 < vb ? va0 : vb, vhi1 = va0 > vb ? va0 : vb;
      for (let c = b + 1; c < n - 2; c++) { const uc = u[c], vc = v[c];
        const ulo = ulo1 < uc ? ulo1 : uc, uhi = uhi1 > uc ? uhi1 : uc;
        const vlo = vlo1 < vc ? vlo1 : vc, vhi = vhi1 > vc ? vhi1 : vc;
        for (let d = c + 1; d < n - 1; d++) { const ud = u[d], vd = v[d];
          const ul2 = ulo < ud ? ulo : ud, uh2 = uhi > ud ? uhi : ud;
          const vl2 = vlo < vd ? vlo : vd, vh2 = vhi > vd ? vhi : vd;
          for (let e = d + 1; e < n; e++) { const ue = u[e], ve = v[e];
            const ul = ul2 < ue ? ul2 : ue, uh = uh2 > ue ? uh2 : ue;
            const vl = vl2 < ve ? vl2 : ve, vh = vh2 > ve ? vh2 : ve;
            const us = uh - ul, vs = vh - vl;
            const box = us > vs ? us : vs;
            const cnt = counts.get(box) || 0;
            counts.set(box, cnt + 1);
          } } } } }
  let q0count = 0; const belowVals = []; let aboveEqCount = 0;
  let minVal = null, minCount = 0;
  for (const [val, cnt] of counts) {
    if (val === boxq0) q0count = cnt;
    else if (val < boxq0) belowVals.push([val, cnt]);
    else aboveEqCount++;
    if (minVal === null || val < minVal) { minVal = val; minCount = cnt; }
  }
  const universeMiss = [];
  const identify = (val) => {
    const fs = vmap.get(val);
    if (!fs) { if (universeMiss.length < 8) universeMiss.push(val.toString()); return null; }
    return fs;
  };
  const belowForms = new Map();
  let belowIdentUnique = true;
  for (const [val, cnt] of belowVals) {
    const fs = identify(val);
    if (!fs) { belowIdentUnique = false; continue; }
    if (fs.length !== 1) belowIdentUnique = false;
    for (const { nm } of fs) if (!belowForms.has(nm)) belowForms.set(nm, { val: val.toString(), cnt });
  }
  const achievedForms = new Set();
  let achievedIdentUnique = true, singleAtomAchieved = 0;
  const singleIdents = [];
  for (const val of counts.keys()) {
    const fs = vmap.get(val);
    if (!fs) { if (universeMiss.length < 8) universeMiss.push(val.toString()); achievedIdentUnique = false; continue; }
    if (fs.length !== 1) achievedIdentUnique = false;
    for (const { nm, single } of fs) {
      achievedForms.add(nm);
      if (single) { singleAtomAchieved++; if (singleIdents.length < 8) singleIdents.push(nm); }
    }
  }
  const minFs = vmap.get(minVal);
  const minFormNames = minFs ? minFs.map(x => x.nm) : null;
  return {
    A, B, t: A / B,
    q0count, distinctValues: counts.size, aboveEq: aboveEqCount,
    belowDistinct: belowVals.length, rank: belowVals.length + 1,
    belowFormCount: belowForms.size,
    belowIdentUnique, achievedIdentUnique,
    achievedFormCount: achievedForms.size,
    achievedForms: [...achievedForms].sort(),
    belowForms: [...belowForms.keys()].sort(),
    universeMiss, singleAtomAchieved, singleIdents,
    minVal: minVal.toString(), minCount,
    minEqFormula: minVal === minFormula,
    minFormNames, minFormUnique: minFs !== undefined && minFs.length === 1,
  };
}
function pickSpots(lo, hi, maxSpots) {
  const spots = [];
  for (let B = 1; B <= 20; B++) {
    for (let A = Math.floor(lo * B) + 1; A <= Math.ceil(hi * B) - 1; A++) {
      const t = A / B;
      if (t <= lo + 1e-9 || t >= hi - 1e-9) continue;
      let g = A, h = B; while (h) { const t2 = g % h; g = h; h = t2; }
      if (g !== 1) continue;
      spots.push([A, B]);
    }
  }
  spots.sort((p, q) => p[0] / p[1] - q[0] / q[1]);
  if (spots.length <= maxSpots) return spots;
  const out = [];
  for (let i = 0; i < maxSpots; i++) out.push(spots[Math.round(i * (spots.length - 1) / (maxSpots - 1))]);
  return out;
}
function aggregateWindow(wname, w, per, out) {
  for (const r of per) {
    if (r.universeMiss.length > 0 || r.q0count === 0) out.allOK = false;
    if (r.belowFormCount !== r.belowDistinct) out.allOK = false;
    if (r.achievedFormCount !== r.distinctValues) out.allOK = false;
    if (r.minCount !== 4 || !r.minEqFormula || !r.minFormUnique) out.allOK = false; // MIN-FAMILY guard
  }
  const belowCount = new Map();
  for (const r of per) for (const f of r.belowForms) belowCount.set(f, (belowCount.get(f) || 0) + 1);
  const always = [...belowCount.entries()].filter(([f, c]) => c === per.length).map(([f]) => f).sort();
  const conditional = [...belowCount.entries()].filter(([f, c]) => c < per.length)
    .map(([f, c]) => ({ form: f, belowAt: c, aboveAt: per.length - c })).sort((a, b) => b.belowAt - a.belowAt);
  const conditionalDetails = conditional.map(cd => {
    const belowTs = [], aboveTs = [];
    for (const r of per) {
      if (r.belowForms.includes(cd.form)) belowTs.push(r.t); else aboveTs.push(r.t);
    }
    belowTs.sort((a, b) => a - b); aboveTs.sort((a, b) => a - b);
    return {
      form: cd.form, belowAt: cd.belowAt, aboveAt: cd.aboveAt,
      minBelowT: belowTs[0], maxAboveT: aboveTs[aboveTs.length - 1],
      bracket: [aboveTs[aboveTs.length - 1], belowTs[0]],
      monotoneBelow: aboveTs.length === 0 || aboveTs[aboveTs.length - 1] < belowTs[0],
    };
  });
  const achSets = per.map(r => new Set(r.achievedForms));
  const achInvariant = achSets.every(s => s.size === achSets[0].size && [...s].every(f => achSets[0].has(f)));
  const achUnion = new Set(); for (const s of achSets) for (const f of s) achUnion.add(f);
  const neverBelow = [...achUnion].filter(f => !belowCount.has(f)).sort();
  const q0counts = [...new Set(per.map(r => r.q0count))];
  const distincts = [...new Set(per.map(r => r.distinctValues))];
  const achCounts = [...new Set(per.map(r => r.achievedFormCount))];
  const ranks = per.map(r => ({ t: r.t, rank: r.rank }));
  const minCounts = [...new Set(per.map(r => r.minCount))];
  const minForms = [...new Set(per.map(r => r.minFormNames ? r.minFormNames[0] : null))];
  const singleAchTotal = per.reduce((s, r) => s + r.singleAtomAchieved, 0);
  const pred = {
    achievedTotal_2k2minus5: 2 * K * K - 5,          // 963
    q0countEpMinus_4C_23_3_p2: 4 * 1771 + 2,           // 7086 = 4*C(23,3)+2
    q0countEpPlus_2: 2,
    minFamily: wname === 'epminus' ? '+f48-f44 (x4)' : '+g44-g48 (x4)',
    famACore: ['+g6+f42', '+g40+f42'], // watch only: g6 promoted to always at k=20, no-return check
  };
  const winObj = {
    tRange: [w.lo, w.hi], boxq0: wname === 'epminus' ? '+g2+g48' : '+f48+g48',
    spots: per.length,
    perSpot: per.map(r => ({
      A: r.A, B: r.B, t: r.t, rank: r.rank, q0count: r.q0count,
      distinctValues: r.distinctValues, aboveEq: r.aboveEq,
      belowDistinct: r.belowDistinct, belowFormCount: r.belowFormCount,
      achievedFormCount: r.achievedFormCount,
      belowIdentUnique: r.belowIdentUnique, achievedIdentUnique: r.achievedIdentUnique,
      universeMissCount: r.universeMiss.length, universeMissSample: r.universeMiss,
      singleAtomAchieved: r.singleAtomAchieved, singleIdents: r.singleIdents,
      belowForms: r.belowForms,
      minVal: r.minVal, minCount: r.minCount, minEqFormula: r.minEqFormula,
      minFormNames: r.minFormNames, minFormUnique: r.minFormUnique,
      elapsedMs: r.elapsedMs,
    })),
    alwaysBelow: always, conditionalCandidates: conditionalDetails,
    neverBelowAchieved: neverBelow,
    achievedInvariant: achInvariant, achievedUnionCount: achUnion.size,
    achievedDistinctValues: distincts, achievedFormCounts: achCounts,
    q0countValues: q0counts, rankByT: ranks,
    minCounts: minCounts, minForms: minForms,
    singleAtomAchievedTotal: singleAchTotal,
    predictions: pred,
    observed: {
      achievedDistinct: distincts[0], alwaysBelow: always.length,
      conditionalCount: conditional.length,
    },
    predictionMatch: {
      achievedTotal: distincts.length === 1 && distincts[0] === pred.achievedTotal_2k2minus5,
      q0countEpMinus: wname === 'epminus' ? q0counts[0] === pred.q0countEpMinus_4C_23_3_p2 : null,
      q0countEpPlus: wname === 'epplus' ? q0counts[0] === pred.q0countEpPlus_2 : null,
      fSPlus1ConditionalEpMinus: wname === 'epminus'
        ? conditional.some(cd => cd.form === '+f46+1') : null, // famD (+f_s+1, s=48) high-t (atlas k=24: 36/42)
      g2Kminus2Plus1ConditionalEpPlus: wname === 'epplus'
        ? conditional.some(cd => cd.form === '+g46+1') : null, // famC (+g_s+1) valley (atlas k=24: 22/35 NONMONO, 2nd consecutive)
      epMinusCoreFamA: wname === 'epminus'
        ? pred.famACore.every(f => conditional.some(cd => cd.form === f)) : null, // watch: expected false (g6 always since k=20)
      epPlusFamENonempty: wname === 'epplus'
        ? conditional.some(cd => /^\+g\d+\+f40$/.test(cd.form)) : null, // famE (f40 = f_{2K-8} at K=24) ep+ comeback probe (4th consecutive hollow candidate, atlas: empty)
      epMinusFamENonempty: wname === 'epminus'
        ? conditional.some(cd => /^\+g\d+\+f40$/.test(cd.form)) : null, // atlas k=24: +g8+f40 28/42, +g38+f40 21/42
      epMinusFamFNonempty: wname === 'epminus'
        ? conditional.some(cd => /^-f6\+g\d+$/.test(cd.form)) : null, // famF ep- (atlas k=24: -f6+g8 12/42)
      epPlusFamFDual38: wname === 'epplus'
        ? conditional.some(cd => cd.form === '-f6+g38') : null, // dual-window -f6+g38 (g_{2K-10} at K=24; expected false — famF ep+ extinct since k=23)
      epMinusFamFDual38: wname === 'epminus'
        ? conditional.some(cd => cd.form === '-f6+g38') : null,
      epPlusFamAg4: wname === 'epplus'
        ? conditional.some(cd => cd.form === '+g4+f42') : null, // famA g4 ep+ (atlas k=24: +g4+f42 28/35, series f38->f40->f42)
      famGWatch: conditional.some(cd => /^-f8\+g\d+$/.test(cd.form)), // famG ep- (atlas k=24: -f8+g12 11/42); ep+ 2nd consecutive hollow
      epMinusFamHf10: wname === 'epminus'
        ? conditional.some(cd => /^-f10\+g\d+$/.test(cd.form)) : null, // famH (-f10+gX) ep- (atlas k=24: -f10+g18 26/42, -f10+g28 20/42)
      epPlusFamHf10: wname === 'epplus'
        ? conditional.some(cd => /^-f10\+g\d+$/.test(cd.form)) : null, // famH ep+ (atlas k=24: empty; k=23 -f10+g24 2/41 was the last ep+ member)
      epPlusFamE2Nonempty: wname === 'epplus'
        ? conditional.some(cd => /^\+g\d+\+f38$/.test(cd.form)) : null, // famE2 (f38 = f_{2K-10} at K=24) ep+ (atlas: empty)
      epMinusFamE2Nonempty: wname === 'epminus'
        ? conditional.some(cd => /^\+g\d+\+f38$/.test(cd.form)) : null, // famE2 ep- (atlas k=24: +g12+f38 27/42, +g34+f38 23/42)
      famE3Watch: conditional.some(cd => /^\+g\d+\+f36$/.test(cd.form)), // famE3 (f36 = f_{2K-12} at K=24): ep- 6-form expansion + ep+ 1 form (atlas)
      minFamilyAllSpots: minCounts.length === 1 && minCounts[0] === 4 &&
        per.every(r => r.minEqFormula && r.minFormUnique),
    },
  };
  if (!achInvariant || q0counts.length !== 1 || distincts.length !== 1 || achCounts.length !== 1) out.allOK = false;
  if (minCounts.length !== 1 || minCounts[0] !== 4) out.allOK = false;
  return winObj;
}
function main() {
  const pi = Math.PI;
  const cot = (x) => 1 / Math.tan(x);
  // atom indices for K=24: names = [f2,g2,f4,g4,...,f48,g48,1]
  // g2 = idx 1, f36 = 34, g36 = 35, f38 = 36, g38 = 37, f40 = 38, g40 = 39, f42 = 40, g42 = 41, f44 = 42, g44 = 43, f46 = 44, g46 = 45, f48 = 46, g48 = 47, '1' = 48.
  const W = {
    epminus: { lo: cot(pi / 92), hi: cot(pi / 93),
      boxq0: { i: 1, j: 47, si: 1, sj: 1 },    // +g2+g48
      min: { i: 46, j: 42, si: 1, sj: -1 } },  // f48 - f44 (K2714 MIN-FAMILY ep-)
    epplus: { lo: cot(pi / 91), hi: cot(pi / 92),
      boxq0: { i: 46, j: 47, si: 1, sj: 1 },   // +f48+g48
      min: { i: 43, j: 47, si: 1, sj: -1 } },  // g44 - g48 (K2714 MIN-FAMILY ep+)
  };
  const base = {
    script: 'prescan48.js', k: K, s: 48,
    universeForms: NATOM * 4 + NATOM * (NATOM - 1) / 2 * 4, // 4900
    subsetsPerSpot: 67910864,
  };
  if (process.env.MERGE) {
    const files = (process.env.SPOTJSONL || '').split(',').filter(x => x);
    const byWin = { epminus: [], epplus: [] };
    const seen = new Set();
    for (const fp of files) {
      for (const line of fs.readFileSync(fp, 'utf8').split('\n')) {
        if (!line.trim()) continue;
        const r = JSON.parse(line);
        const key = r.window + ':' + r.A + '/' + r.B;
        if (seen.has(key)) continue; // duplicate-spot guard (slice rerun safety)
        seen.add(key);
        byWin[r.window].push(r);
      }
    }
    const out = Object.assign({ windows: {}, allOK: true }, base);
    for (const wname of ['epminus', 'epplus']) {
      const per = byWin[wname].sort((a, b) => a.t - b.t);
      out.windows[wname] = aggregateWindow(wname, W[wname], per, out);
    }
    console.log(JSON.stringify(out));
    return;
  }
  const nSpots = parseInt(process.env.NSPOTS || '999', 10);
  const winFilter = (process.env.WINDOWS || 'epminus,epplus').split(',');
  const slice = process.env.SPOTSLICE || null; // "a:b" -> spots[a:b]
  const jsonl = process.env.SPOTJSONL || null;
  for (const wname of winFilter) {
    const w = W[wname];
    const spots = pickSpots(w.lo, w.hi, nSpots);
    const sel = slice ? spots.slice(parseInt(slice.split(':')[0], 10), parseInt(slice.split(':')[1], 10)) : spots;
    console.error(wname + ' window t in (' + w.lo + ', ' + w.hi + '), total spots: ' + spots.length + ', running: ' + sel.length);
    if (slice && !jsonl) throw new Error('SPOTSLICE requires SPOTJSONL');
    const per = [];
    for (const [A, B] of sel) {
      const t0 = Date.now();
      const r = spotScan(A, B, w.boxq0, w.min);
      r.elapsedMs = Date.now() - t0;
      per.push(r);
      if (jsonl) fs.appendFileSync(jsonl, JSON.stringify(Object.assign({ window: wname }, r)) + '\n');
      console.error('  spot ' + A + '/' + B + ': rank=' + r.rank + ' q0count=' + r.q0count +
        ' below=' + r.belowDistinct + ' distinct=' + r.distinctValues + ' forms=' + r.achievedFormCount +
        ' miss=' + r.universeMiss.length + ' singleAch=' + r.singleAtomAchieved +
        ' min=' + r.minVal.slice(0, 12) + '… minCount=' + r.minCount + ' minForm=' + JSON.stringify(r.minFormNames) +
        ' (' + r.elapsedMs + 'ms)');
    }
    if (!slice) {
      const out = Object.assign({ windows: {}, allOK: true }, base);
      out.windows[wname] = aggregateWindow(wname, w, per, out);
      console.log(JSON.stringify(out));
    } else {
      console.log(JSON.stringify({ chunk: { window: wname, slice: slice, ran: per.length, totalSpots: spots.length } }));
    }
  }
}
main();
