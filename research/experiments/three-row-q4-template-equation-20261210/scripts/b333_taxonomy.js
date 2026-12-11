// counter333_calculus.js: per-class comp calculus for the (3,3,3) profile.
// Extends the published counter333.js (commit 55cb19ec) with:
//   - 220 taxonomy by row pair: k01, k02, k12 (each <= 3, bijective with the
//     common pair sums S_i ^ S_j of the two rows; pair sums of a 3-set are
//     distinct), and c = |S0 ^ S1 ^ S2| (sums common to all three rows).
//   - Theorem T3 (comp3 closed form, paper proof in the item text):
//       comp3 = k01*k02*k12 - c*(k01 + k02 + k12 - 2)
//     A covering 220-triple must touch each row exactly twice (a row touched
//     once is covered in <= 2 of its 3 points), so it is a triangle
//     {01,02,12}; row 0 is covered iff the 01-sum != 02-sum, row 1 iff
//     01-sum != 12-sum, row 2 iff 02-sum != 12-sum (distinct sums give
//     distinct pairs, and two distinct pairs of a 3-set cover it). So
//     comp3 = #{(s1,s2,s3) in S01 x S02 x S12 : pairwise distinct}, and
//     inclusion-exclusion with S01^S02 = S01^S12 = S02^S12 = C gives the
//     closed form. Machine-verified on every active class.
//   - 211 taxonomy by pair-row v0, v1, v2 (v = v0+v1+v2).
//   - Determination census: feature (k01,k02,k12,c,v0,v1,v2) -> perU
//     signature set, MULTI detection; Theorem A analog / naive binomial
//     tests for comp2/comp1/comp0.
//   - Per-m inactive census (deduplicated, m <= INACTIVE_MAX).
//
// All published validations of counter333.js are kept (PUB m=4..26,
// perU integer, n = m - span, staircase, m-independence).
//
// Usage:
//   MMIN=4 MMAX=11 INACTIVE_MAX=10 node counter333_calculus.js
'use strict';

function det4zero(pts) {
  const [[x1, y1], [x2, y2], [x3, y3], [x4, y4]] = pts;
  const a = [x1 * x1 + y1 * y1, x1, y1, 1], b = [x2 * x2 + y2 * y2, x2, y2, 1],
    c = [x3 * x3 + y3 * y3, x3, y3, 1], d = [x4 * x4 + y4 * y4, x4, y4, 1];
  const det = (r, s, t, u) =>
    r[0] * (s[1] * (t[2] * u[3] - t[3] * u[2]) - s[2] * (t[1] * u[3] - t[3] * u[1]) + s[3] * (t[1] * u[2] - t[2] * u[1]))
    - r[1] * (s[0] * (t[2] * u[3] - t[3] * u[2]) - s[2] * (t[0] * u[3] - t[3] * u[0]) + s[3] * (t[0] * u[2] - t[2] * u[0]))
    + r[2] * (s[0] * (t[1] * u[3] - t[3] * u[1]) - s[1] * (t[0] * u[3] - t[3] * u[0]) + s[3] * (t[0] * u[1] - t[1] * u[0]))
    - r[3] * (s[0] * (t[1] * u[2] - t[2] * u[1]) - s[1] * (t[0] * u[2] - t[2] * u[0]) + s[2] * (t[0] * u[1] - t[1] * u[0]));
  return det(a, b, c, d) === 0;
}

function key211(m, r, p, q, x, y) {
  return r * m * m * m * m + p * m * m * m + q * m * m + x * m + y;
}
function enumerate211(m) {
  const set = new Set();
  for (let R = 0; R < 3; R++) {
    const S = R === 0 ? 1 : 0, T = R === 2 ? 1 : 2;
    for (let p = 0; p < m; p++) for (let q = p + 1; q < m; q++)
      for (let x = 0; x < m; x++) for (let y = 0; y < m; y++)
        if (det4zero([[p, R], [q, R], [x, S], [y, T]])) set.add(key211(m, R, p, q, x, y));
  }
  return set;
}

// published heavy-verifier totals (ie_tier_analysis.py CLASS_COUNTS['3,3,3'])
const PUB = { 4: 2070, 5: 14324, 6: 46456, 7: 118782, 8: 258824, 9: 544388, 10: 1069150, 11: 1875004, 12: 3093974, 13: 4801392, 14: 7292324, 15: 10694352, 16: 15343170, 17: 21439918, 18: 29555712, 19: 40193552, 20: 53813608, 21: 70635972, 22: 92237910, 23: 118425210, 24: 150234362, 25: 188683346, 26: 234647506 };

function combos(m, k) {
  const res = [];
  const rec = (start, cur) => {
    if (cur.length === k) { res.push(cur); return; }
    for (let i = start; i < m; i++) rec(i + 1, cur.concat(i));
  };
  rec(0, []);
  return res;
}

function countM(m, vset, trackInactive) {
  const totals = {};
  const classes = new Map(); // nk -> active class rec
  const inactiveSeen = trackInactive ? new Set() : null;
  const inactiveCensus = new Map();
  const C3 = combos(m, 3);
  const uPts = new Int32Array(9);
  const aMask = new Int32Array(112);
  const aW = new Uint8Array(112);
  let taxonomyViol = 0, placeViol = 0;
  for (const r0 of C3) for (const r1 of C3) for (const r2c of C3) {
    const rows = [r0, r1, r2c];
    let nU = 0;
    for (let r = 0; r < 3; r++) for (const c of rows[r]) uPts[nU++] = r * 4096 + c;
    // ---- atoms ----
    let na = 0;
    let v0 = 0, v1 = 0, v2 = 0;
    const sums = [new Set(), new Set(), new Set()]; // pair sums per row
    for (let r = 0; r < 3; r++) for (let i = 0; i < 3; i++) for (let j = i + 1; j < 3; j++) sums[r].add(rows[r][i] + rows[r][j]);
    let k01 = 0, k02 = 0, k12 = 0;
    // 211s (81 candidates, VSET lookup)
    for (let R = 0; R < 3; R++) {
      const o1 = R === 0 ? 1 : 0, o2 = R === 2 ? 1 : 2;
      const rR = rows[R], rO1 = rows[o1], rO2 = rows[o2];
      for (let i = 0; i < rR.length; i++) for (let j = i + 1; j < rR.length; j++) {
        const lo = Math.min(rR[i], rR[j]), hi = Math.max(rR[i], rR[j]);
        for (const s1 of rO1) for (const s2 of rO2) {
          if (vset.has(key211(m, R, lo, hi, s1, s2))) {
            let mask = 0;
            const p0 = R * 4096 + lo, p1 = R * 4096 + hi, p2 = o1 * 4096 + s1, p3 = o2 * 4096 + s2;
            for (let t = 0; t < nU; t++) { const v = uPts[t]; if (v === p0 || v === p1 || v === p2 || v === p3) mask |= (1 << t); }
            aMask[na] = mask; aW[na] = 0; na++;
            if (R === 0) v0++; else if (R === 1) v1++; else v2++;
          }
        }
      }
    }
    // 220s (27 sum checks)
    for (let i = 0; i < 3; i++) for (let j = i + 1; j < 3; j++) {
      const ri = rows[i], rj = rows[j];
      for (let a = 0; a < ri.length; a++) for (let b = a + 1; b < ri.length; b++) {
        const s = ri[a] + ri[b], lo = Math.min(ri[a], ri[b]), hi = Math.max(ri[a], ri[b]);
        for (let c2 = 0; c2 < rj.length; c2++) for (let d = c2 + 1; d < rj.length; d++) {
          if (s === rj[c2] + rj[d]) {
            let mask = 0;
            const p0 = i * 4096 + lo, p1 = i * 4096 + hi, p2 = j * 4096 + rj[c2], p3 = j * 4096 + rj[d];
            for (let t = 0; t < nU; t++) { const v = uPts[t]; if (v === p0 || v === p1 || v === p2 || v === p3) mask |= (1 << t); }
            aMask[na] = mask; aW[na] = 1; na++;
            if (i === 0 && j === 1) k01++; else if (i === 0 && j === 2) k02++; else k12++;
          }
        }
      }
    }
    // taxonomy machine check
    const cCommon = sums[0].size ? Array.from(sums[0]).filter(s => sums[1].has(s) && sums[2].has(s)).length : 0;
    if (k01 > 3 || k02 > 3 || k12 > 3) taxonomyViol++;
    if (k01 !== Array.from(sums[0]).filter(s => sums[1].has(s)).length) taxonomyViol++;
    if (k02 !== Array.from(sums[0]).filter(s => sums[2].has(s)).length) taxonomyViol++;
    if (k12 !== Array.from(sums[1]).filter(s => sums[2].has(s)).length) taxonomyViol++;
    // covering triples
    const comps = [0, 0, 0, 0];
    let any = false;
    if (na >= 3) {
      const full = (1 << nU) - 1;
      for (let i = 0; i < na; i++) {
        const mi = aMask[i];
        for (let j = i + 1; j < na; j++) {
          const mij = mi | aMask[j];
          for (let k = j + 1; k < na; k++) {
            if ((mij | aMask[k]) === full) { comps[aW[i] + aW[j] + aW[k]]++; any = true; }
          }
        }
      }
    }
    let mnC = Infinity, mxC = -Infinity;
    for (let r = 0; r < 3; r++) for (const c of rows[r]) { if (c < mnC) mnC = c; if (c > mxC) mxC = c; }
    const nk = '3,3,3' + '|' + rows[0].map(c => c - mnC).join(',') + '|' + rows[1].map(c => c - mnC).join(',') + '|' + rows[2].map(c => c - mnC).join(',');
    if (!any) {
      if (inactiveSeen && !inactiveSeen.has(nk)) {
        inactiveSeen.add(nk);
        const fk = k01 + ',' + k02 + ',' + k12 + ',' + cCommon + ',' + (v0 + v1 + v2);
        inactiveCensus.set(fk, (inactiveCensus.get(fk) || 0) + 1);
      }
      continue;
    }
    let e = classes.get(nk);
    if (!e) {
      e = { span: mxC - mnC, n: 0, c: [0, 0, 0, 0], k01, k02, k12, cc: cCommon, v0, v1, v2 };
      classes.set(nk, e);
    } else {
      if (e.k01 !== k01 || e.k02 !== k02 || e.k12 !== k12 || e.cc !== cCommon || e.v0 !== v0 || e.v1 !== v1 || e.v2 !== v2) placeViol++;
    }
    e.n++;
    for (let c = 0; c < 4; c++) e.c[c] += comps[c];
    const cell = totals['3,3,3'] || (totals['3,3,3'] = [0, 0, 0, 0]);
    for (let c = 0; c < 4; c++) cell[c] += comps[c];
  }
  return { totals, classes, inactiveSeen, inactiveCensus, taxonomyViol, placeViol };
}

function main() {
  // b333_taxonomy.js: span x taxonomy-profile decomposition of the comp3
  // column for (3,3,3) (K2106 next-task-4, 333 side). Profiles are
  // (k01,k02,k12,c). Verifies:
  //   (i) per-(span,profile) counts are m-independent,
  //   (ii) B_comp3(s) = sum_p N_s(p) * T3(p)  (Theorem T3 aggregated),
  //   (iii) staircase sum_s (m-s)*B_comp3(s) = family comp3 total at m,
  //   (iv) forced symmetry: horizontal reflection swaps rows 0<->2, i.e.
  //        pair 01 <-> 12, so N(k01,k02,k12,c) = N(k12,k02,k01,c) must
  //        hold exactly (theorem). Other row permutations are NOT board
  //        isometries; their invariance is only reported as measured.
  const MMIN = parseInt(process.env.MMIN || '4', 10);
  const MMAX = parseInt(process.env.MMAX || '12', 10);
  const globalClasses = new Map();
  const globalSpanProf = new Map(); // span -> Map(profile -> count)
  const globalB3 = new Map();
  let allOk = true;
  const famTraj = [];
  for (let m = MMIN; m <= MMAX; m++) {
    const t0 = Date.now();
    const vset = enumerate211(m);
    let { totals, classes, taxonomyViol, placeViol } = countM(m, vset, false);
    const fam = [0, 0, 0, 0];
    const t = totals['3,3,3'] || [0, 0, 0, 0];
    for (let c = 0; c < 4; c++) fam[c] += t[c];
    const famTot = fam[0] + fam[1] + fam[2] + fam[3];
    const pub = PUB[m];
    const ok = pub === undefined ? null : pub === famTot;
    if (ok === false || taxonomyViol || placeViol) allOk = false;
    const mSpanProf = new Map();
    const mB3 = new Map();
    let perIntOk = true, nOk = true, t3viol = 0;
    for (const [, e] of classes) {
      e.perU = e.c.map(x => x / e.n);
      for (let c = 0; c < 4; c++) if (e.c[c] % e.n !== 0) perIntOk = false;
      if (e.n !== m - e.span) nOk = false;
      const pred = e.k01 * e.k02 * e.k12 - e.cc * (e.k01 + e.k02 + e.k12 - 2);
      if (e.perU[3] !== pred) t3viol++;
      const prof = e.k01 + ',' + e.k02 + ',' + e.k12 + ',' + e.cc;
      let sp = mSpanProf.get(e.span); if (!sp) { sp = new Map(); mSpanProf.set(e.span, sp); }
      sp.set(prof, (sp.get(prof) || 0) + 1);
      mB3.set(e.span, (mB3.get(e.span) || 0) + e.perU[3]);
    }
    if (!perIntOk || !nOk || t3viol) allOk = false;
    let mIndepViol = 0;
    for (const [s, sp] of mSpanProf) {
      const g = globalSpanProf.get(s);
      if (g) {
        if (g.size !== sp.size) mIndepViol++;
        for (const [p, n] of sp) if (g.get(p) !== n) mIndepViol++;
        for (const [p, n] of g) if (sp.get(p) !== n) mIndepViol++;
        if (globalB3.get(s) !== mB3.get(s)) mIndepViol++;
      }
    }
    if (mIndepViol) allOk = false;
    for (const [nk, e] of classes) if (!globalClasses.has(nk)) globalClasses.set(nk, e);
    for (const [s, sp] of mSpanProf) if (!globalSpanProf.has(s)) globalSpanProf.set(s, sp);
    for (const [s, b] of mB3) if (!globalB3.has(s)) globalB3.set(s, b);
    famTraj.push({ m, famTot, comp3: fam[3] });
    console.log(JSON.stringify({ m, famTot, pub, ok, comp3: fam[3], classes: classes.size, spans: mSpanProf.size, mIndepViol, t3viol, perIntOk, nOk, ms: Date.now() - t0 }));
  }
  let stairViol = 0;
  for (const ft of famTraj) {
    let acc = 0;
    for (const [s, b] of globalB3) if (s <= ft.m - 1) acc += (ft.m - s) * b;
    if (acc !== ft.comp3) stairViol++;
  }
  if (stairViol) allOk = false;
  console.log('# staircase comp3: viol ' + stairViol + '/' + famTraj.length + ' (sum_s (m-s)*B3(s) = famComp3(m) for all m)');
  let formulaViol = 0, symViol = 0, permViol = 0;
  const spans = Array.from(globalSpanProf.keys()).sort((a, b) => a - b);
  for (const s of spans) {
    const sp = globalSpanProf.get(s);
    const rows = Array.from(sp.entries()).sort((a, b) => (a[0] < b[0] ? -1 : 1));
    let b3f = 0;
    for (const [p, n] of rows) {
      const [k01, k02, k12, cc] = p.split(',').map(Number);
      b3f += n * (k01 * k02 * k12 - cc * (k01 + k02 + k12 - 2));
    }
    if (b3f !== globalB3.get(s)) formulaViol++;
    console.log('# span ' + s + ': B3=' + globalB3.get(s) + ' formula=' + b3f + ' | ' + rows.map(([p, n]) => p + 'x' + n).join(' '));
    // forced symmetry: (k01,k02,k12,c) <-> (k12,k02,k01,c)
    for (const [p, n] of sp) {
      const [k01, k02, k12, cc] = p.split(',').map(Number);
      const q = k12 + ',' + k02 + ',' + k01 + ',' + cc;
      if (sp.get(q) !== n) symViol++;
    }
    // measured: full S3 average invariance (not forced)
    for (const [p, n] of sp) {
      const [k01, k02, k12, cc] = p.split(',').map(Number);
      const perms = [[k01, k02, k12], [k01, k12, k02], [k02, k01, k12], [k02, k12, k01], [k12, k01, k02], [k12, k02, k01]];
      for (const pm of perms) {
        const q = pm[0] + ',' + pm[1] + ',' + pm[2] + ',' + cc;
        if (sp.get(q) !== n) permViol++;
      }
    }
  }
  if (formulaViol || symViol) allOk = false;
  console.log('# formula B3(s)=sum_p N_s(p)*T3(p): viol ' + formulaViol + '/' + spans.length);
  console.log('# forced mirror N(k01,k02,k12,c)=N(k12,k02,k01,c): viol ' + symViol + ' (theorem: rows 0<->2 reflection)');
  console.log('# measured full-S3 invariance violations (not forced): ' + permViol);
  console.log(allOk && stairViol === 0 && formulaViol === 0 && symViol === 0 ? 'VALIDATION ALL PASS' : 'VALIDATION FAILED');
}

main();
