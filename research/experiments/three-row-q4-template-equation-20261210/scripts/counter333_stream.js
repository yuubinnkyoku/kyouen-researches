// counter333_stream.js: memory-lean per-span B_c(s) extraction for (3,3,3).
// Ports counter333_calculus.js (commit-published logic) but drops the
// per-class Map (the m=14 OOM source: OrderedHashMap rehash of ~730k class
// records). Streaming identity (paper lemma, "Lemma DELTA"):
//   comp_c(m) = sum over concrete classes C of comp_c(C)
//            = sum_s sum_{canonical span-s classes K} perU_c(K) * (m-s)
// so with N_c(s) := sum over ALL concrete span-s classes of comp_c,
//   B_c(s) := N_c(s) / (m-s)      (integer iff per-U constant on placements,
//                                  which holds by translation invariance)
//   comp_c(m) = sum_s (m-s) B_c(s)  (staircase)
//   comp_c(m+1) - comp_c(m) = sum_{s<=m} B_c(s)  (max-coordinate split)
// Validation kept: PUB famTot match, taxonomy checks, staircase check,
// B_c(s) integrality, concrete-count divisibility, and cross-m B_c(s)
// equality (printed for the driver to compare).
// Usage: MMIN=14 MMAX=14 node counter333_stream.js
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

function countMStream(m, vset) {
  const C3 = combos(m, 3);
  const uPts = new Int32Array(9);
  const aMask = new Int32Array(112);
  const aW = new Uint8Array(112);
  // aggregate Theorem-T3 check: sum over concrete classes of
  // [k01*k02*k12 - c*(k01+k02+k12-2)] must equal the comp3 total.
  let t3agg = 0, t3aggAct = 0;
  // per-span accumulators, s = 0..m-1
  const N = [], NC = [], NA = []; // N[c][s], concrete counts, active concrete counts
  for (let c = 0; c < 4; c++) { N.push(new Float64Array(m)); }
  NC.length = m; NA.length = m;
  NC.fill(0); NA.fill(0);
  let taxonomyViol = 0;
  const totals = [0, 0, 0, 0];
  for (const r0 of C3) for (const r1 of C3) for (const r2c of C3) {
    const rows = [r0, r1, r2c];
    let nU = 0;
    for (let r = 0; r < 3; r++) for (const c of rows[r]) uPts[nU++] = r * 4096 + c;
    let na = 0;
    const sums = [new Set(), new Set(), new Set()];
    for (let r = 0; r < 3; r++) for (let i = 0; i < 3; i++) for (let j = i + 1; j < 3; j++) sums[r].add(rows[r][i] + rows[r][j]);
    let k01 = 0, k02 = 0, k12 = 0;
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
    if (k01 > 3 || k02 > 3 || k12 > 3) taxonomyViol++;
    if (k01 !== Array.from(sums[0]).filter(s => sums[1].has(s)).length) taxonomyViol++;
    if (k02 !== Array.from(sums[0]).filter(s => sums[2].has(s)).length) taxonomyViol++;
    if (k12 !== Array.from(sums[1]).filter(s => sums[2].has(s)).length) taxonomyViol++;
    let mnC = Infinity, mxC = -Infinity;
    for (let r = 0; r < 3; r++) for (const c of rows[r]) { if (c < mnC) mnC = c; if (c > mxC) mxC = c; }
    const span = mxC - mnC;
    NC[span]++;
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
    if (any) NA[span]++;
    for (let c = 0; c < 4; c++) { N[c][span] += comps[c]; totals[c] += comps[c]; }
    // T3 aggregate (cCommon computed only when sums are non-empty)
    const cCommon = sums[0].size ? Array.from(sums[0]).filter(s => sums[1].has(s) && sums[2].has(s)).length : 0;
    t3agg += k01 * k02 * k12 - cCommon * (k01 + k02 + k12 - 2);
    if (any) t3aggAct += comps[3];
  }
  return { totals, N, NC, NA, taxonomyViol, t3agg };
}

function main() {
  const MMIN = parseInt(process.env.MMIN || '4', 10);
  const MMAX = parseInt(process.env.MMAX || '4', 10);
  const prevB = new Map(); // s -> [B0..B3] from previous m in this run
  for (let m = MMIN; m <= MMAX; m++) {
    const t0 = Date.now();
    const vset = enumerate211(m);
    const { totals, N, NC, NA, taxonomyViol, t3agg } = countMStream(m, vset);
    const famTot = totals[0] + totals[1] + totals[2] + totals[3];
    const pub = PUB[m];
    const ok = pub === undefined ? null : pub === famTot;
    // B_c(s) = N_c(s)/(m-s); integrality check; staircase check
    let intOk = true, stairOk = true, divOk = true, mIndepViol = 0;
    const B = []; // B[c][s]
    for (let c = 0; c < 4; c++) {
      const row = [];
      for (let s = 2; s < m; s++) {
        const num = N[c][s], den = m - s;
        if (NC[s] % den !== 0) divOk = false;
        if (num % den !== 0) intOk = false;
        row.push(num / den);
        if ((num / den) !== Math.floor(num / den)) intOk = false;
      }
      B.push(row);
      let st = 0;
      for (let s = 2; s < m; s++) st += (m - s) * row[s - 2];
      if (st !== totals[c]) stairOk = false;
    }
    for (let s = 2; s < m; s++) {
      const pb = prevB.get(s);
      if (pb) { for (let c = 0; c < 4; c++) if (pb[c] !== B[c][s - 2]) mIndepViol++; }
      else prevB.set(s, [B[0][s - 2], B[1][s - 2], B[2][s - 2], B[3][s - 2]]);
    }
    const clsAll = [], clsAct = [];
    for (let s = 2; s < m; s++) { clsAll.push(NC[s] / (m - s)); clsAct.push(NA[s] / (m - s)); }
    const t3Ok = t3agg === totals[3];
    console.log('STREAM333 ' + JSON.stringify({
      m, famTot, pub, ok, comps: totals, taxonomyViol, intOk, stairOk, divOk, mIndepViol,
      t3agg, t3Ok,
      ms: Date.now() - t0
    }));
    console.log('SPANB ' + JSON.stringify({
      m, spans: Array.from({ length: m - 2 }, (_, i) => 2 + i),
      B, clsAll, clsAct
    }));
  }
}

main();
