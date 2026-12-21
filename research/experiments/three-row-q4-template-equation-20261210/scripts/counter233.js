// counter233.js: exact structural counter for the (2,3,3) profile family
// (K2104 next task 2: counting-structure characterization of the |u|=8
// big-union class — the largest m^-4 tier member).
//
// Model: 3xm q=4 row-full (K1671). A (2,3,3) union U has rows of sizes
// {3,3,2} (8 points). Structural facts (checked here, see also
// comp3_check.js / comp3_211free.js in this kit):
//   - a 211 (2+1+1) inside U: pair in a 3-row (3 pairs x 3 x 2 = 18 per
//     3-row) or pair in the 2-row (1 x 3 x 3 = 9): 45 candidates, each with
//     ONE true atom key; validity via the precomputed 211 VSET.
//   - a 220 (2+2 in two distinct rows) is concyclic IFF the two column sums
//     are equal (template-equation fact). Candidates: (2-row x 3-row) x 2
//     plus (3-row x 3-row): 15 sum checks.
//   - **comp3 EXISTS for (2,3,3)** (unlike (2,2,3), where it is impossible):
//     three unit squares rows {0,1}/{0,1,2}/{0,1,2} at m=4 cover the union.
//     The (2,2,3) impossibility proof needs a single 3-row; with two 3-rows,
//     3a x 3b 220s (up to 9) make all-220 coverings possible.
//   - **211-free (2,3,3) unions exist and are common** (42% at m=9), so a
//     211-driver (the (2,2,3) schema) is INCOMPLETE here. This counter
//     therefore enumerates ALL column choices directly: complete by
//     construction, no driver branch needed.
//
// Counting: T counts (U, covering atom-triple) incidences, comps[k] =
// triples with k 220s (k = 0..3). Family total (sum of the 3 perm keys)
// validates against the published heavy-verifier CLASS_COUNTS['2,3,3']
// (m=4..12 embedded). Mirror symmetry T('2,3,3') = T('3,3,2') per m.
// Staircase self-check per m: T(m) = sum over classes (m - span) * w_class
// where w_class = perU = per-placement comps vector (e.c / e.n, integer by
// translation invariance) and the class has exactly m - span placements.
//
// Usage:
//   MMIN=4 MMAX=12 node counter233.js
//   MMIN=4 MMAX=8 VAL=1 node counter233.js     # + 220<->det4zero cross-check
//   MMIN=12 MMAX=12 SPANTAB=1 node counter233.js  # + per-key per-comp B(s) table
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
const PUB32 = 142473730;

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

function countM(m, vset) {
  const totals = {};   // pk -> [comp0..comp3]
  const classes = new Map(); // nk -> {span, n, c[4], key}
  const C2 = combos(m, 2), C3 = combos(m, 3);
  const uPts = new Int32Array(8);
  const aMask = new Int32Array(48);
  const aW = new Uint8Array(48);
  const VAL = process.env.VAL === '1';
  let valBad = 0;
  for (const arr of ARRS) {
    const pk = arr.join(',');
    const sel = [arr[0] === 2 ? C2 : C3, arr[1] === 2 ? C2 : C3, arr[2] === 2 ? C2 : C3];
    for (const r0 of sel[0]) for (const r1 of sel[1]) for (const r2c of sel[2]) {
      const rows = [r0, r1, r2c];
      let nU = 0;
      for (let r = 0; r < 3; r++) for (const c of rows[r]) uPts[nU++] = r * 4096 + c;
      // ---- 211s (45 candidates, VSET lookup) ----
      let na = 0;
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
            }
          }
        }
      }
      // ---- 220s (equal column sums in two distinct rows) ----
      for (let i = 0; i < 3; i++) for (let j = i + 1; j < 3; j++) {
        const ri = rows[i], rj = rows[j];
        for (let a = 0; a < ri.length; a++) for (let b = a + 1; b < ri.length; b++) {
          const s = ri[a] + ri[b], lo = Math.min(ri[a], ri[b]), hi = Math.max(ri[a], ri[b]);
          for (let c = 0; c < rj.length; c++) for (let d = c + 1; d < rj.length; d++) {
            if (s === rj[c] + rj[d]) {
              if (VAL && !det4zero([[lo, i], [hi, i], [rj[c], j], [rj[d], j]])) valBad++;
              let mask = 0;
              const p0 = i * 4096 + lo, p1 = i * 4096 + hi, p2 = j * 4096 + rj[c], p3 = j * 4096 + rj[d];
              for (let t = 0; t < nU; t++) { const v = uPts[t]; if (v === p0 || v === p1 || v === p2 || v === p3) mask |= (1 << t); }
              aMask[na] = mask; aW[na] = 1; na++;
            }
          }
        }
      }
      if (na < 3) continue;
      const full = (1 << nU) - 1;
      const comps = [0, 0, 0, 0];
      let any = false;
      for (let i = 0; i < na; i++) {
        const mi = aMask[i];
        for (let j = i + 1; j < na; j++) {
          const mij = mi | aMask[j];
          for (let k = j + 1; k < na; k++) {
            if ((mij | aMask[k]) === full) { comps[aW[i] + aW[j] + aW[k]]++; any = true; }
          }
        }
      }
      if (!any) continue;
      const cell = totals[pk] || (totals[pk] = [0, 0, 0, 0]);
      for (let c = 0; c < 4; c++) cell[c] += comps[c];
      // class record
      let mnC = Infinity, mxC = -Infinity;
      for (let r = 0; r < 3; r++) for (const c of rows[r]) { if (c < mnC) mnC = c; if (c > mxC) mxC = c; }
      const nk = pk + '|' + rows[0].map(c => c - mnC).join(',') + '|' + rows[1].map(c => c - mnC).join(',') + '|' + rows[2].map(c => c - mnC).join(',');
      let e = classes.get(nk);
      if (!e) { e = { span: mxC - mnC, n: 0, c: [0, 0, 0, 0], key: pk }; classes.set(nk, e); }
      e.n++;
      for (let c = 0; c < 4; c++) e.c[c] += comps[c];
    }
  }
  return { totals, classes, valBad };
}

function main() {
  const MMIN = parseInt(process.env.MMIN || '4', 10);
  const MMAX = parseInt(process.env.MMAX || '12', 10);
  const globalClasses = new Map(); // nk -> {span, c[4] first-seen, nFirst, viol}
  let allOk = true;
  const famTraj = [];
  for (let m = MMIN; m <= MMAX; m++) {
    const t0 = Date.now();
    const vset = enumerate211(m);
    const { totals, classes, valBad } = countM(m, vset);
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
    if (!mirrorOk) allOk = false;
    if (valBad > 0) allOk = false;
    // per-placement comps vector perU = e.c / e.n. Translations preserve
    // 211/220 concyclicity and covering, so every placement in a translation
    // class has the SAME comps vector: e.c[c] must be divisible by e.n and
    // perU an integer vector. Also the class must have exactly m - span
    // placements inside [0, m).
    let perIntOk = true, nOk = true;
    for (const [, e] of classes) {
      e.perU = e.c.map(x => x / e.n);
      for (let c = 0; c < 4; c++) if (e.c[c] % e.n !== 0) perIntOk = false;
      if (e.n !== m - e.span) nOk = false;
    }
    if (!perIntOk || !nOk) allOk = false;
    // staircase self-check: T(m) = sum over classes (m - span) * sum(perU)
    let stair = 0;
    for (const [, e] of classes) stair += (m - e.span) * (e.perU[0] + e.perU[1] + e.perU[2] + e.perU[3]);
    const stairOk = stair === famTot;
    if (!stairOk) allOk = false;
    // m-independence of the per-placement comps vector perU
    let viol = 0, newCls = 0;
    for (const [nk, e] of classes) {
      const g = globalClasses.get(nk);
      if (g) {
        for (let c = 0; c < 4; c++) if (g.perU[c] !== e.perU[c]) { viol++; break; }
      } else { globalClasses.set(nk, { span: e.span, perU: e.perU.slice(), key: e.key, firstSeen: m }); newCls++; }
    }
    famTraj.push({ m, famTot, comps: fam });
    console.log(JSON.stringify({
      m, famTot, pub, ok, mirrorOk, stairOk, perIntOk, nOk, comps: fam, comp3: fam[3],
      classes: classes.size, newCls, mIndepViol: viol, ms: Date.now() - t0, valBad
    }));
  }
  // span table: per-visit B(s) per key per comp = sum of perU over merged
  // classes of span s (per translation of each class), plus class count n(s)
  console.log('# (2,3,3) span table (m=' + MMIN + '..' + MMAX + ', classes=' + globalClasses.size + ')');
  const bySpan = new Map();
  for (const [, g] of globalClasses) {
    const s = g.span;
    let row = bySpan.get(s);
    if (!row) { row = { n: 0, keys: {} }; bySpan.set(s, row); }
    row.n++;
    row.keys[g.key] = row.keys[g.key] || [0, 0, 0, 0];
    for (let c = 0; c < 4; c++) row.keys[g.key][c] += g.perU[c];
  }
  const spans = Array.from(bySpan.keys()).sort((a, b) => a - b);
  for (const s of spans) {
    const row = bySpan.get(s);
    const parts = ['2,3,3', '3,2,3', '3,3,2'].map(k => row.keys[k] ? row.keys[k].join(',') : '-');
    console.log('span ' + s + ' -> n=' + row.n + ' B=' + parts.join(' '));
  }
  // staircase reconstruction of the trajectory from the merged table
  // (a class of span s first seen at m0 exists at every m >= m0 with
  //  m - span placements, each contributing sum(perU); span > m-1 impossible)
  let reconOk = true;
  for (const ft of famTraj) {
    const m = ft.m;
    let sum = 0;
    for (const [, g] of globalClasses) {
      if (g.firstSeen > m || g.span > m - 1) continue;
      sum += (m - g.span) * (g.perU[0] + g.perU[1] + g.perU[2] + g.perU[3]);
    }
    const ok = sum === ft.famTot;
    if (!ok) reconOk = false;
    console.log('staircase reconstruction at m=' + m + ': ' + sum + ' vs ' + ft.famTot + ' ' + (ok ? 'PASS' : 'FAIL'));
  }
  if (!reconOk) allOk = false;
  console.log('# family trajectory:', JSON.stringify(famTraj));
  console.log(allOk ? 'VALIDATION ALL PASS' : 'VALIDATION FAILED');
}

main();
