'use strict';
// prescan18.js — s=18 (k=10) q0 rank prescan (fast lane s11, 0830z task 3)
// Windows (K2685 QG pin, all even s [PROVED]):
//   ep-: phi in (pi/37, pi/36), t = A/B in (cot(pi/36), cot(pi/37)), box_q0 = +g2+g20
//   ep+: phi in (pi/36, pi/35), t = A/B in (cot(pi/35), cot(pi/36)), box_q0 = +f20+g20 = 2Im(z^20)
// At each rational spot: full C(42,5)=850,668 subset enumeration (BigInt exact),
// classify achieved box5 values vs box_q0, identify values in the K2701 finite form
// universe (21 atoms, support<=2, coefficients {±1,±2}: 84 single-atom + 840 pair = 924 forms),
// aggregate always/conditional/never-below, and check the K2709 pre-registered
// k-ladder predictions as a pure out-of-sample 6th point:
//   achieved total 2k^2-5 = 195; ep- always-below (3k^2-11k+10)/2 = 100;
//   q0count(ep-) = 4*C(s/2,3)+2 = 4*C(9,3)+2 = 338 (new law, first pure prediction);
//   q0count(ep+) = 2; +f18+1 = +f_s+1 conditional (high-t side).
const { model_points, cipow } = require('./model.js');
const K = 10;
const NATOM = 2 * K + 1; // 21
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
// universe of support<=2 forms with coefficients in {±1,±2} (K2701 corollary):
//   single: ±1*a_i, ±2*a_i  (21*4 = 84)
//   pair (i<j): ±a_i ± a_j  (C(21,2)*4 = 840)
// total 924. form = {i, j, si, sj, single} with j === -1 for single-atom forms.
function universe() {
  const forms = [];
  for (let i = 0; i < NATOM; i++) {
    for (const s of [1, -1]) {
      forms.push({ i, j: -1, si: s, sj: 0, single: true, coef: 1 });   // ±1*a_i
      forms.push({ i, j: i, si: s, sj: s, single: true, coef: 2 });    // ±2*a_i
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
function spotScan(A, B, boxq0Form) {
  const pts = model_points(K, A, B);
  const at = atoms(A, B);
  const U = pts.map(p => p[0] - p[1]);
  const V = pts.map(p => p[0] + p[1]);
  const boxq0 = at.vals[boxq0Form.i] * BigInt(boxq0Form.si) +
    (boxq0Form.j >= 0 ? at.vals[boxq0Form.j] * BigInt(boxq0Form.sj) : 0n);
  // universe value map: value -> [{name, single}]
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
  // enumerate C(42,5) with incremental min/max (5-deep loop)
  const n = 4 * K + 2; // 42
  const counts = new Map(); // value -> subset count
  const u = U, v = V;
  for (let a = 0; a < n - 4; a++) {
    const ua0 = u[a], va0 = v[a];
    for (let b = a + 1; b < n - 3; b++) {
      const ub = u[b], vb = v[b];
      const ulo1 = ua0 < ub ? ua0 : ub, uhi1 = ua0 > ub ? ua0 : ub;
      const vlo1 = va0 < vb ? va0 : vb, vhi1 = va0 > vb ? va0 : vb;
      for (let c = b + 1; c < n - 2; c++) {
        const uc = u[c], vc = v[c];
        const ulo = ulo1 < uc ? ulo1 : uc, uhi = uhi1 > uc ? uhi1 : uc;
        const vlo = vlo1 < vc ? vlo1 : vc, vhi = vhi1 > vc ? vhi1 : vc;
        for (let d = c + 1; d < n - 1; d++) {
          const ud = u[d], vd = v[d];
          const ul2 = ulo < ud ? ulo : ud, uh2 = uhi > ud ? uhi : ud;
          const vl2 = vlo < vd ? vlo : vd, vh2 = vhi > vd ? vhi : vd;
          for (let e = d + 1; e < n; e++) {
            const ue = u[e], ve = v[e];
            const ul = ul2 < ue ? ul2 : ue, uh = uh2 > ue ? uh2 : ue;
            const vl = vl2 < ve ? vl2 : ve, vh = vh2 > ve ? vh2 : ve;
            const us = uh - ul, vs = vh - vl;
            const box = us > vs ? us : vs;
            const cnt = counts.get(box) || 0;
            counts.set(box, cnt + 1);
          }
        }
      }
    }
  }
  // classify
  let q0count = 0; const belowVals = []; let aboveEqCount = 0;
  for (const [val, cnt] of counts) {
    if (val === boxq0) q0count = cnt;
    else if (val < boxq0) belowVals.push([val, cnt]);
    else aboveEqCount++;
  }
  // identify forms
  const universeMiss = [];
  const identify = (val) => {
    const fs = vmap.get(val);
    if (!fs) { if (universeMiss.length < 8) universeMiss.push(val.toString()); return null; }
    return fs;
  };
  const belowForms = new Map(); // formName -> {val, cnt}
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
  // atom indices for K=10: names = [f2,g2,f4,g4,...,f20,g20,1]
  // g2 = idx 1, f20 = idx 18, g20 = idx 19, '1' = idx 20.
  const W = {
    epminus: { lo: cot(pi / 36), hi: cot(pi / 37), boxq0: { i: 1, j: 19, si: 1, sj: 1 } }, // +g2+g20
    epplus: { lo: cot(pi / 35), hi: cot(pi / 36), boxq0: { i: 18, j: 19, si: 1, sj: 1 } }, // +f20+g20
  };
  const out = {
    script: 'prescan18.js', k: K, s: 18,
    universeForms: NATOM * 4 + NATOM * (NATOM - 1) / 2 * 4, // 924
    subsetsPerSpot: 850668,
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
      const r = spotScan(A, B, w.boxq0);
      r.elapsedMs = Date.now() - t0;
      per.push(r);
      console.error('  spot ' + A + '/' + B + ': rank=' + r.rank + ' q0count=' + r.q0count +
        ' below=' + r.belowDistinct + ' distinct=' + r.distinctValues + ' forms=' + r.achievedFormCount +
        ' miss=' + r.universeMiss.length + ' singleAch=' + r.singleAtomAchieved + ' (' + r.elapsedMs + 'ms)');
      if (r.universeMiss.length > 0 || r.q0count === 0) out.allOK = false;
      if (r.belowFormCount !== r.belowDistinct) out.allOK = false; // value-duplication guard
      if (r.achievedFormCount !== r.distinctValues) out.allOK = false; // bijection guard
    }
    // aggregate
    const belowCount = new Map();
    for (const r of per) for (const f of r.belowForms) belowCount.set(f, (belowCount.get(f) || 0) + 1);
    const always = [...belowCount.entries()].filter(([f, c]) => c === per.length).map(([f]) => f).sort();
    const conditional = [...belowCount.entries()].filter(([f, c]) => c < per.length)
      .map(([f, c]) => ({ form: f, belowAt: c, aboveAt: per.length - c })).sort((a, b) => b.belowAt - a.belowAt);
    // crossing brackets for conditional forms: cross in (max above-t, min below-t)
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
    // achieved-set invariance (full achieved form sets, as in prescan12/K2702)
    const achSets = per.map(r => new Set(r.achievedForms));
    const achInvariant = achSets.every(s => s.size === achSets[0].size && [...s].every(f => achSets[0].has(f)));
    const achUnion = new Set(); for (const s of achSets) for (const f of s) achUnion.add(f);
    const neverBelow = [...achUnion].filter(f => !belowCount.has(f)).sort();
    const q0counts = [...new Set(per.map(r => r.q0count))];
    const distincts = [...new Set(per.map(r => r.distinctValues))];
    const achCounts = [...new Set(per.map(r => r.achievedFormCount))];
    const ranks = per.map(r => ({ t: r.t, rank: r.rank }));
    const singleAchTotal = per.reduce((s, r) => s + r.singleAtomAchieved, 0);
    // k-ladder predictions (K2709 laws, 5 points each; s=18 is the pure out-of-sample 6th point)
    const pred = {
      achievedTotal_2k2minus5: 2 * K * K - 5,               // 195
      alwaysBelowEpMinus_3k2_11k_10_2: (3 * K * K - 11 * K + 10) / 2, // 100
      q0countEpMinus_4Csm2_3p2: 4 * 84 + 2,                  // 338 = 4*C(9,3)+2
      q0countEpPlus_2: 2,
    };
    out.windows[wname] = {
      tRange: [w.lo, w.hi], boxq0: wname === 'epminus' ? '+g2+g20' : '+f20+g20',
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
        elapsedMs: r.elapsedMs,
      })),
      alwaysBelow: always, conditionalCandidates: conditionalDetails,
      neverBelowAchieved: neverBelow,
      achievedInvariant: achInvariant, achievedUnionCount: achUnion.size,
      achievedDistinctValues: distincts, achievedFormCounts: achCounts,
      q0countValues: q0counts, rankByT: ranks,
      singleAtomAchievedTotal: singleAchTotal,
      predictions: pred,
      observed: {
        achievedDistinct: distincts[0], alwaysBelow: always.length,
        conditionalCount: conditional.length,
      },
      predictionMatch: {
        achievedTotal: distincts.length === 1 && distincts[0] === pred.achievedTotal_2k2minus5,
        alwaysBelowEpMinus: wname === 'epminus' ? always.length === pred.alwaysBelowEpMinus_3k2_11k_10_2 : null,
        q0countEpMinus: wname === 'epminus' ? q0counts[0] === pred.q0countEpMinus_4Csm2_3p2 : null,
        q0countEpPlus: wname === 'epplus' ? q0counts[0] === pred.q0countEpPlus_2 : null,
        fSPlus1ConditionalEpMinus: wname === 'epminus'
          ? (conditional.some(cd => cd.form === '+f' + (2 * K - 2) + '+1') ? true : false) : null,
      },
    };
    if (!achInvariant || q0counts.length !== 1 || distincts.length !== 1 || achCounts.length !== 1) out.allOK = false;
  }
  console.log(JSON.stringify(out));
}
main();
