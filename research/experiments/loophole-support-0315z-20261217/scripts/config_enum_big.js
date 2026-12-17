#!/usr/bin/env node
// config_enum_big.js — memory-bounded variant of config_enum.js for large s
// (高速レーン 0130z, q0=63 closure).
//
// Identical decision semantics to config_enum.js:
//   does a 5-point integer concyclic config with span <= s and reduced
//   center denominator exactly q0 exist?  YES => first(q0) <= s+1,
//   NO => first(q0) >= s+2 (universal, no M bound).
// Same enumeration (u in D4 sector, v in box, circumcenter divisibility),
// but the u-sector is processed in --blocks chunks: survivor centers are
// deduped per chunk, scanned, and the chunk structures are freed.  A g
// arising in several chunks is scanned several times; results are
// deterministic, so verdict / minSpan5 / circles5 (globally deduped by g)
// are exact.  uniqueG is reported as uniqueGLocalSum (per-chunk sum, an
// upper bound on the distinct count); denomExact is exact via a global set.
//
// Usage: node config_enum_big.js --q0 63 --s 211 [--blocks 24] [--json out.json]
'use strict';

function parseArgs() {
  const a = { json: null, blocks: 24 };
  const argv = process.argv.slice(2);
  for (let i = 0; i < argv.length; i++) {
    if (argv[i] === '--q0') a.q0 = parseInt(argv[++i], 10);
    else if (argv[i] === '--s') a.s = parseInt(argv[++i], 10);
    else if (argv[i] === '--blocks') a.blocks = parseInt(argv[++i], 10);
    else if (argv[i] === '--json') a.json = argv[++i];
    else if (argv[i] === '--maxConfigs') a.maxConfigs = parseInt(argv[++i], 10);
    else throw new Error('unknown arg ' + argv[i]);
  }
  if (!(a.q0 >= 1) || !(a.s >= 1)) throw new Error('need --q0 and --s');
  if (!a.maxConfigs) a.maxConfigs = 50;
  return a;
}

function gcd(a, b) { a = Math.abs(a); b = Math.abs(b); while (b) { const t = a % b; a = b; b = t; } return a; }

function denomExact(gx, gy, q0) {
  const rx = ((gx % q0) + q0) % q0;
  const ry = ((gy % q0) + q0) % q0;
  return gcd(gcd(rx, ry), q0) === 1;
}

function isqrt(n) {
  if (n < 0) return -1;
  let m = Math.sqrt(n);
  m = Math.round(m);
  while (m * m > n) m--;
  while ((m + 1) * (m + 1) <= n) m++;
  return m;
}

function boxPoints(gx, gy, q0, s) {
  const pts = [];
  const q0sq = q0 * q0;
  for (let y = -s; y <= s; y++) {
    const Dp = gx * gx - q0sq * y * y + 2 * q0 * gy * y;
    if (Dp < 0) continue;
    const m = isqrt(Dp);
    if (m * m !== Dp) continue;
    for (let k = 0; k < 2; k++) {
      const num = gx + (k === 0 ? m : -m);
      if (num % q0 !== 0) continue;
      const x = num / q0;
      if (x < -s || x > s) continue;
      pts.push([x, y]);
      if (m === 0) break;
    }
  }
  return pts;
}

function minSpan5(pts) {
  const n = pts.length;
  if (n < 5) return null;
  let best = null;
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
    let i = 4;
    while (i >= 0 && c[i] === n - 5 + i) i--;
    if (i < 0) break;
    c[i]++;
    for (let j = i + 1; j < 5; j++) c[j] = c[j - 1] + 1;
  }
  return best;
}

function main() {
  const a = parseArgs();
  const q0 = a.q0, s = a.s, NB = a.blocks;
  const t0 = Date.now();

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

  // ux block boundaries: e[0]=0 < e[1] < ... < e[NB]=s; block b = [e[b]+1, e[b+1]]
  const e = [0];
  for (let b = 1; b <= NB; b++) e.push(Math.round(b * s / NB));

  let pairs = 0, survivors = 0, uvFails = 0;
  let uniqueGLocalSum = 0;

  // global results, deduped by g
  const circleMap = new Map();  // "gx,gy" -> {g, M, nPoints, minSpan5}
  const denomSet = new Set();  // distinct denomExact g keys
  let denomOK = 0;             // denomExact scan passes (per-chunk, may repeat)

  for (let b = 0; b < NB; b++) {
    const uxLo = e[b] + 1, uxHi = e[b + 1];
    if (uxHi < uxLo) continue;
    const gMap = new Map();     // chunk-local dedup
    const gList = [];
    let chunkUnique = 0;
    for (let ux = uxLo; ux <= uxHi; ux++) {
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
          if (q0 * u2 !== 2 * (gx * ux + gy * uy) || q0 * w2 !== 2 * (gx * wx + gy * wy)) uvFails++;
          let inner = gMap.get(gx);
          if (inner === undefined) { inner = new Set(); gMap.set(gx, inner); }
          if (!inner.has(gy)) { inner.add(gy); chunkUnique++; gList.push(gx, gy); }
        }
      }
    }
    gMap.clear();
    uniqueGLocalSum += chunkUnique;

    for (let j = 0; j < gList.length; j += 2) {
      const gx = gList[j], gy = gList[j + 1];
      if (!denomExact(gx, gy, q0)) continue;
      denomOK++;
      const key = gx + ',' + gy;
      denomSet.add(key);
      const pts = boxPoints(gx, gy, q0, s);
      if (pts.length < 5) continue;
      const ms = minSpan5(pts);
      const prev = circleMap.get(key);
      if (prev === undefined) {
        circleMap.set(key, { g: [gx, gy], M: gx * gx + gy * gy, nPoints: pts.length, minSpan5: ms.span, points: pts, subset: ms.subset.map(k => pts[k]) });
      } else if (ms.span < prev.minSpan5) {
        prev.minSpan5 = ms.span;
        prev.nPoints = pts.length;
        prev.points = pts;
        prev.subset = ms.subset.map(k => pts[k]);
      }
    }
  }

  // aggregate
  const circles5 = [...circleMap.values()];
  circles5.sort((p, r) => p.M - r.M || p.g[0] - r.g[0] || p.g[1] - r.g[1]);
  let minSpan5Global = null, minSpan5Circle = null;
  for (const c of circles5) {
    if (minSpan5Global === null || c.minSpan5 < minSpan5Global) {
      minSpan5Global = c.minSpan5;
      minSpan5Circle = { g: c.g, M: c.M, nPoints: c.nPoints, minSpan5: c.minSpan5 };
    }
  }
  const configs = circles5.filter(c => c.minSpan5 <= s);

  const out = {
    q0: q0, s: s, blocks: NB,
    boxSide: W, vCount: nv,
    pairs: pairs, survivors: survivors,
    uniqueGLocalSum: uniqueGLocalSum,
    denomExactDistinct: denomSet.size,
    denomExactScans: denomOK,
    uvOnCircleFails: uvFails,
    circlesWith5Plus: circles5.length,
    configsFound: configs.length,
    minSpan5OverCircles: minSpan5Global,
    minSpan5Circle: minSpan5Circle,
    verdict: configs.length > 0 ? 'CONFIG_FOUND' : 'NO_CONFIG',
    configs: configs.slice(0, a.maxConfigs).map(c => ({
      g: c.g, M: c.M, nPoints: c.nPoints, minSpan5: c.minSpan5,
      points: c.points, subset: c.subset,
    })),
  };
  const json = JSON.stringify(out, null, 1);
  if (a.json) require('fs').writeFileSync(a.json, json + '\n');
  const summary = {
    q0: q0, s: s, blocks: NB, pairs: pairs, survivors: survivors,
    uniqueGLocalSum: uniqueGLocalSum, denomExact: denomSet.size,
    denomExactScans: denomOK, circles5: circles5.length, configs: configs.length,
    minSpan5: minSpan5Global, verdict: out.verdict,
    uvFails: uvFails, secs: Math.round((Date.now() - t0) / 100) / 10,
  };
  process.stdout.write(JSON.stringify(summary) + '\n');
}
main();
