'use strict';
// prescan22.js — s=22 (k=12) q0 rank prescan (fast lane s11, 0930z task 1)
// v2: fixes v1 side-matching bug ('epplus' vs 'ep+' made every spot use the
//     ep- pin). v1's ep- window results were correct; v1's "ep+" scan actually
//     measured achievers of the ep- pin g2+g24 across the ep+ window and
//     observed a constant 480 = 4*C(10,3) (surviving K2712 below-window family)
//     at all 42 spots — v2 turns that accident into a deliberate measurement.
// Windows (K2685 QG pin, all even s [PROVED]):
//   ep-: t in (cot(pi/44), cot(pi/45)), box_q0 = +g2+g24
//   ep+: t in (cot(pi/43), cot(pi/44)), box_q0 = +f24+g24 = 2Im(z^24)
// Preregistered predictions (K2715 log "次の課題 1", on main before this run):
//   q0count(ep-) = 4*C(11,3)+2 = 662 ; q0count(ep+) = 2
//   achieved distinct = 2k^2-5 = 283 ; S+- = {0,2,4,47,49}/{1,3,5,46,48}
//   MIN-FAMILY ep+ = g20-g24 / ep- = f24-f20, minCount 4, rigid indices
//   ep- conditional +f22+1 (high-t side)
// Extra structural checks:
//   (a) K2712 q0-STRUCT out-of-sample at k=12: ep- achievers decompose
//       poleBoth 0, per-pole 2*C(10,2)+1 = 91, poleNone 4*C(10,3) = 480 in
//       groups of exactly 4 by rung multiset; index tuples spot-invariant.
//   (b) cross-window pin counts: at ep+ spots the ep- pin g2+g24 is achieved
//       by exactly 480 subsets (v1 observation) with the surviving family
//       structure ({1,a,b,c,K} groups x4 + poleOne type D/E); at ep- spots
//       the ep+ pin f24+g24 achiever count is measured.
// Per spot: full C(50,5) = 2,118,760 BigInt enumeration; below values
// identified in the K2701 finite universe (25 atoms, support<=2, coef {1,2}).
const { model_points, cipow } = require('./model.js');
const K = 12;
const NATOM = 2 * K + 1; // 25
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
function rungOf(idx) { return idx < 2 ? 0 : Math.floor((idx + 2) / 4); }
function classifySubs(subs) {
  const recs = [];
  for (const ix of subs) {
    const poles = ix.filter(i => i < 2);
    const rungs = ix.filter(i => i >= 2).map(rungOf).sort((a, b) => a - b);
    recs.push({ key: ix.join(','), poleCount: poles.length, poleIdx: poles.length === 1 ? poles[0] : -1, rungs });
  }
  return recs;
}
function groupStats(subs) {
  const recs = classifySubs(subs);
  const poleBoth = recs.filter(r => r.poleCount === 2).length;
  const pp = [0, 0];
  const poleOneKeys = new Set(), poleNoneGroups = new Map();
  for (const r of recs) {
    if (r.poleCount === 1) { pp[r.poleIdx]++; poleOneKeys.add(r.rungs.join(',')); }
    else if (r.poleCount === 0) {
      const kk = r.rungs.join(',');
      if (!poleNoneGroups.has(kk)) poleNoneGroups.set(kk, 0);
      poleNoneGroups.set(kk, poleNoneGroups.get(kk) + 1);
    }
  }
  return {
    total: recs.length, poleBoth,
    perPole: pp, poleNone: recs.length - poleBoth - pp[0] - pp[1],
    poleOneGroupKeys: [...poleOneKeys].sort(),
    poleNoneGroupKeys: [...poleNoneGroups.keys()].sort(),
    poleNoneGroupSizes: [...poleNoneGroups.values()],
  };
}
function spotScan(A, B, side, captureSubs) {
  const sPlus = side === 'ep+' || side === 'epplus';
  const at = atoms(A, B);
  const pinEpPlus = at.vals[2 * K - 2] + at.vals[2 * K - 1];   // f24+g24
  const pinEpMinus = at.vals[1] + at.vals[2 * K - 1];          // g2+g24
  const pin = sPlus ? pinEpPlus : pinEpMinus;
  const otherPin = sPlus ? pinEpMinus : pinEpPlus;
  const minFormula = sPlus
    ? at.vals[2 * (K - 2) - 1] - at.vals[2 * K - 1]     // g20 - g24
    : at.vals[2 * K - 2] - at.vals[2 * (K - 2) - 2];    // f24 - f20
  const pts = model_points(K, A, B);
  const n = 4 * K + 2;
  const U = pts.map(p => p[0] - p[1]), V = pts.map(p => p[0] + p[1]);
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
  const counts = new Map();
  let minbox = null, minCount = 0, minSubs = [], pinCount = 0, pinSubs = [];
  let otherPinCount = 0, otherPinSubs = [];
  let iter = 0;
  for (let a = 0; a < n - 4; a++) { const ua0 = U[a], va0 = V[a];
    for (let b = a + 1; b < n - 3; b++) { const ub = U[b], vb = V[b];
      const ulo1 = ua0 < ub ? ua0 : ub, uhi1 = ua0 > ub ? ua0 : ub, vlo1 = va0 < vb ? va0 : vb, vhi1 = va0 > vb ? va0 : vb;
      for (let c = b + 1; c < n - 2; c++) { const uc = U[c], vc = V[c];
        const ulo = ulo1 < uc ? ulo1 : uc, uhi = uhi1 > uc ? uhi1 : uc, vlo = vlo1 < vc ? vlo1 : vc, vhi = vhi1 > vc ? vhi1 : vc;
        for (let d = c + 1; d < n - 1; d++) { const ud = U[d], vd = V[d];
          const ul2 = ulo < ud ? ulo : ud, uh2 = uhi > ud ? uhi : ud, vl2 = vlo < vd ? vlo : vd, vh2 = vhi > vd ? vhi : vd;
          for (let e = d + 1; e < n; e++) { const ue = U[e], ve = V[e];
            iter++;
            const ul = ul2 < ue ? ul2 : ue, uh = uh2 > ue ? uh2 : ue, vl = vl2 < ve ? vl2 : ve, vh = vh2 > ve ? vh2 : ve;
            const us = uh - ul, vs = vh - vl;
            const box = us > vs ? us : vs;
            const cnt = counts.get(box) || 0;
            counts.set(box, cnt + 1);
            if (box === pin) { pinCount++; if (pinSubs.length < 4000) pinSubs.push([a, b, c, d, e]); }
            if (box === otherPin) { otherPinCount++; if (otherPinSubs.length < 4000) otherPinSubs.push([a, b, c, d, e]); }
            if (minbox === null || box < minbox) { minbox = box; minCount = 1; minSubs = [[a, b, c, d, e]]; }
            else if (box === minbox) { minCount++; if (minSubs.length < 8) minSubs.push([a, b, c, d, e]); }
          } } } } }
  const key = ix => ix.join(',');
  const belowForms = new Map();
  let belowDistinct = 0, universeMiss = 0;
  const achievedForms = new Set();
  let achievedIdentUnique = true;
  for (const [val, cnt] of counts) {
    const fs = vmap.get(val);
    if (!fs) { universeMiss++; achievedIdentUnique = false; continue; }
    if (fs.length !== 1) achievedIdentUnique = false;
    for (const { nm } of fs) achievedForms.add(nm);
    if (val < pin) {
      belowDistinct++;
      for (const { nm } of fs) if (!belowForms.has(nm)) belowForms.set(nm, cnt);
    }
  }
  const minFs = vmap.get(minbox);
  const minFormNames = minFs ? minFs.map(x => x.nm) : null;
  const mP = 4 * (K - 2) - 2, mQ = 4 * (K - 1) - 2, mR = 4 * K - 2;
  const expMin = sPlus
    ? [[mP, mP + 1, mQ, mQ + 1, mR], [mP, mP + 1, mQ, mQ + 1, mR + 1],
       [mP + 2, mP + 3, mQ + 2, mQ + 3, mR + 2], [mP + 2, mP + 3, mQ + 2, mQ + 3, mR + 3]]
    : [[mP, mQ, mQ + 1, mR, mR + 1], [mP + 1, mQ, mQ + 1, mR, mR + 1],
       [mP + 2, mQ + 2, mQ + 3, mR + 2, mR + 3], [mP + 3, mQ + 2, mQ + 3, mR + 2, mR + 3]];
  const minFamExact = minCount === 4 && minSubs.length === 4 &&
    minSubs.every((ix, i) => key(ix) === key(expMin[i]));
  const Sp = [0, 2, 4, 4 * K - 1, 4 * K + 1], Sm = [1, 3, 5, 4 * K - 2, 4 * K];
  const epPlusAchieversAreSpSm = sPlus ? (pinCount === 2 &&
    pinSubs.length === 2 && key(pinSubs[0]) === key(Sp) && key(pinSubs[1]) === key(Sm)) : null;
  let structCheck = null;
  if (captureSubs) {
    const st = groupStats(pinSubs);
    const ost = groupStats(otherPinSubs);
    structCheck = {
      own: { total: st.total, poleBoth: st.poleBoth, perPole: st.perPole,
        poleNone: st.poleNone, poleOneGroupKeys: st.poleOneGroupKeys,
        poleNoneGroupKeys: st.poleNoneGroupKeys, poleNoneGroupSizes: st.poleNoneGroupSizes,
        allGroupsSize4: st.poleNoneGroupSizes.every(s => s === 4) },
      other: { total: ost.total, poleBoth: ost.poleBoth, perPole: ost.perPole,
        poleNone: ost.poleNone, poleOneGroupKeys: ost.poleOneGroupKeys,
        poleNoneGroupKeys: ost.poleNoneGroupKeys, poleNoneGroupSizes: ost.poleNoneGroupSizes,
        allGroupsSize4: ost.poleNoneGroupSizes.every(s => s === 4) },
      ownSubs: pinSubs.map(key),
      otherSubs: otherPinSubs.map(key),
    };
  }
  return {
    A, B, t: A / B, side: sPlus ? 'ep+' : 'ep-', iter,
    q0count: pinCount, otherPinCount, distinctValues: counts.size,
    belowDistinct, belowForms: [...belowForms.keys()].sort(),
    belowFormCount: [...belowForms.keys()].length,
    universeMiss, achievedFormCount: achievedForms.size,
    achievedForms: [...achievedForms].sort(),
    achievedIdentUnique,
    minVal: minbox.toString(), minCount, minEqFormula: minbox === minFormula,
    minFormNames, minFormUnique: minFs !== undefined && minFs.length === 1,
    minFamilyExact: minFamExact, minSubs: minSubs.map(key),
    epPlusAchieversAreSpSm, structCheck,
  };
}
function pickSpots(lo, hi, maxB) {
  const spots = [];
  for (let B = 1; B <= maxB; B++) {
    for (let A = Math.floor(lo * B) + 1; A <= Math.ceil(hi * B) - 1; A++) {
      const t = A / B;
      if (t <= lo + 1e-9 || t >= hi - 1e-9) continue;
      let g = A, h = B; while (h) { const t2 = g % h; g = h; h = t2; }
      if (g !== 1) continue;
      spots.push([A, B]);
    }
  }
  spots.sort((p, q) => p[0] / p[1] - q[0] / q[1]);
  return spots;
}
function main() {
  const pi = Math.PI;
  const cot = (x) => 1 / Math.tan(x);
  const maxB = parseInt(process.env.MAXB || '20', 10);
  const W = {
    epminus: { lo: cot(pi / 44), hi: cot(pi / 45), boxq0: '+g2+g24' },
    epplus: { lo: cot(pi / 43), hi: cot(pi / 44), boxq0: '+f24+g24' },
  };
  const out = {
    script: 'prescan22.js', version: 2, K, s: 22, maxB,
    subsetsPerSpot: 2118760,
    windows: {}, allOK: true,
  };
  for (const wname of ['epminus', 'epplus']) {
    const w = W[wname];
    const spots = pickSpots(w.lo, w.hi, maxB);
    console.error(wname + ' window t in (' + w.lo + ', ' + w.hi + '), spots: ' + spots.length);
    const per = [];
    for (let si = 0; si < spots.length; si++) {
      const [A, B] = spots[si];
      const t0 = Date.now();
      const capture = si === 0 || si === spots.length - 1;
      const r = spotScan(A, B, wname, capture);
      r.elapsedMs = Date.now() - t0;
      per.push(r);
      console.error('  spot ' + A + '/' + B + ': rank=' + (r.belowDistinct + 1) + ' q0count=' + r.q0count +
        ' otherPin=' + r.otherPinCount + ' below=' + r.belowDistinct + ' distinct=' + r.distinctValues +
        ' forms=' + r.achievedFormCount + ' miss=' + r.universeMiss + ' min=' + r.minVal.slice(0, 10) +
        '… minCount=' + r.minCount + ' minFam=' + r.minFamilyExact + ' (' + r.elapsedMs + 'ms)');
      if (r.universeMiss > 0 || r.q0count === 0) out.allOK = false;
      if (r.belowFormCount !== r.belowDistinct) out.allOK = false;
      if (r.achievedFormCount !== r.distinctValues) out.allOK = false;
      if (r.minCount !== 4 || !r.minEqFormula || !r.minFormUnique || !r.minFamilyExact) out.allOK = false;
      if (wname === 'epplus' && r.epPlusAchieversAreSpSm !== true) out.allOK = false;
      if (r.distinctValues !== 2 * K * K - 5) out.allOK = false;
      if (r.iter !== 2118760) out.allOK = false;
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
    const q0counts = [...new Set(per.map(r => r.q0count))];
    const otherPinCounts = [...new Set(per.map(r => r.otherPinCount))];
    const distincts = [...new Set(per.map(r => r.distinctValues))];
    const minCounts = [...new Set(per.map(r => r.minCount))];
    const minForms = [...new Set(per.map(r => r.minFormNames ? r.minFormNames[0] : null))];
    // structure spot-invariance (first vs last spot captured)
    let structInvariant = null;
    const caps = per.filter(r => r.structCheck);
    if (caps.length === 2) {
      const s0 = caps[0].structCheck, s1 = caps[1].structCheck;
      const own0 = s0.own, own1 = s1.own, oth0 = s0.other, oth1 = s1.other;
      structInvariant = {
        ownSubsEqual: JSON.stringify(s0.ownSubs.slice().sort()) === JSON.stringify(s1.ownSubs.slice().sort()),
        otherSubsEqual: JSON.stringify(s0.otherSubs.slice().sort()) === JSON.stringify(s1.otherSubs.slice().sort()),
        own: { total: own0.total, poleBoth: own0.poleBoth, perPole: own0.perPole,
          poleNone: own0.poleNone, poleNoneGroupCount: own0.poleNoneGroupKeys.length,
          allGroupsSize4: own0.allGroupsSize4,
          poleOneGroupKeysEqual: JSON.stringify(own0.poleOneGroupKeys) === JSON.stringify(own1.poleOneGroupKeys),
          poleNoneGroupKeysEqual: JSON.stringify(own0.poleNoneGroupKeys) === JSON.stringify(own1.poleNoneGroupKeys) },
        other: { total: oth0.total, poleBoth: oth0.poleBoth, perPole: oth0.perPole,
          poleNone: oth0.poleNone, poleNoneGroupCount: oth0.poleNoneGroupKeys.length,
          allGroupsSize4: oth0.allGroupsSize4,
          poleOneGroupKeysEqual: JSON.stringify(oth0.poleOneGroupKeys) === JSON.stringify(oth1.poleOneGroupKeys),
          poleNoneGroupKeysEqual: JSON.stringify(oth0.poleNoneGroupKeys) === JSON.stringify(oth1.poleNoneGroupKeys) },
      };
    }
    out.windows[wname] = {
      tRange: [w.lo, w.hi], boxq0: w.boxq0, spots: spots.length,
      perSpot: per.map(r => ({
        A: r.A, B: r.B, t: r.t, rank: r.belowDistinct + 1, q0count: r.q0count,
        otherPinCount: r.otherPinCount,
        distinctValues: r.distinctValues, belowDistinct: r.belowDistinct,
        belowForms: r.belowForms, achievedFormCount: r.achievedFormCount,
        universeMiss: r.universeMiss, achievedIdentUnique: r.achievedIdentUnique,
        minVal: r.minVal, minCount: r.minCount, minEqFormula: r.minEqFormula,
        minFormNames: r.minFormNames, minFamilyExact: r.minFamilyExact,
        minSubs: r.minSubs, epPlusAchieversAreSpSm: r.epPlusAchieversAreSpSm,
        structCheck: r.structCheck ? {
          own: r.structCheck.own, other: r.structCheck.other,
        } : null,
        elapsedMs: r.elapsedMs,
      })),
      alwaysBelow: always, conditionalCandidates: conditionalDetails,
      achievedInvariant: achInvariant,
      q0countValues: q0counts, otherPinCountValues: otherPinCounts,
      distinctValues: distincts,
      minCounts: minCounts, minForms: minForms,
      structInvariant,
      predictions: {
        achievedTotal_2k2minus5: 2 * K * K - 5,
        q0countEpMinus_4C11_3p2: 4 * 165 + 2,
        q0countEpPlus_2: 2,
        minFamily: wname === 'epminus' ? '+f24-f20 (x4)' : '+g20-g24 (x4)',
      },
      predictionMatch: {
        achievedTotal: distincts.length === 1 && distincts[0] === 2 * K * K - 5,
        q0countEpMinus: wname === 'epminus' ? q0counts[0] === 662 : null,
        q0countEpPlus: wname === 'epplus' ? q0counts[0] === 2 : null,
        fSPlus1ConditionalEpMinus: wname === 'epminus'
          ? conditionalDetails.some(cd => cd.form === '+f22+1') : null,
        fSPlus1HighT: wname === 'epminus'
          ? (conditionalDetails.find(cd => cd.form === '+f22+1') || {}).monotoneBelow === true : null,
        minFamilyAllSpots: minCounts.length === 1 && minCounts[0] === 4 &&
          per.every(r => r.minEqFormula && r.minFormUnique && r.minFamilyExact),
        structCheck: wname === 'epminus' ? (structInvariant ? structInvariant.ownSubsEqual : null) : null,
        otherPinConstant: otherPinCounts.length === 1,
      },
    };
    if (!achInvariant || q0counts.length !== 1 || distincts.length !== 1) out.allOK = false;
    if (minCounts.length !== 1 || minCounts[0] !== 4) out.allOK = false;
  }
  console.log(JSON.stringify(out));
}
main();
