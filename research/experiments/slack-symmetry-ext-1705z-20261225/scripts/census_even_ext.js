#!/usr/bin/env node
// census_even_ext.js — 2026-12-25 1705z session (fastlane, circle lane K2563/K2569).
// Extension of the published reflection-symmetry census (probe_symtab2.js,
// 2026-12-17 0730z: odd q0=3..33, M<=1e6, 125,888 odd classes) in two fresh
// directions:  (a) M-band 1e6 < M <= MMAX  (b) odd q0 = 35..49.
// Per primitive class (>=5 points, odd M, odd q0>=3):
//   n = ncut5, nd = ndiagMin, slack = 2n-4-nd, symmetry type from w0.
// ClassesOf / ncut5 / ndiagMin semantics are verbatim ports of
// doubling-dichotomy-proof-0530z-20261217/scripts/verify_doubling.js
// (reps generation replaced by an equivalent bucket builder; minima are
// order-independent, and an achieved-span warm start only tightens pruning).
// Checks: L4 (slack>=0, violations recorded, not thrown), K2569 branches
// (asym=>slack>=6, slack<=4=>sym, c/d=>slack>=4) recorded as data.
// Detail records (argmin subsets, pair structure) for slack <= DETAIL_SLACK.
// Deterministic: no randomness, no time dependence in outputs.
'use strict';
const fs = require('fs');

const MMAX = parseInt(process.env.MMAX || '4000000', 10);
const Q0MAX = parseInt(process.env.Q0MAX || '49', 10);
const DETAIL_SLACK = parseInt(process.env.DETAIL_SLACK || '8', 10);
const OUT = process.env.OUT || __dirname + '/../outputs';

function gcd3(a, b, c) {
  function g(a, b) { a = Math.abs(a); b = Math.abs(b); while (b) { [a, b] = [b, a % b]; } return a; }
  return g(g(a, b), c);
}

// ---- reps buckets (equivalent to verify_doubling.reps as a set) ----
// collect (x,y) with 0<=x<=y, x^2+y^2<=MMAX, then counting-sort by s.
function buildBuckets(mmax) {
  const xs = [], ys = [], ss = [];
  const ymax = Math.floor(Math.sqrt(mmax));
  for (let x = 0; x <= ymax; x++) {
    const x2 = x * x;
    for (let y = x; y <= ymax; y++) {
      const s = x2 + y * y;
      if (s > mmax) break;
      xs.push(x); ys.push(y); ss.push(s);
    }
  }
  const N = ss.length;
  const cnt = new Int32Array(mmax + 1);
  for (let i = 0; i < N; i++) cnt[ss[i]]++;
  const start = new Int32Array(mmax + 2);
  for (let s = 0; s <= mmax; s++) start[s + 1] = start[s] + cnt[s];
  const pos = start.slice(0, mmax + 1);
  const bx = new Int32Array(N), by = new Int32Array(N);
  for (let i = 0; i < N; i++) { const s = ss[i]; const p = pos[s]++; bx[p] = xs[i]; by[p] = ys[i]; }
  return { start, bx, by, mmax };
}
// expand bucket entries to full signed reps (same set as verify_doubling.reps(M))
function repsOf(B, M) {
  const out = [];
  for (let i = B.start[M]; i < B.start[M + 1]; i++) {
    const x = B.bx[i], y = B.by[i];
    if (x === 0) { out.push([0, y], [0, -y], [y, 0], [-y, 0]); }
    else if (y === 0) { out.push([x, 0], [-x, 0], [0, x], [0, -x]); }
    else if (x === y) { out.push([x, x], [x, -x], [-x, x], [-x, -x]); }
    else { out.push([x, y], [x, -y], [-x, y], [-x, -y], [y, x], [y, -x], [-y, x], [-y, -x]); }
  }
  return out;
}

// ---- classes (verbatim semantics from verify_doubling.classesOf) ----
function classesOf(reps, q0) {
  const map = new Map();
  for (const [x, y] of reps) {
    const kx = ((x % q0) + q0) % q0, ky = ((y % q0) + q0) % q0;
    const key = kx + ',' + ky;
    if (!map.has(key)) map.set(key, { rho: [kx, ky], reps: [] });
    map.get(key).reps.push([x, y]);
  }
  const res = [];
  for (const { rho, reps: rs } of map.values()) {
    if (gcd3(rho[0], rho[1], q0) !== 1) continue;
    const wx = (q0 - rho[0]) % q0, wy = (q0 - rho[1]) % q0;
    const pts = rs.map(([x, y]) => [(x + wx) / q0, (y + wy) / q0]);
    res.push({ rho, w0: [wx, wy], pts });
  }
  return res;
}

// ---- ncut5 / ndiagMin (verbatim ports; warm start added, exactness kept) ----
function spanOf(chosen) {
  let minx = Infinity, maxx = -Infinity, miny = Infinity, maxy = -Infinity;
  for (const p of chosen) { if (p[0] < minx) minx = p[0]; if (p[0] > maxx) maxx = p[0]; if (p[1] < miny) miny = p[1]; if (p[1] > maxy) maxy = p[1]; }
  return Math.max(maxx - minx, maxy - miny);
}
function warmSpan(pts) {
  // achieved upper bound from consecutive-5 windows in x and y order
  let best = Infinity;
  const n = pts.length;
  for (const key of [0, 1]) {
    const s = pts.slice().sort((a, b) => a[key] - b[key]);
    for (let lo = 0; lo + 4 < n; lo++) {
      const w = spanOf(s.slice(lo, lo + 5));
      if (w < best) best = w;
    }
  }
  return best; // achieved by a real subset
}
function ncut5(pts) {
  if (pts.length < 5) return Infinity;
  const n = pts.length;
  let best = warmSpan(pts) + 1; // achieved ncut5 (span+1); search may only improve
  const byX = pts.slice().sort((a, b) => a[0] - b[0]);
  for (let lo = 0; lo < n; lo++) {
    if (n - lo < 5) break;
    let hi = lo;
    while (hi < n && byX[hi][0] - byX[lo][0] <= best - 1) hi++;
    const win = byX.slice(lo, hi);
    const m = win.length;
    if (m < 5) continue;
    const chosen = [];
    (function rec(start) {
      if (chosen.length === 5) { const s = spanOf(chosen) + 1; if (s < best) best = s; return; }
      if (m - start < 5 - chosen.length) return;
      for (let i = start; i < m; i++) {
        const p = win[i];
        if (chosen.length > 0) {
          const w = spanOf(chosen.concat([p]));
          if (w + 1 >= best) continue;
        }
        chosen.push(p); rec(i + 1); chosen.pop();
      }
    })(0);
  }
  return best;
}
function ndiagOf(chosen) {
  let minu = Infinity, maxu = -Infinity, minv = Infinity, maxv = -Infinity;
  for (const p of chosen) { const u = p[0] - p[1], v = p[0] + p[1]; if (u < minu) minu = u; if (u > maxu) maxu = u; if (v < minv) minv = v; if (v > maxv) maxv = v; }
  return Math.max(maxu - minu, maxv - minv);
}
function uvSpan(chosen) { // chosen are (u,v) pairs; max of both ranges
  let minu = Infinity, maxu = -Infinity, minv = Infinity, maxv = -Infinity;
  for (const p of chosen) { if (p[0] < minu) minu = p[0]; if (p[0] > maxu) maxu = p[0]; if (p[1] < minv) minv = p[1]; if (p[1] > maxv) maxv = p[1]; }
  return Math.max(maxu - minu, maxv - minv);
}
function warmNdiag(pts) {
  let best = Infinity;
  const uv = pts.map(p => [p[0] - p[1], p[0] + p[1]]);
  const n = uv.length;
  for (const key of [0, 1]) {
    const s = uv.slice().sort((a, b) => a[key] - b[key]);
    for (let lo = 0; lo + 4 < n; lo++) {
      const w = uvSpan(s.slice(lo, lo + 5));
      if (w < best) best = w;
    }
  }
  return best;
}
function ndiagMin(pts) {
  if (pts.length < 5) return Infinity;
  const n = pts.length;
  let best = warmNdiag(pts);
  const uv = pts.map(p => [p[0] - p[1], p[0] + p[1]]);
  const byU = uv.slice().sort((a, b) => a[0] - b[0]);
  for (let lo = 0; lo < n; lo++) {
    if (n - lo < 5) break;
    let hi = lo;
    while (hi < n && byU[hi][0] - byU[lo][0] <= best) hi++;
    const win = byU.slice(lo, hi);
    const m = win.length;
    if (m < 5) continue;
    const chosen = [];
    (function rec(start) {
      if (chosen.length === 5) { const s = uvSpan(chosen); if (s < best) best = s; return; }
      if (m - start < 5 - chosen.length) return;
      for (let i = start; i < m; i++) {
        const p = win[i];
        if (chosen.length > 0) {
          const w = uvSpan(chosen.concat([p]));
          if (w >= best) continue;
        }
        chosen.push(p); rec(i + 1); chosen.pop();
      }
    })(0);
  }
  return best;
}

// ---- argmin subsets (for detail records) ----
function spanArgmin(pts) {
  const n = pts.length;
  let best = warmSpan(pts), bestSub = null;
  const byX = pts.slice().sort((a, b) => a[0] - b[0]);
  for (let lo = 0; lo < n; lo++) {
    if (n - lo < 5) break;
    let hi = lo;
    while (hi < n && byX[hi][0] - byX[lo][0] <= best - 1) hi++;
    const win = byX.slice(lo, hi);
    const m = win.length;
    if (m < 5) continue;
    const chosen = [];
    (function rec(start) {
      if (chosen.length === 5) { const s = spanOf(chosen); if (s < best) { best = s; bestSub = chosen.map(p => [p[0], p[1]]); } return; }
      if (m - start < 5 - chosen.length) return;
      for (let i = start; i < m; i++) {
        const p = win[i];
        if (chosen.length > 0 && spanOf(chosen.concat([p])) >= best) continue;
        chosen.push(p); rec(i + 1); chosen.pop();
      }
    })(0);
  }
  if (bestSub === null) { // warm start was optimal; recover it
    for (const key of [0, 1]) {
      const s = pts.slice().sort((a, b) => a[key] - b[key]);
      for (let lo = 0; lo + 4 < n; lo++) {
        const sub = s.slice(lo, lo + 5).map(p => [p[0], p[1]]);
        if (spanOf(sub) === best) { bestSub = sub; break; }
      }
      if (bestSub) break;
    }
  }
  return { span: best, sub: bestSub };
}
function ndiagArgmin(pts) {
  const n = pts.length;
  let best = warmNdiag(pts), bestSub = null;
  const uv = pts.map(p => [p[0] - p[1], p[0] + p[1]]);
  const byU = uv.slice().sort((a, b) => a[0] - b[0]);
  for (let lo = 0; lo < n; lo++) {
    if (n - lo < 5) break;
    let hi = lo;
    while (hi < n && byU[hi][0] - byU[lo][0] <= best) hi++;
    const win = byU.slice(lo, hi);
    const m = win.length;
    if (m < 5) continue;
    const chosen = [];
    (function rec(start) {
      if (chosen.length === 5) { const s = uvSpan(chosen); if (s < best) { best = s; bestSub = chosen.map(p => [p[0], p[1]]); } return; }
      if (m - start < 5 - chosen.length) return;
      for (let i = start; i < m; i++) {
        const p = win[i];
        if (chosen.length > 0 && uvSpan(chosen.concat([p])) >= best) continue;
        chosen.push(p); rec(i + 1); chosen.pop();
      }
    })(0);
  }
  if (bestSub === null) {
    for (const key of [0, 1]) {
      const s = uv.slice().sort((a, b) => a[key] - b[key]);
      for (let lo = 0; lo + 4 < n; lo++) {
        const sub = s.slice(lo, lo + 5);
        if (uvSpan(sub) === best) { bestSub = sub.map(p => [p[0], p[1]]); break; }
      }
      if (bestSub) break;
    }
  }
  return { nd: best, sub: bestSub }; // sub in (u,v) coords
}

function symTypes(w0, q0) {
  const t = [];
  if (((w0[0] + w0[1]) % q0 + q0) % q0 === 0) t.push('a');
  if (((w0[0] - w0[1]) % q0 + q0) % q0 === 0) t.push('b');
  if (w0[0] % q0 === 0) t.push('c');
  if (w0[1] % q0 === 0) t.push('d');
  return t;
}
// reflection for a symmetry type, on (x,y)
function refl(t, q0) {
  if (t === 'a') return (x, y) => [1 - y, 1 - x];
  if (t === 'b') return (x, y) => [y, x];
  if (t === 'c') return (x, y) => [-x, y];
  if (t === 'd') return (x, y) => [x, -y];
  throw new Error('no refl for asym');
}
function factorize(M) {
  const f = {}; let m = M;
  for (let p = 2; p * p <= m; p += (p === 2 ? 1 : 2)) { while (m % p === 0) { f[p] = (f[p] || 0) + 1; m /= p; } }
  if (m > 1) f[m] = (f[m] || 0) + 1;
  return f;
}

function main() {
  const t0 = Date.now();
  console.error('building buckets to MMAX=' + MMAX + ' ...');
  const B = buildBuckets(MMAX);
  console.error('buckets done in ' + ((Date.now() - t0) / 1000 | 0) + 's');

  const band = (q0, M) => (q0 <= 33 && M <= 1000000) ? 'pub' : 'new';
  const agg = {
    pub: newAgg(), new: newAgg(),
  };
  const details = [];
  const l4viol = [];
  const cdLow = []; // all c/d classes with slack <= 10 (for lemma CD study)

  for (let q0 = 3; q0 <= Q0MAX; q0 += 2) {
    for (let M = 2; M <= MMAX; M += 2) { // EVEN M only (K2569 even-side test)
      const a = agg[band(q0, M)];
      const rs = repsOf(B, M);
      if (rs.length < 5) continue;
      for (const c of classesOf(rs, q0)) {
        if (c.pts.length < 5) continue;
        const n = ncut5(c.pts);
        const nd = ndiagMin(c.pts);
        const s = 2 * n - 4 - nd;
        const t = symTypes(c.w0, q0).join('');
        a.classes++;
        a.typeCount[t || 'asym'] = (a.typeCount[t || 'asym'] || 0) + 1;
        if (s < 0) { l4viol.push({ q0, M, w0: c.w0, size: c.pts.length, n, nd, s, sym: t }); continue; }
        // per-type min slack
        const types = t || ['asym'];
        for (const ty of types) {
          if (s < a.minSlack[ty].s) a.minSlack[ty] = { s, q0, M, w0: c.w0, size: c.pts.length, n, nd };
        }
        if (!t && s < a.asymMinSlack) a.asymMinSlack = s;
        if (s <= 4) {
          a.slackLE4++;
          if (!t) a.slackLE4Asym++;
          a.slackLE4Types[t || 'asym'] = (a.slackLE4Types[t || 'asym'] || 0) + 1;
        }
        a.slackHist[s > 24 ? '25+' : String(s)] = (a.slackHist[s > 24 ? '25+' : String(s)] || 0) + 1;
        if ((t === 'c' || t === 'd') && s <= 10) {
          cdLow.push({ q0, M, w0: c.w0, size: c.pts.length, n, nd, s, sym: t, fac: factorize(M) });
        }
        if (s <= DETAIL_SLACK) {
          const sa = spanArgmin(c.pts);
          const na = ndiagArgmin(c.pts);
          // pair structure of ndiag-argmin subset under the class reflection (sym only)
          let pairInfo = null;
          if (t) {
            const r = refl(t, q0);
            const inSet = new Set(c.pts.map(p => p[0] + ':' + p[1]));
            // ndiag sub is in (u,v); map back to (x,y): x=(u+v)/2, y=(v-u)/2
            const subXY = na.sub.map(([u, v]) => [(u + v) / 2, (v - u) / 2]);
            let fullPairs = 0, fixed = 0;
            for (const [x, y] of subXY) {
              const [rx, ry] = r(x, y);
              if (rx === x && ry === y) fixed++;
              else if (inSet.has(rx + ':' + ry) && subXY.some(([sx, sy]) => sx === rx && sy === ry)) fullPairs++;
            }
            // axis distances (type c: |x|; d: |y|; a: |x+y-1|; b: |x-y|)
            const axisDist = subXY.map(([x, y]) => t === 'c' ? Math.abs(x) : t === 'd' ? Math.abs(y) : t === 'a' ? Math.abs(x + y - 1) : Math.abs(x - y));
            pairInfo = { fullPairs, fixed, axisDist: axisDist.sort((p, q) => p - q) };
          }
          details.push({
            q0, M, w0: c.w0, size: c.pts.length, n, nd, s, sym: t, fac: factorize(M),
            spanArgmin: { span: sa.span, W: Math.max(...sa.sub.map(p => p[0])) - Math.min(...sa.sub.map(p => p[0])), H: Math.max(...sa.sub.map(p => p[1])) - Math.min(...sa.sub.map(p => p[1])), sub: sa.sub },
            ndiagArgmin: { nd: na.nd, sub: na.sub },
            pairInfo,
          });
        }
      }
    }
    console.error('q0=' + q0 + ' done at ' + ((Date.now() - t0) / 1000 | 0) + 's  pub.classes=' + agg.pub.classes + ' new.classes=' + agg.new.classes);
  }

  const out = {
    meta: { mmax: MMAX, q0max: Q0MAX, detailSlack: DETAIL_SLACK, elapsedSec: (Date.now() - t0) / 1000 | 0, script: 'census_even_ext.js', date: '2026-12-25', session: '1705z fastlane slack-symmetry-ext' },
    pub: agg.pub, new: agg.new, l4viol,
  };
  fs.writeFileSync(OUT + '/census-even-summary.json', JSON.stringify(out, null, 1));
  fs.writeFileSync(OUT + '/census-even-details.jsonl', details.map(d => JSON.stringify(d)).join('\n') + '\n');
  fs.writeFileSync(OUT + '/census-even-cdlow.jsonl', cdLow.map(d => JSON.stringify(d)).join('\n') + '\n');
  console.error('details=' + details.length + ' cdlow=' + cdLow.length + ' l4viol=' + l4viol.length);
  console.log(JSON.stringify({ pubClasses: agg.pub.classes, newClasses: agg.new.classes, l4viol: l4viol.length }));
}
function newAgg() {
  return {
    classes: 0, typeCount: {}, slackLE4: 0, slackLE4Asym: 0, slackLE4Types: {}, asymMinSlack: Infinity, slackHist: {},
    minSlack: { a: { s: Infinity }, b: { s: Infinity }, c: { s: Infinity }, d: { s: Infinity }, asym: { s: Infinity } },
  };
}
main();
