#!/usr/bin/env node
// analyze_cd2.js — CONJECTURE test: for type c/d classes, does the span-argmin
// 5-subset S itself satisfy max(U_S,V_S) <= 2*span(S)-6 (= 2n-8)?
// If yes universally, Lemma CD reduces to proving this single-subset inequality.
// Also records: whether EVERY span-argmin works, and the same quantity for a/b
// (contrast; expect violations there).
// Deterministic. Usage: node analyze_cd2.js odd|even
'use strict';
const fs = require('fs');
const MMAX = parseInt(process.env.MMAX || '4000000', 10);
const Q0MAX = parseInt(process.env.Q0MAX || '49', 10);
const MODE = process.argv[2] || 'odd';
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
function uvSpanXY(chosen) { // chosen are (x,y); returns max(u-range, v-range)
  let minu = Infinity, maxu = -Infinity, minv = Infinity, maxv = -Infinity;
  for (const p of chosen) { const u = p[0] - p[1], v = p[0] + p[1]; if (u < minu) minu = u; if (u > maxu) maxu = u; if (v < minv) minv = v; if (v > maxv) maxv = v; }
  return Math.max(maxu - minu, maxv - minv);
}
function warmNdiag(pts) {
  let best = Infinity;
  const uv = pts.map(p => [p[0] - p[1], p[0] + p[1]]);
  const n = uv.length;
  for (const key of [0, 1]) {
    const s = uv.slice().sort((a, b) => a[key] - b[key]);
    for (let lo = 0; lo + 4 < n; lo++) {
      const w = uvSpanXY(s.slice(lo, lo + 5).map(([u, v]) => [(u + v) / 2, (v - u) / 2]));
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
      if (chosen.length === 5) { const s = uvSpanXY(chosen.map(([u, v]) => [(u + v) / 2, (v - u) / 2])); if (s < best) best = s; return; }
      if (m - start < 5 - chosen.length) return;
      for (let i = start; i < m; i++) {
        const p = win[i];
        if (chosen.length > 0) {
          const w = uvSpanXY(chosen.concat([p]).map(([u, v]) => [(u + v) / 2, (v - u) / 2]));
          if (w >= best) continue;
        }
        chosen.push(p); rec(i + 1); chosen.pop();
      }
    })(0);
  }
  return best;
}
// enumerate ALL span-argmin 5-subsets (exact; classes are small)
function allSpanArgmin(pts) {
  const n = pts.length;
  let best = warmSpan(pts);
  const res = [];
  const idx = new Array(5);
  (function rec(start, depth) {
    if (depth === 5) {
      const sub = idx.map(i => pts[i]);
      const sp = spanOf(sub);
      if (sp < best) { best = sp; res.length = 0; }
      if (sp === best) res.push(sub.map(p => [p[0], p[1]]));
      return;
    }
    for (let i = start; i < n; i++) {
      // prune: partial span can only grow
      idx[depth] = i;
      const sub = idx.slice(0, depth + 1).map(j => pts[j]);
      if (spanOf(sub) <= best) rec(i + 1, depth + 1);
    }
  })(0, 0);
  if (res.length === 0) {
    // warm start was optimal; recover all warm subsets with that span
    for (const key of [0, 1]) {
      const s = pts.slice().sort((a, b) => a[key] - b[key]);
      for (let lo = 0; lo + 4 < n; lo++) {
        const sub = s.slice(lo, lo + 5).map(p => [p[0], p[1]]);
        if (spanOf(sub) === best) res.push(sub);
      }
    }
  }
  return { span: best, subs: res };
}
function symTypes(w0, q0) {
  const t = [];
  if (((w0[0] + w0[1]) % q0 + q0) % q0 === 0) t.push('a');
  if (((w0[0] - w0[1]) % q0 + q0) % q0 === 0) t.push('b');
  if (w0[0] % q0 === 0) t.push('c');
  if (w0[1] % q0 === 0) t.push('d');
  return t;
}
function factorize(M) {
  const f = {}; let m = M;
  for (let p = 2; p * p <= m; p += (p === 2 ? 1 : 2)) { while (m % p === 0) { f[p] = (f[p] || 0) + 1; m /= p; } }
  if (m > 1) f[m] = (f[m] || 0) + 1;
  return f;
}

// first-found span-argmin (verbatim from census_slack_ext.js) for large classes
function spanArgminFirst(pts) {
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
  if (bestSub === null) {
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
function main() {
  const t0 = Date.now();
  console.error('building buckets MMAX=' + MMAX + ' mode=' + MODE + ' ...');
  const B = buildBuckets(MMAX);
  console.error('buckets done in ' + ((Date.now() - t0) / 1000 | 0) + 's');
  let cdTotal = 0, cdArgminOk = 0, cdArgminAllOk = 0, cdViol = [];
  let abTotal = 0, abArgminOk = 0, abViolCount = 0;
  const abViolSample = [];
  let asymTotal = 0, asymArgminOk = 0;
  let l4viol = 0;
  const tightRec = [];

  for (let q0 = 3; q0 <= Q0MAX; q0 += 2) {
    for (let M = MODE === 'odd' ? 5 : 2; M <= MMAX; M += (MODE === 'odd' ? 4 : 2)) {
      const rs = repsOf(B, M);
      if (rs.length < 5) continue;
      for (const c of classesOf(rs, q0)) {
        if (c.pts.length < 5) continue;
        const n = ncut5(c.pts);
        const nd = ndiagMin(c.pts);
        const s = 2 * n - 4 - nd;
        if (s < 0) { l4viol++; continue; }
        const t = symTypes(c.w0, q0).join('');
        if (t !== 'c' && t !== 'd' && t !== 'a' && t !== 'b') { if (!t) { asymTotal++; const boundA = 2 * (n - 1) - 6; if (c.pts.length <= 24) { const sa = allSpanArgmin(c.pts); if (Math.min(...sa.subs.map(sub => uvSpanXY(sub))) <= boundA) asymArgminOk++; } else { const sa = spanArgminFirst(c.pts); if (uvSpanXY(sa.sub) <= boundA) asymArgminOk++; } } continue; }
        const bound = 2 * (n - 1) - 6; // = 2n-8
        let okSome, okAll, saSpan = n - 1, nArgmin = 0, minNd = Infinity, maxNd = -Infinity;
        if (c.pts.length <= 24) {
          const sa = allSpanArgmin(c.pts);
          saSpan = sa.span; nArgmin = sa.subs.length;
          const nds = sa.subs.map(sub => uvSpanXY(sub));
          minNd = Math.min(...nds); maxNd = Math.max(...nds);
          okSome = nds.some(x => x <= bound); okAll = nds.every(x => x <= bound);
        } else {
          const sa = spanArgminFirst(c.pts);
          saSpan = sa.span;
          const x0 = uvSpanXY(sa.sub);
          minNd = x0; maxNd = x0;
          okSome = x0 <= bound; okAll = null;
        }
        if (t === 'c' || t === 'd') {
          cdTotal++;
          if (okSome) cdArgminOk++;
          if (okAll) cdArgminAllOk++;
          if (!okSome) cdViol.push({ q0, M, w0: c.w0, size: c.pts.length, n, nd, s, sym: t, span: saSpan, nArgmin, minNdOverArgmin: minNd, bound, fac: factorize(M) });
          if (s <= 6) tightRec.push({ q0, M, w0: c.w0, size: c.pts.length, n, nd, s, sym: t, span: saSpan, nArgmin, okAll, minNdOverArgmin: minNd, maxNdOverArgmin: maxNd, bound });
        } else {
          abTotal++;
          if (okSome) abArgminOk++;
          if (!okSome) { abViolCount++; if (abViolSample.length < 50) abViolSample.push({ q0, M, w0: c.w0, size: c.pts.length, n, nd, s, sym: t, span: saSpan, minNdOverArgmin: minNd, bound }); }
        }
      }
    }
    console.error('q0=' + q0 + ' done at ' + ((Date.now() - t0) / 1000 | 0) + 's  cd=' + cdTotal + ' ab=' + abTotal);
  }

  const out = {
    meta: { mmax: MMAX, q0max: Q0MAX, mode: MODE, elapsedSec: (Date.now() - t0) / 1000 | 0, script: 'analyze_cd2.js', date: '2026-12-25' },
    cd: { total: cdTotal, argminOkSome: cdArgminOk, argminOkAll: cdArgminAllOk, violCount: cdViol.length },
    ab: { total: abTotal, argminOkSome: abArgminOk, violCount: abViolCount, sample: abViolSample },
    asym: { total: asymTotal, argminOkSome: asymArgminOk },
    l4viol, tightRec,
  };
  fs.writeFileSync(OUT + '/cdargmin-' + MODE + '.json', JSON.stringify(out, null, 1));
  fs.writeFileSync(OUT + '/cdargmin-viol-' + MODE + '.jsonl', cdViol.map(d => JSON.stringify(d)).join('\n') + '\n');
  console.log(JSON.stringify({ cdTotal, cdArgminOk, cdArgminAllOk, cdViol: cdViol.length, abTotal, abArgminOk, abViolCount, asymTotal, asymArgminOk, l4viol }));
}
main();