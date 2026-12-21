#!/usr/bin/env node
// config_enum_all.js — all-denominator variant: enumerate every concyclic
// integer 5-point configuration with span <= s (any center denominator),
// and report the set of reduced denominators that appear, with per-denominator
// minimal span. For s = n-1 this decides the complete denominator set of
// boards <= n, universally (no M bound).
// Usage: node config_enum_all.js --s 40 [--json out.json]
'use strict';

function parseArgs() {
  const a = { json: null, maxExamples: 5 };
  const argv = process.argv.slice(2);
  for (let i = 0; i < argv.length; i++) {
    if (argv[i] === '--s') a.s = parseInt(argv[++i], 10);
    else if (argv[i] === '--json') a.json = argv[++i];
    else throw new Error('unknown arg ' + argv[i]);
  }
  if (!(a.s >= 1)) throw new Error('need --s');
  if (a.s > 45) throw new Error('s > 45 exceeds the numeric key packing bounds');
  return a;
}

function gcd(a, b) { a = Math.abs(a); b = Math.abs(b); while (b) { const t = a % b; a = b; b = t; } return a; }

function isqrt(n) {
  if (n < 0) return -1;
  let m = Math.round(Math.sqrt(n));
  while (m * m > n) m--;
  while ((m + 1) * (m + 1) <= n) m++;
  return m;
}

function boxPointsD(a, b, d, s) {
  // circle centered (a/d, b/d) through 0:  d(x^2+y^2) = 2(ax+by)
  const pts = [];
  for (let y = -s; y <= s; y++) {
    const Dp = a * a - d * d * y * y + 2 * d * b * y;
    if (Dp < 0) continue;
    const m = isqrt(Dp);
    if (m * m !== Dp) continue;
    for (let k = 0; k < 2; k++) {
      const num = a + (k === 0 ? m : -m);
      if (num % d !== 0) continue;
      const x = num / d;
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
  for (;;) {
    let minx = Infinity, maxx = -Infinity, miny = Infinity, maxy = -Infinity;
    for (let k = 0; k < 5; k++) {
      const p = pts[c[k]];
      if (p[0] < minx) minx = p[0];
      if (p[0] > maxx) maxx = p[0];
      if (p[1] < miny) miny = p[1];
      if (p[1] > maxy) maxy = p[1];
    }
    const sp = Math.max(maxx - minx, maxy - miny);
    if (best === null || sp < best) best = sp;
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
  const s = a.s;
  const t0 = Date.now();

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

  // reduced circumcenter triples, deduped by numeric key
  const seen = new Set();
  const A = [], B = [], D = [];
  let pairs = 0;
  for (let ux = 1; ux <= s; ux++) {
    for (let uy = 0; uy <= ux; uy++) {
      const u2 = ux * ux + uy * uy;
      for (let i = 0; i < nv; i++) {
        const wx = vx[i], wy = vy[i];
        const det = ux * wy - uy * wx;
        if (det === 0) continue;
        pairs++;
        const w2 = v2[i];
        let nx = u2 * wy - w2 * uy;
        let ny = ux * w2 - wx * u2;
        let d = 2 * det;
        if (d < 0) { d = -d; nx = -nx; ny = -ny; }
        let g = gcd(gcd(nx, ny), d);
        if (g > 1) { nx /= g; ny /= g; d /= g; }
        // key packing valid for s <= 45 (asserted below)
        const key = ((nx + 131072) * 262144 + (ny + 131072)) * 8192 + (d - 1);
        if (seen.has(key)) continue;
        seen.add(key);
        A.push(nx); B.push(ny); D.push(d);
      }
    }
  }

  // process unique centers
  const perDenom = new Map(); // q0 -> {count, minSpan5, examples[]}
  let circles5 = 0, configs = 0;
  for (let j = 0; j < A.length; j++) {
    const nx = A[j], ny = B[j], d = D[j];
    const denx = d / gcd(nx === 0 ? 0 : Math.abs(nx), d) || d; // careful below
    // reduced coordinate denominators: den_x = d/gcd(|nx|,d)
    const gx = gcd(Math.abs(nx), d), gy = gcd(Math.abs(ny), d);
    const denX = d / gx, denY = d / gy;
    const q0 = denX / gcd(denX, denY) * denY; // lcm
    void denx;
    const pts = boxPointsD(nx, ny, d, s);
    if (pts.length < 5) continue;
    circles5++;
    const ms = minSpan5(pts);
    if (ms === null || ms > s) continue;
    configs++;
    // class M in the q0-convention: W = q0*(nx/d, ny/d), M = |W|^2
    const Wx = q0 * nx / d, Wy = q0 * ny / d;
    const M = Wx * Wx + Wy * Wy;
    let e = perDenom.get(q0);
    if (!e) { e = { count: 0, minSpan5: ms, examples: [] }; perDenom.set(q0, e); }
    e.count++;
    if (ms < e.minSpan5) e.minSpan5 = ms;
    if (e.examples.length < a.maxExamples) {
      e.examples.push({ centerTriple: [nx, ny, d], M, nPoints: pts.length, minSpan5: ms });
    }
  }

  const denomRows = [...perDenom.keys()].sort((x, y) => x - y).map(q0 => ({
    q0, count: perDenom.get(q0).count, minSpan5: perDenom.get(q0).minSpan5,
    examples: perDenom.get(q0).examples,
  }));
  const out = {
    s, pairs, uniqueCenters: A.length, circlesWith5Plus: circles5, configs: configs,
    denomSet: [...perDenom.keys()].sort((x, y) => x - y),
    perDenom: denomRows,
  };
  const json = JSON.stringify(out, null, 1);
  if (a.json) require('fs').writeFileSync(a.json, json + '\n');
  process.stdout.write(JSON.stringify({
    s, pairs, uniqueCenters: A.length, circles5, configs,
    denomSet: out.denomSet, secs: Math.round((Date.now() - t0) / 100) / 10,
  }) + '\n');
}

main();
