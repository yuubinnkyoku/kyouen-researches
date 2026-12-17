#!/usr/bin/env node
'use strict';
// dump_classes.js â re-run reps+grouping for a given list of (q0,m) pairs and dump
// ALL residue classes with >=5 reps (primitive AND non-primitive), so the Python
// verifier can cross-check reps generation, residue grouping, primitivity filter
// and span machinery independently (Python uses brute x-scan reps + brute C(k,5)
// spans, no shared code).
// Env: PAIRS=<json file: [[q0,m],...]>  OUT=<output json>
const fs = require('fs');
const path = require('path');

function gcd(a, b) { a = Math.abs(a); b = Math.abs(b); while (b) { const t = a % b; a = b; b = t; } return a; }
function modq(v, q) { return ((v % q) + q) % q; }

const SIEVE_MAX = 200000;
const SPF = new Int32Array(SIEVE_MAX + 1);
for (let i = 2; i <= SIEVE_MAX; i++) {
  if (SPF[i] === 0) { for (let j = i; j <= SIEVE_MAX; j += i) if (SPF[j] === 0) SPF[j] = i; }
}
const GP = new Map();
for (let p = 5; p <= SIEVE_MAX; p += 4) {
  if (SPF[p] !== p) continue;
  for (let b = 0; 2 * b * b <= p; b++) {
    const s = p - b * b; const a = Math.round(Math.sqrt(s));
    if (a * a === s) { GP.set(p, [a, b]); break; }
  }
}
function repsOfM2(m) {
  let mm = m, base = 1; const splits = [];
  while (mm > 1) {
    const p = SPF[mm]; let e = 0;
    while (mm % p === 0) { mm /= p; e++; }
    if (p === 2 || p % 4 === 3) base *= Math.pow(p, e); else splits.push([p, e]);
  }
  if (splits.length === 0) return null;
  const powLists = splits.map(([p, e]) => {
    const [a, b] = GP.get(p); const list = [];
    for (let c = 0; c <= 2 * e; c++) {
      let x = 1, y = 0;
      for (let k = 0; k < c; k++) { const nx = x * a - y * b, ny = x * b + y * a; x = nx; y = ny; }
      const d = 2 * e - c;
      for (let k = 0; k < d; k++) { const nx = x * a + y * b, ny = -x * b + y * a; x = nx; y = ny; }
      list.push([x, y]);
    }
    return list;
  });
  let prods = [[1, 0]];
  for (const list of powLists) {
    const next = [];
    for (const [px, py] of prods) for (const [qx, qy] of list) next.push([px * qx - py * qy, px * qy + py * qx]);
    prods = next;
  }
  const seen = new Set(); const reps = [];
  for (const [x0, y0] of prods) {
    const X = x0 * base, Y = y0 * base;
    for (const u of [[1, 0], [0, 1], [-1, 0], [0, -1]]) {
      const zx = X * u[0] - Y * u[1], zy = X * u[1] + Y * u[0];
      const key = zx * 4194304 + zy;
      if (!seen.has(key)) { seen.add(key); reps.push([zx, zy]); }
    }
  }
  const r2 = 4 * powLists.reduce((s, l) => s * l.length, 1);
  if (reps.length !== r2) throw new Error('rep count mismatch m=' + m);
  return reps;
}
function minWindow5(pts) {
  const n = pts.length; if (n < 5) return null;
  const px = pts.slice().sort((p, r) => p[0] - r[0] || p[1] - r[1]);
  const xs = new Array(n); for (let i = 0; i < n; i++) xs[i] = px[i][0];
  let ymin = Infinity, ymax = -Infinity;
  for (const p of pts) { if (p[1] < ymin) ymin = p[1]; if (p[1] > ymax) ymax = p[1]; }
  let lo = 0, hi = Math.max(xs[n - 1] - xs[0], ymax - ymin);
  const ys = new Array(n);
  const check = (w) => {
    let j = 0;
    for (let i = 0; i < n; i++) {
      if (j < i) j = i;
      while (j + 1 < n && xs[j + 1] <= xs[i] + w) j++;
      const k = j - i + 1;
      if (k >= 5) {
        let m = 0;
        for (let t = i; t <= j; t++) ys[m++] = px[t][1];
        const s = ys.slice(0, m).sort((x, y) => x - y);
        for (let t = 0; t + 4 < m; t++) if (s[t + 4] - s[t] <= w) return true;
      }
    }
    return false;
  };
  while (lo < hi) { const mid = (lo + hi) >> 1; if (check(mid)) hi = mid; else lo = mid + 1; }
  return lo;
}

const PAIRS = JSON.parse(fs.readFileSync(process.env.PAIRS, 'utf8'));
const OUT = process.env.OUT || 'outputs/class-dump.json';
const dump = [];
for (const [q0, m] of PAIRS) {
  const reps = repsOfM2(m);
  const entry = { q0, m, classes: [] };
  if (reps && reps.length >= 5) {
    const groups = new Map();
    for (const z of reps) {
      const k = modq(z[0], q0) * q0 + modq(z[1], q0);
      let g = groups.get(k); if (!g) { g = []; groups.set(k, g); }
      g.push(z);
    }
    for (const [k, zs] of groups) {
      if (zs.length < 5) continue;
      const cx = Math.floor(k / q0), cy = k % q0;
      const w0x = modq(-cx, q0), w0y = modq(-cy, q0);
      const prim = gcd(gcd(w0x, w0y), q0) === 1;
      const pts = zs.map(z => [(z[0] + w0x) / q0, (z[1] + w0y) / q0]);
      const span = minWindow5(pts);
      entry.classes.push({ cx, cy, w0: [w0x, w0y], size: zs.length, prim, span, pts });
    }
  }
  dump.push(entry);
}
fs.mkdirSync(path.dirname(OUT), { recursive: true });
fs.writeFileSync(OUT, JSON.stringify(dump));
console.log(JSON.stringify({ pairs: PAIRS.length, withClasses: dump.filter(d => d.classes.length).length }));
