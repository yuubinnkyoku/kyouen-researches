#!/usr/bin/env node
// config_enum.js — universal first-appearance decision via concyclic
// 5-point configuration enumeration (高速レーン 0130z).
//
// Decision problem: does there exist a set of 5 integer points with
// span <= s (max bbox side <= s) lying on a common circle whose center
// has reduced denominator exactly q0?
//   YES  =>  first(q0) <= s+1  (place the 5 points on board s+1)
//   NO   =>  first(q0) >= s+2  (universal: no M bound involved)
//
// Method (equivalence + finite enumeration):
//  Translate one config point to the origin. The other points u_i lie in
//  [-s,s]^2, and the circle through {0, u_i} has center gamma = g/q0 with
//  g in Z^2 (integer translation preserves the reduced denominator q0).
//  Any two non-origin points u,v of the config are non-collinear with 0
//  (a line meets the circle in <= 2 points), so gamma is the circumcenter
//  of (0,u,v):
//     gamma = (n_x, n_y) / (2*det),  det = u x v,
//     n_x = |u|^2 v_y - |v|^2 u_y,  n_y = u_x |v|^2 - v_x |u|^2.
//  Hence 2*det | q0*n_x  and  2*det | q0*n_y  (integrality of g).
//  Enumerate pairs (u,v) with u in a D4 fundamental sector S (so that each
//  config is caught after a D4 symmetry, which preserves span, denominator
//  and integrality), dedup by g, keep centers whose reduced denominator is
//  exactly q0, and scan the box [-s,s]^2 for lattice points of the circle:
//     q0*(x^2+y^2) = 2*(g_x*x + g_y*y)
//     per row y:  m^2 = g_x^2 - q0^2*y^2 + 2*q0*g_y*y  (must be a square),
//                 x = (g_x +- m)/q0.
//  A circle with >=5 box points and a 5-subset of span <= s is a config.
//
// Usage: node config_enum.js --q0 15 --s 86 [--json out.json]
'use strict';

function parseArgs() {
  const a = { json: null };
  const argv = process.argv.slice(2);
  for (let i = 0; i < argv.length; i++) {
    if (argv[i] === '--q0') a.q0 = parseInt(argv[++i], 10);
    else if (argv[i] === '--s') a.s = parseInt(argv[++i], 10);
    else if (argv[i] === '--json') a.json = argv[++i];
    else if (argv[i] === '--maxConfigs') a.maxConfigs = parseInt(argv[++i], 10);
    else throw new Error('unknown arg ' + argv[i]);
  }
  if (!(a.q0 >= 1) || !(a.s >= 1)) throw new Error('need --q0 and --s');
  if (!a.maxConfigs) a.maxConfigs = 50;
  return a;
}

function gcd(a, b) { a = Math.abs(a); b = Math.abs(b); while (b) { const t = a % b; a = b; b = t; } return a; }

// exact reduced denominator of the point (gx/q0, gy/q0) equals q0
// <=> for every prime p | q0: p does not divide at least one coordinate
// <=> gcd(gcd(gx mod q0, gy mod q0), q0) == 1   (matches class_analysis_all.py)
function denomExact(gx, gy, q0) {
  const rx = ((gx % q0) + q0) % q0;
  const ry = ((gy % q0) + q0) % q0;
  return gcd(gcd(rx, ry), q0) === 1;
}

function isqrt(n) {
  if (n < 0) return -1;
  let m = Math.sqrt(n);
  m = Math.round(m);
  // guard against double rounding at the boundary
  while (m * m > n) m--;
  while ((m + 1) * (m + 1) <= n) m++;
  return m;
}

// all lattice points of the circle { P : q0*|P|^2 = 2*P.g } inside [-s,s]^2
function boxPoints(gx, gy, q0, s) {
  const pts = [];
  const q0sq = q0 * q0;
  for (let y = -s; y <= s; y++) {
    const Dp = gx * gx - q0sq * y * y + 2 * q0 * gy * y; // = |g|^2 - (q0*y-g_y)^2
    if (Dp < 0) continue;
    const m = isqrt(Dp);
    if (m * m !== Dp) continue;
    for (let k = 0; k < 2; k++) {
      const num = gx + (k === 0 ? m : -m);
      if (num % q0 !== 0) continue;
      const x = num / q0;
      if (x < -s || x > s) continue;
      pts.push([x, y]);
      if (m === 0) break; // double root
    }
  }
  return pts;
}

// min over 5-subsets of max(w,h); returns {span, subset} or null
function minSpan5(pts) {
  const n = pts.length;
  if (n < 5) return null;
  let best = null;
  const idx = [0, 1, 2, 3, 4];
  // iterative combinations over 5 of n
  const c = [0, 1, 2, 3, 4];
  let done = false;
  while (!done) {
    let minx = Infinity, maxx = -Infinity, miny = Infinity, maxy = -Infinity;
    for (let k = 0; k < 5; k++) {
      const p = pts[c[k]];
      if (p[0] < minx) minx = p[0];
      if (p[0] > maxx) maxx = p[0];
      if (p[1] < miny) miny = p[1];
      if (p[1] > maxy) maxy = p[1];
    }
    const sp = Math.max(maxx - minx, maxy - miny);
    if (best === null || sp < best.span) {
      best = { span: sp, subset: c.slice() };
      if (sp === 0) break;
    }
    // next combination
    let i = 4;
    while (i >= 0 && c[i] === n - 5 + i) i--;
    if (i < 0) break;
    c[i]++;
    for (let j = i + 1; j < 5; j++) c[j] = c[j - 1] + 1;
  }
  void idx;
  return best;
}

function main() {
  const a = parseArgs();
  const q0 = a.q0, s = a.s;
  const t0 = Date.now();

  // v arrays: all box points except origin
  const W = 2 * s + 1;
  const vArr = [];
  for (let x = -s; x <= s; x++) for (let y = -s; y <= s; y++) {
    if (x === 0 && y === 0) continue;
    vArr.push(x, y);
  }
  const nv = vArr.length / 2;
  const vx = new Int32Array(nv), vy = new Int32Array(nv), v2 = new Int32Array(nv);
  for (let i = 0; i < nv; i++) {
    vx[i] = vArr[2 * i]; vy[i] = vArr[2 * i + 1];
    v2[i] = vx[i] * vx[i] + vy[i] * vy[i];
  }

  let pairs = 0;          // det != 0 pairs examined
  let survivors = 0;     // pairs passing both divisibility checks
  let uvFails = 0;        // self-check failures (u or v not on circle of g)
  // two-level numeric dedup by g (Map gx -> Set of gy): leaner than string keys
  const gMap = new Map();
  let uniqueG = 0;
  const gList = [];

  // u in D4 fundamental sector: 1 <= a <= s, 0 <= b <= a
  for (let ux = 1; ux <= s; ux++) {
    for (let uy = 0; uy <= ux; uy++) {
      const u2 = ux * ux + uy * uy;
      for (let i = 0; i < nv; i++) {
        const wx = vx[i], wy = vy[i];
        const det = ux * wy - uy * wx;
        if (det === 0) continue;
        pairs++;
        const d2 = 2 * det;
        const w2 = v2[i];
        const nx = u2 * wy - w2 * uy;
        if ((q0 * nx) % d2 !== 0) continue;
        const ny = ux * w2 - wx * u2;
        if ((q0 * ny) % d2 !== 0) continue;
        survivors++;
        const gx = (q0 * nx) / d2, gy = (q0 * ny) / d2;
        // self-check: u and v must lie on the circle of g
        if (q0 * u2 !== 2 * (gx * ux + gy * uy) || q0 * w2 !== 2 * (gx * wx + gy * wy)) uvFails++;
        let inner = gMap.get(gx);
        if (inner === undefined) { inner = new Set(); gMap.set(gx, inner); }
        if (!inner.has(gy)) { inner.add(gy); uniqueG++; gList.push(gx, gy); }
      }
    }
  }
  gMap.clear();

  // process unique centers
  let denomOK = 0;
  const circles5 = [];   // circles with >=5 box points (denominator exactly q0)
  let circles5Count = 0;
  let minSpan5Global = null;
  let minSpan5Circle = null;
  for (let j = 0; j < gList.length; j += 2) {
    const gx = gList[j], gy = gList[j + 1];
    if (!denomExact(gx, gy, q0)) continue;
    denomOK++;
    const pts = boxPoints(gx, gy, q0, s);
    if (pts.length < 5) continue;
    circles5Count++;
    const ms = minSpan5(pts);
    if (minSpan5Global === null || ms.span < minSpan5Global) {
      minSpan5Global = ms.span;
      minSpan5Circle = { g: [gx, gy], M: gx * gx + gy * gy, nPoints: pts.length, minSpan5: ms.span };
    }
    if (ms.span <= s) {
      circles5.push({
        g: [gx, gy], M: gx * gx + gy * gy,
        nPoints: pts.length, minSpan5: ms.span,
        points: pts,
        subset: ms.subset.map(k => pts[k]),
      });
    }
  }
  circles5.sort((p, r) => p.M - r.M || p.g[0] - r.g[0] || p.g[1] - r.g[1]);

  const out = {
    q0: q0, s: s,
    boxSide: W, uSectorCount: 0, vCount: nv,
    pairs: pairs, survivors: survivors, uniqueG: uniqueG,
    denomExactCount: denomOK, uvOnCircleFails: uvFails,
    circlesWith5Plus: circles5Count,
    configsFound: circles5.length,
    minSpan5OverCircles: minSpan5Global,
    minSpan5Circle: minSpan5Circle,
    verdict: circles5.length > 0 ? 'CONFIG_FOUND' : 'NO_CONFIG',
    configs: circles5.slice(0, a.maxConfigs).map(c => ({
      g: c.g, M: c.M, nPoints: c.nPoints, minSpan5: c.minSpan5,
      points: c.points, subset: c.subset,
    })),
    elapsedMs: undefined, // stdout only (kept out of the JSON file)
  };
  let uSectorCount = 0;
  for (let ux = 1; ux <= s; ux++) uSectorCount += ux + 1;
  out.uSectorCount = uSectorCount;

  const json = JSON.stringify(out, (k, v) => (k === 'elapsedMs' ? undefined : v), 1);
  if (a.json) {
    require('fs').writeFileSync(a.json, json + '\n');
  }
  process.stdout.write(json.slice(0, 0)); // empty; summary below
  const summary = {
    q0: q0, s: s, pairs: pairs, survivors: survivors, uniqueG: uniqueG,
    denomExact: denomOK, circles5: circles5Count, configs: circles5.length,
    minSpan5: minSpan5Global, verdict: out.verdict,
    uvFails: uvFails, secs: Math.round((Date.now() - t0) / 100) / 10,
  };
  process.stdout.write(JSON.stringify(summary) + '\n');
}

main();
