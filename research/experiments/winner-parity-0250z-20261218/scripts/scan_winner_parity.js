#!/usr/bin/env node
// scan_winner_parity.js — per-parity winner audit at even q0 (Task G).
//
// Question (from the 0240z tight-case structure): even-q0 tight cases
// (image of a v2=1 class achieving first(q0)) exist only at 4|q0. By the
// halving dictionary (bijective: odd class (M',q0,rho") <-> v2=1 class
// (2M',q0,(1-i)rho")), tight at q0 (within the census M <= 1e6) exists iff
// some odd-M class with M <= 5e5 achieves first(q0). So the tight pattern
// should follow from the WINNER PARITY pattern: 4|q0 => odd-M winners,
// q0 = 2 mod 4 => v2=1 winners (K2606 audited this only for k = 60..88
// witnesses). This scan measures, for EVERY even q0 in 4..64, the minimum
// ncut5 over odd-M classes and over v2=1 classes separately (M <= 1e6),
// and compares each with first(q0).
'use strict';
const fs = require('fs');
const dataDir = __dirname + '/../data/';
const outDir = process.env.OUTDIR || (__dirname + '/../outputs/');

function gcd(a, b) { a = Math.abs(a); b = Math.abs(b); while (b) { [a, b] = [b, a % b]; } return a; }
function gcd3(a, b, c) { return gcd(gcd(a, b), c); }
function isqrt(n) { if (n < 0) return -1; let r = Math.floor(Math.sqrt(n)); while (r * r > n) r--; while ((r + 1) * (r + 1) <= n) r++; return r; }
function reps(M) {
  const out = [];
  const r = isqrt(M);
  for (let x = 0; x <= r; x++) {
    const y2 = M - x * x;
    const y = isqrt(y2);
    if (y * y !== y2) continue;
    if (x === 0) out.push([0, y], [0, -y]);
    else if (y === 0) out.push([x, 0], [-x, 0]);
    else out.push([x, y], [x, -y], [-x, y], [-x, -y]);
  }
  return out;
}
function spanOf(pts) {
  let mn0 = Infinity, mx0 = -Infinity, mn1 = Infinity, mx1 = -Infinity;
  for (const p of pts) {
    if (p[0] < mn0) mn0 = p[0]; if (p[0] > mx0) mx0 = p[0];
    if (p[1] < mn1) mn1 = p[1]; if (p[1] > mx1) mx1 = p[1];
  }
  return Math.max(mx0 - mn0, mx1 - mn1);
}
function greedySpan5(pts) {
  let best = Infinity;
  for (const key of [0, 1]) {
    const s = pts.slice().sort((a, b) => a[key] - b[key]);
    for (let i = 0; i + 4 < s.length; i++) {
      const v = spanOf(s.slice(i, i + 5)) + 1;
      if (v < best) best = v;
    }
  }
  return best;
}
function ncut5(pts) {
  if (pts.length < 5) return Infinity;
  let best = greedySpan5(pts);
  const n = pts.length;
  const byX = pts.slice().sort((a, b) => a[0] - b[0] || a[1] - b[1]);
  for (let lo = 0; lo < n; lo++) {
    let hi = lo;
    while (hi < n && byX[hi][0] - byX[lo][0] <= best - 1) hi++;
    const win = byX.slice(lo, hi);
    const m = win.length;
    if (m < 5) continue;
    function rec(start, chosen, minx, maxx, miny, maxy) {
      if (chosen === 5) {
        const s = Math.max(maxx - minx, maxy - miny) + 1;
        if (s < best) best = s;
        return;
      }
      if (m - start < 5 - chosen) return;
      for (let i = start; i < m; i++) {
        const p = win[i];
        const nx0 = Math.min(minx, p[0]), nx1 = Math.max(maxx, p[0]);
        const ny0 = Math.min(miny, p[1]), ny1 = Math.max(maxy, p[1]);
        if (Math.max(nx1 - nx0, ny1 - ny0) + 1 >= best) continue;
        rec(i + 1, chosen + 1, nx0, nx1, ny0, ny1);
      }
    }
    rec(0, 0, Infinity, -Infinity, Infinity, -Infinity);
  }
  return best;
}

const rows80 = JSON.parse(fs.readFileSync(dataDir + 'first-table-q0-1-80.json', 'utf8')).rows;
const rows100 = JSON.parse(fs.readFileSync(dataDir + 'first-table-q0-81-100.json', 'utf8')).rows;
const firstMap = {};
for (const r of rows80.concat(rows100)) firstMap[r.q0] = r.first;

function main() {
  const t0 = Date.now();
  const QMAX = parseInt(process.env.QMAX || '64', 10);
  const MMAX = parseInt(process.env.MMAX || '1000000', 10);
  const perQ = {};
  for (let q = 4; q <= QMAX; q += 2) {
    perQ[q] = {
      q0: q, first: firstMap[q],
      oddMinN: Infinity, oddMinM: null, oddAchieves: 0,
      v2MinN: Infinity, v2MinM: null, v2Achieves: 0,
      oddClasses: 0, v2Classes: 0,
    };
  }
  for (let M = 5; M <= MMAX; M++) {
    if (M % 4 === 0 || M % 4 === 3) continue;
    const rs = reps(M);
    if (rs.length < 5) continue;
    const oddM = M % 2 === 1;
    for (let q = 4; q <= QMAX; q += 2) {
      const map = new Map();
      for (const [x, y] of rs) {
        const kx = ((x % q) + q) % q, ky = ((y % q) + q) % q;
        const key = kx + ',' + ky;
        if (!map.has(key)) map.set(key, { rho: [kx, ky], reps: [] });
        map.get(key).reps.push([x, y]);
      }
      for (const { rho, reps: rr } of map.values()) {
        if (gcd3(rho[0], rho[1], q) !== 1) continue;
        const wx = (q - rho[0]) % q, wy = (q - rho[1]) % q;
        const pts = rr.map(([x, y]) => [(x + wx) / q, (y + wy) / q]);
        if (pts.length < 5) continue;
        const rec = perQ[q];
        if (oddM) rec.oddClasses++; else rec.v2Classes++;
        const n = ncut5(pts);
        if (oddM) {
          if (n < rec.oddMinN) { rec.oddMinN = n; rec.oddMinM = M; }
          if (n === rec.first) rec.oddAchieves++;
        } else {
          if (n < rec.v2MinN) { rec.v2MinN = n; rec.v2MinM = M; }
          if (n === rec.v2MinN && n === rec.first) rec.v2Achieves++;
        }
      }
    }
    if (M % 100000 === 0) process.stderr.write('M=' + M + ' t=' + ((Date.now() - t0) / 1000).toFixed(0) + 's\n');
  }
  const out = { config: { qRange: '4..' + QMAX + ' even', mRange: '5..' + MMAX, runtimeSec: 0 }, perQ: [] };
  for (let q = 4; q <= QMAX; q += 2) out.perQ.push(perQ[q]);
  out.runtimeSec = (Date.now() - t0) / 1000;
  fs.writeFileSync(outDir + 'winner-parity.json', JSON.stringify(out, null, 1));
  // summary table
  const lines = [];
  let pat4 = { ok: 0, bad: 0 }, pat2 = { ok: 0, bad: 0 };
  for (const r of out.perQ) {
    const winnerOdd = r.oddMinN <= r.v2MinN;
    const exp = (r.q0 % 4 === 0) ? 'odd' : 'v2';
    const got = winnerOdd ? 'odd' : 'v2';
    const bucket = r.q0 % 4 === 0 ? pat4 : pat2;
    if (got === exp) bucket.ok++; else bucket.bad++;
    lines.push(`q0=${r.q0} first=${r.first} oddMin=${r.oddMinN}(M=${r.oddMinM},achv=${r.oddAchieves}) v2Min=${r.v2MinN}(M=${r.v2MinM},achv=${r.v2Achieves}) winner=${got} exp=${exp}`);
  }
  const summary = {
    pattern4modQ: pat4, pattern2modQ: pat2,
    note: 'winner = argmin parity between families; exp from K2606 witness pattern (4|q0 => odd, q0=2mod4 => v2)',
    lines,
  };
  fs.writeFileSync(outDir + 'winner-parity-summary.json', JSON.stringify(summary, null, 1));
  console.log(JSON.stringify({ pattern4modQ: pat4, pattern2modQ: pat2, runtimeSec: out.runtimeSec }));
}
main();
