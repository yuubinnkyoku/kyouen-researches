#!/usr/bin/env node
// analyze_cd.js — Lemma CD mechanism study (fastlane circle lane, 2135z session).
// Reuses the published census functions VERBATIM (census_slack_ext.js, 1705z kit)
// and adds, per class: full-class u-range Ufull and v-range Vfull.
// Hypotheses under test (type c/d classes):
//   H1: Ufull === Vfull (mirror exchanges u and v)
//   H2: Ufull <= 2n-8  (would imply Lemma CD since ndiag(T) <= max(Ufull,Vfull) for all T)
//   H3: nd <= Ufull (trivial sanity)
//   H4: nd === Ufull (full range forced even for the best 5-subset)
// Contrast (type a/b): Ufull,Vfull vs 2n-8 (expect violations since a/b reach slack 0).
// Calibration: pub band (q0<=33, M<=1e6) aggregates must match the published
// census-summary.json exactly (classes, slackLE4, typeCount, minSlack, l4viol).
// Deterministic. Usage: node analyze_cd.js odd|even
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
function factorize(M) {
  const f = {}; let m = M;
  for (let p = 2; p * p <= m; p += (p === 2 ? 1 : 2)) { while (m % p === 0) { f[p] = (f[p] || 0) + 1; m /= p; } }
  if (m > 1) f[m] = (f[m] || 0) + 1;
  return f;
}

function main() {
  const t0 = Date.now();
  console.error('building buckets to MMAX=' + MMAX + ' mode=' + MODE + ' ...');
  const B = buildBuckets(MMAX);
  console.error('buckets done in ' + ((Date.now() - t0) / 1000 | 0) + 's');

  const band = (q0, M) => (q0 <= 33 && M <= 1000000) ? 'pub' : 'new';
  const agg = { pub: newAgg(), new: newAgg() };
  const l4viol = [];
  const cdRec = [];      // c/d classes slack<=10 with full-range info
  const h2viol = [];     // c/d classes with Ufull > 2n-8 (H2 violators)
  const abViol = [];     // a/b classes with max(Ufull,Vfull) > 2n-8 (contrast sample)
  const slack4cd = [];   // c/d slack==4 classes with full points (tight cases)
  let h1viol = 0, h3viol = 0, h4eq = 0, h4ne = 0, cdCount = 0, abCount = 0;
  let abViolCount = 0, cdH2okCount = 0;

  for (let q0 = 3; q0 <= Q0MAX; q0 += 2) {
    for (let M = MODE === 'odd' ? 5 : 2; M <= MMAX; M += (MODE === 'odd' ? 4 : 2)) {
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

        // full-class u/v ranges
        let umin = Infinity, umax = -Infinity, vmin = Infinity, vmax = -Infinity;
        for (const p of c.pts) {
          const u = p[0] - p[1], v = p[0] + p[1];
          if (u < umin) umin = u; if (u > umax) umax = u;
          if (v < vmin) vmin = v; if (v > vmax) vmax = v;
        }
        const Uf = umax - umin, Vf = vmax - vmin;

        if (t === 'c' || t === 'd') {
          cdCount++;
          if (Uf !== Vf) h1viol++;
          if (nd > Uf) h3viol++;
          if (nd === Uf) h4eq++; else h4ne++;
          if (Uf <= 2 * n - 8) cdH2okCount++; else h2viol.push({ q0, M, w0: c.w0, size: c.pts.length, n, nd, s, sym: t, Uf, Vf, fac: factorize(M) });
          if (s <= 10) cdRec.push({ q0, M, w0: c.w0, size: c.pts.length, n, nd, s, sym: t, Uf, Vf, fac: factorize(M) });
          if (s === 4) slack4cd.push({ q0, M, w0: c.w0, size: c.pts.length, n, nd, s, sym: t, Uf, Vf, pts: c.pts });
        } else if (t === 'a' || t === 'b') {
          abCount++;
          if (Math.max(Uf, Vf) > 2 * n - 8) {
            abViolCount++;
            if (abViol.length < 200) abViol.push({ q0, M, w0: c.w0, size: c.pts.length, n, nd, s, sym: t, Uf, Vf });
          }
        }
      }
    }
    console.error('q0=' + q0 + ' done at ' + ((Date.now() - t0) / 1000 | 0) + 's  pub=' + agg.pub.classes + ' new=' + agg.new.classes);
  }

  const out = {
    meta: { mmax: MMAX, q0max: Q0MAX, mode: MODE, elapsedSec: (Date.now() - t0) / 1000 | 0, script: 'analyze_cd.js', date: '2026-12-25', session: '2135z fastlane lemma-cd' },
    pub: agg.pub, new: agg.new, l4viol,
    cdStats: { cdCount, h1viol, h3viol, h4eq, h4ne, cdH2okCount, h2violCount: h2viol.length },
    abStats: { abCount, abViolCount },
  };
  fs.writeFileSync(OUT + '/cdanalysis-summary-' + MODE + '.json', JSON.stringify(out, null, 1));
  fs.writeFileSync(OUT + '/cdanalysis-cdrec-' + MODE + '.jsonl', cdRec.map(d => JSON.stringify(d)).join('\n') + '\n');
  fs.writeFileSync(OUT + '/cdanalysis-h2viol-' + MODE + '.jsonl', h2viol.map(d => JSON.stringify(d)).join('\n') + '\n');
  fs.writeFileSync(OUT + '/cdanalysis-abviol-' + MODE + '.jsonl', abViol.map(d => JSON.stringify(d)).join('\n') + '\n');
  fs.writeFileSync(OUT + '/cdanalysis-slack4cd-' + MODE + '.jsonl', slack4cd.map(d => JSON.stringify(d)).join('\n') + '\n');
  console.error('cd=' + cdCount + ' h1viol=' + h1viol + ' h3viol=' + h3viol + ' h4eq=' + h4eq + ' h4ne=' + h4ne + ' H2viol=' + h2viol.length + ' ab=' + abCount + ' abViol=' + abViolCount + ' slack4cd=' + slack4cd.length);
  console.log(JSON.stringify({ pubClasses: agg.pub.classes, newClasses: agg.new.classes, l4viol: l4viol.length, cdCount, h2viol: h2viol.length, abViolCount }));
}
function newAgg() {
  return {
    classes: 0, typeCount: {}, slackLE4: 0, slackLE4Asym: 0, slackLE4Types: {}, asymMinSlack: Infinity, slackHist: {},
    minSlack: { a: { s: Infinity }, b: { s: Infinity }, c: { s: Infinity }, d: { s: Infinity }, asym: { s: Infinity } },
  };
}
main();