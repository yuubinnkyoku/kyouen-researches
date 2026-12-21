// counter123.js: exact structural counter for the (1,2,3) profile family
// (K2076 next task 5: complete the (1,2,3) span table).
//
// Model: 3xm q=4 row-full (K1671). A (1,2,3) union U has rows of sizes
// {3,2,1} (6 points). Structural facts (proved here, checked empirically):
//   - any 220 (chord) inside U must use the 2-point row pair + a pair of the
//     3-point row with equal column sum (circle through (p,R),(q,R),(x,S),
//     (y,S) forces D = -(p+q) = -(x+y)); two distinct 3-row pairs cannot
//     have equal sums (u+v = u+w => v=w), so AT MOST ONE valid 220 per U =>
//     comp2 (two 220s) and comp3 (three 220s) are STRUCTURALLY IMPOSSIBLE;
//     every (1,2,3) triple is comp0 (three 211s) or comp1 (one 220 + two
//     211s) => every triple contains a valid 211 => enumerating unions that
//     contain >= 1 valid 211 is COMPLETE for the whole (1,2,3) family.
//   - 211 candidates inside U (exactly 9): pair = the 2-point row with
//     singles one-from-3-row x one-from-1-row (3), or pair = one of the 3
//     pairs of the 3-point row with singles one-from-2-row x the 1-row
//     point (2 each). Each candidate has exactly ONE true atom key: the
//     atom (R,p,q,S,T,x,y) has (S,T) = OTHERS[R] in that fixed order, so
//     the scan must place the single of row OTHERS[R][0] in the x slot.
//
// Driver completeness (4 branches, supersedes the 2-branch (1,2,2) scheme):
// a valid 211 atom a inside U has its pair-row R with 2 points in U, so R is
// U's 2-point row (the 3-row is then S or T: branches 1/2) or U's 3-point
// row (the 2-row is then S or T: branches 3/4). Hence U is visited once per
// valid 211 contained in it, and is counted exactly once, at the visit whose
// discoverer key equals the MINIMUM valid-211 key inside U (canonical).
// Unions with no valid 211 admit no comp0/comp1 triple (comp2/comp3 are
// structurally impossible), so never visiting them is exact.
//
// Validation: totals per permutation key and consolidated vs the published
// heavy-verifier perProfile (ie_tier_analysis.py, m=7..26, 120 + 20 points).
//
// Span table: classes are m-independent; cls -> {span, per-U comps} is
// checked for consistency across all m and printed at the end:
// span -> per perm key: #classes and per-U comp sums (a span-s class
// enters the counts at m = s+1).
//
// Usage:
//   MMIN=7 MMAX=26 node counter123.js                 # validation
//   MMIN=7 MMAX=60 DUMPCLASSES=../output/classes123_60.json node counter123.js
'use strict';
const fs = require('fs');

// ---- 211 enumeration (verbatim from profile_counter.js) ----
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
const uPts = new Int32Array(6);
const aMask = new Int32Array(16);
const aW = new Uint8Array(16);
let TOTALS = null;   // key -> [comp0..comp3]
let CLASSES = null;  // cls -> {span, n, c, key}

function processU(rows, dk) {
  let nU = 0;
  for (let r = 0; r < 3; r++) { const rr = rows[r]; for (let i = 0; i < rr.length; i++) uPts[nU++] = r * 4096 + rr[i]; }
  const len0 = rows[0].length, len1 = rows[1].length, len2 = rows[2].length;
  const pk = len0 + ',' + len1 + ',' + len2;
  let r3 = -1, r2 = -1, r1 = -1;
  for (let r = 0; r < 3; r++) { const L = rows[r].length; if (L === 3) r3 = r; else if (L === 2) r2 = r; else r1 = r; }
  // ---- valid 211s inside U (9 candidates, each with its ONE true key) ----
  let nv = 0, mn = Infinity;
  // (a) pair = the 2-point row; (S,T) = OTHERS[r2] fixed order
  {
    const s = OTHERS[r2][0], t = OTHERS[r2][1];
    const rs = rows[s], rt = rows[t];
    for (let ii = 0; ii < rs.length; ii++) {
      const xs = rs[ii];
      for (let jj = 0; jj < rt.length; jj++) {
        const yt = rt[jj];
        const key = key211(M, r2, rows[r2][0], rows[r2][1], xs, yt);
        if (VSET.has(key)) {
          let mask = 0;
          const p0 = r2 * 4096 + rows[r2][0], p1 = r2 * 4096 + rows[r2][1], p2 = s * 4096 + xs, p3 = t * 4096 + yt;
          for (let i = 0; i < nU; i++) { const v = uPts[i]; if (v === p0 || v === p1 || v === p2 || v === p3) mask |= (1 << i); }
          aMask[nv] = mask; aW[nv] = 0; nv++;
          if (key < mn) mn = key;
        }
      }
    }
  }
  // (b) pair = a pair of the 3-point row; (S,T) = OTHERS[r3] fixed order
  {
    const S3 = OTHERS[r3][0], T3 = OTHERS[r3][1];
    const rs = rows[S3], rt = rows[T3];
    const R3 = rows[r3];
    for (let i = 0; i < 3; i++) for (let j = i + 1; j < 3; j++) {
      const lo = Math.min(R3[i], R3[j]), hi = Math.max(R3[i], R3[j]);
      for (let ii = 0; ii < rs.length; ii++) {
        const xs = rs[ii];
        for (let jj = 0; jj < rt.length; jj++) {
          const yt = rt[jj];
          const key = key211(M, r3, lo, hi, xs, yt);
          if (VSET.has(key)) {
            let mask = 0;
            const p0 = r3 * 4096 + lo, p1 = r3 * 4096 + hi, p2 = S3 * 4096 + xs, p3 = T3 * 4096 + yt;
            for (let i2 = 0; i2 < nU; i2++) { const v = uPts[i2]; if (v === p0 || v === p1 || v === p2 || v === p3) mask |= (1 << i2); }
            aMask[nv] = mask; aW[nv] = 0; nv++;
            if (key < mn) mn = key;
          }
        }
      }
    }
  }
  if (mn !== dk) return; // not canonical: a smaller-key valid 211 lives in U
  // ---- valid 220s inside U: 2-row pair x 3-row pair, equal column sums ----
  let na = nv;
  {
    const sum2 = rows[r2][0] + rows[r2][1];
    const R3 = rows[r3];
    for (let i = 0; i < 3; i++) for (let j = i + 1; j < 3; j++) {
      if (R3[i] + R3[j] === sum2) {
        let mask = 0;
        const p0 = r2 * 4096 + rows[r2][0], p1 = r2 * 4096 + rows[r2][1], p2 = r3 * 4096 + R3[i], p3 = r3 * 4096 + R3[j];
        for (let i2 = 0; i2 < nU; i2++) { const v = uPts[i2]; if (v === p0 || v === p1 || v === p2 || v === p3) mask |= (1 << i2); }
        aMask[na] = mask; aW[na] = 1; na++;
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
    // branch 1: R 2-row, S 3-row, T 1-row
    rows[R] = [p, q]; rows[T] = [y];
    for (let s2 = 0; s2 < m; s2++) {
      if (s2 === x) continue;
      for (let s3 = s2 + 1; s3 < m; s3++) {
        if (s3 === x) continue;
        rows[S] = [x, s2, s3];
        processU(rows, key);
      }
    }
    // branch 2: R 2-row, S 1-row, T 3-row
    rows[S] = [x];
    for (let t2 = 0; t2 < m; t2++) {
      if (t2 === y) continue;
      for (let t3 = t2 + 1; t3 < m; t3++) {
        if (t3 === y) continue;
        rows[T] = [y, t2, t3];
        processU(rows, key);
      }
    }
    // branch 3: R 3-row, S 2-row, T 1-row
    rows[T] = [y];
    for (let r3 = 0; r3 < m; r3++) {
      if (r3 === p || r3 === q) continue;
      rows[R] = [p, q, r3];
      for (let s2 = 0; s2 < m; s2++) {
        if (s2 === x) continue;
        rows[S] = x < s2 ? [x, s2] : [s2, x];
        processU(rows, key);
      }
    }
    // branch 4: R 3-row, S 1-row, T 2-row
    rows[S] = [x];
    for (let r4 = 0; r4 < m; r4++) {
      if (r4 === p || r4 === q) continue;
      rows[R] = [p, q, r4];
      for (let t2 = 0; t2 < m; t2++) {
        if (t2 === y) continue;
        rows[T] = y < t2 ? [y, t2] : [t2, y];
        processU(rows, key);
      }
    }
  }
  return { totals: TOTALS, classes: CLASSES };
}

// ---- published validation data (ie_tier_analysis.py, machine-extracted) ----
const PUB_TOTAL = { 7:8,8:20,9:32,10:48,11:64,12:80,13:96,14:112,15:128,16:148,17:168,18:192,19:228,20:264,21:300,22:340,23:380,24:420,25:460,26:500 };
const PUB_PERM = {
  '1,2,3': { 16:2,17:4,18:6,19:8,20:10,21:12,22:14,23:16,24:18,25:20,26:22 },
  '2,1,3': { 7:2,8:4,9:6,10:8,11:10,12:12,13:14,14:16,15:18,16:20,17:22,18:24,19:28,20:32,21:36,22:40,23:44,24:48,25:52,26:56 },
  '1,3,2': { 7:2,8:6,9:10,10:16,11:22,12:28,13:34,14:40,15:46,16:52,17:58,18:66,19:78,20:90,21:102,22:116,23:130,24:144,25:158,26:172 },
};

function main() {
  const MMIN = parseInt(process.env.MMIN || '7', 10);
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
    // validation vs published (m=7..26)
    let val = 'n/a';
    if (PUB_TOTAL[m] !== undefined) {
      let ok = rec.total === PUB_TOTAL[m];
      const rev = k => k.split(',').reverse().join(',');
      for (const k of Object.keys(rec.perKey)) {
        if (rec.perKey[k].t !== rec.perKey[rev(k)].t) ok = false;
      }
      for (const [k, pub] of Object.entries(PUB_PERM)) {
        if (pub[m] !== undefined) {
          if (rec.perKey[k]?.t !== pub[m] || rec.perKey[rev(k)]?.t !== pub[m]) ok = false;
        }
      }
      // structural: comp2/comp3 must be identically 0
      for (const k of Object.keys(rec.perKey)) {
        if (rec.perKey[k].c2 !== 0 || rec.perKey[k].c3 !== 0) { ok = false; console.log('COMP2/3 NONZERO ' + m + ' ' + k); }
      }
      val = ok ? 'PASS' : 'FAIL';
      if (!ok) { allOk = false; console.log(JSON.stringify(rec)); console.log('  pub total=' + PUB_TOTAL[m] + ' mine=' + rec.total); }
    }
    // class consistency across m
    for (const [nk, e] of classes) {
      const g = globalClasses.get(nk);
      if (!g) globalClasses.set(nk, { span: e.span, key: e.key, perU: e.c.map(c => c / e.n), mFirst: m });
      else {
        if (g.span !== e.span) { console.log('SPAN INCONSISTENCY ' + nk + ' ' + g.span + ' vs ' + e.span); allOk = false; }
        const pu = e.c.map(c => c / e.n);
        if (JSON.stringify(pu) !== JSON.stringify(g.perU)) { console.log('PERU INCONSISTENCY ' + nk); allOk = false; }
      }
    }
    out.push({ m, total: rec.total, perKey: rec.perKey, classes: classes.size, val, elapsed_ms: elapsed });
    console.log(JSON.stringify(out[out.length - 1]));
  }
  // span table: span -> key -> {ncls, perU}
  const spanTab = new Map();
  for (const [nk, g] of globalClasses) {
    const s = g.span;
    if (!spanTab.has(s)) spanTab.set(s, {});
    const st = spanTab.get(s);
    if (!st[g.key]) st[g.key] = { ncls: 0, perU: g.perU };
    st[g.key].ncls++;
  }
  const spans = Array.from(spanTab.keys()).sort((a, b) => a - b);
  console.log('# (1,2,3) span table (m=' + MMIN + '..' + MMAX + ', classes=' + globalClasses.size + ')');
  for (const s of spans) {
    const st = spanTab.get(s);
    const parts = Object.entries(st).map(([k, v]) => k + ':' + v.ncls + 'cls perU=' + v.perU.slice(0, 2).join(','));
    console.log('span ' + s + ' -> ' + parts.join('  '));
  }
  console.log('VALIDATION ' + (allOk ? 'ALL PASS' : 'FAIL'));
  if (process.env.DUMPCLASSES) {
    fs.writeFileSync(process.env.DUMPCLASSES, JSON.stringify(Array.from(globalClasses.entries()).map(([k, v]) => ({ cls: k, span: v.span, key: v.key, perU: v.perU, mFirst: v.mFirst })), null, 1));
    console.log('classes written to ' + process.env.DUMPCLASSES);
  }
}
main();
