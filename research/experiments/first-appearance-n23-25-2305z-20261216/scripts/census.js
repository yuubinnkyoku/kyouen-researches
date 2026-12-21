#!/usr/bin/env node
'use strict';
//
// first-appearance census extension (n=23,24,25; sanity n=13,19,22)
//
// Complete enumeration of every circle through >= 3 points of the n x n
// integer board [0, n-1]^2, by visiting every unordered triple of distinct
// board points. A circle with m board points is visited exactly C(m,3)
// times, so m >= 5  <=>  visit count >= 10. No center assumption (the
// 2010z lesson: never enumerate circles via half-integer centers for n >= 9).
//
// Circle identity: reduced center (cu/cd, cv/cd) with gcd(cu,cv,cd)=1, cd>0,
// and base = cd*|p|^2 - 2*(cu*px + cv*py) (constant on the circle).
// M := cd*base + cu^2 + cv^2 = cd^2 * R^2  (K2543 conventions).
//
// Two-pass exact visit counting:
//   pass 1: K1 = pack(cu+OFF, cv+OFF, cd, base mod 2^15) in 62 bits, stored
//           in a BigInt64Array, sorted, run-length scanned. Candidates are
//           K1 values with run length >= 10. K1 collisions can only MERGE
//           runs, never split them, so an m>=5 circle always keeps its
//           >= 10 visits in one run: candidate selection has no false
//           negatives. (False positives from merged small circles are
//           resolved exactly in pass 2.)
//   pass 2: rescan all triples; for triples whose K1 is a candidate, count
//           by the EXACT full key (cu, cv, cd, base). Full keys identify
//           circles bijectively, so the final per-circle visit counts are
//           exact and m = C^-1(m,3) is exact.
//
// Determinism: pure integer arithmetic; all output maps key-sorted; timing
// goes to stdout only (never into the JSON).
//
// Mutations for sensitivity testing (env MUT): base1, swap, sign, cdplus,
// thresh11, thresh4. Each must change the output or crash the internal
// C(m,3) consistency assert (X2 kill).
//
const fs = require('fs');

const OFF = 131072; // 2^17; |cu| <= 6(n-1)^3 = 82944 for n=25, so cu+OFF in [1, 2^18)
const MUT = process.env.MUT || '';
const KNOWN = new Set([1, 2, 3, 4, 5, 6, 7, 8, 10, 14, 22]); // m>=5 denominators seen for n<=22 (K2543)

function comb3(m) { return m * (m - 1) * (m - 2) / 6; }
const CNT2M = new Map();
for (let m = 3; m <= 64; m++) CNT2M.set(comb3(m), m);

function main() {
  const n = parseInt(process.argv[2], 10);
  const outFile = process.argv[3];
  if (!(n >= 3 && n <= 40)) throw new Error('bad n');
  const t0 = Date.now();
  const N = n * n;
  const px = new Int32Array(N), py = new Int32Array(N), ps = new Int32Array(N);
  for (let k = 0; k < N; k++) {
    const x = k % n, y = (k / n) | 0;
    px[k] = x; py[k] = y; ps[k] = x * x + y * y;
  }
  const totalTriples = N * (N - 1) * (N - 2) / 6;

  // ---------- pass 1 ----------
  const K1arr = new BigInt64Array(totalTriples);
  let cnt = 0, collinear = 0;
  let maxACu = 0, maxACv = 0, maxCd = 0, maxABase = 0;
  {
    for (let i = 0; i < N - 2; i++) {
      const xi = px[i], yi = py[i], si = ps[i];
      for (let j = i + 1; j < N - 1; j++) {
        const xj = px[j], yj = py[j], sj = ps[j];
        for (let k = j + 1; k < N; k++) {
          const xk = px[k], yk = py[k], sk = ps[k];
          // D = 2*(xi*(yj-yk) + xj*(yk-yi) + xk*(yi-yj))
          const D = 2 * (xi * (yj - yk) + xj * (yk - yi) + xk * (yi - yj));
          if (D === 0) { collinear++; continue; }
          const ux = si * (yj - yk) + sj * (yk - yi) + sk * (yi - yj);
          const uy = si * (xk - xj) + sj * (xi - xk) + sk * (xj - xi);
          let Da, cua, cva;
          if (D < 0) { Da = -D; cua = -ux; cva = -uy; }
          else { Da = D; cua = ux; cva = uy; }
          if (MUT === 'sign' && D < 0) { cua = ux; cva = uy; } // mutation: wrong sign
          // g = gcd(Da, |cua|, |cva|), Euclid, all values < 2^31
          let g = Da, a = cua < 0 ? -cua : cua, b = cva < 0 ? -cva : cva, t;
          while (a) { t = g % a; g = a; a = t; }
          while (b) { t = g % b; g = b; b = t; }
          let cd = (Da / g) | 0;
          if (MUT === 'cdplus') cd = cd + 1;
          let cu = (cua / g) | 0;
          let cv = (cva / g) | 0;
          if (MUT === 'swap') { const tmp = cu; cu = cv; cv = tmp; }
          let base = cd * si - 2 * (cu * xi + cv * yi);
          if (MUT === 'base1') base = base + 1;
          const acu = cu < 0 ? -cu : cu, acv = cv < 0 ? -cv : cv;
          const abase = base < 0 ? -base : base;
          if (acu > maxACu) maxACu = acu;
          if (acv > maxACv) maxACv = acv;
          if (cd > maxCd) maxCd = cd;
          if (abase > maxABase) maxABase = abase;
          const co = cu + OFF, cvo = cv + OFF;
          if (co < 1 || co > 262143 || cvo < 1 || cvo > 262143 || cd < 1 || cd > 2047)
            throw new Error('pack budget violated: cu=' + cu + ' cv=' + cv + ' cd=' + cd);
          const hi = co * 4096 + (cvo >> 6);
          const lo = ((cvo & 63) * 67108864) + (cd * 32768) + (base & 32767);
          K1arr[cnt++] = BigInt(hi) * 4294967296n + BigInt(lo);
        }
      }
    }
  }
  const sortT0 = Date.now();
  const view = K1arr.subarray(0, cnt);
  view.sort();
  const sortMs = Date.now() - sortT0;

  // ---------- run-length scan ----------
  const candThresh = (MUT === 'thresh11') ? 11 : (MUT === 'thresh4') ? 4 : 10;
  let uniqAll = 0, uniqCdGe3 = 0, anomalousRuns = 0;
  const runLenHist = new Map();
  const candSet = new Set();
  {
    let start = 0;
    const v0 = view[0];
    for (let i = 1; i <= cnt; i++) {
      if (i === cnt || view[i] !== view[i - 1]) {
        const len = i - start;
        const val = view[start];
        uniqAll++;
        const lo = Number(val & 4294967295n);
        const cd = (lo >>> 15) & 2047;
        if (cd >= 3) uniqCdGe3++;
        runLenHist.set(len, (runLenHist.get(len) || 0) + 1);
        if (!CNT2M.has(len)) anomalousRuns++;
        if (len >= candThresh) candSet.add(val);
        start = i;
      }
    }
  }

  // ---------- pass 2 ----------
  const circMap = new Map(); // exact full key -> [cu, cv, cd, base, count]
  let matched = 0;
  {
    for (let i = 0; i < N - 2; i++) {
      const xi = px[i], yi = py[i], si = ps[i];
      for (let j = i + 1; j < N - 1; j++) {
        const xj = px[j], yj = py[j], sj = ps[j];
        for (let k = j + 1; k < N; k++) {
          const xk = px[k], yk = py[k], sk = ps[k];
          const D = 2 * (xi * (yj - yk) + xj * (yk - yi) + xk * (yi - yj));
          if (D === 0) continue;
          const ux = si * (yj - yk) + sj * (yk - yi) + sk * (yi - yj);
          const uy = si * (xk - xj) + sj * (xi - xk) + sk * (xj - xi);
          let Da, cua, cva;
          if (D < 0) { Da = -D; cua = -ux; cva = -uy; }
          else { Da = D; cua = ux; cva = uy; }
          if (MUT === 'sign' && D < 0) { cua = ux; cva = uy; } // mutation: wrong sign
          let g = Da, a = cua < 0 ? -cua : cua, b = cva < 0 ? -cva : cva, t;
          while (a) { t = g % a; g = a; a = t; }
          while (b) { t = g % b; g = b; b = t; }
          let cd = (Da / g) | 0;
          if (MUT === 'cdplus') cd = cd + 1;
          let cu = (cua / g) | 0;
          let cv = (cva / g) | 0;
          if (MUT === 'swap') { const tmp = cu; cu = cv; cv = tmp; }
          let base = cd * si - 2 * (cu * xi + cv * yi);
          if (MUT === 'base1') base = base + 1;
          const co = cu + OFF, cvo = cv + OFF;
          const hi = co * 4096 + (cvo >> 6);
          const lo = ((cvo & 63) * 67108864) + (cd * 32768) + (base & 32767);
          const K1 = BigInt(hi) * 4294967296n + BigInt(lo);
          if (!candSet.has(K1)) continue;
          matched++;
          const fk = BigInt(co) * 18014398509481984n + BigInt(cvo) * 68719476736n
                   + BigInt(cd) * 33554432n + BigInt(base + 16777216);
          let rec = circMap.get(fk);
          if (rec === undefined) { rec = [cu, cv, cd, base, 1]; circMap.set(fk, rec); }
          else rec[4]++;
        }
      }
    }
  }

  // ---------- aggregate ----------
  const mThresh = 5;
  let m5Total = 0, nonhalfM5 = 0;
  const m5ByM = new Map(), denomHist = new Map(), nonhalfDenomHist = new Map();
  const censusMinM = new Map(), censusMaxM = new Map();
  const newCircles = [];
  const allSorted = []; // every m>=mThresh circle, for deterministic sampling
  for (const [fk, rec] of circMap) {
    const c = rec[4];
    const m = CNT2M.get(c);
    if (m === undefined) throw new Error('exact full-key visit count ' + c + ' is not C(m,3) — impossible');
    if (m < mThresh) continue;
    const cu = rec[0], cv = rec[1], cd = rec[2], base = rec[3];
    const M = cd * base + cu * cu + cv * cv;
    m5Total++;
    m5ByM.set(m, (m5ByM.get(m) || 0) + 1);
    denomHist.set(cd, (denomHist.get(cd) || 0) + 1);
    if (cd >= 3) { nonhalfM5++; nonhalfDenomHist.set(cd, (nonhalfDenomHist.get(cd) || 0) + 1); }
    const prev = censusMinM.get(cd);
    if (prev === undefined || M < prev) censusMinM.set(cd, M);
    const prevMax = censusMaxM.get(cd);
    if (prevMax === undefined || M > prevMax) censusMaxM.set(cd, M);
    allSorted.push([cd, cu, cv, base, M, m]);
  }
  allSorted.sort((p, q) => p[0] - q[0] || p[1] - q[1] || p[2] - q[2] || p[3] - q[3]);
  // deterministic sample: every 500th m>=5 circle (full data for RC verification)
  const sample = [];
  for (let i = 0; i < allSorted.length; i += 500) sample.push(allSorted[i]);
  // top-10 largest-M m>=5 circles (full data, for RC verification of extremes)
  const topM = allSorted.slice().sort((p, q) => q[4] - p[4] || p[0] - q[0] || p[1] - q[1] || p[2] - q[2]).slice(0, 10);
  // new-denominator circles: full data with board points
  for (const e of allSorted) {
    if (KNOWN.has(e[0])) continue;
    const cd = e[0], cu = e[1], cv = e[2], base = e[3], M = e[4], m = e[5];
    const pts = [];
    const cc = cu * cu + cv * cv;
    for (let k = 0; k < N; k++) {
      if (cd * cd * ps[k] - 2 * cd * (cu * px[k] + cv * py[k]) + cc === M) pts.push([px[k], py[k]]);
    }
    if (pts.length !== m) throw new Error('board point recount mismatch for new circle');
    newCircles.push({ cu: cu, cv: cv, cd: cd, base: base, M: M, m: m, points: pts });
  }

  // ---------- output (key-sorted, deterministic) ----------
  function sortedObj(map, keyFn, valFn) {
    const keys = Array.from(map.keys()).sort(keyFn || ((a, b) => (a < b ? -1 : a > b ? 1 : 0)));
    const o = {};
    for (const k of keys) o[String(k)] = valFn ? valFn(k) : map.get(k);
    return o;
  }
  const out = {
    n: n,
    board_points: N,
    total_triples: totalTriples,
    collinear_triples: collinear,
    visits: cnt,
    unique_k1: uniqAll,
    unique_k1_cd_ge3: uniqCdGe3,
    anomalous_runs: anomalousRuns,
    run_length_hist: sortedObj(runLenHist, (a, b) => a - b),
    candidates: candSet.size,
    matched_triples_pass2: matched,
    circles_pass2: circMap.size,
    m5_total: m5Total,
    m5_by_m: sortedObj(m5ByM, (a, b) => a - b),
    denom_hist: sortedObj(denomHist, (a, b) => a - b),
    nonhalf_m5: nonhalfM5,
    nonhalf_denom_hist: sortedObj(nonhalfDenomHist, (a, b) => a - b),
    census_minM: sortedObj(censusMinM, (a, b) => a - b),
    census_maxM: sortedObj(censusMaxM, (a, b) => a - b),
    max_observed: { abs_cu: maxACu, abs_cv: maxACv, cd: maxCd, abs_base: maxABase },
    new_denom_circles: newCircles,
    sample_circles: sample.map(e => ({ cd: e[0], cu: e[1], cv: e[2], base: e[3], M: e[4], m: e[5] })),
    topM_circles: topM.map(e => ({ cd: e[0], cu: e[1], cv: e[2], base: e[3], M: e[4], m: e[5] }))
  };
  fs.writeFileSync(outFile, JSON.stringify(out, null, 1) + '\n');
  console.error('n=' + n + ' pass1+sort=' + (sortT0 - t0) + 'ms sort=' + sortMs +
    'ms pass2+agg=' + (Date.now() - sortT0 - sortMs) + 'ms visits=' + cnt +
    ' uniq=' + uniqAll + ' anomalous=' + anomalousRuns + ' m5=' + m5Total +
    ' newdenom=' + newCircles.length);
}

main();
