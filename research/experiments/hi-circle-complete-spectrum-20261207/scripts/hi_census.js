#!/usr/bin/env node
// hi-circle (q >= 3) m-1 / m-3 realization census.
//
// K1830 proved the lo-circle (q <= 2) law: m-1 and m-3 are both realizable
// iff the circle has a tangent point (iff a unique extreme point exists,
// K1829). For hi circles (q >= 3) K1830's Lemma 1 breaks (mid-circle classes
// of size 1 occur) and the theorem is explicitly out of scope; the published
// data only recorded the m=8 contrast (12 hi circles, all realize 5 and 7).
//
// This census asks the open question: for hi circles, how are m-1 and m-3
// jointly distributed, and what class structure realizes them?
//
// Population conventions IDENTICAL to K1828/K1829/K1830 (Pop(.;8,100)):
//   q in 1..8, (a,b) in [0,q)^2 with gcd(a,b,q)=1, p = r^2*q^2 in [1, 100*q^2],
//   the circle is the full set of lattice points (x,y) with (q*x-a)^2 +
//   (q*y-b)^2 = p, m = |P| >= 2. Here we keep q <= 2 only for the K1829
//   cross-check assertion and census the q >= 3 side.
// Out-of-sample extension: 100*q^2 < p <= 400*q^2 (same convention as K1830).
//
// Fail-closed: any K1829 violation (m-1 realizable iff unique extreme point)
// aborts with exit code 1. Standard library only.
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

function levelData(pts, coord) {
  const map = new Map();
  for (const p of pts) {
    const v = p[coord];
    if (!map.has(v)) map.set(v, []);
    map.get(v).push(p);
  }
  const lv = Array.from(map.keys()).sort((u, v) => u - v);
  const cum = [];
  let acc = 0;
  for (const v of lv) { acc += map.get(v).length; cum.push(acc); }
  return { lv, map, cum, L: lv.length };
}

function nIntervalX(D, i, j) {
  const L = D.L, lv = D.lv;
  const wxLo = i === 0 ? -INF : lv[i - 1] + 1;
  const wxHi = i === L ? INF : lv[i];
  const reLo = j === 0 ? lv[L - 1] : (j === L ? -INF : lv[L - 1 - j]);
  const reHi = j === 0 ? INF : lv[L - j] - 1;
  let nlo = reLo - wxHi + 1;
  const nhi = reHi - wxLo + 1;
  if (nlo < 1) nlo = 1;
  return nlo <= nhi ? [nlo, nhi] : null;
}

// Complete realizable count spectrum via cut quadruples (identical semantics
// to K1830 v2: all (i,j,k,l) with a shared integer n >= 1).
function analyse(pts) {
  const m = pts.length;
  const X = levelData(pts, 'x'), Y = levelData(pts, 'y');
  const minx = X.lv[0], maxx = X.lv[X.L - 1];
  const miny = Y.lv[0], maxy = Y.lv[Y.L - 1];
  const xs = pts.map(p => p.x), ys = pts.map(p => p.y);
  const ue = [];
  if (xs.filter(v => v === minx).length === 1) ue.push('minx');
  if (xs.filter(v => v === maxx).length === 1) ue.push('maxx');
  if (ys.filter(v => v === miny).length === 1) ue.push('miny');
  if (ys.filter(v => v === maxy).length === 1) ue.push('maxy');
  const quad = new Set([0]);
  const m3cuts = []; // cut vectors realizing exclusion exactly 3
  const m1cuts = [];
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
    const ex = new Set();
    for (let t = 0; t < a.i; t++) for (const p of X.map.get(X.lv[t])) ex.add(p);
    for (let t = 0; t < a.j; t++) for (const p of X.map.get(X.lv[X.L - 1 - t])) ex.add(p);
    for (let t = 0; t < b.k; t++) for (const p of Y.map.get(Y.lv[t])) ex.add(p);
    for (let t = 0; t < b.l; t++) for (const p of Y.map.get(Y.lv[Y.L - 1 - t])) ex.add(p);
    const c = m - ex.size;
    quad.add(c);
    if (ex.size === 3 && m3cuts.length < 8) m3cuts.push([a.i, a.j, b.k, b.l]);
    if (ex.size === 1 && m1cuts.length < 8) m1cuts.push([a.i, a.j, b.k, b.l]);
  }
  // class size profile
  const xClassSizes = Array.from(X.map.values(), a => a.length).sort((u, v) => u - v);
  const yClassSizes = Array.from(Y.map.values(), a => a.length).sort((u, v) => u - v);
  return { m, ue, quad, m3cuts, m1cuts, xClassSizes, yClassSizes,
    X: { L: X.L, cum: X.cum }, Y: { L: Y.L, cum: Y.cum } };
}

function main() {
  const QMAX = 8, R2MAX = 100;
  const mode = process.argv[2] || 'pop';
  const violations = [];
  const summary = { mode, population: { QMAX, R2MAX } };

  // CHECK0 mode: brute rectangle sweep vs quad spectrum on a sample of hi
  // circles (validation of the re-implemented cut model, K1830 CHECK0 style).
  if (mode === 'check0') {
    let checked = 0, bad = 0;
    const witnesses = [];
    for (let q = 3; q <= QMAX; q++) {
      for (let a = 0; a < q; a++) for (let b = 0; b < q; b++) {
        if (gcd(gcd(a, b), q) !== 1) continue;
        for (let p = 1; p <= R2MAX * q * q; p++) {
          const pts = pointsOn(a, b, q, p);
          const m = pts.length;
          if (m < 3) continue;
          if ((p + a + b + q) % 97 !== 0) continue; // deterministic sample
          const A = analyse(pts);
          // brute sweep: all integer rectangles [wx,wx+n) x [wy,wy+n') with
          // edges at point coords +-1 (any axis-parallel rectangle that
          // changes a count has edges just outside point coords)
          const xs = pts.map(pt => pt.x), ys = pts.map(pt => pt.y);
          const minx = Math.min(...xs), maxx = Math.max(...xs);
          const miny = Math.min(...ys), maxy = Math.max(...ys);
          const ex = new Set([minx - 1, ...xs, maxx + 1]);
          const ey = new Set([miny - 1, ...ys, maxy + 1]);
          const brute = new Set([0]);
          for (const x1 of ex) for (const x2 of ex) { if (x1 >= x2) continue;
            for (const y1 of ey) for (const y2 of ey) { if (y1 >= y2) continue;
              let c = 0;
              for (const pt of pts) if (x1 <= pt.x && pt.x < x2 && y1 <= pt.y && pt.y < y2) c++;
              brute.add(c);
            }
          }
          checked++;
          for (const v of brute) if (!A.quad.has(v)) {
            bad++;
            if (witnesses.length < 10) witnesses.push({ q, a, b, p, m, bruteOnly: v });
          }
        }
      }
    }
    console.log(JSON.stringify({ mode: 'check0', circles_checked: checked, brute_only_counts: bad, witnesses }, null, 1));
    process.exit(bad ? 1 : 0);
  }

  const pLo = R2MAX * 1; // unused; kept for clarity
  const hiRecords = [];
  let nHi = 0, nLoChecked = 0, k1829Viol = 0;
  let axisThmViol = 0, completeSpecViol = 0, completeSpecChecked = 0;
  let allXSingleton = 0, allYSingleton = 0;
  const joint = new Map(); // key: m-1,m-3,tangent,ue -> count
  const mCensus = new Map();
  const m3NoM1 = [];   // m-3 present, m-1 absent (witnesses)
  const m1NoM3 = [];   // m-1 present, m-3 absent (witnesses)
  const pMax = mode === 'out' ? 400 : R2MAX;

  for (let q = 1; q <= QMAX; q++) {
    for (let a = 0; a < q; a++) for (let b = 0; b < q; b++) {
      if (gcd(gcd(a, b), q) !== 1) continue;
      for (let p = 1; p <= pMax * q * q; p++) {
        if (mode === 'out' && p <= R2MAX * q * q) continue;
        const pts = pointsOn(a, b, q, p);
        const m = pts.length;
        if (m < 2) continue;
        const lo = q <= 2;
        const hasTangent = pts.some(pt => pt.X === 0 || pt.Y === 0);
        const A = analyse(pts);
        const hasM1 = A.quad.has(m - 1), hasM3 = A.quad.has(m - 3);
        const hasUE = A.ue.length > 0;
        // K1829 assert on EVERY circle (lo and hi)
        if (hasM1 !== hasUE) {
          k1829Viol++;
          if (violations.length < 20) violations.push(`K1829 q${q} a${a} b${b} p${p} m${m} m1=${hasM1} ue=${hasUE}`);
        }
        if (lo) { nLoChecked++; continue; }
        nHi++;
        mCensus.set(m, (mCensus.get(m) || 0) + 1);
        // ---- axis theorem asserts (fail-closed) ----
        // vertical pair possible iff 2b === 0 (mod q); horizontal iff 2a === 0 (mod q).
        const vPairPossible = (2 * b) % q === 0;
        const hPairPossible = (2 * a) % q === 0;
        const xAll1 = A.xClassSizes.every(s => s === 1);
        const yAll1 = A.yClassSizes.every(s => s === 1);
        if (!vPairPossible && !xAll1) { axisThmViol++; if (violations.length < 40) violations.push(`AXIS-x q${q} a${a} b${b} p${p} m${m}: 2b%q!=0 but x-classes not all singleton`); }
        if (!hPairPossible && !yAll1) { axisThmViol++; if (violations.length < 40) violations.push(`AXIS-y q${q} a${a} b${b} p${p} m${m}: 2a%q!=0 but y-classes not all singleton`); }
        if (vPairPossible && hPairPossible) { axisThmViol++; if (violations.length < 40) violations.push(`AXIS-both q${q} a${a} b${b} p${p}: both pair types possible (theorem says impossible for q>=3)'); `); }
        if (xAll1) allXSingleton++; else if (yAll1) allYSingleton++;
        // complete spectrum: {0..m} all realized
        let complete = true;
        for (let t = 0; t <= m; t++) if (!A.quad.has(t)) { complete = false; break; }
        if (xAll1 || yAll1) {
          completeSpecChecked++;
          if (!complete) { completeSpecViol++; if (violations.length < 40) violations.push(`SPEC q${q} a${a} b${b} p${p} m${m}: singleton axis but spectrum incomplete`); }
        }
        const key = `${hasM1 ? 1 : 0},${hasM3 ? 1 : 0},${hasTangent ? 1 : 0},${hasUE ? 1 : 0}`;
        joint.set(key, (joint.get(key) || 0) + 1);
        const rec = { q, a, b, p, m, tangent: hasTangent, ue: A.ue,
          x_classes: A.X.L, y_classes: A.Y.L,
          x_sizes: A.xClassSizes, y_sizes: A.yClassSizes,
          m1: hasM1, m3: hasM3 };
        if (hasM3 && !hasM1 && m3NoM1.length < 50) {
          rec.m3cuts = A.m3cuts; m3NoM1.push(rec);
        }
        if (hasM1 && !hasM3 && m1NoM3.length < 50) {
          rec.m1cuts = A.m1cuts; m1NoM3.push(rec);
        }
        if (hiRecords.length < 300) hiRecords.push({ q, a, b, p, m, t: hasTangent ? 1 : 0, ue: A.ue.length, m1: hasM1 ? 1 : 0, m3: hasM3 ? 1 : 0, xAll1: xAll1 ? 1 : 0, yAll1: yAll1 ? 1 : 0 });
      }
    }
  }

  summary.counts = { hi_circles: nHi, lo_circles_k1829_checked: nLoChecked, k1829_violations: k1829Viol };
  summary.axis_theorem = { all_x_singleton: allXSingleton, all_y_singleton: allYSingleton,
    both_pair_types_possible_violations: axisThmViol,
    complete_spectrum_checked: completeSpecChecked, complete_spectrum_violations: completeSpecViol,
    note: 'vertical pair iff 2b=0 mod q, horizontal iff 2a=0 mod q; q>=3 gcd-1 forbids both, so one axis is all-singleton and the spectrum is complete {0..m}' };
  summary.hi_m_census = Object.fromEntries(Array.from(mCensus.entries()).sort((u, v) => u[0] - v[0]).map(([k, v]) => [String(k), v]));
  summary.joint_m1_m3_tangent_ue = Object.fromEntries(Array.from(joint.entries()).sort((u, v) => (u[0] < v[0] ? -1 : 1)));
  summary.m3_without_m1 = { count: m3NoM1.length, witnesses: m3NoM1 };
  summary.m1_without_m3 = { count: m1NoM3.length, witnesses: m1NoM3 };
  summary.hi_records_sample = hiRecords;

  const totalViol = violations.length;
  console.log(JSON.stringify({ summary, first_violations: violations, total_violations: totalViol }, null, 1));
  process.exit(totalViol ? 1 : 0);
}

main();
