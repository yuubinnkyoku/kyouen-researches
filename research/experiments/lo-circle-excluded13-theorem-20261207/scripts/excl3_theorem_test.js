#!/usr/bin/env node
// Theorem machine test v2: excluded-1 / excluded-3 characterization for
// complete lattice circles with centre in (1/2 Z)^2 ("lo" circles, q <= 2).
//
// v2 CHANGE (honest incident record): v1 computed the "full spectrum over all
// window sizes" as brute(n <= spanD) + single-axis prefix/suffix sums, based
// on the claim ">= 2 nonempty cuts force n <= spanD - 1".  That claim is
// FALSE: two ADJACENT cuts (e.g. L and D) impose no size bound (U empty means
// no upper edge constraint).  v1's own CHECK0 empirical sweep caught it
// (circle (0,0) r^2=5, m=8: window [2,6]x[1,5] at n=5=spanD+1 excludes
// 7 = 3 cuts).  The THEOREM (excluded sizes 1 and 3 impossible for tangent-free
// lo circles, m >= 5) is unaffected: its case analysis never bounds n.
// v2 computes the TRUE complete spectrum by enumerating all cut quadruples
//   (i, j, k, l) = (#left x-classes, #right x-classes, #bottom y-classes,
//                   #top y-classes)
// with the exact n-interval realizability test (Minkowski difference of the
// integer edge intervals, x-side and y-side must share an n >= 1), and keeps
// CHECK0 as brute-vs-quad containment validation.
//
// Claims tested (fail-closed; PROOFS in the experiment README):
//  (A) tangent parity: lo circle with tangent => m % 8 === 4 or m % 4 === 2.
//      In particular m = 8 lo circles are tangent-free (any radius).
//  (B) lo, m >= 5, tangent-free: all x/y classes size exactly 2; no corner
//      of the bounding box in P; and m-1, m-3 absent from the complete
//      spectrum (all window sizes, all positions).
//  (C) lo, m >= 5, WITH tangent: m-1 and m-3 both present.
//      All lo: m-1 present <=> unique extreme point (K1829 cross-check).
//      All lo: m even (class-size parity corollary).
//  (D) m = 4 lo: tangent-free => count 1 (m-3) present iff corner in P.
//      Full (tangent, corner, count1) cross-tab recorded.
//  (E) hi (q >= 3) m = 8 circles: theorem inapplicable; spectra recorded.
//  (F) out-of-sample: same checks on NEW lo circles with 100 < r^2 <= 400.
//
// Population conventions IDENTICAL to K1828/K1829. Standard library only.
'use strict';

const INF = 1e9;

function isqrt(x) {
  let s = Math.floor(Math.sqrt(x));
  while (s * s > x) s--;
  while ((s + 1) * (s + 1) <= x) s++;
  return s;
}
function gcd(a, b) { while (b) { const t = a % b; a = b; b = t; } return a; }

function pointsOn(a, b, q, p) {
  // [{x, y, X, Y}]; X = q*x - a, Y = q*y - b, X^2 + Y^2 = p;
  // tangent point <=> X === 0 or Y === 0.
  const pts = [];
  const r = isqrt(p);
  for (let X = -r; X <= r; X++) {
    const rem = p - X * X;
    if (rem < 0) continue;
    const s = isqrt(rem);
    if (s * s !== rem) continue;
    for (const Y of (s === 0 ? [0] : [s, -s])) {
      if (((X + a) % q === 0) && ((Y + b) % q === 0)) {
        pts.push({ x: (X + a) / q, y: (Y + b) / q, X, Y });
      }
    }
  }
  return pts;
}

// levels: sorted distinct coordinate values; cls: level -> point list.
// cutSize(prefix i) = total points in the i lowest levels.
function levelData(pts, coord) {
  const map = new Map();
  for (const p of pts) {
    const v = p[coord];
    if (!map.has(v)) map.set(v, []);
    map.get(v).push(p);
  }
  const lv = Array.from(map.keys()).sort((u, v) => u - v);
  const cum = []; // cum[i] = #points in levels 0..i
  let acc = 0;
  for (const v of lv) { acc += map.get(v).length; cum.push(acc); }
  return { lv, map, cum, L: lv.length };
}

// n-interval for cutting the i lowest and j highest levels (0 <= i, j; i+j <= L
// not required: i+j > L means over-cut, interval becomes empty naturally).
function nIntervalX(D, i, j) {
  const L = D.L, lv = D.lv;
  const wxLo = i === 0 ? -INF : lv[i - 1] + 1;
  const wxHi = i === L ? INF : lv[i];
  const reLo = j === 0 ? lv[L - 1] : (j === L ? -INF : lv[L - 1 - j]);
  const reHi = j === 0 ? INF : lv[L - j] - 1;
  let nlo = reLo - wxHi + 1;
  let nhi = reHi - wxLo + 1;
  if (nlo < 1) nlo = 1;
  return nlo <= nhi ? [nlo, nhi] : null;
}

function analyse(pts) {
  const m = pts.length;
  const X = levelData(pts, 'x'), Y = levelData(pts, 'y');
  const minx = X.lv[0], maxx = X.lv[X.L - 1];
  const miny = Y.lv[0], maxy = Y.lv[Y.L - 1];
  const spanD = Math.max(maxx - minx, maxy - miny);
  const pset = new Set(pts.map(p => p.x + ',' + p.y));
  const hasCorner = [[minx, miny], [minx, maxy], [maxx, miny], [maxx, maxy]]
    .some(c => pset.has(c[0] + ',' + c[1]));
  const xs = pts.map(p => p.x), ys = pts.map(p => p.y);
  const ue = [];
  if (xs.filter(v => v === minx).length === 1) ue.push('minx');
  if (xs.filter(v => v === maxx).length === 1) ue.push('maxx');
  if (ys.filter(v => v === miny).length === 1) ue.push('miny');
  if (ys.filter(v => v === maxy).length === 1) ue.push('maxy');
  const classSizesAll2 = D => Array.from(D.map.values()).every(a => a.length === 2);

  // ---- complete spectrum: all cut quadruples with shared n >= 1 ----
  const quad = new Set([0]);
  const quadList = []; // {c, nlo, nhi} for per-n spectra
  const inX = [], inY = [];
  for (let i = 0; i <= X.L; i++) for (let j = 0; j <= X.L; j++) {
    const nx = nIntervalX(X, i, j);
    if (nx) inX.push({ i, j, nx });
  }
  for (let k = 0; k <= Y.L; k++) for (let l = 0; l <= Y.L; l++) {
    const ny = nIntervalX(Y, k, l);
    if (ny) inY.push({ k, l, ny });
  }
  for (const a of inX) for (const b of inY) {
    const nlo = Math.max(a.nx[0], b.ny[0]), nhi = Math.min(a.nx[1], b.ny[1]);
    if (nlo > nhi) continue;
    // excluded = union of the a.i lowest + a.j highest x-levels and
    // b.k lowest + b.l highest y-levels
    const ex = new Set();
    for (let t = 0; t < a.i; t++) for (const p of X.map.get(X.lv[t])) ex.add(p);
    for (let t = 0; t < a.j; t++) for (const p of X.map.get(X.lv[X.L - 1 - t])) ex.add(p);
    for (let t = 0; t < b.k; t++) for (const p of Y.map.get(Y.lv[t])) ex.add(p);
    for (let t = 0; t < b.l; t++) for (const p of Y.map.get(Y.lv[Y.L - 1 - t])) ex.add(p);
    quad.add(m - ex.size);
    quadList.push({ c: m - ex.size, nlo, nhi });
  }
  const spectrumAt = n => {
    const s = new Set([0]);
    for (const e of quadList) if (e.nlo <= n && n <= e.nhi) s.add(e.c);
    return s;
  };
  // single-axis sums (for reporting)
  const singleAxis = new Set([0]);
  for (let i = 1; i <= X.L; i++) singleAxis.add(X.cum[i - 1]);
  for (let j = 1; j <= X.L; j++) singleAxis.add(X.cum[X.L - 1] - X.cum[X.L - 1 - j]);
  for (let k = 1; k <= Y.L; k++) singleAxis.add(Y.cum[k - 1]);
  for (let l = 1; l <= Y.L; l++) singleAxis.add(Y.cum[Y.L - 1] - Y.cum[Y.L - 1 - l]);
  return { m, minx, maxx, miny, maxy, spanD, X, Y, hasCorner, ue, quad, singleAxis, classSizesAll2, spectrumAt };
}

// brute-force sweep n = 1..spanD+3, all positions (validation only)
function bruteSweep(pts, A, extra) {
  const seen = new Set([0]);
  const top = A.spanD + (extra || 0);
  for (let n = 1; n <= top; n++) {
    for (let wx = A.minx - n + 1; wx <= A.maxx; wx++) {
      for (let wy = A.miny - n + 1; wy <= A.maxy; wy++) {
        let c = 0;
        for (const p of pts) if (wx <= p.x && p.x < wx + n && wy <= p.y && p.y < wy + n) c++;
        seen.add(c);
      }
    }
  }
  return seen;
}

function main() {
  const QMAX = 8, R2MAX = 100;
  const violations = [];
  const V = (tag, msg) => violations.push(tag + ': ' + msg);
  const summary = { population: { QMAX, R2MAX, note: 'identical enumeration to K1828/K1829' } };
  let nLo = 0, nHi = 0;
  const tangentLoM = new Map(), loMCensus = new Map();
  const m4lo = [], m8lo = [], hi8 = [];
  let eqViol = 0, classViol = 0, cornerViol = 0, parityViol = 0, specViol = 0, ueViol = 0, m4viol = 0, c0viol = 0, oddViol = 0;
  let checkedFree = 0, checkedTan = 0, c0checked = 0;
  let m8loTangent = 0, tangentHiM8 = 0;

  for (let q = 1; q <= QMAX; q++) {
    for (let a = 0; a < q; a++) for (let b = 0; b < q; b++) {
      if (gcd(gcd(a, b), q) !== 1) continue;
      for (let p = 1; p <= R2MAX * q * q; p++) {
        const pts = pointsOn(a, b, q, p);
        const m = pts.length;
        if (m < 2) continue;
        const lo = q <= 2;
        if (lo) nLo++; else nHi++;
        const hasTangent = pts.some(pt => pt.X === 0 || pt.Y === 0);
        if (lo) {
          loMCensus.set(m, (loMCensus.get(m) || 0) + 1);
          tangentLoM.set(m, (tangentLoM.get(m) || 0) + (hasTangent ? 1 : 0));
          const A = analyse(pts);
          const hasUE = A.ue.length > 0;
          if (hasTangent !== hasUE) { eqViol++; V('eq', `q${q} a${a} b${b} p${p} m${m}`); }
          if (m % 2 === 1) { oddViol++; V('odd-m', `q${q} a${a} b${b} p${p} m${m}`); }
          if (hasTangent && !(m % 8 === 4 || m % 4 === 2)) { parityViol++; V('parity', `q${q} a${a} b${b} p${p} m${m}`); }
          if (m >= 5 && !hasTangent) {
            checkedFree++;
            if (!A.classSizesAll2(A.X) || !A.classSizesAll2(A.Y)) { classViol++; V('class', `q${q} a${a} b${b} p${p} m${m}`); }
            if (A.hasCorner) { cornerViol++; V('corner', `q${q} a${a} b${b} p${p} m${m}`); }
            if (A.quad.has(m - 1) || A.quad.has(m - 3)) { specViol++; V('spec-free', `q${q} a${a} b${b} p${p} m${m} m-1=${A.quad.has(m - 1)} m-3=${A.quad.has(m - 3)}`); }
          }
          if (m >= 5 && hasTangent) {
            checkedTan++;
            if (!A.quad.has(m - 1) || !A.quad.has(m - 3)) { specViol++; V('spec-tan', `q${q} a${a} b${b} p${p} m${m} m-1=${A.quad.has(m - 1)} m-3=${A.quad.has(m - 3)}`); }
          }
          if (A.quad.has(m - 1) !== hasUE) { ueViol++; V('ue', `q${q} a${a} b${b} p${p} m${m}`); }
          if (m === 4) {
            m4lo.push({ q, a, b, p, hasTangent, hasCorner: A.hasCorner, count1: A.quad.has(1) });
            if (!hasTangent && (A.quad.has(1) !== A.hasCorner)) { m4viol++; V('m4', `q${q} a${a} b${b} p${p}`); }
          }
          if (m === 8) {
            if (hasTangent) m8loTangent++;
            const s32 = Array.from(A.spectrumAt(32)).sort((u, v) => u - v);
            m8lo.push({ q, a, b, p, hasTangent, span: A.spanD,
              single_axis_sums: Array.from(A.singleAxis).sort((u, v) => u - v),
              complete_spectrum: Array.from(A.quad).sort((u, v) => u - v),
              spectrum_n32: s32, kinds_n32_incl0: s32.length });
          }
          // CHECK0: brute-vs-quad containment on m in {4,6,8} (validation)
          if (m === 4 || m === 6 || m === 8) {
            const br = bruteSweep(pts, A, 3);
            c0checked++;
            for (const v of br) if (!A.quad.has(v)) { c0viol++; V('check0', `q${q} a${a} b${b} p${p} m${m} brute-only count ${v}`); break; }
          }
        } else if (m === 8) {
          if (hasTangent) tangentHiM8++;
          const A = analyse(pts);
          hi8.push({ q, a, b, p, hasTangent, hasUE: A.ue.length > 0,
            complete_spectrum: Array.from(A.quad).sort((u, v) => u - v),
            has5: A.quad.has(5), has7: A.quad.has(7) });
        }
      }
    }
  }
  summary.counts = { lo_circles: nLo, hi_circles: nHi };
  summary.lo_m_census = Object.fromEntries(Array.from(loMCensus.entries()).sort((u, v) => u[0] - v[0]).map(([k, v]) => [String(k), v]));
  summary.tangent_lo_m_values = Object.fromEntries(Array.from(tangentLoM.entries()).sort((u, v) => u[0] - v[0]).map(([k, v]) => [String(k), v]));
  summary.lo = { checked_tangent_free_m5plus: checkedFree, checked_tangent_m5plus: checkedTan,
    violations: { tangent_ue_equivalence: eqViol, odd_m: oddViol, tangent_parity: parityViol, class_sizes: classViol, corners: cornerViol, spectrum: specViol, m1_iff_ue: ueViol, m4_corner: m4viol, check0_brute_vs_quad: c0viol } };
  summary.check0 = { circles_brute_validated: c0checked, note: 'brute sweep n<=spanD+3 vs complete quad spectrum, containment' };
  summary.m8_lo = { count: m8lo.length, tangent: m8loTangent };
  summary.m8_lo_spectra = m8lo;
  summary.hi_m8 = { count: hi8.length, tangent: tangentHiM8, records: hi8 };
  {
    const tab = {};
    for (const r of m4lo) {
      const k = `tangent=${r.hasTangent ? 1 : 0},corner=${r.hasCorner ? 1 : 0},count1=${r.count1 ? 1 : 0}`;
      tab[k] = (tab[k] || 0) + 1;
    }
    summary.m4_corner_crosstab = tab;
    summary.m4_lo_total = m4lo.length;
  }

  // ---- out-of-sample: NEW lo circles with 100 < true r^2 <= 400 ----
  {
    let n = 0, tan = 0, parityV = 0, specV = 0, classV = 0, cornerV = 0, eqV = 0, c0v = 0;
    const tanM = new Map();
    const m8new = []; let m8newTan = 0;
    let m6free = 0; const m6freeRecs = [];
    for (let q = 1; q <= 2; q++) {
      for (let a = 0; a < q; a++) for (let b = 0; b < q; b++) {
        if (gcd(gcd(a, b), q) !== 1) continue;
        for (let p = R2MAX * q * q + 1; p <= 400 * q * q; p++) {
          const pts = pointsOn(a, b, q, p);
          const m = pts.length;
          if (m < 5) continue;
          n++;
          const A = analyse(pts);
          const hasTangent = pts.some(pt => pt.X === 0 || pt.Y === 0);
          const hasUE = A.ue.length > 0;
          if (hasTangent !== hasUE) eqV++;
          if (hasTangent) {
            tan++;
            tanM.set(m, (tanM.get(m) || 0) + 1);
            if (!(m % 8 === 4 || m % 4 === 2)) parityV++;
            if (!A.quad.has(m - 1) || !A.quad.has(m - 3)) specV++;
          } else {
            if (!A.classSizesAll2(A.X) || !A.classSizesAll2(A.Y)) classV++;
            if (A.hasCorner) cornerV++;
            if (A.quad.has(m - 1) || A.quad.has(m - 3)) specV++;
            if (m === 6) { m6free++; if (m6freeRecs.length < 20) m6freeRecs.push({ q, a, b, p, complete_spectrum: Array.from(A.quad).sort((u, v) => u - v) }); }
          }
          if (m === 8) {
            if (hasTangent) m8newTan++;
            else m8new.push({ q, a, b, p, has5: A.quad.has(5), has7: A.quad.has(7), complete_spectrum: Array.from(A.quad).sort((u, v) => u - v) });
          }
          if (m === 6 || m === 8) {
            const br = bruteSweep(pts, A, 3);
            for (const v of br) if (!A.quad.has(v)) { c0v++; break; }
          }
        }
      }
    }
    summary.out_of_sample = {
      definition: 'lo circles (q<=2) with 100 < true r^2 <= 400, m >= 5 (NEW circles only)',
      new_circles_m5plus: n, tangent: tan,
      tangent_m_values: Object.fromEntries(Array.from(tanM.entries()).sort((u, v) => u[0] - v[0]).map(([k, v]) => [String(k), v])),
      violations: { parity: parityV, spectrum: specV, class: classV, corner: cornerV, tangent_ue: eqV, check0: c0v },
      m8_tangent_free_new: m8new.length, m8_tangent: m8newTan,
      m8_tangent_free_has5_or_7: m8new.filter(r => r.has5 || r.has7).length,
      m6_tangent_free: m6free, m6_tangent_free_records: m6freeRecs,
    };
  }

  const totalViol = violations.length;
  console.log(JSON.stringify({ summary, first_violations: violations.slice(0, 20), total_violations: totalViol }, null, 1));
  process.exit(totalViol ? 1 : 0);
}

main();
