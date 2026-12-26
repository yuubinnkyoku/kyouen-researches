#!/usr/bin/env node
// k8k10.js — the q0 in {4,6,8,10} kernel-side D in {4,5} program (K3418).
//
// Background (K3320/K3326/K3328): a k=3 type d class at level q0 (center
// c = w0x/q0, radius^2 M/q0^2) has shape invariants (z, Dx, Dy) and
//   D = 2*max(Dy, Dx + z) - z = |X - T| + Dx + Dy   (both identities).
// On the even band q0 = 2h: EQ-GAP2 gives h | g for every pairwise x-gap,
// so kernel Dx <= 5 forces Dx = h (Dx in {a,b}, a,b multiples of h >= h;
// Dx = X forces X <= 5 < 2h... see shape mode), i.e. kernel D in {4,5}
// lives only at q0 in {4,6,8,10} (EQ-LEQ5). This kit:
//
//   shape            arithmetic D <= 5 shape space per even q0 (kernel +
//                    endpoint tables), cross-checked against the K3328
//                    13-shape open core (D <= 3).
//   witness          GAP-FAM grounding: the 4 published kernel witnesses
//                    (M=12325@6, 166225/9968425@8, 331409@10) decompose as
//                    M = (t^2+h^2)(b^2+h^2) and their gap-h pair is exactly
//                    the mechanism pair z1 = gbar*alpha, z2 = -gbar*alphabar
//                    with Re(z1 - z2) = 2h^2; FAM-KILL-D11 sharp M=6929@4
//                    re-verified.
//   census <MMAX>    focused exhaustive census at q0 in {4,6,8,10}:
//                    every k=3 class (all primitive kx), both identities,
//                    xgap law, M = w0x^2 mod 2q0, complete lists of
//                    kernel D <= 5 (q0=4: kernel D <= 10) and endpoint
//                    D <= 5 realizers with GAP-FAM fits.
//
// Deterministic (single-threaded, stdlib only). Usage:
//   node k8k10.js shape
//   node k8k10.js witness
//   node k8k10.js census 200000000
'use strict';
const fs = require('fs');
const OUT = __dirname + '/../outputs';

function gcd(a, b) { a = Math.abs(a); b = Math.abs(b); while (b) { [a, b] = [b, a % b]; } return a; }

// analyze(): verbatim port from the K3328 kit k3eqlow.js (same invariants).
function analyze(pts) {
  const xs = pts.map(p => p[0]), ys = pts.map(p => p[1]);
  const X = Math.max(...xs) - Math.min(...xs);
  const ysort = ys.slice().sort((a, b) => b - a);
  const T = ysort[0] + ysort[1];
  const S = Math.max(X, T);
  const b = xs.map((x, i) => x + ys[i]);
  const a = xs.map((x, i) => x - ys[i]);
  const Ufull = Math.max(...b) - Math.min(...a);
  const D = 2 * S - Ufull;
  let pi = 0; for (let i = 1; i < 3; i++) if (b[i] > b[pi]) pi = i;
  let qi = 0; for (let i = 1; i < 3; i++) if (a[i] < a[qi]) qi = i;
  const Dx = X - (xs[pi] - xs[qi]);
  const Dy = T - (ys[pi] + ys[qi]);
  const z = a[pi] - b[qi];
  const Dpred = 2 * Math.max(Dy, Dx + z) - z;
  const Dabs = Math.abs(X - T) + Dx + Dy;
  return { X, T, D, Dx, Dy, z, Dpred, Dabs, Ufull };
}

// ---------------------------------------------------------------- shape mode
// K3328's 13-shape open core (D <= 3), for cross-checking.
const K3328_CORE = [
  [1, 0, 1], [2, 0, 1], [2, 0, 2], [1, 0, 2], [3, 0, 1], [3, 0, 2], [3, 0, 3], [-1, 0, 1],
  [-2, 2, 0], [-1, 2, 0], [-1, 2, 1], [-3, 2, 0], [-3, 3, 0],
];

function shapeMode() {
  const perQ0 = [];
  for (let q0 = 4; q0 <= 12; q0 += 2) {
    const h = q0 / 2;
    const kernel = [], endpoint = [];
    for (let z = -5; z <= 5; z++) {
      if (z === 0) continue;
      for (let Dx = 0; Dx <= 5; Dx++) {
        if (Dx > 0 && Dx % h !== 0) continue;      // EQ-GAP2: gaps are multiples of h
        for (let Dy = 0; Dy <= 5; Dy++) {
          if (Dx === 0 && Dy === 0) continue;      // L-CONC
          const D = 2 * Math.max(Dy, Dx + z) - z;
          if (D > 5) continue;
          const rec = { z, Dx, Dy, D };
          if (Dx > 0) kernel.push(rec); else endpoint.push(rec);
        }
      }
    }
    // cross-check the D <= 3 subset against K3328's 13-shape open core:
    // the 8 endpoint shapes appear at every even q0; the kernel shapes
    // (-2,2,0),(-1,2,0),(-1,2,1),(-3,2,0) only at q0=4 and (-3,3,0) only at q0=6.
    const d3 = [...kernel, ...endpoint].filter(r => r.D <= 3).map(r => [r.z, r.Dx, r.Dy]);
    const key = (s) => s.join(',');
    const got = new Set(d3.map(key));
    const expSet = new Set(K3328_CORE.map(key));
    if (q0 > 6) for (const s of [[-2,2,0],[-1,2,0],[-1,2,1],[-3,2,0],[-3,3,0]]) expSet.delete(key(s));
    else if (q0 > 4) for (const s of [[-2,2,0],[-1,2,0],[-1,2,1],[-3,2,0]]) expSet.delete(key(s));
    else expSet.delete(key([-3,3,0]));
    const missing = [...expSet].filter(k => !got.has(k));
    const extra = [...got].filter(k => !expSet.has(k));
    perQ0.push({
      q0, h,
      kernelShapes: kernel, endpointShapes: endpoint,
      kernelD45: kernel.filter(r => r.D >= 4),
      d3Missing: missing, d3Extra: extra,
      d3Check: missing.length === 0 && extra.length === 0,
    });
  }
  // endpoint shapes are q0-independent; verify equality across q0
  const epKey = (l) => JSON.stringify(l.map(r => [r.z, r.Dx, r.Dy, r.D]));
  const epSame = perQ0.every(p => epKey(p.endpointShapes) === epKey(perQ0[0].endpointShapes));
  const res = {
    mode: 'shape',
    identity: 'D = 2*max(Dy, Dx+z) - z; L-CONC (Dx,Dy)!=(0,0); L-AUTO |z|<=5 for D<=5',
    eqconf: 'kernel Dx<=5 at q0=2h forces Dx=h (h=2: Dx in {2,4}); Dx=1 impossible; q0>=12: no kernel Dx<=5',
    perQ0: perQ0.map(p => ({
      q0: p.q0, h: p.h,
      nKernel: p.kernelShapes.length, nEndpoint: p.endpointShapes.length,
      kernelD45: p.kernelD45.map(r => `(z=${r.z},Dx=${r.Dx},Dy=${r.Dy})D=${r.D}`),
      kernelAll: p.kernelShapes.map(r => `(z=${r.z},Dx=${r.Dx},Dy=${r.Dy})D=${r.D}`),
      d3Check: p.d3Check, d3Missing: p.d3Missing, d3Extra: p.d3Extra,
    })),
    endpointIndependence: epSame,
    endpointAll: perQ0[0].endpointShapes.map(r => `(z=${r.z},Dx=${r.Dx},Dy=${r.Dy})D=${r.D}`),
  };
  fs.mkdirSync(OUT, { recursive: true });
  fs.writeFileSync(OUT + '/k8k10-shape.json', JSON.stringify(res, null, 1));
  console.log(JSON.stringify({ ...res, perQ0: res.perQ0.map(p => ({ q0: p.q0, nK: p.nKernel, nE: p.nEndpoint, d3: p.d3Check })) }));
}

// ------------------------------------------------------------- witness mode
// GAP-FAM (universal, hand-proved in the item): at q0 = 2h, for any
// t, b with t = b (mod 2), M = (t^2+h^2)(b^2+h^2) carries the two reps
//   z1 = gbar*alpha = (h^2+tb) + h(b-t)i,  z2 = -gbar*alphabar = (tb-h^2) + h(b+t)i
// with Re(z1) - Re(z2) = 2h^2 = q0*h, i.e. an x-gap of exactly h at level q0
// (B1 = h(b-t), B2 = h(b+t) are multiples of q0 = 2h since b +- t even).
function famPoints(h, t, b) {
  return {
    z1: [h * h + t * b, h * (b - t)],
    z2: [t * b - h * h, h * (b + t)],
  };
}
function familyFit(M, h) {
  const fits = [];
  const h2 = h * h;
  for (let t = 1; t * t + h2 <= M; t++) {
    const d = t * t + h2;
    if (M % d !== 0) continue;
    const d2 = M / d;
    const b2 = d2 - h2;
    if (b2 < 1) continue;
    const b = Math.round(Math.sqrt(b2));
    if (b * b === b2) fits.push([t, b]);
  }
  return fits;
}

const WITNESSES = [
  { M: 12325, q0: 6, expect: 'K3326/K3328 violator, shape (-4,3,0), D=4' },
  { M: 166225, q0: 8, expect: 'K3326/K3328 violator, shape (-4,4,0), D=4' },
  { M: 9968425, q0: 8, expect: 'K3326/K3328 violator, shape (-5,4,0), D=5' },
  { M: 331409, q0: 10, expect: 'K3326/K3328 violator, shape (-5,5,0), D=5' },
  { M: 6929, q0: 4, expect: 'FAM-KILL-D11 sharp witness (K3395/K3407), shape (-11,2,0), D=11' },
];

function classesOf(M, q0) {
  // all primitive k=3 classes of M at level q0 (focused enumeration:
  // good pairs are (o, y), o odd >= 1, y >= 1, M = o^2 + (q0*y)^2)
  const q2 = q0 * q0;
  const pairs = [];
  for (let y = 1; q2 * y * y < M; y++) {
    const r = M - q2 * y * y;
    const o = Math.round(Math.sqrt(r));
    if (o >= 1 && o % 2 === 1 && o * o === r) pairs.push([o, y]);
  }
  const byClass = new Map();
  for (const [o, y] of pairs) {
    const r = o % q0;
    for (const kx of [r, (q0 - r) % q0]) {
      if (!byClass.has(kx)) byClass.set(kx, []);
      byClass.get(kx).push([o, y]);
    }
  }
  const out = [];
  for (const [kx, ps] of byClass) {
    if (gcd(kx, q0) !== 1) continue;
    if (ps.length !== 3) continue;
    const w0x = (q0 - kx) % q0;
    const pts = ps.map(([o, y]) => {
      const A = (o % q0 === kx) ? o : -o;
      return [(A + w0x) / q0, y];
    });
    out.push({ kx, w0x, pts, pairs: ps });
  }
  return out;
}

function witnessMode() {
  const results = [];
  for (const w of WITNESSES) {
    const h = w.q0 / 2;
    const cls = classesOf(w.M, w.q0);
    const fits = familyFit(w.M, h);
    const perClass = cls.map(c => {
      const an = analyze(c.pts);
      // A-coordinates of the class points
      const Acoords = c.pairs.map(([o, y]) => [(o % w.q0 === c.kx) ? o : -o, w.q0 * y]);
      // gap-h pair check + mechanism match
      let gapPair = null, mechMatch = false, mechFit = null;
      for (let i = 0; i < 3; i++) for (let j = i + 1; j < 3; j++) {
        const g = Math.abs(Acoords[i][0] - Acoords[j][0]);
        if (g === 2 * h * h) gapPair = [Acoords[i], Acoords[j]];
      }
      if (gapPair) {
        for (const [t, b] of fits) {
          const m = famPoints(h, t, b);
          const cand = [[m.z1[0], m.z1[1]], [m.z2[0], m.z2[1]]];
          const norm = (p) => [Math.abs(p[0]), p[1]];
          const s1 = JSON.stringify(gapPair.map(norm).sort());
          const s2 = JSON.stringify(cand.map(norm).sort());
          if (s1 === s2) { mechMatch = true; mechFit = [t, b]; break; }
        }
      }
      return {
        kx: c.kx, w0x: c.w0x, pts: c.pts, ...an,
        Acoords, gapPair, mechMatch, mechFit,
        normCheck: c.pairs.every(([o, y]) => {
          const A = (o % w.q0 === c.kx) ? o : -o;
          return A * A + (w.q0 * y) * (w.q0 * y) === w.M;
        }),
      };
    });
    results.push({
      M: w.M, q0: w.q0, h, expect: w.expect,
      fits, nClasses: cls.length,
      modCheck: perClass.every(c => w.M % (2 * w.q0) === (c.w0x * c.w0x) % (2 * w.q0)),
      classes: perClass,
    });
  }
  const allOk = results.every(r =>
    r.classes.length >= 1 &&
    r.classes.every(c => c.Dpred === c.D && c.Dabs === c.D && c.normCheck && c.mechMatch));
  const res = { mode: 'witness', allOk, results };
  fs.mkdirSync(OUT, { recursive: true });
  fs.writeFileSync(OUT + '/k8k10-witness.json', JSON.stringify(res, null, 1));
  console.log(JSON.stringify({
    allOk,
    summary: results.map(r => ({
      M: r.M, q0: r.q0, fits: r.fits, nCls: r.nClasses, modCheck: r.modCheck,
      shapes: r.classes.map(c => `(z=${c.z},Dx=${c.Dx},Dy=${c.Dy})D=${c.D}`),
      mech: r.classes.map(c => c.mechFit),
    })),
  }));
}

// ------------------------------------------------------------- census mode
function censusMode(MMAX) {
  const t0 = Date.now();
  const Q0S = censusMode.Q0S_OVERRIDE || [4, 6, 8, 10];
  const SEG = 25000000;
  const perQ0 = [];
  const kernelLow = [];   // kernel D <= 5 (q0=4: D <= 10)
  const endpointLow = []; // endpoint D <= 5
  const kernelMid = [];   // kernel D <= 15 (all q0), for pattern analysis
  for (const q0 of Q0S) {
    const h = q0 / 2, q2 = q0 * q0;
    const yMax = Math.floor(Math.sqrt((MMAX - 1) / q2));
    const cnt = new Uint8Array(SEG);
    let k3 = 0, minD = Infinity, minKerD = Infinity, idfail = 0, xgapFail = 0, modFail = 0;
    const kernelDHist = new Map();
    for (let M0 = 1; M0 <= MMAX; M0 += SEG) {
      const target = new Map(); // M -> pairs (cnt >= 3 only), per segment (memory-bounded)
      const M1 = Math.min(M0 + SEG - 1, MMAX);
      cnt.fill(0);
      // pass A: count good pairs per M in [M0, M1]
      for (let y = 1; y <= yMax; y++) {
        const By = q2 * y * y;
        if (By + 1 > M1) break;
        let oLo = Math.ceil(Math.sqrt(Math.max(1, M0 - By)));
        if (oLo % 2 === 0) oLo++;
        const oHi = Math.floor(Math.sqrt(M1 - By));
        for (let o = Math.max(1, oLo); o <= oHi; o += 2) {
          const idx = By + o * o - M0;
          if (cnt[idx] < 200) cnt[idx]++;
        }
      }
      // pass B: collect pairs for M with cnt >= 3
      for (let y = 1; y <= yMax; y++) {
        const By = q2 * y * y;
        if (By + 1 > M1) break;
        let oLo = Math.ceil(Math.sqrt(Math.max(1, M0 - By)));
        if (oLo % 2 === 0) oLo++;
        const oHi = Math.floor(Math.sqrt(M1 - By));
        for (let o = Math.max(1, oLo); o <= oHi; o += 2) {
          const M = By + o * o;
          if (cnt[M - M0] >= 3) {
            let l = target.get(M);
            if (!l) { l = []; target.set(M, l); }
            l.push([o, y]);
        }
        }
      }
      // process classes per segment (target is discarded after each segment)
    for (const [M, pairs] of target) {
      const byClass = new Map();
      for (const [o, y] of pairs) {
        const r = o % q0;
        for (const kx of [r, (q0 - r) % q0]) {
          if (!byClass.has(kx)) byClass.set(kx, []);
          byClass.get(kx).push([o, y]);
        }
      }
      for (const [kx, ps] of byClass) {
        if (gcd(kx, q0) !== 1) continue;
        if (ps.length !== 3) continue;
        const w0x = (q0 - kx) % q0;
        const pts = ps.map(([o, y]) => {
          const A = (o % q0 === kx) ? o : -o;
          return [(A + w0x) / q0, y];
        });
        const an = analyze(pts);
        k3++;
        if (an.Dpred !== an.D || an.Dabs !== an.D) idfail++;
        if (an.D < minD) minD = an.D;
        // xgap law: h | every pairwise x-gap
        for (let i = 0; i < 3; i++) for (let j = i + 1; j < 3; j++)
          if (Math.abs(pts[i][0] - pts[j][0]) % h !== 0) xgapFail++;
        // M = w0x^2 mod 2q0
        if (M % (2 * q0) !== (w0x * w0x) % (2 * q0)) modFail++;
        if (an.Dx > 0) {
          if (an.D < minKerD) minKerD = an.D;
          kernelDHist.set(an.D, (kernelDHist.get(an.D) || 0) + 1);
          const cap = (q0 === 4) ? 10 : 5;
          if (an.D <= cap) {
            const Acoords = ps.map(([o, y]) => [(o % q0 === kx) ? o : -o, q0 * y]);
            let gapPair = null, mechMatch = false, mechFit = null;
            for (let i = 0; i < 3; i++) for (let j = i + 1; j < 3; j++)
              if (Math.abs(Acoords[i][0] - Acoords[j][0]) === 2 * h * h) gapPair = [Acoords[i], Acoords[j]];
            if (gapPair) {
              for (const [t, b] of familyFit(M, h)) {
                const m = famPoints(h, t, b);
                const norm = (p) => [Math.abs(p[0]), p[1]];
                if (JSON.stringify(gapPair.map(norm).sort()) ===
                    JSON.stringify([[m.z1[0], m.z1[1]], [m.z2[0], m.z2[1]]].map(norm).sort())) {
                  mechMatch = true; mechFit = [t, b]; break;
                }
              }
            }
            kernelLow.push({ M, q0, kx, w0x, pts, ...an, gapPair, mechMatch, mechFit });
          }
          if (an.D <= 15) kernelMid.push({ M, q0, kx, w0x, Dx: an.Dx, Dy: an.Dy, z: an.z, D: an.D });
        } else if (an.D <= 5) {
          endpointLow.push({ M, q0, kx, w0x, pts, ...an });
        }
      }
      }
    }
    perQ0.push({
      q0, h, k3, minD, minKerD, idfail, xgapFail, modFail,
      kernelDHist: [...kernelDHist.entries()].filter(([d]) => d <= 15).sort((a, b) => a[0] - b[0]),
      nKernelLow: kernelLow.filter(r => r.q0 === q0).length,
      nEndpointLow: endpointLow.filter(r => r.q0 === q0).length,
    });
  }
  const res = {
    mode: 'census', MMAX, q0s: Q0S,
    perQ0,
    kernelLow, endpointLow, kernelMid,
    elapsedSec: ((Date.now() - t0) / 1000) | 0,
  };
  fs.mkdirSync(OUT, { recursive: true });
  fs.writeFileSync(OUT + '/k8k10-census.json', JSON.stringify(res, null, 1));
  console.log(JSON.stringify({
    mode: 'census', MMAX, perQ0: res.perQ0,
    nKernelLow: kernelLow.length, nEndpointLow: endpointLow.length, nKernelMid: kernelMid.length,
    kernelMidSummary: kernelMid.map(r => `M=${r.M}@q0=${r.q0}:(z=${r.z},Dx=${r.Dx},Dy=${r.Dy})D=${r.D}`),
    kernelLowSummary: kernelLow.map(r => `M=${r.M}@q0=${r.q0}:(z=${r.z},Dx=${r.Dx},Dy=${r.Dy})D=${r.D}${r.mechMatch ? ' fam(' + r.mechFit + ')' : ' NOFAM'}`),
    endpointLowSummary: endpointLow.map(r => `M=${r.M}@q0=${r.q0}:(z=${r.z},Dx=${r.Dx},Dy=${r.Dy})D=${r.D}`),
    elapsedSec: res.elapsedSec,
  }));
}

function main() {
  const mode = process.argv[2] || 'shape';
  if (mode === 'shape') { shapeMode(); return; }
  if (mode === 'witness') { witnessMode(); return; }
  if (mode === 'census') {
    const MMAX = parseInt(process.argv[3] || '200000000', 10);
    if (process.argv[4]) censusMode.Q0S_OVERRIDE = process.argv[4].split(',').map(Number);
    censusMode(MMAX); return;
  }
  console.error('unknown mode'); process.exit(1);
}
main();
