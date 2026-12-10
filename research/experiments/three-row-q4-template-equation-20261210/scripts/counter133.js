// counter133.js: exact structural counter for the (1,3,3) profile family
// (K2076 next task 2, first target: counting-structure characterization of
//  the big-union (1,3,3) class).
//
// Model: 3xm q=4 row-full (K1671). A (1,3,3) union U has rows of sizes
// {3,3,1} (7 points). Structural facts (proved here, checked empirically):
//   - a 211 (chord) inside U has its pair in one of the two 3-point rows
//     (the 1-point row cannot supply a pair) and its singles in the other
//     3-point row and in the 1-point row: exactly 18 candidates, each with
//     ONE true atom key (the atom (R,p,q,S,T,x,y) has (S,T) = OTHERS[R] in
//     that fixed order, so the single of row OTHERS[R][0] goes in the x slot).
//   - a 220 inside U uses a pair of each 3-point row with equal column sum
//     (same 4-concyclic argument as (1,2,3): circle through (p,A),(q,A),
//     (x,B),(y,B) forces p+q = x+y). Pair sums within a row are distinct,
//     so at most 3 valid 220s per U; comp3 (three 220s) never covers the
//     1-point row => comp3 is STRUCTURALLY IMPOSSIBLE (asserted at runtime).
//   - every triple (comp0/1/2) contains at least one 211 (a comp2 triple is
//     two 220s + one 211; 220s never touch the 1-point row, so the third
//     atom must be a 211 covering it) => enumerating unions that contain
//     >= 1 valid 211 is COMPLETE for the whole (1,3,3) family.
//
// Driver completeness (2 branches): a valid 211 atom a inside U has its
// pair-row R with 2 points in U; R is one of U's two 3-point rows, and of
// the two single rows (S,T) = OTHERS[R], exactly one is U's other 3-point
// row (branch 1: S; branch 2: T). Hence U is visited once per valid 211
// contained in it and counted exactly once, at the visit whose discoverer
// key equals the MINIMUM valid-211 key inside U (canonical).
//
// Validation: consolidated total vs the published heavy-verifier perProfile
// (ie_tier_analysis.py CLASS_COUNTS['1,3,3'], m=4..26) and, if run at m=32,
// CLASS_COUNTS_32['1,3,3'] = 2041256. Mirror symmetry T('1,3,3')=T('3,3,1')
// per m; comp3 == 0; class-level: per-U comps constant per class across m
// AND per-class union count == m - span (translation classes).
//
// Staircase decomposition: T(m) = sum over classes (m - span_c) * perU_c,
// i.e. T(m) = sum_s (m-s) * A(s) with A(s) = sum of perU over span-s classes
// (a span-s class enters at m = s+1). A(s) is printed per span: the growth
// law of A(s) is the counting-structure target.
//
// Usage:
//   MMIN=4 MMAX=26 node counter133.js
//   MMIN=4 MMAX=26 DUMPCLASSES=../output/classes133_26.json node counter133.js
'use strict';
const fs = require('fs');

// ---- 211 enumeration (verbatim from counter123.js / profile_counter.js) ----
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
const OTHERS = [[1, 2], [0, 2], [0, 1]];
function key211(m, r, p, q, x, y) {
  return r * m * m * m * m + p * m * m * m + q * m * m + x * m + y;
}
function enumerate211(m) {
  const atoms = [];
  for (let R = 0; R < 3; R++) {
    const S = OTHERS[R][0], T = OTHERS[R][1];
    for (let p = 0; p < m; p++) for (let q = p + 1; q < m; q++) {
      for (let x = 0; x < m; x++) for (let y = 0; y < m; y++) {
        if (det4zero([[p, R], [q, R], [x, S], [y, T]])) {
          atoms.push({ R, p, q, S, T, x, y, key: key211(m, R, p, q, x, y) });
        }
      }
    }
  }
  return atoms;
}

// ---- per-m counting (module-scope scratch, single-threaded) ----
let M = 0, VSET = null;
const uPts = new Int32Array(7);
const aMask = new Int32Array(24);
const aW = new Uint8Array(24);
let TOTALS = null;   // key -> [comp0..comp3]
let CLASSES = null;  // cls -> {span, n, c, key}

function processU(rows, dk) {
  let nU = 0;
  for (let r = 0; r < 3; r++) { const rr = rows[r]; for (let i = 0; i < rr.length; i++) uPts[nU++] = r * 4096 + rr[i]; }
  const pk = rows[0].length + ',' + rows[1].length + ',' + rows[2].length;
  let r3a = -1, r3b = -1, r1 = -1;
  for (let r = 0; r < 3; r++) { const L = rows[r].length; if (L === 3) { if (r3a < 0) r3a = r; else r3b = r; } else r1 = r; }
  // ---- valid 211s inside U (18 candidates, each with its ONE true key) ----
  let nv = 0, mn = Infinity;
  for (let pi = 0; pi < 2; pi++) {
    const P = pi === 0 ? r3a : r3b;          // pair row (a 3-row)
    const other3 = pi === 0 ? r3b : r3a;     // the other 3-row
    const S = OTHERS[P][0], T = OTHERS[P][1];
    const rP = rows[P], rO = rows[other3], rOne = rows[r1];
    for (let i = 0; i < 3; i++) for (let j = i + 1; j < 3; j++) {
      const lo = Math.min(rP[i], rP[j]), hi = Math.max(rP[i], rP[j]);
      for (let ii = 0; ii < 3; ii++) {
        const xs = rO[ii];
        const key = S === other3 ? key211(M, P, lo, hi, xs, rOne[0]) : key211(M, P, lo, hi, rOne[0], xs);
        if (VSET.has(key)) {
          let mask = 0;
          const p0 = P * 4096 + lo, p1 = P * 4096 + hi;
          const p2 = S * 4096 + (S === other3 ? xs : rOne[0]);
          const p3 = T * 4096 + (T === other3 ? xs : rOne[0]);
          for (let i2 = 0; i2 < nU; i2++) { const v = uPts[i2]; if (v === p0 || v === p1 || v === p2 || v === p3) mask |= (1 << i2); }
          aMask[nv] = mask; aW[nv] = 0; nv++;
          if (key < mn) mn = key;
        }
      }
    }
  }
  if (mn !== dk) return; // not canonical: a smaller-key valid 211 lives in U
  // ---- valid 220s inside U: 3-row pair x other-3-row pair, equal column sums ----
  let na = nv;
  {
    const A = rows[r3a], B = rows[r3b];
    for (let i = 0; i < 3; i++) for (let j = i + 1; j < 3; j++) {
      const sa = A[i] + A[j];
      for (let k = 0; k < 3; k++) for (let l = k + 1; l < 3; l++) {
        if (B[k] + B[l] === sa) {
          let mask = 0;
          const p0 = r3a * 4096 + A[i], p1 = r3a * 4096 + A[j], p2 = r3b * 4096 + B[k], p3 = r3b * 4096 + B[l];
          for (let i2 = 0; i2 < nU; i2++) { const v = uPts[i2]; if (v === p0 || v === p1 || v === p2 || v === p3) mask |= (1 << i2); }
          aMask[na] = mask; aW[na] = 1; na++;
        }
      }
    }
  }
  if (na < 3) return;
  const full = (1 << nU) - 1;
  const comps = [0, 0, 0, 0];
  let any = false;
  for (let i = 0; i < na; i++) for (let j = i + 1; j < na; j++) {
    const mij = aMask[i] | aMask[j];
    for (let k = j + 1; k < na; k++) {
      if ((mij | aMask[k]) === full) { comps[aW[i] + aW[j] + aW[k]]++; any = true; }
    }
  }
  if (!any) return;
  const cell = TOTALS[pk] || (TOTALS[pk] = [0, 0, 0, 0]);
  for (let c = 0; c < 4; c++) cell[c] += comps[c];
  // class record (rows sorted => canonical normalized key)
  let mnC = Infinity, mxC = -Infinity;
  for (let r = 0; r < 3; r++) for (const c of rows[r]) { if (c < mnC) mnC = c; if (c > mxC) mxC = c; }
  const nk = rows[0].slice().sort((a, b) => a - b).map(c => c - mnC).join(',') + '|' +
    rows[1].slice().sort((a, b) => a - b).map(c => c - mnC).join(',') + '|' +
    rows[2].slice().sort((a, b) => a - b).map(c => c - mnC).join(',');
  let e = CLASSES.get(nk);
  if (!e) { e = { span: mxC - mnC, n: 0, c: [0, 0, 0, 0], key: pk }; CLASSES.set(nk, e); }
  e.n++;
  for (let c = 0; c < 4; c++) e.c[c] += comps[c];
}

function countM(m, atoms) {
  M = m; VSET = new Set(atoms.map(a => a.key)); TOTALS = {}; CLASSES = new Map();
  const rows = [[], [], []];
  for (const a of atoms) {
    const R = a.R, p = a.p, q = a.q, S = a.S, T = a.T, x = a.x, y = a.y, key = a.key;
    // branch 1: R 3-row, S 3-row, T 1-row
    rows[T] = [y];
    for (let r3 = 0; r3 < m; r3++) {
      if (r3 === p || r3 === q) continue;
      rows[R] = [p, q, r3];
      for (let s2 = 0; s2 < m; s2++) {
        if (s2 === x) continue;
        for (let s3 = s2 + 1; s3 < m; s3++) {
          if (s3 === x) continue;
          rows[S] = [x, s2, s3];
          processU(rows, key);
        }
      }
    }
    // branch 2: R 3-row, S 1-row, T 3-row
    rows[S] = [x];
    for (let r3 = 0; r3 < m; r3++) {
      if (r3 === p || r3 === q) continue;
      rows[R] = [p, q, r3];
      for (let t2 = 0; t2 < m; t2++) {
        if (t2 === y) continue;
        for (let t3 = t2 + 1; t3 < m; t3++) {
          if (t3 === y) continue;
          rows[T] = [y, t2, t3];
          processU(rows, key);
        }
      }
    }
  }
  return { totals: TOTALS, classes: CLASSES };
}

// ---- published validation data (ie_tier_analysis.py CLASS_COUNTS['1,3,3']) ----
const PUB_TOTAL = { 4:882,5:2836,6:6134,7:10910,8:17418,9:27202,10:41248,11:58518,12:79430,13:103438,14:132660,15:166008,16:206252,17:251454,18:304030,19:364672,20:435226,21:512304,22:603900,23:703420,24:811334,25:931836,26:1061752,32:2041256 };

function main() {
  const MMIN = parseInt(process.env.MMIN || '4', 10);
  const MMAX = parseInt(process.env.MMAX || '26', 10);
  const globalClasses = new Map(); // cls -> {span, key, perU, mFirst}
  let allOk = true;
  const out = [];
  for (let m = MMIN; m <= MMAX; m++) {
    const t0 = Date.now();
    const atoms = enumerate211(m);
    const { totals, classes } = countM(m, atoms);
    const elapsed = Date.now() - t0;
    const rec = { m, n211: atoms.length, elapsed_ms: elapsed, perKey: {}, total: 0 };
    for (const k of Object.keys(totals)) {
      const t = totals[k][0] + totals[k][1] + totals[k][2] + totals[k][3];
      rec.perKey[k] = { t, c0: totals[k][0], c1: totals[k][1], c2: totals[k][2], c3: totals[k][3] };
      rec.total += t;
    }
    // validation vs published
    let val = 'n/a';
    if (PUB_TOTAL[m] !== undefined) {
      let ok = rec.total === PUB_TOTAL[m];
      const rev = k => k.split(',').reverse().join(',');
      for (const k of Object.keys(rec.perKey)) {
        if (rec.perKey[k].t !== rec.perKey[rev(k)].t) ok = false;   // mirror symmetry
        if (rec.perKey[k].c3 !== 0) { ok = false; console.log('COMP3 NONZERO ' + m + ' ' + k); }
      }
      val = ok ? 'PASS' : 'FAIL';
      if (!ok) { allOk = false; console.log(JSON.stringify(rec)); console.log('  pub total=' + PUB_TOTAL[m] + ' mine=' + rec.total); }
    }
    // class consistency across m + translation-class count check
    for (const [nk, e] of classes) {
      const g = globalClasses.get(nk);
      if (!g) globalClasses.set(nk, { span: e.span, key: e.key, perU: e.c.map(c => c / e.n), mFirst: m });
      else {
        if (g.span !== e.span) { console.log('SPAN INCONSISTENCY ' + nk + ' ' + g.span + ' vs ' + e.span); allOk = false; }
        const pu = e.c.map(c => c / e.n);
        if (JSON.stringify(pu) !== JSON.stringify(g.perU)) { console.log('PERU INCONSISTENCY ' + nk); allOk = false; }
      }
      if (e.n !== m - e.span) { console.log('CLASSCOUNT ' + nk + ' m=' + m + ' n=' + e.n + ' expected ' + (m - e.span)); allOk = false; }
    }
    out.push({ m, total: rec.total, perKey: rec.perKey, classes: classes.size, val, elapsed_ms: elapsed });
    console.log(JSON.stringify(out[out.length - 1]));
  }
  // span table: span -> key -> {ncls, perU}; plus A(s) = sum of perU over span-s classes
  const spanTab = new Map();
  for (const [nk, g] of globalClasses) {
    const s = g.span;
    if (!spanTab.has(s)) spanTab.set(s, { ncls: 0, A: 0 });
    const st = spanTab.get(s);
    st.ncls++;
    st.A += g.perU[0] + g.perU[1] + g.perU[2] + g.perU[3];
  }
  const spans = Array.from(spanTab.keys()).sort((a, b) => a - b);
  console.log('# (1,3,3) span table (m=' + MMIN + '..' + MMAX + ', classes=' + globalClasses.size + ')');
  for (const s of spans) {
    const st = spanTab.get(s);
    console.log('span ' + s + ' -> ncls=' + st.ncls + ' A(s)=' + st.A);
  }
  // staircase reconstruction check against the largest validated m
  const mtop = Math.min(MMAX, 26);
  if (PUB_TOTAL[mtop] !== undefined) {
    let T = 0;
    for (const [nk, g] of globalClasses) if (g.span <= mtop - 1) T += (mtop - g.span) * (g.perU[0] + g.perU[1] + g.perU[2] + g.perU[3]);
    console.log('staircase reconstruction at m=' + mtop + ': ' + T + ' vs published ' + PUB_TOTAL[mtop] + (T === PUB_TOTAL[mtop] ? ' PASS' : ' FAIL'));
    if (T !== PUB_TOTAL[mtop]) allOk = false;
  }
  console.log('VALIDATION ' + (allOk ? 'ALL PASS' : 'FAIL'));
  if (process.env.DUMPCLASSES) {
    fs.writeFileSync(process.env.DUMPCLASSES, JSON.stringify(Array.from(globalClasses.entries()).map(([k, v]) => ({ cls: k, span: v.span, key: v.key, perU: v.perU, mFirst: v.mFirst })), null, 1));
    console.log('classes written to ' + process.env.DUMPCLASSES);
  }
}
main();
