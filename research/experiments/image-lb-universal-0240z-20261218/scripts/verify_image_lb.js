#!/usr/bin/env node
// verify_image_lb.js — Theorem D battery: image-class completeness + universal
// lower bound (Corollary D1). Rebuilt 2026-12-18 03xxz after sandbox loss of the
// 0220z kit; math content identical, regenerated outputs.
//
// Theorem D (hand proof, universal over classes with v2(M) <= 1, any q0 >= 2,
// primitive or not):
//   (i)   reps(2M) = (1+i)*reps(M) as a bijection (M odd => image coords both
//         odd; v2(M)=1 => both even).
//   (ii)  pullback (PB): for a class (M, q0, rho) with w0 = -rho mod q0, every
//         image rep (1+i)z of a class rep lands in one of the TWO residues
//           rho'0 = -(1+i)w0 mod 2q0,   rho'1 = rho'0 + (q0,q0) mod 2q0,
//         and conversely every rep u of 2M with u = rho' mod 2q0 (rho' in
//         {rho'0, rho'1}) is (1+i)z with z = rho mod q0 (PB converse: the two
//         image residues are fed ONLY by reps of the source class).
//   (iii) the image class (all reps of 2M in residue rho' mod 2q0) is EXACTLY
//         the complete primitive class of (2M/g^2, 2q0/g, rho'/g) with
//         g = gcd(rho'x, rho'y, 2q0); point sets coincide EXACTLY (no
//         translation needed): (u/g + w'')/(2q0/g) = (u + w')/(2q0).
// Lemma G (primitive sources): g = 1 for M odd, g = 2 exactly for v2(M) = 1.
// Halving dictionary (v2 = 1): the image class is the complete primitive class
// of (M/2, q0, rho'/2) — an ODD class at the SAME parameter q0.
// Non-splitting at odd q0: every class (any M parity) has exactly ONE image
// class (rep differences are q0*s with s component-parities equal, so the
// (1+i)-shift is 0 mod 2q0); at even q0 at most two (one per (Px-Py) parity
// part, E2).
// Corollary D1: image class with >= 5 points => ncut5(D) >= first(2q0/g)
// (K2606 primitivity lemma: reduced center denominator exactly 2q0/g;
// K2554 identity first(q) = ncut*(q)).
// L3p (K2606): ncut5(D) = ndiagMin(C_part)/2 + 1 for each matched part.
//
// Grids: MODE=even -> q0 in {4..64} even (anchor: 212,108 classes = K2606
// census 0120z); MODE=odd -> q0 in {3..63} odd (anchor: 1124 smallScan classes
// of 0530z at q0 3..25, M <= 20000, odd M). M in [5, MMAX], M % 4 not in {0,3},
// reps >= 5, primitive classes with >= 5 points.
//
// Mutations (reduced grid): MUT_A (L3p off-by-one), MUT_B (PB inverted),
// MUT_C (reduced-class primitivity inverted).
'use strict';
const fs = require('fs');

const MODE = process.env.MODE || 'even';
const MUT = {
  l3pPlusOne: process.env.MUT_A === '1',
  flipPB: process.env.MUT_B === '1',
  flipPrim: process.env.MUT_C === '1',
};
const QMAX = parseInt(process.env.QMAX || (MODE === 'even' ? '64' : '63'), 10);
const MMAX = parseInt(process.env.MMAX || '1000000', 10);
const OUT = process.env.OUTDIR || (__dirname + '/../outputs/');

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
function ndiagMin(pts) {
  if (pts.length < 5) return Infinity;
  const uv = pts.map(p => [p[0] - p[1], p[0] + p[1]]);
  let best = Infinity;
  for (const key of [0, 1]) {
    const s = uv.slice().sort((a, b) => a[key] - b[key]);
    for (let i = 0; i + 4 < s.length; i++) {
      const v = spanOf(s.slice(i, i + 5));
      if (v < best) best = v;
    }
  }
  const n = uv.length;
  const byU = uv.slice().sort((a, b) => a[0] - b[0] || a[1] - b[1]);
  for (let lo = 0; lo < n; lo++) {
    let hi = lo;
    while (hi < n && byU[hi][0] - byU[lo][0] <= best) hi++;
    const win = byU.slice(lo, hi);
    const m = win.length;
    if (m < 5) continue;
    function rec(start, chosen, minu, maxu, minv, maxv) {
      if (chosen === 5) {
        const s = Math.max(maxu - minu, maxv - minv);
        if (s < best) best = s;
        return;
      }
      if (m - start < 5 - chosen) return;
      for (let i = start; i < m; i++) {
        const p = win[i];
        const nu0 = Math.min(minu, p[0]), nu1 = Math.max(maxu, p[0]);
        const nv0 = Math.min(minv, p[1]), nv1 = Math.max(maxv, p[1]);
        if (Math.max(nu1 - nu0, nv1 - nv0) >= best) continue;
        rec(i + 1, chosen + 1, nu0, nu1, nv0, nv1);
      }
    }
    rec(0, 0, Infinity, -Infinity, Infinity, -Infinity);
  }
  return best;
}

function normKey(pts) {
  const s = pts.slice().sort((a, b) => a[0] - b[0] || a[1] - b[1]);
  const bx = s[0][0], by = s[0][1];
  return s.map(p => (p[0] - bx) + ':' + (p[1] - by)).join('|');
}
function setKey(pts) {
  return pts.slice().sort((a, b) => a[0] - b[0] || a[1] - b[1]).map(p => p[0] + ',' + p[1]).join('|');
}

// ---------- first table ----------
const dataDir = __dirname + '/../data/';
const rows80 = JSON.parse(fs.readFileSync(dataDir + 'first-table-q0-1-80.json', 'utf8')).rows;
const rows100 = JSON.parse(fs.readFileSync(dataDir + 'first-table-q0-81-100.json', 'utf8')).rows;
const firstEven = JSON.parse(fs.readFileSync(dataDir + 'first-even.json', 'utf8')).first;
const firstMap = {};
for (const r of rows80.concat(rows100)) firstMap[r.q0] = r.first;
// cross-check: even q <= 100 in rows must equal first-even.json
let xcheck = 0, xcheckFails = [];
for (const q of Object.keys(firstEven)) {
  const qi = parseInt(q, 10);
  if (qi <= 100 && firstMap[qi] !== undefined) {
    xcheck++;
    if (firstMap[qi] !== firstEven[q]) xcheckFails.push({ q: qi, rows: firstMap[qi], fe: firstEven[q] });
  }
}
// source audit for even 102..126 (needed by the grids): K2575 kit (Q = 2 mod 4)
// and first-4q kits (4 | Q). Cross-check against fetched kit tables.
const src102198 = JSON.parse(fs.readFileSync(dataDir + 'src-first-even-102-198.json', 'utf8'));
const srcScan = JSON.parse(fs.readFileSync(dataDir + 'src-scan-104-108-112.json', 'utf8'));
const srcQ116 = JSON.parse(fs.readFileSync(dataDir + 'src-merged-q116-s149.json', 'utf8'));
const srcQ120 = JSON.parse(fs.readFileSync(dataDir + 'src-merged-q120-s292.json', 'utf8'));
const srcQ124 = JSON.parse(fs.readFileSync(dataDir + 'src-merged-q124-s135.json', 'utf8'));
const srcAudit = { q2mod4: {}, fourQ: {} };
for (const row of src102198) {
  if (row.Q % 4 === 2 && row.Q <= 126) {
    srcAudit.q2mod4[row.Q] = { kit: row.first, fe: firstEven[String(row.Q)] };
  }
}
for (const q of [104, 108, 112]) {
  const st = srcScan.st[String(q)];
  srcAudit.fourQ[q] = { kit: st.best.ncut5, fe: firstEven[String(q)] };
}
for (const [q, d] of [[116, srcQ116], [120, srcQ120], [124, srcQ124]]) {
  srcAudit.fourQ[q] = { kit: d.s + 1, fe: firstEven[String(q)] };
}
let srcAuditFails = 0;
for (const k of Object.keys(srcAudit.q2mod4)) if (srcAudit.q2mod4[k].kit !== srcAudit.q2mod4[k].fe) srcAuditFails++;
for (const k of Object.keys(srcAudit.fourQ)) if (srcAudit.fourQ[k].kit !== srcAudit.fourQ[k].fe) srcAuditFails++;

function firstOf(q) {
  if (firstMap[q] !== undefined) return firstMap[q];
  if (q % 2 === 0 && firstEven[String(q)] !== undefined) return firstEven[String(q)];
  return undefined;
}

// ---------- main ----------
function main() {
  const t0 = Date.now();
  const qList = [];
  if (MODE === 'even') { for (let q = 4; q <= QMAX; q += 2) qList.push(q); }
  else { for (let q = 3; q <= QMAX; q += 2) qList.push(q); }

  const agg = {
    config: { mode: MODE, qRange: (MODE === 'even' ? '4..' : '3..') + QMAX, mRange: '5..' + MMAX + ' (M%4 not in {0,3})', mut: MUT },
    firstTable: { rows80: rows80.length, rows100: rows100.length, xcheck, xcheckFails: xcheckFails.length, srcAuditFails },
    bij: { mChecked: 0, total: 0, fails: [] },
    classes: 0, classesOddM: 0, classesV2M1: 0,
    pb: { reps: 0, total: 0, fails: [] },
    img: { total: 0, gHist: {}, lemmaG: { checked: 0, total: 0, fails: [] }, gSqDivides: 0 },
    completeness: { checked: 0, total: 0, fails: [] },
    halving: { checked: 0, total: 0, fails: [], mHalfOdd: 0 },
    e2: { checked: 0, matchC0: 0, matchC1: 0, matchNone: 0, total: 0, fails: [] },
    split: { hist: {}, oddQ0Single: { checked: 0, total: 0, fails: [] }, evenQ0Max2: { checked: 0, total: 0, fails: [] } },
    l3p: { checked: 0, total: 0, fails: [] },
    lb: { checked: 0, violations: [], violationsTotal: 0, tight: 0, tightList: [], minNcut5D: Infinity, minCase: null },
    smallScanAnchor: null,
    sample: [],
  };
  let sampleCounter = 0;
  const oddQ0 = MODE === 'odd';

  for (let M = 5; M <= MMAX; M++) {
    if (M % 4 === 0 || M % 4 === 3) continue;
    const rs = reps(M);
    if (rs.length < 5) continue;
    // bijection reps(2M) = (1+i) reps(M)
    const rs2 = reps(2 * M);
    agg.bij.mChecked++;
    if (rs2.length !== rs.length) { agg.bij.total++; agg.bij.fails.push({ M, n1: rs.length, n2: rs2.length }); continue; }
    const seen = new Set();
    let bijOk = true;
    for (const [x, y] of rs) {
      const u = [x - y, x + y];
      if (u[0] * u[0] + u[1] * u[1] !== 2 * M) { bijOk = false; break; }
      const k = u[0] + ',' + u[1];
      if (seen.has(k)) { bijOk = false; break; }
      seen.add(k);
    }
    if (!bijOk) { agg.bij.total++; agg.bij.fails.push({ M, type: 'map' }); continue; }
    for (const [ux, uy] of rs2) {
      if (((ux + uy) % 2 + 2) % 2 !== 0 || ((uy - ux) % 2 + 2) % 2 !== 0) { bijOk = false; break; }
      const zx = (ux + uy) / 2, zy = (uy - ux) / 2;
      if (zx * zx + zy * zy !== M) { bijOk = false; break; }
    }
    if (!bijOk) { agg.bij.total++; agg.bij.fails.push({ M, type: 'surject' }); continue; }

    const rsHalf = (M % 2 === 0) ? reps(M / 2) : null; // reps(M/2): halving dictionary + reps(2M/4) for g=2
    const rs2g = { 1: rs2, 2: rsHalf }; // reps(2M/g^2): g=1 -> 2M, g=2 -> M/2 (v2=1 only)

    for (const q of qList) {
      // group reps mod q0 (all residues; primitive filter below)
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
        agg.classes++;
        const oddM = M % 2 === 1;
        if (oddM) agg.classesOddM++; else agg.classesV2M1++;
        if (oddQ0 && oddM && q <= 25 && M <= 20000) {
          agg.smallScanAnchor = (agg.smallScanAnchor || 0) + 1;
        }

        // parts by (Px-Py) parity
        const C0 = [], C1 = [];
        for (const p of pts) ((((p[0] - p[1]) % 2) + 2) % 2 === 0 ? C0 : C1).push(p);

        // image reps from class points; PB check
        const rho0 = [((-(wx - wy)) % (2 * q) + 2 * q) % (2 * q), ((-(wx + wy)) % (2 * q) + 2 * q) % (2 * q)];
        const rho1 = [(rho0[0] + q) % (2 * q), (rho0[1] + q) % (2 * q)];
        const hit = new Map();
        for (const P of pts) {
          const zx = q * P[0] - wx, zy = q * P[1] - wy;
          if (zx * zx + zy * zy !== M) throw new Error('rep recovery q=' + q + ' M=' + M);
          const ax = zx - zy, ay = zx + zy;
          const kx = ((ax % (2 * q)) + 2 * q) % (2 * q), ky = ((ay % (2 * q)) + 2 * q) % (2 * q);
          const isR0 = kx === rho0[0] && ky === rho0[1];
          const isR1 = kx === rho1[0] && ky === rho1[1];
          agg.pb.reps++;
          if (MUT.flipPB ? (isR0 || isR1) : !(isR0 || isR1)) {
            agg.pb.total++;
            if (agg.pb.fails.length < 20) agg.pb.fails.push({ q, M, rho, imgRho: [kx, ky], rho0, rho1 });
          }
          const key = kx + ',' + ky;
          if (!hit.has(key)) hit.set(key, { rho: [kx, ky], reps: [] });
          hit.get(key).reps.push([ax, ay]);
        }

        // split accounting
        const nImg = hit.size;
        agg.split.hist[String(nImg)] = (agg.split.hist[String(nImg)] || 0) + 1;
        if (oddQ0) {
          agg.split.oddQ0Single.checked++;
          if (nImg !== 1) { agg.split.oddQ0Single.total++; if (agg.split.oddQ0Single.fails.length < 20) agg.split.oddQ0Single.fails.push({ q, M, rho, nImg }); }
        } else {
          agg.split.evenQ0Max2.checked++;
          if (nImg > 2) { agg.split.evenQ0Max2.total++; if (agg.split.evenQ0Max2.fails.length < 20) agg.split.evenQ0Max2.fails.push({ q, M, rho, nImg }); }
        }
        if (nImg !== (C0.length ? 1 : 0) + (C1.length ? 1 : 0)) {
          agg.e2.total++;
          if (agg.e2.fails.length < 20) agg.e2.fails.push({ q, M, rho, type: 'partCount', nImg, e0: C0.length, e1: C1.length });
        }

        // E2 expected keys
        const exp0 = C0.map(p => [(p[0] - p[1]) / 2, (p[0] + p[1]) / 2]);
        const exp1 = C1.map(p => [(p[0] - p[1] - 1) / 2, (p[0] + p[1] - 1) / 2]);
        const k0 = C0.length ? normKey(exp0) : null;
        const k1 = C1.length ? normKey(exp1) : null;

        const rec = { q, M, v2: oddM ? 0 : 1, rho, w0: [wx, wy], size: pts.length, e0: C0.length, e1: C1.length, img: [] };

        for (const d of hit.values()) {
          const rp = d.rho;
          const g = gcd3(rp[0], rp[1], 2 * q);
          agg.img.total++;
          agg.img.gHist[String(g)] = (agg.img.gHist[String(g)] || 0) + 1;
          // Lemma G: primitive source => g == (M odd ? 1 : 2)
          agg.img.lemmaG.checked++;
          const gExp = oddM ? 1 : 2;
          if (g !== gExp) { agg.img.lemmaG.total++; if (agg.img.lemmaG.fails.length < 20) agg.img.lemmaG.fails.push({ q, M, rho, imgRho: rp, g, gExp }); }
          if (2 * M % (g * g) === 0) agg.img.gSqDivides++;
          // image point set
          const wpx = (2 * q - rp[0]) % (2 * q), wpy = (2 * q - rp[1]) % (2 * q);
          const dPts = d.reps.map(([ax, ay]) => [(ax + wpx) / (2 * q), (ay + wpy) / (2 * q)]);
          for (const p of dPts) if (!Number.isInteger(p[0]) || !Number.isInteger(p[1])) throw new Error('img non-integer q=' + q + ' M=' + M);
          // completeness: reduced class from reps(2M/g^2) at (2q0/g, rho'/g)
          const Q2 = 2 * q / g, M2 = 2 * M / (g * g);
          const rp2 = [rp[0] / g, rp[1] / g];
          let src = rs2g[g];
          if (!src) {
            if (!Number.isInteger(M2) || M2 < 1 || !Number.isInteger(rp2[0]) || !Number.isInteger(rp2[1])) {
              if (agg.completeness.fails.length < 20) agg.completeness.fails.push({ q, M, rho, imgRho: rp, g, type: 'nonIntegerReduction' });
              src = [];
            } else src = rs2g[g] = reps(M2);
          }
          let redPts = null, redPrim = null;
          const rmap = new Map();
          for (const [x, y] of src) {
            const kx = ((x % Q2) + Q2) % Q2, ky = ((y % Q2) + Q2) % Q2;
            const key = kx + ',' + ky;
            if (!rmap.has(key)) rmap.set(key, []);
            rmap.get(key).push([x, y]);
          }
          const rreps = rmap.get(rp2[0] + ',' + rp2[1]);
          if (rreps) {
            const w2x = (Q2 - rp2[0]) % Q2, w2y = (Q2 - rp2[1]) % Q2;
            redPts = rreps.map(([x, y]) => [(x + w2x) / Q2, (y + w2y) / Q2]);
            redPrim = gcd3(rp2[0], rp2[1], Q2) === 1;
          }
          agg.completeness.checked++;
          let compOk = redPts !== null && redPts.length === dPts.length && setKey(redPts) === setKey(dPts);
          if (compOk) {
            const primOk = MUT.flipPrim ? redPrim !== true : redPrim === true;
            if (!primOk) compOk = false;
          }
          if (!compOk) {
            agg.completeness.total++;
            if (agg.completeness.fails.length < 20) agg.completeness.fails.push({ q, M, rho, imgRho: rp, g, redSize: redPts ? redPts.length : -1, dSize: dPts.length, redPrim });
          }
          // halving dictionary (v2 = 1): image == class of (M/2, q0, rho'/2)
          if (!oddM) {
            agg.halving.checked++;
            const q0h = q, Mh = M / 2;
            const rph = [rp[0] / 2 % q, rp[1] / 2 % q];
            const hmap = new Map();
            for (const [x, y] of rsHalf) {
              const kx = ((x % q) + q) % q, ky = ((y % q) + q) % q;
              const key = kx + ',' + ky;
              if (!hmap.has(key)) hmap.set(key, []);
              hmap.get(key).push([x, y]);
            }
            const hreps = hmap.get(rph[0] + ',' + rph[1]);
            let hOk = false;
            if (hreps) {
              const whx = (q - rph[0]) % q, why = (q - rph[1]) % q;
              const hPts = hreps.map(([x, y]) => [(x + whx) / q, (y + why) / q]);
              hOk = hPts.length === dPts.length && setKey(hPts) === setKey(dPts) && gcd3(rph[0], rph[1], q) === 1;
            }
            if (Mh % 2 === 1) agg.halving.mHalfOdd++;
            if (!hOk) { agg.halving.total++; if (agg.halving.fails.length < 20) agg.halving.fails.push({ q, M, rho, imgRho: rp, hSize: hreps ? hreps.length : -1, dSize: dPts.length }); }
          }
          // E2 match
          agg.e2.checked++;
          const dk = normKey(dPts);
          const m0 = k0 !== null && dk === k0, m1 = k1 !== null && dk === k1;
          if (m0) agg.e2.matchC0++; else if (m1) agg.e2.matchC1++; else { agg.e2.matchNone++; agg.e2.total++; if (agg.e2.fails.length < 20) agg.e2.fails.push({ q, M, rho, imgRho: rp, type: 'matchNone' }); }
          const which = m0 ? 'C0' : (m1 ? 'C1' : 'none');
          // L3p + LB
          let nD = null, first2g = null, lbOk = null, tight = false;
          if (dPts.length >= 5) {
            nD = ncut5(dPts);
            first2g = firstOf(2 * q / g);
            agg.lb.checked++;
            if (first2g !== undefined) {
              if (nD >= first2g) { if (nD === first2g) tight = true; }
              else { agg.lb.violationsTotal++; if (agg.lb.violations.length < 20) agg.lb.violations.push({ q, M, rho, imgRho: rp, g, nD, first2g }); }
            }
            if (tight) {
              agg.lb.tight++;
              if (agg.lb.tightList.length < 400) {
                const part = which === 'C0' ? C0 : C1;
                agg.lb.tightList.push({ q, M, v2: oddM ? 0 : 1, rho, imgRho: rp, g, size: dPts.length, nD, first2g, srcN: ncut5(pts), srcFirst: firstOf(q) });
              }
            }
            if (nD < agg.lb.minNcut5D) { agg.lb.minNcut5D = nD; agg.lb.minCase = { q, M, rho, imgRho: rp, g, nD, first2g }; }
            const part = which === 'C0' ? C0 : (which === 'C1' ? C1 : null);
            if (part && part.length >= 5) {
              const ndPart = ndiagMin(part);
              agg.l3p.checked++;
              const want = MUT.l3pPlusOne ? ndPart / 2 + 2 : ndPart / 2 + 1;
              if (nD !== want) { agg.l3p.total++; if (agg.l3p.fails.length < 20) agg.l3p.fails.push({ q, M, rho, imgRho: rp, nD, ndPart }); }
            }
          }
          rec.img.push({ rho: rp, g, size: dPts.length, match: which, nD, first2g, tight });
        }
        sampleCounter++;
        if (sampleCounter % 997 === 0 && agg.sample.length < 160) agg.sample.push(rec);
      }
    }
    if (M % 100000 === 0) process.stderr.write('M=' + M + ' classes=' + agg.classes + ' t=' + ((Date.now() - t0) / 1000).toFixed(0) + 's\n');
  }

  agg.runtimeSec = (Date.now() - t0) / 1000;
  fs.writeFileSync(OUT + 'image-lb-' + MODE + '.json', JSON.stringify(agg, null, 1));
  const summary = {
    mode: MODE,
    classes: agg.classes, classesOddM: agg.classesOddM, classesV2M1: agg.classesV2M1,
    bij: { mChecked: agg.bij.mChecked, fails: agg.bij.total },
    pb: { reps: agg.pb.reps, fails: agg.pb.total },
    img: { total: agg.img.total, gHist: agg.img.gHist, lemmaGFails: agg.img.lemmaG.total },
    completeness: { checked: agg.completeness.checked, fails: agg.completeness.total },
    halving: { checked: agg.halving.checked, fails: agg.halving.total },
    e2: { checked: agg.e2.checked, matchC0: agg.e2.matchC0, matchC1: agg.e2.matchC1, matchNone: agg.e2.matchNone, fails: agg.e2.total },
    split: { hist: agg.split.hist, oddQ0SingleFails: agg.split.oddQ0Single.total, evenQ0Max2Fails: agg.split.evenQ0Max2.total },
    l3p: { checked: agg.l3p.checked, fails: agg.l3p.total },
    lb: { checked: agg.lb.checked, violations: agg.lb.violationsTotal, tight: agg.lb.tight, minNcut5D: agg.lb.minNcut5D },
    smallScanAnchor: agg.smallScanAnchor,
    firstTable: agg.firstTable,
    runtimeSec: agg.runtimeSec,
  };
  fs.writeFileSync(OUT + 'image-lb-' + MODE + '-summary.json', JSON.stringify(summary, null, 1));
  console.log(JSON.stringify(summary));
}
main();
