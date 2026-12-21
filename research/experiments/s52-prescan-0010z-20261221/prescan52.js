'use strict';
// prescan52.js — s=52 (k=26) q0 rank prescan (fast lane s11, 0010z resume of the 1815z claim)
// Windows (K2685 QG pin, all even s [PROVED]):
//   ep-: t in (cot(pi/100), cot(pi/101)), box_q0 = +g2+g52
//   ep+: t in (cot(pi/99), cot(pi/100)), box_q0 = +f52+g52 = 2Im(z^52)
// At each rational spot (B<=20, reduced): full C(106,5)=101,340,876 subset
// enumeration (BigInt exact), classify achieved box5 values vs box_q0,
// identify values in the K2701 finite form universe (53 atoms, support<=2,
// coefficients {±1,±2}: 212 single-atom + 5512 pair = 5724 forms),
// aggregate always/conditional/never-below, verify the K2714 MIN-FAMILY
// (global min = exactly 4 subsets; ep- box = f52-f48 / ep+ box = g48-g52),
// and check the pre-registered k-ladder predictions (22nd point):
//   (a) 1815z claim 8342627c (subset-enumeration lane; predictions unchanged
//       by the 0010z takeover — kit was never published before this session);
//   (b) K2728 FAMDEBUT atlas k=26 row (atom-level classification lane,
//       preregistered 12:10Z, method fully independent). Core predictions:
//   achieved total 2k^2-5 = 1347; q0count(ep-) = 4*C(25,3)+2 = 9202;
//   q0count(ep+) = 2; MIN-FAMILY ep- = -f48+f52 / ep+ = +g48-g52 (x4);
//   always-below 22nd point: ep- 752 / ep+ 747 (jump +59/+61 vs k=25
//   +60/+58 — first deceleration-vs-acceleration divergence candidate);
//   famD +f50+1 (ep-, 33/39); famC +g50+1 (ep+, 30/41 NONMONO valley,
//   4th consecutive non-monotone);
//   famE (f44 = f_{2K-8} at K=26): ep- {+g8+f44 17/39, +g42+f44 16/39},
//     ep+ empty;
//   famE2 (f42 = f_{2K-10} at K=26): ep- {+g12+f42 16/39, +g38+f42 7/39},
//     ep+ {+g10+f42 33/41} — 2nd consecutive;
//   famE3 (f40 = f_{2K-12} at K=26): ep- FOUR forms {+g16+f40 33/39,
//     +g34+f40 33/39, +g18+f40 11/39, +g32+f40 4/39} (expanded from 3 at
//     k=25), ep+ empty;
//   famF (-f6+gX): ep- ABSENT (first famF ep- absence candidate in the
//     ladder); famG (-f8+gX): ABSENT in both windows (2nd consecutive);
//   famH (-f10+gX): COMEBACK in both windows (ep- {-f10+g16 27/39,
//     -f10+g34 17/39}, ep+ {-f10+g34 13/41 NONMONO});
//   famA: g4 ep+ (+g4+f46 25/41, series f38->f40->f42->f44->f46); g6 no-return;
//   single-atom law (K2736 RUNG-WITNESS, universal): ep- {+2g_2r r<=25,
//   +2f52}, ep+ {+2g_2r r<=24, +2f50, +2f52}, n=26, +2f52 always achieved.
// Execution modes (disclosed in kit README; identical to K2730/K2735/K2739/K2740 kits):
//   SPOTSLICE=a:b with SPOTJSONL=file (append-only per-spot JSONL),
//   MERGE=1 SPOTJSONL=f1[,f2...] (publication path), WINDOWS filter,
//   default in-window aggregation (compatibility, not used for output).
const fs = require('fs');
const { model_points, cipow } = require('./model.js');
const K = 26;
const NATOM = 2 * K + 1; // 53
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
  const n = 4 * K + 2; // 106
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
    achievedTotal_2k2minus5: 2 * K * K - 5,          // 1347
    q0countEpMinus_4C_25_3_p2: 4 * 2300 + 2,           // 9202 = 4*C(25,3)+2
    q0countEpPlus_2: 2,
    minFamily: wname === 'epminus' ? '+f52-f48 (x4)' : '+g48-g52 (x4)',
    famACore: ['+g6+f46', '+g44+f46'], // watch only: g6 promoted to always at k=20, no-return check
  };
  const winObj = {
    tRange: [w.lo, w.hi], boxq0: wname === 'epminus' ? '+g2+g52' : '+f52+g52',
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
      q0countEpMinus: wname === 'epminus' ? q0counts[0] === pred.q0countEpMinus_4C_25_3_p2 : null,
      q0countEpPlus: wname === 'epplus' ? q0counts[0] === pred.q0countEpPlus_2 : null,
      fSPlus1ConditionalEpMinus: wname === 'epminus'
        ? conditional.some(cd => cd.form === '+f50+1') : null, // famD (+f_s+1, s=52) high-t (atlas k=26: 33/39)
      g2Kminus2Plus1ConditionalEpPlus: wname === 'epplus'
        ? conditional.some(cd => cd.form === '+g50+1') : null, // famC (+g_s+1) valley (atlas k=26: 30/41 NONMONO, 4th consecutive)
      epMinusCoreFamA: wname === 'epminus'
        ? pred.famACore.every(f => conditional.some(cd => cd.form === f)) : null, // watch: expected false (g6 always since k=20)
      epPlusFamE2Nonempty42: wname === 'epplus'
        ? conditional.some(cd => /^\+g\d+\+f42$/.test(cd.form)) : null, // famE2 (f42 = f_{2K-10} at K=26) ep+ (atlas k=26: +g10+f42 33/41 — 2nd consecutive)
      epMinusFamE2Nonempty42: wname === 'epminus'
        ? conditional.some(cd => /^\+g\d+\+f42$/.test(cd.form)) : null, // atlas k=26: +g12+f42 16/39, +g38+f42 7/39
      epMinusFamFNonempty: wname === 'epminus'
        ? conditional.some(cd => /^-f6\+g\d+$/.test(cd.form)) : null, // famF ep- (atlas k=26: ABSENT — first famF ep- absence candidate in the ladder)
      epPlusFamFDual42: wname === 'epplus'
        ? conditional.some(cd => cd.form === '-f6+g42') : null, // dual-window -f6+g42 (g_{2K-10} at K=26; expected false — famF ep+ extinct since k=23)
      epMinusFamFDual42: wname === 'epminus'
        ? conditional.some(cd => cd.form === '-f6+g42') : null,
      epPlusFamAg4: wname === 'epplus'
        ? conditional.some(cd => cd.form === '+g4+f46') : null, // famA g4 ep+ (atlas k=26: +g4+f46 25/41, series f38->f40->f42->f44->f46)
      famGWatch: conditional.some(cd => /^-f8\+g\d+$/.test(cd.form)), // famG (atlas k=26: ABSENT in both windows — 2nd consecutive ep- famG absence)
      epMinusFamHf10: wname === 'epminus'
        ? conditional.some(cd => /^-f10\+g\d+$/.test(cd.form)) : null, // famH (-f10+gX) ep- (atlas k=26: COMEBACK {-f10+g16 27/39, -f10+g34 17/39})
      epPlusFamHf10: wname === 'epplus'
        ? conditional.some(cd => /^-f10\+g\d+$/.test(cd.form)) : null, // famH ep+ (atlas k=26: COMEBACK -f10+g34 13/41 NONMONO)
      epPlusFamENonempty44: wname === 'epplus'
        ? conditional.some(cd => /^\+g\d+\+f44$/.test(cd.form)) : null, // famE (f44 = f_{2K-8} at K=26) ep+ (atlas k=26: empty)
      epMinusFamENonempty44: wname === 'epminus'
        ? conditional.some(cd => /^\+g\d+\+f44$/.test(cd.form)) : null, // famE ep- (atlas k=26: +g8+f44 17/39, +g42+f44 16/39)
      famE3Watch: conditional.some(cd => /^\+g\d+\+f40$/.test(cd.form)), // famE3 (f40 = f_{2K-12} at K=26): ep- 4 forms + ep+ 0 (atlas)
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
  // atom indices for K=26: names = [f2,g2,f4,g4,...,f52,g52,1]
  // g2 = idx 1, f40 = 38, g40 = 39, f42 = 40, g42 = 41, f44 = 42, g44 = 43, f46 = 44, g46 = 45, f48 = 46, g48 = 47, f50 = 48, g50 = 49, f52 = 50, g52 = 51, '1' = 52.
  const W = {
    epminus: { lo: cot(pi / 100), hi: cot(pi / 101),
      boxq0: { i: 1, j: 51, si: 1, sj: 1 },    // +g2+g52
      min: { i: 50, j: 46, si: 1, sj: -1 } },  // f52 - f48 (K2714 MIN-FAMILY ep-)
    epplus: { lo: cot(pi / 99), hi: cot(pi / 100),
      boxq0: { i: 50, j: 51, si: 1, sj: 1 },   // +f52+g52
      min: { i: 47, j: 51, si: 1, sj: -1 } },  // g48 - g52 (K2714 MIN-FAMILY ep+)
  };
  const base = {
    script: 'prescan52.js', k: K, s: 52,
    universeForms: NATOM * 4 + NATOM * (NATOM - 1) / 2 * 4, // 5724
    subsetsPerSpot: 101340876,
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
