// counter233_calculus.js: per-class comp calculus for the (2,3,3) profile family.
// Extends the published counter233.js (commit 55cb19ec) with:
//   - Theorem K233 (220 taxonomy by row-pair): kA, kB in {0,1} (220s between
//     the 2-row and each 3-row), kC <= 3 (220s between the two 3-rows,
//     bijective with common pair sums), so k = kA+kB+kC <= 5. Paper proof:
//     pair sums of a 3-set are distinct; the 2-row has a single pair sum.
//   - Theorem C3 (comp3 closed form, paper proof in the item text):
//       comp3 = (kA+kB)*C(kC,2) + kA*kB*(kC-1)
//     Covering 220-triples are exactly {A,C,C}, {B,C,C} (always cover:
//     two distinct pairs of a 3-set cover it, A/B cover the 2-row) and
//     {A,B,C} with the C-sum != s2 (if the C shares the sum s2 with A and
//     B, its pairs coincide with A's r3a pair and B's r3b pair and the
//     third points of both 3-rows stay uncovered). {C,C,C} never covers
//     the 2-row. Machine-verified on every active class.
//   - 211 taxonomy by pair-row: v2 (pair in the 2-row), va, vb (pair in each
//     3-row); v = v2+va+vb.
//   - Activity census: inactive classes (no covering triple) are censused
//     per m by (kA,kB,kC,v) — the K2105 next-task-3 analog for (2,3,3).
//     Inactive classes are NOT stored as objects (memory); the per-m count
//     and histogram are exact, deduplicated by class key.
//   - Theorem A analog test: comp2 ?= C(k,2)*v (expected to FAIL here; the
//     census quantifies the deviation), comp1 ?= k*C(v,2), comp0 ?= C(v,3),
//     and the {C,C}-pair lower bound comp2 >= C(kC,2)*v2.
//   - Determination census: feature vector (kA,kB,kC,v2,va,vb) -> set of
//     perU comp signatures, with full MULTI-bucket listings.
//
// All published validations of counter233.js are kept (PUB family totals
// m=4..15, mirror, perU integer, n = m - span, staircase reconstruction,
// per-U m-independence).
//
// Usage:
//   MMIN=4 MMAX=12 node counter233_calculus.js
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

// published heavy-verifier family totals (ie_tier_analysis.py CLASS_COUNTS['2,3,3'])
const PUB = { 4: 6388, 5: 25638, 6: 63162, 7: 130742, 8: 238744, 9: 422638, 10: 723432, 11: 1134610, 12: 1694576, 13: 2410828, 14: 3366534, 15: 4569338 };

const ARRS = [[2, 3, 3], [3, 2, 3], [3, 3, 2]];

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
  const totals = {};   // pk -> [comp0..comp3]
  const classes = new Map(); // nk -> {span, n, c[4], key, kA,kB,kC, v2,va,vb} (ACTIVE only)
  const inactiveSeen = trackInactive ? new Set() : null; // nk strings, per-m dedupe
  const inactiveCensus = new Map(); // (kA,kB,kC,v) -> class count (per m)
  const inactiveKHist = new Map(); // k -> class count (per m)
  const C2 = combos(m, 2), C3 = combos(m, 3);
  const uPts = new Int32Array(8);
  const aMask = new Int32Array(48);
  const aW = new Uint8Array(48);
  let taxonomyViol = 0, placeViol = 0, activityViol = 0;
  for (const arr of ARRS) {
    const pk = arr.join(',');
    const r2i = arr.indexOf(2);
    const t1 = [0, 1, 2].filter(r => r !== r2i)[0];
    const t2 = [0, 1, 2].filter(r => r !== r2i)[1];
    const sel = [arr[0] === 2 ? C2 : C3, arr[1] === 2 ? C2 : C3, arr[2] === 2 ? C2 : C3];
    for (const r0 of sel[0]) for (const r1 of sel[1]) for (const r2c of sel[2]) {
      const rows = [r0, r1, r2c];
      let nU = 0;
      for (let r = 0; r < 3; r++) for (const c of rows[r]) uPts[nU++] = r * 4096 + c;
      // ---- atoms ----
      let na = 0;
      let kA = 0, kB = 0, kC = 0, v2 = 0, va = 0, vb = 0;
      // 211s (45 candidates, VSET lookup)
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
              if (R === r2i) v2++; else if (R === t1) va++; else vb++;
            }
          }
        }
      }
      // 220s (equal column sums in two distinct rows)
      for (let i = 0; i < 3; i++) for (let j = i + 1; j < 3; j++) {
        const ri = rows[i], rj = rows[j];
        for (let a = 0; a < ri.length; a++) for (let b = a + 1; b < ri.length; b++) {
          const s = ri[a] + ri[b], lo = Math.min(ri[a], ri[b]), hi = Math.max(ri[a], ri[b]);
          for (let c = 0; c < rj.length; c++) for (let d = c + 1; d < rj.length; d++) {
            if (s === rj[c] + rj[d]) {
              let mask = 0;
              const p0 = i * 4096 + lo, p1 = i * 4096 + hi, p2 = j * 4096 + rj[c], p3 = j * 4096 + rj[d];
              for (let t = 0; t < nU; t++) { const v = uPts[t]; if (v === p0 || v === p1 || v === p2 || v === p3) mask |= (1 << t); }
              aMask[na] = mask; aW[na] = 1; na++;
              const has2 = (i === r2i || j === r2i), hasT1 = (i === t1 || j === t1);
              if (has2 && hasT1) kA++; else if (has2) kB++; else kC++;
            }
          }
        }
      }
      // Theorem K233 machine check (paper proof: 3-set pair sums distinct)
      if (kA > 1 || kB > 1 || kC > 3 || kA + kB + kC > 5) taxonomyViol++;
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
      const nk = pk + '|' + rows[0].map(c => c - mnC).join(',') + '|' + rows[1].map(c => c - mnC).join(',') + '|' + rows[2].map(c => c - mnC).join(',');
      if (!any) {
        if (inactiveSeen && !inactiveSeen.has(nk)) {
          inactiveSeen.add(nk);
          const fk = kA + ',' + kB + ',' + kC + ',' + (v2 + va + vb);
          inactiveCensus.set(fk, (inactiveCensus.get(fk) || 0) + 1);
          const k = kA + kB + kC;
          inactiveKHist.set(k, (inactiveKHist.get(k) || 0) + 1);
          // Activity theorem machine check: (kA+kB >= 1 && kC >= 2) => active
          // (paper proof: A (or B) covers the 2-row; two distinct type-C
          //  atoms have distinct pairs in BOTH 3-rows, and two distinct
          //  pairs of a 3-set cover it). Hence k >= 4 => active.
          if (kA + kB >= 1 && kC >= 2) activityViol++;
        }
        continue;
      }
      let e = classes.get(nk);
      if (!e) {
        e = { span: mxC - mnC, n: 0, c: [0, 0, 0, 0], key: pk, kA, kB, kC, v2, va, vb };
        classes.set(nk, e);
      } else {
        // translation invariance of the taxonomy (machine check)
        if (e.kA !== kA || e.kB !== kB || e.kC !== kC || e.v2 !== v2 || e.va !== va || e.vb !== vb) placeViol++;
      }
      e.n++;
      for (let c = 0; c < 4; c++) e.c[c] += comps[c];
      const cell = totals[pk] || (totals[pk] = [0, 0, 0, 0]);
      for (let c = 0; c < 4; c++) cell[c] += comps[c];
    }
  }
  return { totals, classes, inactiveSeen, inactiveCensus, inactiveKHist, taxonomyViol, placeViol, activityViol };
}

function main() {
  const MMIN = parseInt(process.env.MMIN || '4', 10);
  const MMAX = parseInt(process.env.MMAX || '12', 10);
  const globalClasses = new Map(); // nk -> active class rec (first seen)
  let allOk = true;
  const famTraj = [];
  for (let m = MMIN; m <= MMAX; m++) {
    const t0 = Date.now();
    const vset = enumerate211(m);
    const trackInactive = m <= (parseInt(process.env.INACTIVE_MAX || '11', 10));
    let { totals, classes, inactiveSeen, inactiveCensus, inactiveKHist, taxonomyViol, placeViol, activityViol } = countM(m, vset, trackInactive);
    const fam = [0, 0, 0, 0];
    for (const pk of ['2,3,3', '3,2,3', '3,3,2']) {
      const t = totals[pk] || [0, 0, 0, 0];
      for (let c = 0; c < 4; c++) fam[c] += t[c];
    }
    const famTot = fam[0] + fam[1] + fam[2] + fam[3];
    const pub = PUB[m];
    const ok = pub === undefined ? null : pub === famTot;
    if (ok === false) allOk = false;
    const t233 = (totals['2,3,3'] || [0, 0, 0, 0]).reduce((a, b) => a + b, 0);
    const t332 = (totals['3,3,2'] || [0, 0, 0, 0]).reduce((a, b) => a + b, 0);
    const mirrorOk = t233 === t332;
    if (!mirrorOk || taxonomyViol || placeViol || activityViol) allOk = false;
    let perIntOk = true, nOk = true;
    for (const [, e] of classes) {
      e.perU = e.c.map(x => x / e.n);
      for (let c = 0; c < 4; c++) if (e.c[c] % e.n !== 0) perIntOk = false;
      if (e.n !== m - e.span) nOk = false;
    }
    if (!perIntOk || !nOk) allOk = false;
    let stair = 0;
    for (const [, e] of classes) stair += (m - e.span) * (e.perU[0] + e.perU[1] + e.perU[2] + e.perU[3]);
    const stairOk = stair === famTot;
    if (!stairOk) allOk = false;
    // merge active into global map with m-independence check
    let viol = 0, newCls = 0;
    for (const [nk, e] of classes) {
      const g = globalClasses.get(nk);
      if (g) {
        for (let c = 0; c < 4; c++) if (g.perU[c] !== e.perU[c]) { viol++; break; }
        if (g.kA !== e.kA || g.kB !== e.kB || g.kC !== e.kC || g.v2 !== e.v2 || g.va !== e.va || g.vb !== e.vb) viol++;
      } else { globalClasses.set(nk, e); newCls++; }
    }
    famTraj.push({ m, famTot, comps: fam });
    console.log(JSON.stringify({
      m, famTot, pub, ok, mirrorOk, stairOk, perIntOk, nOk, comps: fam, comp3: fam[3],
      classes: classes.size, inactive: inactiveSeen ? inactiveSeen.size : -1, newCls, mIndepViol: viol,
      taxonomyViol, placeViol, activityViol, ms: Date.now() - t0
    }));
    // per-m inactive census (exact, deduplicated; skipped for m > INACTIVE_MAX)
    if (inactiveSeen) {
      const irows = Array.from(inactiveCensus.entries()).sort((a, b) => b[1] - a[1]);
      console.log('# inactive census m=' + m + ': ' + irows.length + ' buckets, ' + inactiveSeen.size + ' classes, k-hist ' + JSON.stringify(Array.from(inactiveKHist.entries()).sort((a, b) => a[0] - b[0])));
      console.log('#   top: ' + irows.slice(0, 8).map(([fk, n]) => fk + ' x' + n).join('  '));
    } else {
      console.log('# inactive census m=' + m + ': SKIPPED (m > INACTIVE_MAX, memory)');
    }
    // free per-m inactive structures before the next iteration (the previous
    // iteration's Set must not stay referenced during countM(m+1))
    inactiveSeen = null; inactiveCensus = null; inactiveKHist = null;
  }

  // ===== calculus section (active classes only) =====
  const act = Array.from(globalClasses.values());
  console.log('# active classes (cumulative): ' + act.length);

  // Theorem C3: comp3 = (kA+kB)*C(kC,2) + kA*kB*(kC-1)
  let c3viol = 0, c3checked = 0, c3examples = [];
  for (const e of act) {
    const pred = (e.kA + e.kB) * (e.kC * (e.kC - 1) / 2) + e.kA * e.kB * (e.kC - 1);
    c3checked++;
    if (e.perU[3] !== pred) {
      c3viol++;
      if (c3examples.length < 5) c3examples.push({ kA: e.kA, kB: e.kB, kC: e.kC, got: e.perU[3], pred, key: e.key, span: e.span });
    }
  }
  console.log('# Theorem C3 comp3 = (kA+kB)*C(kC,2)+kA*kB*(kC-1): checked ' + c3checked + ' viol ' + c3viol + (c3examples.length ? ' examples ' + JSON.stringify(c3examples) : ''));

  // Theorem A analog and naive binomial tests
  const tests = [
    ['A23: comp2 = C(k,2)*v', e => { const k = e.kA + e.kB + e.kC, v = e.v2 + e.va + e.vb; return e.perU[2] === (k * (k - 1) / 2) * v; }],
    ['N1: comp1 = k*C(v,2)', e => { const k = e.kA + e.kB + e.kC, v = e.v2 + e.va + e.vb; return e.perU[1] === k * (v * (v - 1) / 2); }],
    ['N0: comp0 = C(v,3)', e => { const v = e.v2 + e.va + e.vb; return e.perU[0] === v * (v - 1) * (v - 2) / 6; }],
    ['C2cc: comp2 >= C(kC,2)*v2', e => e.perU[2] >= (e.kC * (e.kC - 1) / 2) * e.v2],
  ];
  for (const [name, fn] of tests) {
    let viol = 0, ex = [];
    for (const e of act) { if (!fn(e)) { viol++; if (ex.length < 3) ex.push({ kA: e.kA, kB: e.kB, kC: e.kC, v2: e.v2, va: e.va, vb: e.vb, perU: e.perU, key: e.key, span: e.span }); } }
    console.log('# ' + name + ': viol ' + viol + '/' + act.length + (ex.length ? ' examples ' + JSON.stringify(ex) : ''));
  }

  // determination census: (kA,kB,kC,v2,va,vb) -> {signature -> count}
  const census = new Map();
  for (const e of act) {
    const fk = e.kA + ',' + e.kB + ',' + e.kC + ',' + e.v2 + ',' + e.va + ',' + e.vb;
    let sig = census.get(fk);
    if (!sig) { sig = new Map(); census.set(fk, sig); }
    const s = e.perU.join(',');
    sig.set(s, (sig.get(s) || 0) + 1);
  }
  let multi = 0;
  const rows = [];
  for (const [fk, sig] of census) {
    if (sig.size > 1) multi++;
    const tot = Array.from(sig.values()).reduce((a, b) => a + b, 0);
    for (const [s, n] of sig) rows.push({ fk, sig: s, n, frac: n / tot, multi: sig.size });
  }
  rows.sort((a, b) => b.n - a.n);
  console.log('# census: ' + census.size + ' feature vectors, ' + multi + ' with multiple signatures, ' + act.length + ' active classes');
  for (const r of rows.slice(0, 50)) console.log('# census ' + r.fk + ' -> (' + r.sig + ') x' + r.n + (r.multi > 1 ? ' MULTI(' + r.multi + ')' : ''));
  console.log('# MULTI buckets in full:');
  for (const [fk, sig] of census) {
    if (sig.size > 1) {
      const tot = Array.from(sig.values()).reduce((a, b) => a + b, 0);
      const parts = Array.from(sig.entries()).sort((a, b) => b[1] - a[1]).map(([s, n]) => '(' + s + ')x' + n);
      console.log('# MULTI ' + fk + ' total=' + tot + ' -> ' + parts.join('  '));
    }
  }

  // k-histogram of active classes
  const khist = new Map();
  for (const e of act) { const k = e.kA + e.kB + e.kC; khist.set(k, (khist.get(k) || 0) + 1); }
  console.log('# k-histogram active: ' + JSON.stringify(Array.from(khist.entries()).sort((a, b) => a[0] - b[0])));

  console.log('# family trajectory:', JSON.stringify(famTraj));
  console.log(allOk && c3viol === 0 ? 'VALIDATION ALL PASS' : 'VALIDATION FAILED (allOk=' + allOk + ' c3viol=' + c3viol + ')');
}

main();
