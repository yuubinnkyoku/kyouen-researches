#!/usr/bin/env node
// analyze_3pair.js — LEM-3PAIR route test (fastlane circle lane, 2215z session).
//
// For every type c/d class in the census band (odd M ≡ 1 mod 4 or even M,
// q0 = 3..49 odd, M ≤ MMAX), build the mirror-pair structure under the class
// mirror σ (type c: (x,y)->(-x,y); type d: (x,y)->(x,-y)) and the
// u-endpoint interval of each pair:
//   type c pair {(x,y),(-x,y)}: u-values {x-y, -x-y}  -> interval [lo,hi]
//   type d pair {(x,y),(x,-y)}: u-values {x-y, x+y}  -> interval [lo,hi]
//   fixed point (0,y*) [c] / (x*,0) [d]: degenerate interval [u,u]
//
// LEM-3PAIR (proved here, see kit README): for T = two full pairs + one
// singleton of a third pair, nd(T) = max(U_T, V_T) equals
//   max( range(A ∪ {a_m}), range(A ∪ {b_m}) )
// where A = the 4 endpoints of the two full pairs and {a_m,b_m} = the third
// pair's endpoints. In particular nd(T) <= endpoint-range of the 3 pairs.
// Hence ndiagMin(C) <= minTriple := min over interval triples of endpoint-range.
//
// C-3PAIR (conjecture under test): minTriple <= 2n-8 for every c/d class
// with >= 3 intervals. This would imply Lemma CD.
//
// For classes violating C-3PAIR we additionally compute the refined bound
// ndPair := min over (i,j,m distinct) of max(range(A_ij ∪ {a_m}),
// range(A_ij ∪ {b_m}))  (brute force, k <= KCAP) to see whether the
// 2-pair+singleton route still proves Lemma CD there.
//
// Census functions are verbatim from census_slack_ext.js (1705z kit).
// Deterministic. Usage: node analyze_3pair.js odd|even
'use strict';
const fs = require('fs');

const MMAX = parseInt(process.env.MMAX || '4000000', 10);
const Q0MAX = parseInt(process.env.Q0MAX || '49', 10);
const MODE = process.argv[2] || 'odd';
const KCAP = parseInt(process.env.KCAP || '60', 10);
const OUT = __dirname + '/../outputs';

function gcd3(a, b, c) {
  function g(a, b) { a = Math.abs(a); b = Math.abs(b); while (b) { [a, b] = [b, a % b]; } return a; }
  return g(g(a, b), c);
}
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
function spanOf(chosen) {
  let minx = Infinity, maxx = -Infinity, miny = Infinity, maxy = -Infinity;
  for (const p of chosen) { if (p[0] < minx) minx = p[0]; if (p[0] > maxx) maxx = p[0]; if (p[1] < miny) miny = p[1]; if (p[1] > maxy) maxy = p[1]; }
  return Math.max(maxx - minx, maxy - miny);
}
function warmSpan(pts) {
  let best = Infinity;
  const n = pts.length;
  for (const key of [0, 1]) {
    const s = pts.slice().sort((a, b) => a[key] - b[key]);
    for (let lo = 0; lo + 4 < n; lo++) {
      const w = spanOf(s.slice(lo, lo + 5));
      if (w < best) best = w;
    }
  }
  return best;
}
function ncut5(pts) {
  if (pts.length < 5) return Infinity;
  const n = pts.length;
  let best = warmSpan(pts) + 1;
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
function uvSpan(chosen) {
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
function symTypes(w0, q0) {
  const t = [];
  if (((w0[0] + w0[1]) % q0 + q0) % q0 === 0) t.push('a');
  if (((w0[0] - w0[1]) % q0 + q0) % q0 === 0) t.push('b');
  if (w0[0] % q0 === 0) t.push('c');
  if (w0[1] % q0 === 0) t.push('d');
  return t;
}

// ---- pair structure & 3-pair route --------------------------------------

// Build interval list for a c/d class. Returns array of [lo,hi] u-endpoint
// intervals, one per mirror pair (width>0) or fixed point (degenerate).
function intervalsOf(pts, type) {
  const iv = [];
  if (type === 'c') {
    // sigma(x,y) = (-x, y); pairs share y; fixed points have x=0
    const byY = new Map();
    for (const [x, y] of pts) {
      if (x === 0) { iv.push([-y, -y]); continue; } // fixed point, u = -y
      if (!byY.has(y)) byY.set(y, []);
      byY.get(y).push(x);
    }
    for (const [y, xs] of byY) {
      // expect exactly {x, -x}; u-values {x-y, -x-y}
      const x = xs[0] > 0 ? xs[0] : -xs[0];
      const u1 = x - y, u2 = -x - y;
      iv.push([Math.min(u1, u2), Math.max(u1, u2)]);
    }
  } else {
    // type d: sigma(x,y) = (x,-y); pairs share x; fixed points have y=0
    const byX = new Map();
    for (const [x, y] of pts) {
      if (y === 0) { iv.push([x, x]); continue; } // fixed point, u = x
      if (!byX.has(x)) byX.set(x, []);
      byX.get(x).push(y);
    }
    for (const [x, ys] of byX) {
      const y = ys[0] > 0 ? ys[0] : -ys[0];
      const u1 = x - y, u2 = x + y;
      iv.push([Math.min(u1, u2), Math.max(u1, u2)]);
    }
  }
  return iv;
}

// sanity: intervals reconstruct the point multiset sizes
function checkPairs(pts, type, iv) {
  let n = 0;
  for (const [lo, hi] of iv) n += (lo === hi) ? 1 : 2;
  return n === pts.length;
}

// minTriple: min over interval triples of endpoint range (two-pointer window)
function minTripleOf(iv) {
  const k = iv.length;
  if (k < 3) return Infinity;
  const eps = [];
  for (let i = 0; i < k; i++) { eps.push({ v: iv[i][0], id: i, isLo: true }); eps.push({ v: iv[i][1], id: i, isLo: false }); }
  eps.sort((a, b) => a.v - b.v || (a.isLo ? -1 : 1) - (b.isLo ? -1 : 1));
  const inside = new Int32Array(k); // 1 = lo seen, 2 = complete
  let complete = 0, best = Infinity, r = 0;
  for (let l = 0; l < eps.length; l++) {
    if (l > 0) {
      const e = eps[l - 1];
      if (inside[e.id] === 2) { complete--; inside[e.id] = 1; }
      else if (inside[e.id] === 1) inside[e.id] = 0;
    }
    if (eps.length - l < 6) break;
    while (r < eps.length && complete < 3) {
      const e = eps[r];
      if (inside[e.id] === 0) inside[e.id] = 1;
      else if (inside[e.id] === 1) { inside[e.id] = 2; complete++; }
      r++;
    }
    if (complete >= 3) {
      const w = eps[r - 1].v - eps[l].v;
      if (w < best) best = w;
    }
  }
  return best;
}

// brute-force exact value of the 2-pair+singleton route (k <= KCAP)
function ndPairOf(iv) {
  const k = iv.length;
  if (k < 3) return Infinity;
  let best = Infinity;
  for (let i = 0; i < k; i++) {
    for (let j = i + 1; j < k; j++) {
      const lo = Math.min(iv[i][0], iv[j][0]), hi = Math.max(iv[i][1], iv[j][1]);
      const R = hi - lo;
      if (R >= best) continue;
      for (let m = 0; m < k; m++) {
        if (m === i || m === j) continue;
        const a = iv[m][0], b = iv[m][1];
        // singleton p_m contributes u = one endpoint, v = the other (up to
        // sign for type c; ranges are the same). U_T = range(A ∪ {a}),
        // V_T = range(A ∪ {b}) after the sign normalization (LEM-3PAIR).
        const u = Math.max(hi, a) - Math.min(lo, a);
        const v = Math.max(hi, b) - Math.min(lo, b);
        const mx = Math.max(u, v);
        if (mx < best) best = mx;
        if (best <= R) break;
      }
    }
  }
  return best;
}

function main() {
  const t0 = Date.now();
  console.error('building buckets to MMAX=' + MMAX + ' mode=' + MODE + ' ...');
  const B = buildBuckets(MMAX);
  console.error('buckets done in ' + ((Date.now() - t0) / 1000 | 0) + 's');

  let cdCount = 0, lt3 = 0, pairCheckFail = 0;
  let c3ok = 0, c3viol = 0, ndpairOk = 0, ndpairViol = 0, ndpairSkip = 0;
  const violRec = [];   // C-3PAIR violators (minTriple > 2n-8)
  const hardRec = [];   // ndPair > 2n-8 too (route fails entirely)
  const kHist = new Map();

  for (let q0 = 3; q0 <= Q0MAX; q0 += 2) {
    for (let M = MODE === 'odd' ? 5 : 2; M <= MMAX; M += (MODE === 'odd' ? 4 : 2)) {
      const reps = repsOf(B, M);
      if (reps.length < 5) continue;
      const classes = classesOf(reps, q0);
      for (const cl of classes) {
        const types = symTypes(cl.w0, q0);
        if (!types.includes('c') && !types.includes('d')) continue;
        const type = types.includes('c') ? 'c' : 'd';
        if (cl.pts.length < 5) continue;
        cdCount++;
        const iv = intervalsOf(cl.pts, type);
        if (!checkPairs(cl.pts, type, iv)) { pairCheckFail++; continue; }
        const k = iv.length;
        kHist.set(k, (kHist.get(k) || 0) + 1);
        const n = ncut5(cl.pts);
        const nd = ndiagMin(cl.pts);
        const bound = 2 * n - 8;
        if (k < 3) { lt3++; continue; }
        const mt = minTripleOf(iv);
        if (mt <= bound) { c3ok++; continue; }
        c3viol++;
        const rec = { M, q0, w0: cl.w0, type, k, size: cl.pts.length, n, nd, slack: 2 * n - 4 - nd, minTriple: mt, bound };
        if (k <= KCAP) {
          const np = ndPairOf(iv);
          rec.ndPair = np;
          if (np <= bound) { ndpairOk++; } else { ndpairViol++; hardRec.push(rec); }
        } else { rec.ndPair = null; ndpairSkip++; }
        violRec.push(rec);
      }
    }
  }

  const summary = {
    mode: MODE, MMAX, Q0MAX, KCAP,
    cdClasses: cdCount, pairCheckFail, lt3IntervalClasses: lt3,
    c3pairOk: c3ok, c3pairViol: c3viol,
    ndpairSaves: ndpairOk, ndpairStillViol: ndpairViol, ndpairSkipped: ndpairSkip,
    kHist: Object.fromEntries([...kHist.entries()].sort((a, b) => a[0] - b[0])),
    elapsedSec: ((Date.now() - t0) / 1000) | 0,
  };
  fs.writeFileSync(OUT + `/threepair-summary-${MODE}.json`, JSON.stringify(summary, null, 1));
  const vStream = fs.createWriteStream(OUT + `/threepair-viol-${MODE}.jsonl`);
  for (const r of violRec) vStream.write(JSON.stringify(r) + '\n');
  vStream.end();
  const hStream = fs.createWriteStream(OUT + `/threepair-hard-${MODE}.jsonl`);
  for (const r of hardRec) hStream.write(JSON.stringify(r) + '\n');
  hStream.end();
  console.error(JSON.stringify(summary, null, 1));
}
main();