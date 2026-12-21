// famatlas.js — FAMDEBUT atlas (claim 2026-12-20-1210z, commit fafe5cda).
// Atom-level cross-atlas of the full support<=2 universe {f_{2r}, g_{2r}, '1'}
// (singles +-X, +-2X; pairs +-X+-Y) over both endpoint windows ep- / ep+,
// k=8..30, plus 1-spot full achievement enumeration per window per k,
// validation against all published conditional observations (k=8..19),
// preregistered predictions for k=20..30, and big-k family classification
// (k=40/70/100) checked against the O(1/K) asymptotic law.
//
// Conventions (verbatim from s16/s34 prescan kits):
//   atoms: f_{2r} = N^(k-r) (im-re), g_{2r} = N^(k-r) (im+re) from cipow([A,B],2r),
//          '1' = N^k.  names = [f2,g2,f4,g4,...,f{2K},g{2K},'1'].
//   universe: singles {i, j:-1, si:+-1|+-2} and pairs i<j, 4 sign combos.
//   form value = si*v[i] + (j>=0 ? sj*v[j] : 0n).
//   windows: ep- t in (cot(pi/(4k-4)), cot(pi/(4k-3))),
//            ep+ t in (cot(pi/(4k-5)), cot(pi/(4k-4))).   (K2685 QG [PROVED])
//   pins (box_q0): ep- = +g2+g{2K}, ep+ = +f{2K}+g{2K}.
//   q0count(window) = multiplicity (# of 5-subsets) of the pin value
//                     (law 4*C(k-1,3)+2 for ep-, published).
//   MIN-FAMILY: ep- min form = -f{2K-4}+f{2K}, ep+ min form = +g{2K-4}-g{2K},
//               minCount 4 (published).
// NOTE (found this session): the achieved form set is WINDOW-DEPENDENT
//   (e.g. k=8: 6 forms swap between ep- and ep+ spots, including the min
//   family), so achievement is enumerated separately per window.
// All classification arithmetic is exact BigInt; cross t* values are float
// (Math bisection on the trig-normalized identity) and are labelled as such.

'use strict';
const fs = require('fs');
const path = require('path');
const { cipow, model_points, box5 } = require('./model.js');

const PI = Math.PI;
const cot = x => 1 / Math.tan(x);

// ---------- atoms ----------
function atomNames(K) {
  const names = [];
  for (let r = 1; r <= K; r++) { names.push('f' + (2 * r), 'g' + (2 * r)); }
  names.push('1');
  return names;
}

function atoms(K, A, B) {
  const N = BigInt(A * A + B * B);
  const z = [BigInt(A), BigInt(B)];
  const vals = [];
  for (let r = 1; r <= K; r++) {
    const w = cipow(z, 2 * r);
    let nk = 1n; for (let i = 0; i < K - r; i++) nk *= N;
    vals.push(nk * (w[1] - w[0]));      // f_{2r}, idx 2(r-1)
    vals.push(nk * (w[1] + w[0]));      // g_{2r}, idx 2(r-1)+1
  }
  let nk = 1n; for (let i = 0; i < K; i++) nk *= N;
  vals.push(nk);                        // '1', idx 2K
  return vals;
}

// ---------- universe ----------
function universeForms(NATOM) {
  const forms = [];
  for (let i = 0; i < NATOM; i++) {
    for (const si of [1, -1]) {
      forms.push({ i, j: -1, si, sj: 0, coef: 1 });         // +-X
      forms.push({ i, j: -1, si: 2 * si, sj: 0, coef: 2 }); // +-2X
    }
  }
  for (let i = 0; i < NATOM; i++) for (let j = i + 1; j < NATOM; j++)
    for (const si of [1, -1]) for (const sj of [1, -1])
      forms.push({ i, j, si, sj, coef: 1 });
  return forms;
}

function formName(f, names) {
  const sgn = v => v < 0 ? '-' : '+';
  if (f.j < 0) {
    const c = f.coef === 2 ? '2' : '';
    return (f.si < 0 ? '-' : '+') + c + names[f.i];
  }
  return sgn(f.si) + names[f.i] + sgn(f.sj) + names[f.j];
}

function formValue(f, vals) {
  let val = vals[f.i] * BigInt(f.si);
  if (f.j >= 0) val += vals[f.j] * BigInt(f.sj);
  return val;
}

// ---------- spots ----------
function pickSpots(lo, hi, maxSpots) {
  const out = [];
  for (let B = 1; B <= 20; B++) {
    const alo = Math.floor(lo * B), ahi = Math.ceil(hi * B);
    for (let A = alo + 1; A < ahi; A++) {
      const t = A / B;
      if (t <= lo + 1e-9 || t >= hi - 1e-9) continue;
      let g = A, h = B; while (h) { const r = g % h; g = h; h = r; }
      if (g !== 1) continue;
      out.push([A, B]);
    }
  }
  out.sort((a, b) => a[0] / a[1] - b[0] / b[1]);
  return out.slice(0, maxSpots);
}

function windowsFor(k) {
  return {
    'ep-': { lo: cot(PI / (4 * k - 4)), hi: cot(PI / (4 * k - 3)), pin: { i: 1, j: 2 * k - 1, si: 1, sj: 1 } },
    'ep+': { lo: cot(PI / (4 * k - 5)), hi: cot(PI / (4 * k - 4)), pin: { i: 2 * k - 2, j: 2 * k - 1, si: 1, sj: 1 } },
  };
}

// ---------- classification ----------
// Below mask per spot; below means form value < pin value (exact BigInt).
function classify(K, w, forms, names, nSpots) {
  const spots = pickSpots(w.lo, w.hi, nSpots);
  const n = spots.length;
  const masks = new Array(n);
  for (let s = 0; s < n; s++) {
    const [A, B] = spots[s];
    const vals = atoms(K, A, B);
    const pinVal = vals[w.pin.i] + vals[w.pin.j];
    const m = new Uint8Array(forms.length);
    for (let fi = 0; fi < forms.length; fi++) {
      if (formValue(forms[fi], vals) < pinVal) m[fi] = 1;
    }
    masks[s] = m;
  }
  const always = [], conditional = [];
  let never = 0;
  for (let fi = 0; fi < forms.length; fi++) {
    let c = 0; for (let s = 0; s < n; s++) c += masks[s][fi];
    const nm = formName(forms[fi], names);
    if (c === n) always.push(nm);
    else if (c === 0) never++;
    else {
      const belowTs = [], aboveTs = [];
      for (let s = 0; s < n; s++) (masks[s][fi] ? belowTs : aboveTs).push(spots[s][0] / spots[s][1]);
      belowTs.sort((a, b) => a - b); aboveTs.sort((a, b) => a - b);
      const maxAbove = aboveTs.length ? aboveTs[aboveTs.length - 1] : null;
      const minBelow = belowTs[0];
      const monotone = aboveTs.length === 0 || maxAbove < minBelow;
      conditional.push({
        form: nm, below: c, above: n - c,
        bracket: [maxAbove, minBelow], monotoneBelow: monotone,
        crossT: monotone ? floatCross(K, forms[fi], w, maxAbove, minBelow) : null,
      });
    }
  }
  always.sort();
  conditional.sort((a, b) => a.form < b.form ? -1 : a.form > b.form ? 1 : 0);
  return { spots: n, always, neverCount: never, conditional };
}

// Float cross t* by bisection on the trig-normalized identity (spot-independent
// up to the N^k*sqrt(2) factor): below <=> F(theta) < 0, theta = atan(1/t).
function atomTrig(K, idx, theta) {
  if (idx === 2 * K) return Math.SQRT1_2;                 // '1' = sin(pi/4)
  const r = (idx >> 1) + 1;
  const a = 2 * r;
  return (idx & 1) === 0 ? Math.sin(a * theta - PI / 4)   // f_{2r}
                         : Math.sin(a * theta + PI / 4);  // g_{2r}
}
function trigDiff(K, f, pin, theta) {
  const v = idx => atomTrig(K, idx, theta);
  const form = f.si * v(f.i) + (f.j >= 0 ? f.sj * v(f.j) : 0);
  const pv = pin.si * v(pin.i) + pin.sj * v(pin.j);
  return form - pv;
}
function floatCross(K, f, w, tAbove, tBelow) {
  // diff(tAbove) > 0 (above), diff(tBelow) < 0 (below); bisect 60 iters.
  let lo = tAbove, hi = tBelow;
  for (let it = 0; it < 60; it++) {
    const mid = (lo + hi) / 2;
    const th = Math.atan(1 / mid);
    if (trigDiff(K, f, w.pin, th) > 0) lo = mid; else hi = mid;
  }
  return (lo + hi) / 2;
}

// ---------- achievement enumeration (1 spot per window, full C(4k+2,5)) ----------
// Verbatim structure from prescan kits' 5-fold loop with incremental min/max.
function achieve(K, wn, A, B) {
  const pts = model_points(K, A, B);
  const NP = pts.length; // 4k+2
  const names = atomNames(K);
  const forms = universeForms(2 * K + 1);
  const vals = atoms(K, A, B);
  const vmap = new Map();
  for (const f of forms) {
    const nm = formName(f, names);
    const arr = vmap.get(formValue(f, vals));
    if (arr) arr.push(nm); else vmap.set(formValue(f, vals), [nm]);
  }
  const pinVal = vals[wn === 'ep-' ? 1 : 2 * K - 2] + vals[2 * K - 1];
  const counts = new Map();
  const U = new Array(5), V = new Array(5);
  const idx = [0, 0, 0, 0, 0];
  let minVal = null, minCount = 0;
  for (idx[0] = 0; idx[0] < NP - 4; idx[0]++) {
    U[0] = pts[idx[0]][0] - pts[idx[0]][1]; V[0] = pts[idx[0]][0] + pts[idx[0]][1];
    let ulo0 = U[0], uhi0 = U[0], vlo0 = V[0], vhi0 = V[0];
    for (idx[1] = idx[0] + 1; idx[1] < NP - 3; idx[1]++) {
      U[1] = pts[idx[1]][0] - pts[idx[1]][1]; V[1] = pts[idx[1]][0] + pts[idx[1]][1];
      let ulo = ulo0, uhi = uhi0, vlo = vlo0, vhi = vhi0;
      if (U[1] < ulo) ulo = U[1]; if (U[1] > uhi) uhi = U[1];
      if (V[1] < vlo) vlo = V[1]; if (V[1] > vhi) vhi = V[1];
      const ulo1 = ulo, uhi1 = uhi, vlo1 = vlo, vhi1 = vhi;
      for (idx[2] = idx[1] + 1; idx[2] < NP - 2; idx[2]++) {
        U[2] = pts[idx[2]][0] - pts[idx[2]][1]; V[2] = pts[idx[2]][0] + pts[idx[2]][1];
        ulo = ulo1; uhi = uhi1; vlo = vlo1; vhi = vhi1;
        if (U[2] < ulo) ulo = U[2]; if (U[2] > uhi) uhi = U[2];
        if (V[2] < vlo) vlo = V[2]; if (V[2] > vhi) vhi = V[2];
        const ulo2 = ulo, uhi2 = uhi, vlo2 = vlo, vhi2 = vhi;
        for (idx[3] = idx[2] + 1; idx[3] < NP - 1; idx[3]++) {
          U[3] = pts[idx[3]][0] - pts[idx[3]][1]; V[3] = pts[idx[3]][0] + pts[idx[3]][1];
          ulo = ulo2; uhi = uhi2; vlo = vlo2; vhi = vhi2;
          if (U[3] < ulo) ulo = U[3]; if (U[3] > uhi) uhi = U[3];
          if (V[3] < vlo) vlo = V[3]; if (V[3] > vhi) vhi = V[3];
          const ulo3 = ulo, uhi3 = uhi, vlo3 = vlo, vhi3 = vhi;
          for (idx[4] = idx[3] + 1; idx[4] < NP; idx[4]++) {
            U[4] = pts[idx[4]][0] - pts[idx[4]][1]; V[4] = pts[idx[4]][0] + pts[idx[4]][1];
            let ulo4 = ulo3, uhi4 = uhi3, vlo4 = vlo3, vhi4 = vhi3;
            if (U[4] < ulo4) ulo4 = U[4]; if (U[4] > uhi4) uhi4 = U[4];
            if (V[4] < vlo4) vlo4 = V[4]; if (V[4] > vhi4) vhi4 = V[4];
            const us = uhi4 - ulo4, vs = vhi4 - vlo4;
            const val = us > vs ? us : vs;
            const c = counts.get(val);
            if (c === undefined) counts.set(val, 1); else counts.set(val, c + 1);
            if (minVal === null || val < minVal) { minVal = val; minCount = 1; }
            else if (val === minVal) minCount++;
          }
        }
      }
    }
  }
  // aggregate
  const achieved = [];
  let universeMiss = 0, ambiguous = 0;
  let q0count = 0, below = 0;
  for (const [val, c] of counts) {
    const fs = vmap.get(val);
    if (!fs) { universeMiss++; continue; }
    if (fs.length !== 1) ambiguous++;
    for (const nm of fs) achieved.push(nm);
    if (val === pinVal) q0count = c;
    if (val < pinVal) below++;
  }
  achieved.sort();
  const minForms = vmap.get(minVal) || [];
  return {
    k: K, window: wn, spot: [A, B], distinct: counts.size, achievedCount: achieved.length,
    achieved, q0count, pinRank: below + 1,
    minVal: minVal.toString(), minCount, minForms,
    universeMiss, ambiguous,
  };
}

// ---------- published observations to validate (k=8..19) ----------
// conditional form -> below count (null = below count unknown, identity only).
// always counts per window (achieved forms); total distinct = 2k^2-5;
// q0count(ep-) = 4*C(k-1,3)+2; MIN-FAMILY per window, minCount 4.
const PUB = {
  8:  { 'ep-': { always: 57, cond: { '+f14+1': 24 } },
        'ep+': { always: 52, cond: { '+g6+f10': 36, '+g8+f10': 40 } } },
  9:  { 'ep-': { always: 77, cond: { '+f16+1': 29 } },
        'ep+': { always: 70, cond: { '-f4+g8': 30, '+g10+f12': 19, '+g6+f12': 18, '+g8+f12': 3 } } },
  10: { 'ep-': { always: 96, cond: { '+f18+1': 30, '+g8+f14': 26, '+g10+f14': 25, '-f4+g8': 4 } },
        'ep+': { always: 90, cond: { '-f4+g6': 24, '+g12+f14': 5, '+g6+f14': 4 } } },
  11: { 'ep-': { always: 116, cond: { '+f20+1': 26, '+g6+f16': 32, '+g14+f16': 31, '+g8+f16': null, '+g12+f16': null, '-f4+g6': 26, '-f4+g14': 17 } },
        'ep+': { always: 113, cond: { '+g20+1': 1 } } },
  12: { 'ep-': { always: 143, cond: { '+f22+1': 33, '+g6+f18': 31, '+g16+f18': 28, '-f4+g6': 16 } },
        'ep+': { always: 140, cond: { '+g22+1': 7 } } },
  13: { 'ep-': { always: 173, cond: { '+f24+1': 31, '+g6+f20': 24, '+g18+f20': 18, '-f4+g6': 5 } },
        'ep+': { always: 168, cond: { '+g10+f18': 32, '+g12+f18': 30, '+g24+1': 5 } } },
  14: { 'ep-': { always: 202, cond: { '+g12+f20': 38, '+g14+f20': 38, '+f26+1': 33, '-f6+g12': 32, '-f6+g14': 31, '+g6+f22': 21, '+g20+f22': 13 } },
        'ep+': { always: 196, cond: { '+g4+f22': 39, '+g16+f20': 16, '+g10+f20': 12, '+g26+1': 15 } } },
  15: { 'ep-': { always: 232, cond: { '+g10+f22': 37, '+g18+f22': 36, '-f6+g10': 32, '+f28+1': 31, '-f6+g18': 28, '+g12+f22': 16, '+g16+f22': 16, '+g14+f22': 15, '+g6+f24': 15, '+g22+f24': 7 } },
        'ep+': { always: 228, cond: { '+g4+f24': 39, '+g28+1': 16, '-f6+g18': 7 } } },
  16: { 'ep-': { always: 269, cond: { '+f30+1': 33, '+g10+f24': 27, '+g20+f24': 25, '+g6+f26': 12, '-f6+g10': 9, '+g12+f24': 5 } },
        'ep+': { always: 264, cond: { '+g8+f24': 27, '+g4+f26': 34, '+g30+1': 20 } } },
  17: { 'ep-': { always: 309, cond: { '+f32+1': 34, '+g10+f26': 21, '+g22+f26': 14, '+g6+f28': 9 } },
        'ep+': { always: 303, cond: { '+g24+f26': 35, '+g4+f28': 36, '+g8+f26': 20, '+g32+1': 24 } } },
  18: { 'ep-': { always: 352, cond: { '+f34+1': 39, '+g10+f28': 15, '+g6+f30': 10, '+g24+f28': 7 } },
        'ep+': { always: 342, cond: { '+g20+f26': 32, '+g14+f26': 27, '+g16+f26': 12, '+g18+f26': 12, '+g26+f28': 20, '+g8+f28': 14, '+g4+f30': 33, '+g34+1': 24 } } },
  19: { 'ep-': { always: 392, cond: { '+f36+1': 29, '+g16+f28': 28, '+g18+f28': 28, '+g20+f28': 28, '-f8+g16': 11, '+g10+f30': 4, '+g6+f32': 4, '-f8+g20': 4 } },
        'ep+': { always: 383, cond: { '+g12+f28': 41, '+g14+f28': 4, '+g22+f28': 4, '+g28+f30': 10, '+g8+f30': 6, '+g4+f32': 32, '+g36+1': 23 } } },
};
const PUB_TOTAL = k => 2 * k * k - 5;
const PUB_Q0 = { 8: 142, 9: 226, 10: 338, 11: 482, 12: 662, 13: 882, 14: 1146, 15: 1458, 16: 1822, 17: 2242, 18: 2722, 19: 3266 };
function pubMinForm(K, wn) {
  return wn === 'ep-' ? '-f' + (2 * K - 4) + '+f' + (2 * K)
                      : '+g' + (2 * K - 4) + '-g' + (2 * K);
}

// ---------- validation ----------
// Published always/conditional lists are achieved-form lists (they partition
// the 2k^2-5 distinct achieved values), so validation intersects the atlas
// classification with the per-window achieved set. Below counts are spot
// counts over the full B<=20 spot set.
function validate(atlasRows, achieveRows) {
  const out = { perK: [], allOK: true };
  for (let k = 8; k <= 19; k++) {
    const row = { k, windows: {}, achieve: {}, ok: true };
    for (const wn of ['ep-', 'ep+']) {
      const a = atlasRows[k][wn];
      const p = PUB[k][wn];
      const ach = achieveRows[k][wn];
      const achSet = new Set(ach.achieved);
      const w = {};
      w.spots = a.spots;
      w.uniAlways = a.always.length;
      const achAlways = a.always.filter(f => achSet.has(f));
      w.achAlways = achAlways.length;
      w.alwaysExpected = p.always;
      w.alwaysOK = achAlways.length === p.always;
      const condMap = new Map(a.conditional.map(c => [c.form, c]));
      const achCond = a.conditional.filter(c => achSet.has(c.form));
      w.achCondCount = achCond.length;
      w.condExpectedCount = Object.keys(p.cond).length;
      w.condSetOK = achCond.length === w.condExpectedCount &&
        achCond.every(c => Object.prototype.hasOwnProperty.call(p.cond, c.form));
      w.belowOK = true; w.belowGot = {};
      for (const fn of Object.keys(p.cond)) {
        const below = p.cond[fn];
        const c = condMap.get(fn);
        w.belowGot[fn] = c ? c.below : null;
        if (!c || !achSet.has(fn)) w.belowOK = false;
        else if (below !== null && c.below !== below) w.belowOK = false;
      }
      w.achNever = ach.distinct - achAlways.length - achCond.length;
      w.partitionOK = achAlways.length + achCond.length + w.achNever === ach.distinct;
      w.ok = w.alwaysOK && w.condSetOK && w.belowOK && w.partitionOK;
      if (!w.ok) row.ok = false;
      row.windows[wn] = w;
    }
    const achM = achieveRows[k]['ep-'];
    const rowAch = {
      distinctExpected: PUB_TOTAL(k), distinctGotEpM: achM.distinct,
      q0Expected: PUB_Q0[k], q0Got: achM.q0count,
      minCountExpected: 4,
      minEpM: { count: achM.minCount, forms: achM.minForms },
      minEpP: { count: achieveRows[k]['ep+'].minCount, forms: achieveRows[k]['ep+'].minForms },
      minFormExpectedEpM: pubMinForm(k, 'ep-'), minFormExpectedEpP: pubMinForm(k, 'ep+'),
      universeMiss: { 'ep-': achM.universeMiss, 'ep+': achieveRows[k]['ep+'].universeMiss },
      ambiguous: { 'ep-': achM.ambiguous, 'ep+': achieveRows[k]['ep+'].ambiguous },
    };
    row.achieve = rowAch;
    const achP = achieveRows[k]['ep+'];
    if (achM.distinct !== PUB_TOTAL(k) || achP.distinct !== PUB_TOTAL(k) ||
        achM.q0count !== PUB_Q0[k] || achM.minCount !== 4 || achP.minCount !== 4 ||
        !achM.minForms.includes(pubMinForm(k, 'ep-')) ||
        !achP.minForms.includes(pubMinForm(k, 'ep+')) ||
        achM.universeMiss !== 0 || achP.universeMiss !== 0 ||
        achM.ambiguous !== 0 || achP.ambiguous !== 0) row.ok = false;
    if (!row.ok) out.allOK = false;
    out.perK.push(row);
  }
  return out;
}

// ---------- predictions (k=20..30) ----------
function predictions(atlasRows, achieveRows, kLo, kHi) {
  const out = [];
  for (let k = kLo; k <= kHi; k++) {
    const row = {
      k, preregistered: '2026-12-20T12:10Z claim fafe5cda (FAMDEBUT atlas)',
      distinct: achieveRows[k]['ep-'].distinct, // predicted = 2k^2-5
      q0countEpminus: achieveRows[k]['ep-'].q0count, // predicted = 4*C(k-1,3)+2
      windows: {},
    };
    for (const wn of ['ep-', 'ep+']) {
      const a = atlasRows[k][wn];
      const ach = achieveRows[k][wn];
      const achSet = new Set(ach.achieved);
      const cond = a.conditional.filter(c => achSet.has(c.form));
      const alwaysAch = a.always.filter(f => achSet.has(f));
      row.windows[wn] = {
        spot: ach.spot, spots: a.spots,
        distinct: ach.distinct, q0count: ach.q0count, pinRank: ach.pinRank,
        minFamily: { minCount: ach.minCount, minForms: ach.minForms },
        alwaysUniverse: a.always.length, alwaysAchieved: alwaysAch.length,
        conditionalUniverse: a.conditional.length,
        conditionalAchieved: cond,
        neverUniverse: a.neverCount,
        universeMiss: ach.universeMiss, ambiguous: ach.ambiguous,
      };
    }
    out.push(row);
  }
  return out;
}

// ---------- big-k family classification vs refined asymptotic law ----------
// Refined law (u = 4K*theta - pi; ep- window uK/pi in (0.75, 1);
// ep+ window uK/pi in (1, 1.25)). m = K - r (tracking parameter).
// Derived to O(1/K) (solid) or resolved at O(1/K^2) (solid2); boundary members
// have a cross converging to a window edge and are reported, not mismatched.
//   F_j = g_{2r} + f_{2K-4-2j} (f-member m_f = j+2):
//     both windows: solid always <=> r <= j or m <= j+1;
//                   solid never  <=> j+2 <= r <= K-j-3;
//     solid2 (O(1/K^2) resolved): m = j+2 => always, except (j=0, ep+) => never;
//     boundary: r = j+1 (ep-: empirically always; ep+: always -> conditional
//               -> never as k grows; flip k increases with j).
//   B_c = -f_{2c} + g_{2r}:
//     ep-: solid always <=> r <= c or m <= c; solid never <=> c+1 <= r <= K-c-2;
//          solid2: m = c+1 => always (empirically from k = 2c+1).
//     ep+: solid always <=> r <= c-1 or m <= c+1; solid never <=> c+1 <= r <= K-c-2;
//          solid2: r = c => always (c >= 2).
//   famD = f_{2K-2}+1: ep+ solid never; ep- boundary (cross -> lo-t edge,
//          below-fraction -> 100%, i.e. -> always; conditional at all k <= 30).
//   famC = g_{2K-2}+1: ep- boundary (zero at O(1/K); empirically never for all
//          computed k); ep+ boundary (edge-contested; always k <= 10,
//          conditional k >= 11 with below-fraction growing toward always).
// Classification here is FLOAT (trig identity sampled across the full
// continuous window, bisection for the cross), labelled as such; the k<=30
// exact BigInt atlas over the full B<=20 spot sets is the ground truth.
function floatClassifyWindow(K, w, f, nSamples) {
  const N = nSamples || 41;
  const ts = [], ds = [];
  for (let i = 0; i < N; i++) {
    const t = w.lo + (w.hi - w.lo) * (i + 0.5) / N;
    ts.push(t);
    ds.push(trigDiff(K, f, w.pin, Math.atan(1 / t)));
  }
  let below = 0;
  for (const d of ds) if (d < 0) below++;
  if (below === 0) return { cls: 'never', crossT: null };
  if (below === N) return { cls: 'always', crossT: null };
  let i0 = -1;
  for (let i = 0; i < N - 1; i++) if ((ds[i] < 0) !== (ds[i + 1] < 0)) { i0 = i; break; }
  let lo = ts[i0], hi = ts[i0 + 1], d0 = ds[i0] < 0;
  for (let it = 0; it < 80; it++) {
    const mid = (lo + hi) / 2;
    const d = trigDiff(K, f, w.pin, Math.atan(1 / mid));
    if ((d < 0) === d0) lo = mid; else hi = mid;
  }
  return { cls: 'conditional', crossT: (lo + hi) / 2 };
}

function bigkClassify(K, wn, w) {
  const gIdx = r => 2 * (r - 1) + 1, fIdx = r => 2 * (r - 1);
  const entries = []; // {f, tag, cat, lawCls}
  for (let j = 0; j <= 5; j++) {
    const fi = fIdx(K - 2 - j); // f_{2K-4-2j}
    for (let r = 1; r <= K; r++) {
      const m = K - r;
      let cat, cls;
      if (r <= j) { cat = 'solid'; cls = 'always'; }
      else if (r === j + 1) { cat = 'boundary'; cls = null; }
      else if (m === j + 2) {
        cat = 'solid2';
        cls = (j === 0 && wn === 'ep+') ? 'never' : 'always';
      }
      else if (m <= j + 1) { cat = 'solid'; cls = 'always'; }
      else { cat = 'solid'; cls = 'never'; }
      entries.push({ f: { i: gIdx(r), j: fi, si: 1, sj: 1 }, tag: 'F' + j + ':r' + r, cat, lawCls: cls });
    }
  }
  for (let c = 2; c <= 7; c++) {
    const fi = fIdx(c);
    for (let r = 1; r <= K; r++) {
      const m = K - r;
      let cat, cls;
      if (wn === 'ep-') {
        if (r <= c) { cat = 'solid'; cls = 'always'; }
        else if (m === c + 1) { cat = 'solid2'; cls = 'always'; }
        else if (m <= c) { cat = 'solid'; cls = 'always'; }
        else { cat = 'solid'; cls = 'never'; }
      } else {
        if (r <= c - 1) { cat = 'solid'; cls = 'always'; }
        else if (r === c) { cat = 'solid2'; cls = 'always'; }
        else if (m <= c + 1) { cat = 'solid'; cls = 'always'; }
        else { cat = 'solid'; cls = 'never'; }
      }
      entries.push({ f: { i: fi, j: gIdx(r), si: -1, sj: 1 }, tag: 'B' + c + ':r' + r, cat, lawCls: cls });
    }
  }
  entries.push({ f: { i: fIdx(K - 1), j: 2 * K, si: 1, sj: 1 }, tag: 'famD', cat: wn === 'ep-' ? 'boundary' : 'solid', lawCls: wn === 'ep-' ? null : 'never' });
  entries.push({ f: { i: gIdx(K - 1), j: 2 * K, si: 1, sj: 1 }, tag: 'famC', cat: 'boundary', lawCls: null });

  const mismatches = [], boundary = [], rows = [];
  for (const e of entries) {
    const fc = floatClassifyWindow(K, w, e.f);
    rows.push({ tag: e.tag, cat: e.cat, law: e.lawCls, computed: fc.cls, crossT: fc.crossT });
    if (e.cat === 'boundary') {
      boundary.push({ tag: e.tag, computed: fc.cls, crossT: fc.crossT });
    } else if (fc.cls !== e.lawCls) {
      mismatches.push({ tag: e.tag, cat: e.cat, law: e.lawCls, computed: fc.cls });
    }
  }
  return { k: K, window: wn, method: 'float-trig-full-window', nForms: entries.length, mismatches, boundary, rows };
}

// ---------- main ----------
const KMIN = 8, KMAX = 30, KMAX_ACHIEVE = parseInt(process.env.FAM_KMAX_ACHIEVE || '30', 10);
const NSPOTS = parseInt(process.env.FAM_NSPOTS || '999', 10);

function midSpot(k, wn) {
  const w = windowsFor(k)[wn];
  const spots = pickSpots(w.lo, w.hi, 999);
  return spots[(spots.length - 1) >> 1];
}

async function main() {
  const t0 = Date.now();
  const mode = process.argv[2] || 'all';
  const outdir = path.join(__dirname, 'outputs');
  fs.mkdirSync(outdir, { recursive: true });

  if (mode === 'atlas' || mode === 'all') {
    const rows = {};
    for (let k = KMIN; k <= KMAX; k++) {
      const names = atomNames(k);
      const forms = universeForms(2 * k + 1);
      const ws = windowsFor(k);
      rows[k] = {};
      for (const wn of ['ep-', 'ep+'])
        rows[k][wn] = classify(k, ws[wn], forms, names, NSPOTS);
      process.stderr.write(`atlas k=${k} done (${Date.now() - t0}ms)\n`);
    }
    fs.writeFileSync(path.join(outdir, 'famatlas.json'), JSON.stringify(rows, null, 1));
  }

  if (mode === 'achieve' || mode === 'all') {
    const KMIN_A = parseInt(process.env.FAM_KMIN || String(KMIN), 10);
    const OUT = process.env.FAM_ACHIEVE_OUT || 'achieve.json';
    const rows = {};
    for (let k = KMIN_A; k <= Math.min(KMAX, KMAX_ACHIEVE); k++) {
      rows[k] = {};
      for (const wn of ['ep-', 'ep+']) {
        const mid = midSpot(k, wn);
        const t1 = Date.now();
        rows[k][wn] = achieve(k, wn, mid[0], mid[1]);
        process.stderr.write(`achieve k=${k} ${wn} spot=${mid} (${Date.now() - t1}ms, distinct=${rows[k][wn].distinct}, q0=${rows[k][wn].q0count}, miss=${rows[k][wn].universeMiss}, amb=${rows[k][wn].ambiguous})\n`);
      }
    }
    fs.writeFileSync(path.join(outdir, OUT), JSON.stringify(rows, null, 1));
  }

  if (mode === 'validate' || mode === 'all') {
    const atlasRows = JSON.parse(fs.readFileSync(path.join(outdir, 'famatlas.json'), 'utf8'));
    const achieveRows = JSON.parse(fs.readFileSync(path.join(outdir, 'achieve.json'), 'utf8'));
    const v = validate(atlasRows, achieveRows);
    fs.writeFileSync(path.join(outdir, 'validate.json'), JSON.stringify(v, null, 1));
    process.stderr.write(`validate allOK=${v.allOK}\n`);
    if (!v.allOK) process.exitCode = 2;
  }

  if (mode === 'predictions' || mode === 'all') {
    const atlasRows = JSON.parse(fs.readFileSync(path.join(outdir, 'famatlas.json'), 'utf8'));
    const achieveRows = JSON.parse(fs.readFileSync(path.join(outdir, 'achieve.json'), 'utf8'));
    const p = predictions(atlasRows, achieveRows, 20, Math.min(KMAX, KMAX_ACHIEVE));
    fs.writeFileSync(path.join(outdir, 'predictions.json'), JSON.stringify(p, null, 1));
  }

  if (mode === 'bigk' || mode === 'all') {
    const out = [];
    for (const K of [40, 70, 100]) {
      const ws = windowsFor(K);
      for (const wn of ['ep-', 'ep+'])
        out.push(bigkClassify(K, wn, ws[wn]));
      process.stderr.write(`bigk k=${K} done (${Date.now() - t0}ms)\n`);
    }
    fs.writeFileSync(path.join(outdir, 'bigk.json'), JSON.stringify(out, null, 1));
    const mism = out.flatMap(o => o.mismatches.map(m => ({ k: o.k, w: o.window, ...m })));
    process.stderr.write(`bigk solid-branch mismatches=${mism.length}\n`);
    if (mism.length) process.stderr.write(JSON.stringify(mism.slice(0, 20)) + '\n');
  }
  process.stderr.write(`total ${Date.now() - t0}ms\n`);
}

main().catch(e => { console.error(e); process.exit(1); });
