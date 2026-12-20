'use strict';
// prescan38.js — s=38 (k=20) q0 rank prescan (fast lane s11, 1130z task 4)
// Windows (K2685 QG pin, all even s [PROVED]):
//   ep-: t in (cot(pi/76), cot(pi/77)), box_q0 = +g2+g40
//   ep+: t in (cot(pi/75), cot(pi/76)), box_q0 = +f40+g40 = 2Im(z^40)
// At each rational spot (B<=20, reduced): full C(82,5)=27,285,336 subset
// enumeration (BigInt exact), classify achieved box5 values vs box_q0,
// identify values in the K2701 finite form universe (41 atoms, support<=2,
// coefficients {±1,±2}: 164 single-atom + 3280 pair = 3444 forms),
// aggregate always/conditional/never-below, verify the K2714 MIN-FAMILY
// (global min = exactly 4 subsets; ep+ box = g36-g40 / ep- box = f40-f36),
// and check the pre-registered k-ladder predictions (16th point,
// preregistered in the s36 session log next-resume before this run):
//   achieved total 2k^2-5 = 795; q0count(ep-) = 4*C(19,3)+2 = 3878;
//   q0count(ep+) = 2; +f38+1 = +f_s+1 conditional (high-t side, famD
//   series 24/29/30/26/33/31/33/31/33/34/39/29 -> ?);
//   ep+ conditional candidate +g38+1 (g-mirror, low-t side, famC
//   below-count series 1 (k=11) -> 7 -> 5 -> 15 -> 16 -> 20 -> 24 -> 24 -> 23 -> ?);
//   famE (f32 = f_{2K-8} at K=20): ep+ member turnover from {g30
//   (g28->g30 tracking), g8} and ep- member turnover from {g10, g28
//   (g26->g28 tracking)};
//   famE2 (f30 = f_{2K-10} at K=20): survival/turnover of the k=19
//   dual-window members ep- {g16, g18, g20} / ep+ {g12, g14, g22}
//   (tracking member g24 = g_{2K-16});
//   famE3 (f28 = f_{2K-12} at K=20) conditional-debut watch;
//   famF (-f6+gX) persistence probe (absent since k=16);
//   famG (-f8+gX) persistence probe (k=19 debut: -f8+g16, -f8+g20);
//   famA: g6 persistence probe (+g6+f34 at K=20) and core 2nd member
//   (g32+f34) no-return check; g4 ep+ below-count evolution (32/42 at k=19);
//   rank shape evolution (ep- simultaneous-cross jumps at k=19:
//   continuation? ep+ dip at k=18/19: continuation?);
//   ep- always-below: no law (series .../309/352/392/?);
//   ep+ always series .../303/342/383/?.
const { model_points, cipow } = require('./model.js');
const K = 20;
const NATOM = 2 * K + 1; // 41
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
  const n = 4 * K + 2; // 78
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
  // atom indices for K=20: names = [f2,g2,f4,g4,...,f40,g40,1]
  // g2 = idx 1, f32 = 30, g32 = 31, f34 = 32, g34 = 33, f36 = 34, g36 = 35, f38 = 36, g38 = 37, f40 = 38, g40 = 39, '1' = 40.
  const W = {
    epminus: { lo: cot(pi / 76), hi: cot(pi / 77),
      boxq0: { i: 1, j: 39, si: 1, sj: 1 },    // +g2+g40
      min: { i: 38, j: 34, si: 1, sj: -1 } },  // f40 - f36 (K2714 MIN-FAMILY ep-)
    epplus: { lo: cot(pi / 75), hi: cot(pi / 76),
      boxq0: { i: 38, j: 39, si: 1, sj: 1 },   // +f40+g40
      min: { i: 35, j: 39, si: 1, sj: -1 } },  // g36 - g40 (K2714 MIN-FAMILY ep+)
  };
  const out = {
    script: 'prescan38.js', k: K, s: 38,
    universeForms: NATOM * 4 + NATOM * (NATOM - 1) / 2 * 4, // 3444
    subsetsPerSpot: 27285336,
    windows: {}, allOK: true,
  };
  const nSpots = parseInt(process.env.NSPOTS || '16', 10);
  // WINDOWS run mode (disclosed in kit README): comma-separated window filter,
  // e.g. WINDOWS=epminus runs only the ep- window (for single-call execution
  // under shell time caps). Default runs both windows as before.
  const winFilter = (process.env.WINDOWS || 'epminus,epplus').split(',');
  for (const wname of winFilter) {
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
      achievedTotal_2k2minus5: 2 * K * K - 5,          // 795
      q0countEpMinus_4C_19_3_p2: 4 * 969 + 2,           // 3878 = 4*C(19,3)+2
      q0countEpPlus_2: 2,
      minFamily: wname === 'epminus' ? '+f40-f36 (x4)' : '+g36-g40 (x4)',
      famACore: ['+g6+f34', '+g32+f34'], // post-break probe (g32 = g_{2K-8}; finite core law k=8..15)
    };
    out.windows[wname] = {
      tRange: [w.lo, w.hi], boxq0: wname === 'epminus' ? '+g2+g40' : '+f40+g40',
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
        q0countEpMinus: wname === 'epminus' ? q0counts[0] === pred.q0countEpMinus_4C_19_3_p2 : null,
        q0countEpPlus: wname === 'epplus' ? q0counts[0] === pred.q0countEpPlus_2 : null,
        fSPlus1ConditionalEpMinus: wname === 'epminus'
          ? conditional.some(cd => cd.form === '+f38+1') : null,
        g2Kminus2Plus1ConditionalEpPlus: wname === 'epplus'
          ? conditional.some(cd => cd.form === '+g38+1') : null,
        epMinusCoreFamA: wname === 'epminus'
          ? pred.famACore.every(f => conditional.some(cd => cd.form === f)) : null, // K2718 core law
        epPlusFamENonempty: wname === 'epplus'
          ? conditional.some(cd => /^\+g\d+\+f32$/.test(cd.form)) : null, // famE (f32 = f_{2K-8} at K=20) ep+ member turnover probe
        epMinusFamFNonempty: wname === 'epminus'
          ? conditional.some(cd => /^-f6\+g\d+$/.test(cd.form)) : null, // famF persistence probe
        epPlusFamAg4: wname === 'epplus'
          ? conditional.some(cd => cd.form === '+g4+f34') : null, // famA g4 ep+ evolution probe
        epPlusFamFDual18: wname === 'epplus'
          ? conditional.some(cd => cd.form === '-f6+g18') : null, // dual-window -f6+g18 persistence (K2722 first observation)
        epMinusFamFDual18: wname === 'epminus'
          ? conditional.some(cd => cd.form === '-f6+g18') : null,
        famGWatch: conditional.some(cd => /^-f8\+g\d+$/.test(cd.form)), // famG (-f8+gX) persistence probe (k=19 debut: -f8+g16, -f8+g20)
        epPlusFamE2Nonempty: wname === 'epplus'
          ? conditional.some(cd => /^\+g\d+\+f30$/.test(cd.form)) : null, // famE2 (f30 = f_{2K-10} at K=20) survival probe (k=19 dual-window family)
        epMinusFamE2Nonempty: wname === 'epminus'
          ? conditional.some(cd => /^\+g\d+\+f30$/.test(cd.form)) : null,
        famE3Watch: conditional.some(cd => /^\+g\d+\+f28$/.test(cd.form)), // famE3 (f28 = f_{2K-12} at K=20) debut watch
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
