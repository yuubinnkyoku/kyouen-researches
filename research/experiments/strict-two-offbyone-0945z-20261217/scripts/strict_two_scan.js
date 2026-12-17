'use strict';
// strict_two_scan.js — audit of the "corrected TWO" chain (K2570) off-by-one.
//
// Claims tested on the wide corpus (odd q0 = 3..33, M <= 1e6):
//  (U1) universal bound:  ncut5(X) <= ndiagMin(X) + 1   for every class X (|X|>=5).
//       (hand proof: ndiag(Q) >= span(Q) for every 5-subset Q)
//  (S1) strict bound:      ncut5(X) <= ndiagMin(X)       — "failure" = equality.
//       Lemma 2 (hand proof): failure => d:=ndiagMin even, X is type c or d,
//       every ndiag-optimal Q* has the horizontal/vertical midpoint-chord structure.
//  (P1) v2=1 pairs: ncut5(C) = ndiagMin(C1)+1 (I2-A), ncut5(C1) <= ncut5(C),
//       tie  <=>  failure(C1).
//  (D1) doubling: L2 (single primitive image), L3 (ncut5(D)=ndiagMin/2+1),
//       K2568 identity slack = 2*(ncut5 - ncut5(D) - 1).
// Anchors: published wide-census counts (125,888 odd / 99,136 even / 56,044 pairs),
//          M=325 (n=12,d=16,slack 4), M=40885 q0=9 w0=(5,6) (n=36,d=62,slack 6, asym),
//          M=883745 (slack 0), M=576665 (slack 2), low-slack type cross-tab.

const fs = require('fs');
const path = require('path');

const MMAX = 1000000;
const Q0S = [];
for (let q = 3; q <= 33; q += 2) Q0S.push(q);

// first(q0) published values (odd q0 <= 33), from first-table-merged.json (0715z kit data).
const FIRST = { 3: 12, 5: 22, 7: 19, 9: 34, 11: 28, 13: 34, 15: 88, 17: 39, 19: 38,
  21: 82, 23: 47, 25: 89, 27: 78, 29: 64, 31: 67, 33: 85 };

// ---------- basic number theory ----------
const SPF = new Int32Array(MMAX + 1);
{
  for (let i = 2; i <= MMAX; i++) {
    if (SPF[i] === 0) {
      for (let j = i; j <= MMAX; j += i) if (SPF[j] === 0) SPF[j] = i;
    }
  }
}
function gcd3(a, b, q) { return gcd(gcd(Math.abs(a), Math.abs(b)), q); }
function gcd(a, b) { while (b) { const t = a % b; a = b; b = t; } return a; }

// r2(M): number of integer representations x^2+y^2=M; 0 if impossible.
function r2(M) {
  let m = M, prod = 1;
  while (m > 1) {
    const p = SPF[m];
    let e = 0;
    while (m % p === 0) { m /= p; e++; }
    if (p % 4 === 3) { if (e % 2 === 1) return 0; }
    else if (p % 4 === 1) prod *= (e + 1);
    // p === 2: no effect
  }
  return 4 * prod;
}

const ISQ = new Int32Array(MMAX + 1).fill(-1);
for (let i = 0; i * i <= MMAX; i++) ISQ[i * i] = i;

// all reps of M (both signs), deterministic order
function repsOf(M) {
  const out = [];
  for (let x = 0; x * x <= M; x++) {
    const s = M - x * x;
    const y = ISQ[s];
    if (y < 0) continue;
    if (x === 0) {
      if (y === 0) out.push([0, 0]);
      else out.push([0, y], [0, -y]);
    } else if (y === 0) out.push([x, 0], [-x, 0]);
    else if (x === y) out.push([x, x], [x, -x], [-x, x], [-x, -x]);
    else out.push([x, y], [x, -y], [-x, y], [-x, -y]);
  }
  return out;
}

// ---------- class machinery ----------
// w0 lists per q0, bucketed by (|w0|^2 mod q0)
const W0 = new Map();
function w0List(q0) {
  if (W0.has(q0)) return W0.get(q0);
  const byRes = Array.from({ length: q0 }, () => []);
  for (let a = 0; a < q0; a++)
    for (let b = 0; b < q0; b++)
      if (gcd3(a, b, q0) === 1) byRes[(a * a + b * b) % q0].push([a, b]);
  W0.set(q0, byRes);
  return byRes;
}
function modq(v, q) { return ((v % q) + q) % q; }

// type of a class from canonical w0 (q0 odd >= 3, primitive)
function typeOf(w0, q0) {
  const a = w0[0], b = w0[1];
  const t = [];
  if ((a + b) % q0 === 0) t.push('a');
  if (a === b) t.push('b');
  if (a === 0) t.push('c');
  if (b === 0) t.push('d');
  if (t.length > 1) throw new Error('type exclusivity violated q0=' + q0 + ' w0=' + w0);
  return t.length ? t[0] : 'asym';
}

// ---------- window minimization ----------
// min w such that some axis-aligned w x w box contains >= 5 points; null if < 5 points
function minWindow5(pts) {
  const n = pts.length;
  if (n < 5) return null;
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
        ys.length = m;
        const s = ys.slice(0, m).sort((x, y) => x - y);
        for (let t = 0; t + 4 < m; t++) if (s[t + 4] - s[t] <= w) return true;
      }
    }
    return false;
  };
  while (lo < hi) { const mid = (lo + hi) >> 1; if (check(mid)) hi = mid; else lo = mid + 1; }
  return lo;
}

function ncut5Of(pts) { const w = minWindow5(pts); return w === null ? null : w + 1; }
function ndiagMinOf(pts) {
  const uv = pts.map(p => [p[0] - p[1], p[0] + p[1]]);
  return minWindow5(uv);
}

// all 5-subsets achieving ndiag == d (only among points inside a d-box in (u,v))
function ndiagOptimalSets(pts, d) {
  let skippedWindows = 0;
  const uv = pts.map(p => [p[0] - p[1], p[0] + p[1]]);
  const n = uv.length;
  const pu = uv.slice().sort((p, r) => p[0] - r[0] || p[1] - r[1]);
  const us = pu.map(p => p[0]);
  const found = [];
  for (let i = 0; i < n; i++) {
    // window [us[i], us[i]+d]
    const inwin = [];
    for (let j = i; j < n && us[j] <= us[i] + d; j++) inwin.push(pu[j]);
    if (inwin.length < 5) continue;
    if (inwin.length > 16) { skippedWindows++; continue; }
    // enumerate 5-subsets of inwin
    const k = inwin.length;
    const idx = [0, 1, 2, 3, 4];
    while (true) {
      const Q = idx.map(t => inwin[t]);
      let umin = Infinity, umax = -Infinity, vmin = Infinity, vmax = -Infinity;
      for (const q of Q) { if (q[0] < umin) umin = q[0]; if (q[0] > umax) umax = q[0]; if (q[1] < vmin) vmin = q[1]; if (q[1] > vmax) vmax = q[1]; }
      if (Math.max(umax - umin, vmax - vmin) === d) found.push(Q);
      // next combination
      let t = 4;
      while (t >= 0 && idx[t] === k - 5 + t) t--;
      if (t < 0) break;
      idx[t]++;
      for (let u = t + 1; u < 5; u++) idx[u] = idx[u - 1] + 1;
    }
  }
  // dedup by sorted key
  const seen = new Set();
  const out = [];
  for (const Q of found) {
    const key = Q.map(p => p[0] + ',' + p[1]).sort().join(';');
    if (!seen.has(key)) { seen.add(key); out.push(Q); }
  }
  return { sets: out, skippedWindows };
}

// ---------- failure diagnostics ----------
function diagFailure(q0, M, w0, pts, n, d) {
  const rec = { q0, M, w0: w0.slice(), size: pts.length, n, d, slack: 2 * n - 4 - d,
    type: typeOf(w0, q0), dEven: d % 2 === 0 };
  const starRes = ndiagOptimalSets(pts, d);
  const stars = starRes.sets;
  rec.skippedWindows = starRes.skippedWindows;
  rec.numOptimalSets = stars.length;
  rec.structOk = true;
  rec.structMsgs = [];
  if (stars.length === 0) { rec.structOk = false; rec.structMsgs.push('no ndiag-optimal set found'); }
  const whichRange = { x: 0, y: 0 };
  for (const Q of stars) {
    // Q is in (u,v); map back: x=(u+v)/2, y=(v-u)/2
    const P = Q.map(p => [(p[0] + p[1]) / 2, (p[1] - p[0]) / 2]);
    let xmin = Infinity, xmax = -Infinity, ymin = Infinity, ymax = -Infinity;
    for (const p of P) { if (p[0] < xmin) xmin = p[0]; if (p[0] > xmax) xmax = p[0]; if (p[1] < ymin) ymin = p[1]; if (p[1] > ymax) ymax = p[1]; }
    const span = Math.max(xmax - xmin, ymax - ymin);
    if (span !== d) { rec.structOk = false; rec.structMsgs.push('span(Q*)=' + span + '!=d'); }
    // ru = rv = d check
    let umin = Infinity, umax = -Infinity, vmin = Infinity, vmax = -Infinity;
    for (const q of Q) { if (q[0] < umin) umin = q[0]; if (q[0] > umax) umax = q[0]; if (q[1] < vmin) vmin = q[1]; if (q[1] > vmax) vmax = q[1]; }
    if (umax - umin !== d || vmax - vmin !== d) { rec.structOk = false; rec.structMsgs.push('ru/rv not both d'); }
    const rx = xmax - xmin, ry = ymax - ymin;
    if (rx === d && ry === d) { rec.structOk = false; rec.structMsgs.push('both ranges = d (excluded by type exclusivity)'); }
    if (rx === d) {
      whichRange.x++;
      const pmin = P.filter(p => p[0] === xmin), pmax = P.filter(p => p[0] === xmax);
      if (pmin.length !== 1 || pmax.length !== 1) { rec.structOk = false; rec.structMsgs.push('x-extreme not unique'); }
      else {
        if (pmax[0][1] !== pmin[0][1]) { rec.structOk = false; rec.structMsgs.push('y(p+)!=y(p-)'); }
        if (pmax[0][0] - pmin[0][0] !== d) { rec.structOk = false; rec.structMsgs.push('x(p+)-x(p-)!=d'); }
        // center on vertical line: 2*w0x == q0*(2*x(p-)+d)
        if (2 * w0[0] !== q0 * (2 * pmin[0][0] + d)) { rec.structOk = false; rec.structMsgs.push('center not on x=x(p-)+d/2'); }
        if (rec.type !== 'c') { rec.structOk = false; rec.structMsgs.push('range_x=d but type!=' + 'c'); }
      }
    } else if (ry === d) {
      whichRange.y++;
      const pmin = P.filter(p => p[1] === ymin), pmax = P.filter(p => p[1] === ymax);
      if (pmin.length !== 1 || pmax.length !== 1) { rec.structOk = false; rec.structMsgs.push('y-extreme not unique'); }
      else {
        if (pmax[0][0] !== pmin[0][0]) { rec.structOk = false; rec.structMsgs.push('x(p+)!=x(p-)'); }
        if (pmax[0][1] - pmin[0][1] !== d) { rec.structOk = false; rec.structMsgs.push('y(p+)-y(p-)!=d'); }
        if (2 * w0[1] !== q0 * (2 * pmin[0][1] + d)) { rec.structOk = false; rec.structMsgs.push('center not on y=y(p-)+d/2'); }
        if (rec.type !== 'd') { rec.structOk = false; rec.structMsgs.push('range_y=d but type!=d'); }
      }
    } else { rec.structOk = false; rec.structMsgs.push('neither range = d'); }
  }
  rec.whichRange = whichRange;
  if (!rec.dEven) { rec.structOk = false; rec.structMsgs.push('d odd'); }
  // partner class C = (1+i)X (v2=1 class of 2M at q0): ncut5(C) must be d+1, type a/b
  const w0C = [modq(w0[0] - w0[1], q0), modq(w0[0] + w0[1], q0)];
  const ptsC = pts.map(p => {
    const z = [q0 * p[0] - w0[0], q0 * p[1] - w0[1]];
    const zc = [z[0] - z[1], z[0] + z[1]];
    return [(zc[0] + w0C[0]) / q0, (zc[1] + w0C[1]) / q0];
  });
  for (const p of ptsC) if (!Number.isInteger(p[0]) || !Number.isInteger(p[1])) throw new Error('non-integer partner point');
  rec.partnerNcut5 = ncut5Of(ptsC);
  rec.partnerType = typeOf(w0C, q0);
  rec.partnerI2Aok = rec.partnerNcut5 === d + 1;
  rec.partnerTie = rec.partnerNcut5 === n; // ncut5(C)=ncut5(X) (the tie)
  // minimal-tied check
  rec.first = FIRST[q0] !== undefined ? FIRST[q0] : null;
  rec.isMinimalTied = rec.first !== null && n === rec.first;
  return rec;
}

// ---------- main scan ----------
function main() {
  const t0 = Date.now();
  const odd = { classes: 0, byType: {}, slackHist: {}, minSlackByType: {}, lowSlack: [],
    failures: [], minNcut5ByQ0: {}, u1Violations: 0, d1: { l2ok: 0, l3ok: 0, k2568ok: 0, l2bad: 0, l3bad: 0, k2568bad: 0 } };
  const even = { classes: 0, byType: {}, slackHist: {}, minSlackByType: {}, lowSlack: [],
    failures: [], u1Violations: 0 };
  const pairs = { pairs: 0, i2aOk: 0, i2aBad: 0, nonStrictOk: 0, ties: 0, tieMismatchWithFailure: 0, strictHolds: 0, strictFails: 0, dImgOk: 0, dImgBad: 0, rAltOk: 0, rAltBad: 0 };
  const anchors = [];

  function recordClass(scan, q0, M, w0, pts) {
    const n = ncut5Of(pts);
    const d = ndiagMinOf(pts);
    const slack = 2 * n - 4 - d;
    const ty = typeOf(w0, q0);
    scan.classes++;
    scan.byType[ty] = (scan.byType[ty] || 0) + 1;
    scan.slackHist[slack] = (scan.slackHist[slack] || 0) + 1;
    if (!(ty in scan.minSlackByType) || slack < scan.minSlackByType[ty]) scan.minSlackByType[ty] = slack;
    if (slack <= 4) scan.lowSlack.push({ q0, M, w0: w0.slice(), n, d, slack, type: ty, size: pts.length });
    // U1: universal bound
    if (n > d + 1) { scan.u1Violations++; console.error('U1 VIOLATION', q0, M, w0, n, d); }
    // S1: strict bound / failure
    if (n === d + 1) {
      const rec = diagFailure(q0, M, w0, pts, n, d);
      scan.failures.push(rec);
    }
    return { n, d, slack, ty };
  }

  for (let M = 1; M <= MMAX; M++) {
    const isOdd = M % 2 === 1;
    const isV2p1 = M % 4 === 2;
    // class needs >=5 reps in one residue class => r2(M) >= 5 (i.e. >= 8)
    if (r2(M) < 8) continue;
    const R = repsOf(M);
    for (const q0 of Q0S) {
      if (M % q0 !== M % q0) { /* trivial */ }
      const byRes = w0List(q0);
      const res = M % q0;
      // bucket reps by residue
      const buckets = new Map();
      for (const z of R) {
        const key = modq(z[0], q0) * q0 + modq(z[1], q0);
        let arr = buckets.get(key);
        if (!arr) { arr = []; buckets.set(key, arr); }
        arr.push(z);
      }
      for (const w0 of byRes[res]) {
        const key = modq(-w0[0], q0) * q0 + modq(-w0[1], q0);
        const zs = buckets.get(key);
        if (!zs || zs.length < 5) continue;
        const pts = zs.map(z => [(z[0] + w0[0]) / q0, (z[1] + w0[1]) / q0]);
        // class found
        if (isOdd) {
          const info = recordClass(odd, q0, M, w0, pts);
          // per-q0 min ncut5
          const cur = odd.minNcut5ByQ0[q0];
          if (cur === undefined || info.n < cur.v) odd.minNcut5ByQ0[q0] = { v: info.n, M, w0: w0.slice() };
          // doubling checks (L2/L3/K2568)
          {
            // parity of u across class
            let uPar = null, ok = true;
            for (const p of pts) { const u = p[0] - p[1]; const par = ((u % 2) + 2) % 2; if (uPar === null) uPar = par; else if (uPar !== par) ok = false; }
            if (!ok) throw new Error('L1 parity violated ' + q0 + ' ' + M);
            const E = uPar === 0;
            // w0'' raw (unreduced) is required for the |z_D|^2 = 2M identity:
            // z_D = 2*q0*P_D - w0'' holds over the integers with the RAW value;
            // reducing mod 2q0 first breaks it.  Primitivity uses the reduced
            // form (gcd is invariant under mod), so we keep both.
            const w0ppRaw = E
              ? [w0[0] - w0[1], w0[0] + w0[1]]
              : [w0[0] - w0[1] - q0, w0[0] + w0[1] - q0];
            const w0pp = [modq(w0ppRaw[0], 2 * q0), modq(w0ppRaw[1], 2 * q0)];
            const ptsD = pts.map(p => {
              const u = p[0] - p[1], v = p[0] + p[1];
              return E ? [u / 2, v / 2] : [(u - 1) / 2, (v - 1) / 2];
            });
            // L2: single primitive image
            let l2ok = true;
            for (let k = 0; k < ptsD.length; k++) {
              const p = ptsD[k];
              const zd = [2 * q0 * p[0] - w0ppRaw[0], 2 * q0 * p[1] - w0ppRaw[1]];
              if (zd[0] * zd[0] + zd[1] * zd[1] !== 2 * M) l2ok = false;
              // z_D must equal (1+i)z for the source point z = q0*P - w0
              const src = pts[k];
              const zx = q0 * src[0] - w0[0], zy = q0 * src[1] - w0[1];
              if (zd[0] !== zx - zy || zd[1] !== zx + zy) l2ok = false;
            }
            if (gcd3(w0pp[0], w0pp[1], 2 * q0) !== 1) l2ok = false;
            if (l2ok) odd.d1.l2ok++; else odd.d1.l2bad++;
            // L3
            const nD = ncut5Of(ptsD);
            if (nD === info.d / 2 + 1) odd.d1.l3ok++; else odd.d1.l3bad++;
            // K2568
            if (info.slack === 2 * (info.n - nD - 1)) odd.d1.k2568ok++; else odd.d1.k2568bad++;
          }
        } else {
          recordClass(even, q0, M, w0, pts);
          if (isV2p1) {
            // reduction C1: z -> z/(1+i)
            const Mh = M / 2;
            let w0p = null;
            const pts1 = [];
            for (const z of zs) {
              const w = [(z[0] + z[1]) / 2, (z[1] - z[0]) / 2];
              const wp = [modq(-w[0], q0), modq(-w[1], q0)];
              if (w0p === null) w0p = wp;
              else if (w0p[0] !== wp[0] || w0p[1] !== wp[1]) throw new Error('C1 residue not constant ' + q0 + ' ' + M);
              pts1.push([(w[0] + w0p[0]) / q0, (w[1] + w0p[1]) / q0]);
            }
            for (const p of pts1) if (!Number.isInteger(p[0]) || !Number.isInteger(p[1])) throw new Error('non-integer C1 point');
            if (gcd3(w0p[0], w0p[1], q0) !== 1) throw new Error('C1 not primitive ' + q0 + ' ' + M);
            if ((Mh - (w0p[0] * w0p[0] + w0p[1] * w0p[1])) % q0 !== 0) throw new Error('C1 consistency ' + q0 + ' ' + M);
            const nC = ncut5Of(pts);
            const d1 = ndiagMinOf(pts1);
            const n1 = ncut5Of(pts1);
            pairs.pairs++;
            if (nC === d1 + 1) pairs.i2aOk++; else { pairs.i2aBad++; console.error('I2-A FAIL', q0, M, w0, nC, d1); }
            if (n1 <= nC) pairs.nonStrictOk++;
            if (n1 === nC) pairs.ties++;
            const failureC1 = n1 === d1 + 1;
            if (n1 === nC && !failureC1) pairs.tieMismatchWithFailure++;
            if (n1 <= d1) pairs.strictHolds++; else pairs.strictFails++;
            // r-alternation identities: with s := minSpan, d := ndiagMin,
            //   d((1+i)Y) = 2*s(Y) and s((1+i)Y) = d(Y)  ⟹  r((1+i)Y) = 2/r(Y).
            // here Y = C1 (so (1+i)Y = C): d(C) =? 2*s(C1), s(C) =? d(C1) [I2-A],
            // and the ratio form d(C)*d(C1) =? 2*s(C)*s(C1).
            const dC = ndiagMinOf(pts);
            const sC = nC - 1, s1 = n1 - 1;
            if (dC === 2 * s1) pairs.dImgOk++; else pairs.dImgBad++;
            if (dC * d1 === 2 * sC * s1) pairs.rAltOk++; else pairs.rAltBad++;
          }
        }
      }
    }
    // anchors
    if (M === 325 || M === 40885 || M === 42025 || M === 576665 || M === 883745) {
      // handled inside loop per class; collect below via a second mechanism
    }
  }
  // anchor extraction from recorded data
  const anchorMs = [325, 40885, 42025, 576665, 883745];
  const anchorOut = [];
  for (const M of anchorMs) {
    const R = repsOf(M);
    for (const q0 of Q0S) {
      const byRes = w0List(q0);
      const res = M % q0;
      const buckets = new Map();
      for (const z of R) { const key = modq(z[0], q0) * q0 + modq(z[1], q0); (buckets.get(key) || buckets.set(key, []).get(key)).push(z); }
      for (const w0 of byRes[res]) {
        const zs = buckets.get(modq(-w0[0], q0) * q0 + modq(-w0[1], q0));
        if (!zs || zs.length < 5) continue;
        const pts = zs.map(z => [(z[0] + w0[0]) / q0, (z[1] + w0[1]) / q0]);
        const n = ncut5Of(pts), d = ndiagMinOf(pts);
        anchorOut.push({ M, q0, w0: w0.slice(), size: pts.length, n, d, slack: 2 * n - 4 - d, type: typeOf(w0, q0) });
      }
    }
  }

  const out = {
    meta: { script: 'strict_two_scan.js', MMAX, q0s: Q0S, elapsedMs: null },
    odd, even, pairs, anchors: anchorOut
  };
  out.meta.elapsedMs = null; // determinism: no timing
  const summary = {
    oddClasses: odd.classes, evenClasses: even.classes, pairs: pairs.pairs,
    oddByType: odd.byType, evenByType: even.byType,
    oddSlackHist: odd.slackHist, evenSlackHist: even.slackHist,
    oddMinSlackByType: odd.minSlackByType, evenMinSlackByType: even.minSlackByType,
    oddLowSlackCount: odd.lowSlack.length, evenLowSlackCount: even.lowSlack.length,
    oddU1Violations: odd.u1Violations, evenU1Violations: even.u1Violations,
    oddFailures: odd.failures.length, evenFailures: even.failures.length,
    pairsI2aOk: pairs.i2aOk, pairsI2aBad: pairs.i2aBad,
    pairsNonStrictOk: pairs.nonStrictOk, pairsTies: pairs.ties,
    pairsTieMismatch: pairs.tieMismatchWithFailure,
    pairsStrictHolds: pairs.strictHolds, pairsStrictFails: pairs.strictFails,
    pairsDImgOk: pairs.dImgOk, pairsDImgBad: pairs.dImgBad,
    pairsRAltOk: pairs.rAltOk, pairsRAltBad: pairs.rAltBad,
    doubling: odd.d1, minNcut5ByQ0: odd.minNcut5ByQ0
  };
  fs.writeFileSync(path.join(__dirname, 'outputs-scan-summary.json'), JSON.stringify(summary, null, 1));
  fs.writeFileSync(path.join(__dirname, 'outputs-scan-odd.json'), JSON.stringify({
    summary, lowSlack: odd.lowSlack, failures: odd.failures, minNcut5ByQ0: odd.minNcut5ByQ0
  }, null, 1));
  fs.writeFileSync(path.join(__dirname, 'outputs-scan-even.json'), JSON.stringify({
    summary, lowSlack: even.lowSlack, failures: even.failures
  }, null, 1));
  fs.writeFileSync(path.join(__dirname, 'outputs-anchors.json'), JSON.stringify(anchorOut, null, 1));
  console.log(JSON.stringify(summary, null, 1));
  console.error('elapsed ms (not recorded in outputs): ' + (Date.now() - t0));
}

main();
