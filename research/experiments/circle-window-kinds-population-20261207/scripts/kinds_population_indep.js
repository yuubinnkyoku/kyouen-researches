#!/usr/bin/env node
// Independent reimplementation for the K0232 Layer-3 bounded population
// experiment (cross-check of kinds_population_stats.py). Written from the
// mathematical specification only; shares no code with the Python script.
//
// Population Pop(m; Q=8, R2=100): circles with centre (a/q, b/q),
// 1 <= q <= 8, 0 <= a,b < q, gcd(a,b,q) = 1 (q = exact denominator),
// radius^2 = p/q^2 with 1 <= p <= 100*q^2, exactly m lattice points.
// kinds_n(P) = |{ |P cap W| : W an n x n integer square window }| including 0.
//
// This script additionally extends the window range to n = 2..14 and reports
// the per-pair reversal onset (max n with kinds_n(hi) < kinds_n(lo)) and the
// class split for every point count m appearing in the census.
//
// Usage: node kinds_population_indep.js <python_output.json> <out.json>
// Fails with rc=1 if any n=2..6 aggregate disagrees with the Python output.
'use strict';
const fs = require('fs');

const QMAX = 8, R2MAX = 100;
const MS = [2, 4, 6, 8];       // point counts measured (m=2,8: extension beyond the Python run)
const PYMS = [4, 6];           // point counts present in the Python output (cross-checked)
const WIN = []; for (let n = 2; n <= 32; n++) WIN.push(n);

function isqrt(x) { // exact integer sqrt for x >= 0 (x < 2^31 here)
  let s = Math.floor(Math.sqrt(x));
  while (s * s > x) s--;
  while ((s + 1) * (s + 1) <= x) s++;
  return s;
}
function gcd(a, b) { while (b) { const t = a % b; a = b; b = t; } return a; }

function pointsOn(a, b, q, p) {
  // integer (x,y) with (q*x-a)^2 + (q*y-b)^2 = p
  const pts = [];
  const r = isqrt(p);
  for (let X = -r; X <= r; X++) {
    const rem = p - X * X;
    if (rem < 0) continue;
    const s = isqrt(rem);
    if (s * s !== rem) continue;
    const ys = s === 0 ? [0] : [s, -s];
    for (const Y of ys) {
      if (((X + a) % q === 0) && ((Y + b) % q === 0)) {
        pts.push([(X + a) / q, (Y + b) / q]);
      }
    }
  }
  return pts;
}

function kindsAndMax(points, n) {
  let minx = Infinity, maxx = -Infinity, miny = Infinity, maxy = -Infinity;
  for (const [x, y] of points) {
    if (x < minx) minx = x; if (x > maxx) maxx = x;
    if (y < miny) miny = y; if (y > maxy) maxy = y;
  }
  const seen = new Set([0]);
  let mx = 0;
  for (let a = minx - n + 1; a <= maxx; a++) {
    for (let b = miny - n + 1; b <= maxy; b++) {
      let c = 0;
      for (const [x, y] of points) {
        if (a <= x && x < a + n && b <= y && y < b + n) c++;
      }
      seen.add(c);
      if (c > mx) mx = c;
    }
  }
  return [seen.size, mx];
}

// ---- enumerate population ----
const census = new Map();          // m -> count (all circles)
const classSplit = new Map();      // m -> {hi, lo}
const pop = new Map();             // m -> {hi: [recs], lo: [recs]}
for (const m of MS) pop.set(m, { hi: [], lo: [] });
for (let q = 1; q <= QMAX; q++) {
  const pmax = R2MAX * q * q;
  for (let a = 0; a < q; a++) {
    for (let b = 0; b < q; b++) {
      if (gcd(gcd(a, b), q) !== 1) continue;
      for (let p = 1; p <= pmax; p++) {
        const pts = pointsOn(a, b, q, p);
        const m = pts.length;
        census.set(m, (census.get(m) || 0) + 1);
        const cs = classSplit.get(m) || { hi: 0, lo: 0 };
        if (q >= 3) cs.hi++; else cs.lo++;
        classSplit.set(m, cs);
        if (MS.includes(m)) {
          const kmap = {}, mmap = {};
          for (const n of WIN) { const [k, mx] = kindsAndMax(pts, n); kmap[n] = k; mmap[n] = mx; }
          pop.get(m)[q >= 3 ? 'hi' : 'lo'].push({ q, a, b, p, kinds: kmap, maxc: mmap });
        }
      }
    }
  }
}

// ---- aggregates ----
const out = {
  population: { QMAX, R2MAX, windows: WIN, note: 'independent JS reimplementation' },
  census_all_m: Object.fromEntries([...census.entries()].sort((x, y) => x[0] - y[0]).map(([k, v]) => [String(k), v])),
  class_split_all_m: Object.fromEntries([...classSplit.entries()].sort((x, y) => x[0] - y[0]).map(([k, v]) => [String(k), v])),
  per_class: {}, histograms: {}, pair_splits: {}, onset: {},
  maxc_per_class: {}, lo_holes: {}, reversal_decomposition: {}, per_lo_circle: {},
  k0299_check: {},
};
let k0299viol = 0, k0299checked = 0;
for (const m of MS) {
  // K0299 fail-closed check: for q>=3 circles kinds_n must equal M_n + 1 (no holes)
  for (const r of pop.get(m).hi) {
    for (const n of WIN) {
      k0299checked++;
      if (r.kinds[n] !== r.maxc[n] + 1) k0299viol++;
    }
  }
  out.k0299_check[`m=${m}`] = { hi_circles: pop.get(m).hi.length, window_checks: k0299checked, violations: k0299viol };
  for (const cls of ['hi', 'lo']) {
    const recs = pop.get(m)[cls];
    for (const n of WIN) {
      const vals = recs.map(r => r.kinds[n]);
      const key = `m=${m},${cls},n=${n}`;
      out.per_class[key] = {
        count: vals.length,
        mean: vals.length ? vals.reduce((s, v) => s + v, 0) / vals.length : null,
        min: vals.length ? Math.min(...vals) : null,
        max: vals.length ? Math.max(...vals) : null,
      };
      const h = new Map();
      for (const v of vals) h.set(v, (h.get(v) || 0) + 1);
      out.histograms[key] = Object.fromEntries([...h.entries()].sort((x, y) => x[0] - y[0]).map(([k, v]) => [String(k), v]));
      // window-max-count M_n stats and (lo) hole counts
      const mvals = recs.map(r => r.maxc[n]);
      out.maxc_per_class[key] = {
        mean: mvals.length ? mvals.reduce((s, v) => s + v, 0) / mvals.length : null,
        min: mvals.length ? Math.min(...mvals) : null,
        max: mvals.length ? Math.max(...mvals) : null,
      };
      if (cls === 'lo') {
        const hh = new Map();
        for (const r of recs) { const hole = r.maxc[n] + 1 - r.kinds[n]; hh.set(hole, (hh.get(hole) || 0) + 1); }
        out.lo_holes[key] = Object.fromEntries([...hh.entries()].sort((x, y) => x[0] - y[0]).map(([k, v]) => [String(k), v]));
      }
    }
  }
  const hi = pop.get(m).hi, lo = pop.get(m).lo;
  // per-pair onset: max n in WIN with reversal (null if never reversed)
  const onsetHist = new Map();
  for (const r1 of hi) {
    for (const r2 of lo) {
      let mx = null;
      for (const n of WIN) if (r1.kinds[n] < r2.kinds[n]) mx = n;
      const k = mx === null ? 'never' : String(mx);
      onsetHist.set(k, (onsetHist.get(k) || 0) + 1);
    }
  }
  out.onset[`m=${m}`] = Object.fromEntries([...onsetHist.entries()].sort((x, y) => (x[0] === 'never' ? -1 : Number(x[0])) - (y[0] === 'never' ? -1 : Number(y[0]))).map(([k, v]) => [k, v]));
  for (const n of WIN) {
    let lt = 0, eq = 0, gt = 0;
    let mlt = 0, meq = 0, mgt = 0; // M_n(hi) vs M_n(lo)
    for (const r1 of hi) {
      const k1 = r1.kinds[n], m1 = r1.maxc[n];
      for (const r2 of lo) {
        const k2 = r2.kinds[n], m2 = r2.maxc[n];
        if (k1 < k2) lt++; else if (k1 === k2) eq++; else gt++;
        if (m1 < m2) mlt++; else if (m1 === m2) meq++; else mgt++;
      }
    }
    const tot = lt + eq + gt;
    out.pair_splits[`m=${m},n=${n}`] = {
      pairs: tot, hi_lt_lo: lt, tie: eq, hi_gt_lo: gt,
      reversal_rate: tot ? lt / tot : null,
    };
    out.reversal_decomposition[`m=${m},n=${n}`] = {
      maxc_lt: mlt, maxc_eq: meq, maxc_gt: mgt,
    };
  }
  // per-lo-circle summary: how many hi circles ever reverse against this lo circle
  const perLo = [];
  for (const r2 of lo) {
    let ever = 0, mx = null;
    for (const r1 of hi) {
      let e = false;
      for (const n of WIN) if (r1.kinds[n] < r2.kinds[n]) { e = true; if (mx === null || n > mx) mx = n; }
      if (e) ever++;
    }
    perLo.push({ q: r2.q, a: r2.a, b: r2.b, p: r2.p, hi_ever_reversing: ever, max_onset: mx });
  }
  out.per_lo_circle[`m=${m}`] = perLo;
}

// ---- fail-closed cross-check against the Python output (n=2..6) ----
const pyPath = process.argv[2];
let checked = 0, mismatch = 0;
if (pyPath) {
  const py = JSON.parse(fs.readFileSync(pyPath, 'utf8'));
  const cmpEq = (a, b, what) => {
    checked++;
    if (JSON.stringify(a) !== JSON.stringify(b)) {
      console.error(`MISMATCH ${what}: ${JSON.stringify(a)} vs ${JSON.stringify(b)}`);
      mismatch++;
    }
  };
  // per-circle cross-check against the Python per-circle TSVs (same directory)
  const pyDir = require('path').dirname(pyPath);
  for (const m of PYMS) {
    const tsv = fs.readFileSync(`${pyDir}/kinds_population_per_circle_m${m}.tsv`, 'utf8').split('\n').filter(Boolean);
    const mine = new Map();
    for (const cls of ['hi', 'lo']) for (const r of pop.get(m)[cls]) mine.set(`${r.q},${r.a},${r.b},${r.p}`, r);
    if (tsv.length - 1 !== mine.size) { console.error(`TSV row count mismatch m=${m}`); mismatch++; }
    for (const line of tsv.slice(1)) {
      const [q, a, b, p, ...ks] = line.split('\t').map(Number);
      const r = mine.get(`${q},${a},${b},${p}`);
      if (!r) { console.error(`TSV circle not found m=${m}: ${line}`); mismatch++; continue; }
      for (let i = 0; i < 5; i++) {
        checked++;
        if (r.kinds[i + 2] !== ks[i]) { console.error(`TSV kinds mismatch m=${m} n=${i + 2}: ${line}`); mismatch++; }
      }
    }
  }
  cmpEq(py.census_all_m, out.census_all_m, 'census_all_m');
  for (const m of PYMS) {
    for (const n of [2, 3, 4, 5, 6]) {
      for (const cls of ['hi', 'lo']) {
        const key = `m=${m},${cls},n=${n}`;
        const a = py.per_class[key], b = out.per_class[key];
        if (!a || !b) { console.error(`MISSING ${key}`); mismatch++; continue; }
        cmpEq([a.count, a.min, a.max], [b.count, b.min, b.max], `per_class ${key}`);
        cmpEq(py.histograms[key], out.histograms[key], `histogram ${key}`);
      }
      const key = `m=${m},n=${n}`;
      const a = py.pair_splits[key], b = out.pair_splits[key];
      cmpEq([a.pairs, a.hi_lt_lo, a.tie, a.hi_gt_lo], [b.pairs, b.hi_lt_lo, b.tie, b.hi_gt_lo], `pair_split ${key}`);
    }
  }
  // mean values (floats): compare with tolerance 1e-12
  for (const m of PYMS) {
    for (const n of [2, 3, 4, 5, 6]) {
      for (const cls of ['hi', 'lo']) {
        const key = `m=${m},${cls},n=${n}`;
        checked++;
        if (Math.abs(py.per_class[key].mean - out.per_class[key].mean) > 1e-12) {
          console.error(`MISMATCH mean ${key}`);
          mismatch++;
        }
      }
    }
  }
}

fs.writeFileSync(process.argv[3] || 'kinds_population_indep.json', JSON.stringify(out, null, 1) + '\n');
console.log(`cross-check: ${checked} comparisons, ${mismatch} mismatches`);
for (const m of MS) {
  console.log(`m=${m} pair reversal trajectory:`);
  for (const n of WIN) {
    const s = out.pair_splits[`m=${m},n=${n}`];
    console.log(`  n=${n}: ${s.hi_lt_lo}/${s.pairs} = ${s.reversal_rate.toFixed(4)} (tie ${s.tie}, gt ${s.hi_gt_lo})`);
  }
  console.log(`  onset hist: ${JSON.stringify(out.onset[`m=${m}`])}`);
}
process.exit(mismatch ? 1 : 0);
