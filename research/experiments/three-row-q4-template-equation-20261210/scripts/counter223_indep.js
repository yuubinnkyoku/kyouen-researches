// counter223.js: exact structural counter for the (2,2,3) profile family
// (K2081 next task 3: counting-structure characterization of the second
//  big-union |u|=7 class, (2,2,3) — the remaining piece of the K2076 erratum's
//  big-union 4-class booking after K2081's (1,3,3)).
//
// Model: 3xm q=4 row-full (K1671). A (2,2,3) union U has rows of sizes
// {3,2,2} (7 points). Structural facts (proved here, checked empirically):
//   - a 211 (chord) inside U has its pair row with >=2 points in U and its
//     singles in the other two rows: 24 candidates (pair in the 3-row:
//     3 pairs x 2 x 2 = 12; pair in a 2-row: 1 x 3 x 2 = 6 each), each with
//     ONE true atom key ((S,T) = OTHERS[R] in that fixed order, so the
//     single of row OTHERS[R][0] goes in the x slot).
//   - a 220 inside U is two pairs in two distinct rows with equal column
//     sums (concyclicity for 2+2 in two rows is EQUIVALENT to equal sums).
//     The 3-row's three pair sums are pairwise DISTINCT (a+b=a+c => b=c),
//     so at most one 3-row pair matches sumA and at most one matches sumB:
//     at most 3 valid 220s per U ({P x A, P x B, A x B} when sumA=sumB=s(P);
//     at most {P1 x A, P2 x B} when sumA != sumB).
//   - **comp3 is STRUCTURALLY IMPOSSIBLE** (paper proof, asserted at
//     runtime): three 220s must cover the 3-row's 3 points, which needs
//     >= 2 distinct 3-row-pair 220s; if sumA != sumB only 2 220s exist;
//     if sumA = sumB = s(P) the only 220s are {P x A, P x B, A x B} whose
//     union misses the third 3-row point. Hence every covering triple
//     contains a 211 (comp0/1/2 by definition, comp3 impossible), so
//     enumerating unions that contain >= 1 valid 211 is COMPLETE.
//
// Driver completeness (3 branches): a valid 211 atom a inside U has its
// pair row R with 2 points in U; U's 3-row is R (branch A), S (branch B)
// or T (branch C), where (S,T) = OTHERS[R]. Each (U, valid 211) incidence
// is visited exactly once, and U is counted exactly once, at the visit
// whose discoverer key equals the MINIMUM valid-211 key inside U
// (canonical).
//
// Validation: consolidated total vs the published heavy-verifier perProfile
// (ie_tier_analysis.py CLASS_COUNTS['2,2,3'], m=4..26) and, at m=32,
// CLASS_COUNTS_32['2,2,3'] = 2967702. Mirror symmetry T('2,2,3')=T('3,2,2')
// per m; comp3 == 0; class-level: per-U comps constant per class across m
// AND per-class union count == m - span (translation classes).
//
// Staircase decomposition: T(m) = sum over classes (m - span_c) * perU_c
// = sum_s (m-s) * A(s), A(s) = sum of perU over span-s classes.
//
// Usage:
//   MMIN=4 MMAX=26 node counter223.js
//   MMIN=4 MMAX=26 DUMPCLASSES=../output/classes223_26.json node counter223.js
'use strict';
const fs = require('fs');

// ---- 211 enumeration (verbatim from counter133.js / counter123.js) ----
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
const aMask = new Int32Array(32);
const aW = new Uint8Array(32);
let TOTALS = null;   // key -> [comp0..comp3]
let CLASSES = null;  // cls -> {span, n, c, key}

function processU(rows, dk) {
  let nU = 0;
  for (let r = 0; r < 3; r++) { const rr = rows[r]; for (let i = 0; i < rr.length; i++) uPts[nU++] = r * 4096 + rr[i]; }
  const pk = rows[0].length + ',' + rows[1].length + ',' + rows[2].length;
  let r3 = -1, a2 = -1, b2 = -1;
  for (let r = 0; r < 3; r++) { const L = rows[r].length; if (L === 3) r3 = r; else if (a2 < 0) a2 = r; else b2 = r; }
  const rT = rows[r3], rA = rows[a2], rB = rows[b2];
  // ---- valid 211s inside U (24 candidates, each with its ONE true key) ----
  let nv = 0, mn = Infinity;
  // type 1: pair in the 3-row, singles in the two 2-rows
  {
    const S = OTHERS[r3][0], T = OTHERS[r3][1];
    const rS = S === a2 ? rA : rB, rTt = T === a2 ? rA : rB;
    for (let i = 0; i < 3; i++) for (let j = i + 1; j < 3; j++) {
      const lo = Math.min(rT[i], rT[j]), hi = Math.max(rT[i], rT[j]);
      for (let si = 0; si < 2; si++) for (let ti = 0; ti < 2; ti++) {
        const key = key211(M, r3, lo, hi, rS[si], rTt[ti]);
        if (VSET.has(key)) {
          let mask = 0;
          const p0 = r3 * 4096 + lo, p1 = r3 * 4096 + hi, p2 = S * 4096 + rS[si], p3 = T * 4096 + rTt[ti];
          for (let i2 = 0; i2 < nU; i2++) { const v = uPts[i2]; if (v === p0 || v === p1 || v === p2 || v === p3) mask |= (1 << i2); }
          aMask[nv] = mask; aW[nv] = 0; nv++;
          if (key < mn) mn = key;
        }
      }
    }
  }
  // type 2: pair in a 2-row, singles in the 3-row and the other 2-row
  for (let pi = 0; pi < 2; pi++) {
    const P = pi === 0 ? a2 : b2;          // pair row (a 2-row)
    const S = OTHERS[P][0], T = OTHERS[P][1];
    const rP = pi === 0 ? rA : rB;
    const rS = S === r3 ? rT : (S === a2 ? rA : rB);
    const rTt = T === r3 ? rT : (T === a2 ? rA : rB);
    const lo = Math.min(rP[0], rP[1]), hi = Math.max(rP[0], rP[1]);
    for (let si = 0; si < rS.length; si++) for (let ti = 0; ti < rTt.length; ti++) {
      const key = key211(M, P, lo, hi, rS[si], rTt[ti]);
      if (VSET.has(key)) {
        let mask = 0;
        const p0 = P * 4096 + lo, p1 = P * 4096 + hi, p2 = S * 4096 + rS[si], p3 = T * 4096 + rTt[ti];
        for (let i2 = 0; i2 < nU; i2++) { const v = uPts[i2]; if (v === p0 || v === p1 || v === p2 || v === p3) mask |= (1 << i2); }
        aMask[nv] = mask; aW[nv] = 0; nv++;
        if (key < mn) mn = key;
      }
    }
  }
  if (mn !== dk) return; // not canonical: a smaller-key valid 211 lives in U
  // ---- valid 220s inside U (<= 3; see header): 3-row pair x 2-row pair
  //      with equal sums, and A-pair x B-pair if sumA == sumB ----
  let na = nv;
  const sA = rA[0] + rA[1], sB = rB[0] + rB[1];
  const add220 = (r1, c1, c2, r2, d1, d2) => {
    let mask = 0;
    const p0 = r1 * 4096 + c1, p1 = r1 * 4096 + c2, p2 = r2 * 4096 + d1, p3 = r2 * 4096 + d2;
    for (let i2 = 0; i2 < nU; i2++) { const v = uPts[i2]; if (v === p0 || v === p1 || v === p2 || v === p3) mask |= (1 << i2); }
    aMask[na] = mask; aW[na] = 1; na++;
  };
  for (let i = 0; i < 3; i++) for (let j = i + 1; j < 3; j++) {
    const s = rT[i] + rT[j];
    const lo = Math.min(rT[i], rT[j]), hi = Math.max(rT[i], rT[j]);
    if (s === sA) add220(r3, lo, hi, a2, Math.min(rA[0], rA[1]), Math.max(rA[0], rA[1]));
    if (s === sB) add220(r3, lo, hi, b2, Math.min(rB[0], rB[1]), Math.max(rB[0], rB[1]));
  }
  if (sA === sB) add220(a2, Math.min(rA[0], rA[1]), Math.max(rA[0], rA[1]), b2, Math.min(rB[0], rB[1]), Math.max(rB[0], rB[1]));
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
    // branch A: R is U's 3-row, S and T are U's 2-rows
    for (let r3 = 0; r3 < m; r3++) {
      if (r3 === p || r3 === q) continue;
      rows[R] = [p, q, r3];
      for (let s2 = 0; s2 < m; s2++) {
        if (s2 === x) continue;
        rows[S] = [x, s2];
        for (let t2 = 0; t2 < m; t2++) {
          if (t2 === y) continue;
          rows[T] = [y, t2];
          processU(rows, key);
        }
      }
    }
    // branch B: S is U's 3-row (R is a 2-row, T is a 2-row)
    for (let r2 = 0; r2 < m; r2++) {
      if (r2 === x) continue;
      for (let r3b = r2 + 1; r3b < m; r3b++) {
        if (r3b === x) continue;
        rows[S] = [x, r2, r3b];
        rows[R] = [p, q];
        for (let t2 = 0; t2 < m; t2++) {
          if (t2 === y) continue;
          rows[T] = [y, t2];
          processU(rows, key);
        }
      }
    }
    // branch C: T is U's 3-row (R is a 2-row, S is a 2-row)
    for (let r2 = 0; r2 < m; r2++) {
      if (r2 === y) continue;
      for (let r3b = r2 + 1; r3b < m; r3b++) {
        if (r3b === y) continue;
        rows[T] = [y, r2, r3b];
        rows[R] = [p, q];
        for (let s2 = 0; s2 < m; s2++) {
          if (s2 === x) continue;
          rows[S] = [x, s2];
          processU(rows, key);
        }
      }
    }
  }
  return { totals: TOTALS, classes: CLASSES };
}

// ---- published validation data (ie_tier_analysis.py CLASS_COUNTS['2,2,3']) ----
const PUB_TOTAL = { 4:1878,5:5303,6:10932,7:18903,8:29230,9:45259,10:68432,11:95863,12:128674,13:165697,14:210384,15:260675,16:322142,17:390071,18:468788,19:559939,20:666170,21:781497,22:919320,23:1066075,24:1224222,25:1400667,26:1589524,32:2967702 };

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
    } else {
      // internal checks still run for unpublished m
      const rev = k => k.split(',').reverse().join(',');
      for (const k of Object.keys(rec.perKey)) {
        if (rec.perKey[k].t !== rec.perKey[rev(k)].t) { allOk = false; console.log('MIRROR FAIL ' + m + ' ' + k); }
        if (rec.perKey[k].c3 !== 0) { allOk = false; console.log('COMP3 NONZERO ' + m + ' ' + k); }
      }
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
  // span table: span -> {ncls, A(s)}
  const spanTab = new Map();
  for (const [nk, g] of globalClasses) {
    const s = g.span;
    if (!spanTab.has(s)) spanTab.set(s, { ncls: 0, A: 0 });
    const st = spanTab.get(s);
    st.ncls++;
    st.A += g.perU[0] + g.perU[1] + g.perU[2] + g.perU[3];
  }
  const spans = Array.from(spanTab.keys()).sort((a, b) => a - b);
  console.log('# (2,2,3) span table (m=' + MMIN + '..' + MMAX + ', classes=' + globalClasses.size + ')');
  for (const s of spans) {
    const st = spanTab.get(s);
    console.log('span ' + s + ' -> ncls=' + st.ncls + ' A(s)=' + st.A);
  }
  // staircase reconstruction check against the largest validated m
  const mtop = Math.max.apply(null, Object.keys(PUB_TOTAL).map(Number).filter(v => v <= MMAX));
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
