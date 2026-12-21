'use strict';
// prescan30.js — s=30 (k=16) q0 rank prescan (fast lane s11, 0830z task 13)
// Windows (K2685 QG pin, all even s [PROVED]):
//   ep-: t in (cot(pi/60), cot(pi/61)), box_q0 = +g2+g32
//   ep+: t in (cot(pi/59), cot(pi/60)), box_q0 = +f32+g32 = 2Im(z^32)
// At each rational spot (B<=20, reduced): full C(66,5)=8,936,928 subset
// enumeration (BigInt exact), classify achieved box5 values vs box_q0,
// identify values in the K2701 finite form universe (33 atoms, support<=2,
// coefficients {±1,±2}: 132 single-atom + 2112 pair = 2244 forms),
// aggregate always/conditional/never-below, verify the K2714 MIN-FAMILY
// (global min = exactly 4 subsets; ep+ box = g28-g32 / ep- box = f32-f28),
// and check the pre-registered k-ladder predictions (12th point,
// preregistered in the K2722 claim Notes before this run):
//   achieved total 2k^2-5 = 507; q0count(ep-) = 4*C(15,3)+2 = 1822;
//   q0count(ep+) = 2; +f30+1 = +f_s+1 conditional (high-t side, famD
//   series 24/29/30/26/33/31/33/31 -> ?);
//   ep+ conditional candidate +g30+1 (g-mirror, low-t side, famC
//   below-count series 1 (k=11) -> 7 -> 5 -> 15 -> 16 (k=15) -> ?);
//   famE (f24 = f_{2K-8} at K=16): ep+ vacancy persistence probe (k=15
//   fully vacated ep+; do new members re-enter?) and ep- member turnover
//   from {g10,g18,g12,g16,g14};
//   famF (-f6+gX) ep- member turnover (k=15 {g10,g18}) and the DUAL-WINDOW
//   conditional -f6+g18 persistence (k=15 first observation: ep- high-t
//   28/40 + ep+ low-t 7/40; does the ep+ side survive at k=16?);
//   famA g4 ep+ below-count evolution (39/40 at k=14/15) and g2 ep+ entry;
//   famA core {+g6+f26, +g24+f26} (g24 = g_{2K-8}) 9/9 probe;
//   famG (-f8+gX) first-appearance watch (famB (-f4) k=10..13 -> famF
//   (-f6) k=14.. pattern suggests -f8 could enter at k=16..17);
//   ep- always-below: no law (series 15/26/40/57/77/96/116/143/173/202/232/?);
//   ep+ always series 11/22/37/52/70/90/113/140/168/196/228/?.
const { model_points, cipow } = require('./model.js');
const K = 16;
const NATOM = 2 * K + 1; // 33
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
  const n = 4 * K + 2; // 66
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
function main() {
  const pi = Math.PI;
  const cot = (x) => 1 / Math.tan(x);
  // atom indices for K=16: names = [f2,g2,f4,g4,...,f32,g32,1]
  // g2 = idx 1, f26 = 24, g26 = 25, f28 = 26, g28 = 27, f30 = 28, g30 = 29, f32 = 30, g32 = 31, '1' = 32.
  const W = {
    epminus: { lo: cot(pi / 60), hi: cot(pi / 61),
      boxq0: { i: 1, j: 31, si: 1, sj: 1 },    // +g2+g32
      min: { i: 30, j: 26, si: 1, sj: -1 } },  // f32 - f28 (K2714 MIN-FAMILY ep-)
    epplus: { lo: cot(pi / 59), hi: cot(pi / 60),
      boxq0: { i: 30, j: 31, si: 1, sj: 1 },   // +f32+g32
      min: { i: 27, j: 31, si: 1, sj: -1 } },  // g28 - g32 (K2714 MIN-FAMILY ep+)
  };
  const out = {
    script: 'prescan30.js', k: K, s: 30,
    universeForms: NATOM * 4 + NATOM * (NATOM - 1) / 2 * 4, // 2244
    subsetsPerSpot: 8936928,
    windows: {}, allOK: true,
  };
  const nSpots = parseInt(process.env.NSPOTS || '16', 10);
  for (const wname of ['epminus', 'epplus']) {
    const w = W[wname];
    const spots = pickSpots(w.lo, w.hi, nSpots);
    console.error(wname + ' window t in (' + w.lo + ', ' + w.hi + '), spots: ' + JSON.stringify(spots));
    const per = [];
    for (const [A, B] of spots) {
      const t0 = Date.now();
      const r = spotScan(A, B, w.boxq0, w.min);
      r.elapsedMs = Date.now() - t0;
      per.push(r);
      console.error('  spot ' + A + '/' + B + ': rank=' + r.rank + ' q0count=' + r.q0count +
        ' below=' + r.belowDistinct + ' distinct=' + r.distinctValues + ' forms=' + r.achievedFormCount +
        ' miss=' + r.universeMiss.length + ' singleAch=' + r.singleAtomAchieved +
        ' min=' + r.minVal.slice(0, 12) + '… minCount=' + r.minCount + ' minForm=' + JSON.stringify(r.minFormNames) +
        ' (' + r.elapsedMs + 'ms)');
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
      achievedTotal_2k2minus5: 2 * K * K - 5,          // 507
      q0countEpMinus_4C_15_3_p2: 4 * 455 + 2,           // 1822 = 4*C(15,3)+2
      q0countEpPlus_2: 2,
      minFamily: wname === 'epminus' ? '+f32-f28 (x4)' : '+g28-g32 (x4)',
      famACore: ['+g6+f26', '+g24+f26'], // K2718 core law probe (g24 = g_{2K-8})
    };
    out.windows[wname] = {
      tRange: [w.lo, w.hi], boxq0: wname === 'epminus' ? '+g2+g32' : '+f32+g32',
      spots: spots.length,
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
        q0countEpMinus: wname === 'epminus' ? q0counts[0] === pred.q0countEpMinus_4C_15_3_p2 : null,
        q0countEpPlus: wname === 'epplus' ? q0counts[0] === pred.q0countEpPlus_2 : null,
        fSPlus1ConditionalEpMinus: wname === 'epminus'
          ? conditional.some(cd => cd.form === '+f30+1') : null,
        g2Kminus2Plus1ConditionalEpPlus: wname === 'epplus'
          ? conditional.some(cd => cd.form === '+g30+1') : null,
        epMinusCoreFamA: wname === 'epminus'
          ? pred.famACore.every(f => conditional.some(cd => cd.form === f)) : null, // K2718 core law
        epPlusFamENonempty: wname === 'epplus'
          ? conditional.some(cd => /^\+g\d+\+f24$/.test(cd.form)) : null, // famE (f24 = f_{2K-8} at K=16) ep+ vacancy probe
        epMinusFamFNonempty: wname === 'epminus'
          ? conditional.some(cd => /^-f6\+g\d+$/.test(cd.form)) : null, // famF persistence probe
        epPlusFamAg4: wname === 'epplus'
          ? conditional.some(cd => cd.form === '+g4+f26') : null, // famA g4 ep+ evolution probe
        epPlusFamFDual18: wname === 'epplus'
          ? conditional.some(cd => cd.form === '-f6+g18') : null, // dual-window -f6+g18 persistence (K2722 first observation)
        epMinusFamFDual18: wname === 'epminus'
          ? conditional.some(cd => cd.form === '-f6+g18') : null,
        famGWatch: conditional.some(cd => /^-f8\+g\d+$/.test(cd.form)), // famG (-f8+gX) first-appearance watch
        minFamilyAllSpots: minCounts.length === 1 && minCounts[0] === 4 &&
          per.every(r => r.minEqFormula && r.minFormUnique),
      },
    };
    if (!achInvariant || q0counts.length !== 1 || distincts.length !== 1 || achCounts.length !== 1) out.allOK = false;
    if (minCounts.length !== 1 || minCounts[0] !== 4) out.allOK = false;
  }
  console.log(JSON.stringify(out));
}
main();
