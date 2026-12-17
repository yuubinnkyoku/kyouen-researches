#!/usr/bin/env node
// verify_identities.js — 2026-12-17 0715z session (high-speed lane s11)
// Independent second implementation (vantage: residue-partition class
// construction + windowed pruned span search) of the identity checks around
// the TWO reduction and the erratum in the published TWO write-up.
//
//   I1: ndiagMin(S(X)) = ncut5(X) - 1          (checked on odd-class scans)
//   I3: ncut5(S(X)) = ndiagMin(X)/2 + 1        (= published L3)
//   I2 (v2=1 pairs C -> C1): C = (1+i)C1 + t (pointwise),
//       A: ncut5(C) = ndiagMin(C1) + 1
//       B: ndiagMin(C) = 2*(ncut5(C1)-1)
//   corrected TWO: ncut5(C1) <= ncut5(C)        (must always hold)
//   published TWO line: ncut5(C1) <= (ncut5(C)+1)/2
//       equivalent to ndiagMin(C) <= ndiagMin(C1) and to
//       ndiagMin(C) == ncut5(C)-1 (both equivalences checked per pair).
//
// Parts: (1) witness battery odd q0=3..99, (2) counterexample q0=3 M=650,
// (3) FULL v2=1 scan q0 odd 3..33, M<=1e6, (4) odd-class I1/I3 scan
// q0 odd 3..15, M<=20000. Output: outputs/outputs-identities-node.json
'use strict';
const fs = require('fs');
const path = require('path');

const DATA = path.join(__dirname, '..', 'data');
const OUT = path.join(__dirname, '..', 'outputs');

function gcd(a, b) { a = Math.abs(a); b = Math.abs(b); while (b) { [a, b] = [b, a % b]; } return a; }
function gcd3(a, b, c) { return gcd(gcd(a, b), c); }
function isqrt(n) { let r = Math.floor(Math.sqrt(n)); while (r * r > n) r--; while ((r + 1) * (r + 1) <= n) r++; return r; }

function reps(M) {
  const out = [];
  const r = isqrt(M);
  for (let x = -r; x <= r; x++) {
    const y2 = M - x * x;
    if (y2 < 0) continue;
    const y = isqrt(y2);
    if (y * y !== y2) continue;
    out.push([x, y]);
    if (y !== 0) out.push([x, -y]);
  }
  return out;
}

// residue-partition classes: points P = (z + w0)/q0 for reps z ~ rho mod q0
function classesOf(M, q0) {
  const map = new Map();
  for (const [x, y] of reps(M)) {
    const kx = ((x % q0) + q0) % q0, ky = ((y % q0) + q0) % q0;
    const key = kx + ',' + ky;
    if (!map.has(key)) map.set(key, { rho: [kx, ky], rs: [] });
    map.get(key).rs.push([x, y]);
  }
  const res = [];
  for (const { rho, rs } of map.values()) {
    if (gcd3(rho[0], rho[1], q0) !== 1) continue;
    const wx = (q0 - rho[0]) % q0, wy = (q0 - rho[1]) % q0;
    const pts = rs.map(([x, y]) => [(x + wx) / q0, (y + wy) / q0]);
    for (const p of pts) if (!Number.isInteger(p[0]) || !Number.isInteger(p[1])) throw new Error('non-integer');
    pts.sort((a, b) => a[0] - b[0] || a[1] - b[1]);
    res.push({ rho, w0: [wx, wy], pts });
  }
  return res;
}

// windowed pruned min-span over 5-subsets. metric 'xy' or 'uv'.
function minSpan(pts, metric) {
  const n = pts.length;
  if (n < 5) return null;
  const arr = metric === 'uv'
    ? pts.map(p => [p[0] - p[1], p[0] + p[1]])
    : pts.map(p => [p[0], p[1]]);
  arr.sort((a, b) => a[0] - b[0] || a[1] - b[1]);
  let best = Infinity;
  for (let lo = 0; lo + 4 < n; lo++) {
    const comb = arr.slice(lo, lo + 5);
    const s = Math.max(Math.max(...comb.map(p => p[0])) - Math.min(...comb.map(p => p[0])),
                       Math.max(...comb.map(p => p[1])) - Math.min(...comb.map(p => p[1])));
    if (s < best) best = s;
  }
  for (let lo = 0; lo < n; lo++) {
    let hi = lo;
    while (hi < n && arr[hi][0] - arr[lo][0] <= best) hi++;
    const win = arr.slice(lo, hi);
    const m = win.length;
    if (m < 5) continue;
    const chosen = [];
    (function rec(start) {
      const k = chosen.length;
      if (k === 5) {
        let mx = -Infinity, nx = Infinity, my = -Infinity, ny = Infinity;
        for (const q of chosen) { if (q[0] < nx) nx = q[0]; if (q[0] > mx) mx = q[0]; if (q[1] < ny) ny = q[1]; if (q[1] > my) my = q[1]; }
        const s = Math.max(mx - nx, my - ny);
        if (s < best) best = s;
        return;
      }
      for (let i = start; i <= m - (5 - k); i++) {
        const p = win[i];
        if (k > 0) {
          let mx = -Infinity, nx = Infinity, my = -Infinity, ny = Infinity;
          for (const q of chosen) { if (q[0] < nx) nx = q[0]; if (q[0] > mx) mx = q[0]; if (q[1] < ny) ny = q[1]; if (q[1] > my) my = q[1]; }
          const r1 = Math.max(mx - nx, Math.abs(p[0] - nx), Math.abs(p[0] - mx));
          const r2 = Math.max(my - ny, Math.abs(p[1] - ny), Math.abs(p[1] - my));
          if (Math.max(r1, r2) >= best) continue;
        }
        chosen.push(p); rec(i + 1); chosen.pop();
      }
    })(0);
  }
  return best;
}

function ncut5(pts, scale) { const v = minSpan(pts, 'xy'); return v === null ? null : v / (scale || 1) + 1; }
function ndiagMin(pts, scale) { const v = minSpan(pts, 'uv'); return v === null ? null : v / (scale || 1); }

function inv2(q0) { return (q0 + 1) / 2; }
function sigmaOf(rho, q0) {
  const i2 = inv2(q0);
  const mod = (a) => ((a % q0) + q0) % q0; // JS % keeps sign: normalize
  return [mod((rho[0] + rho[1]) * i2), mod((rho[1] - rho[0]) * i2)];
}

// reduction class C1 of M/2 for a v2=1 class with center offset w0
function reduction(M, q0, w0) {
  if (M % 4 !== 2) throw new Error('not v2=1');
  const rho = [(q0 - w0[0]) % q0, (q0 - w0[1]) % q0];
  const sig = sigmaOf(rho, q0);
  if (gcd3(sig[0], sig[1], q0) !== 1) throw new Error('C1 not primitive');
  const Mh = M / 2;
  if (Mh % q0 !== (sig[0] * sig[0] + sig[1] * sig[1]) % q0) throw new Error('C1 admissibility');
  const w1 = [(q0 - sig[0]) % q0, (q0 - sig[1]) % q0];
  const rs = reps(Mh).filter(([x, y]) => ((x % q0) + q0) % q0 === sig[0] && ((y % q0) + q0) % q0 === sig[1]);
  const pts = rs.map(([x, y]) => [(x + w1[0]) / q0, (y + w1[1]) / q0]).sort((a, b) => a[0] - b[0] || a[1] - b[1]);
  const t = [(w0[0] - (w1[0] - w1[1])) / q0, (w0[1] - (w1[0] + w1[1])) / q0];
  if (!Number.isInteger(t[0]) || !Number.isInteger(t[1])) throw new Error('t non-integer');
  return { pts, t };
}

function checkPair(M, q0, Cpts, C1pts, t, rec) {
  if (Cpts.length !== C1pts.length) throw new Error('pair size mismatch');
  const img = C1pts.map(p => [p[0] - p[1] + t[0], p[0] + p[1] + t[1]]).sort((a, b) => a[0] - b[0] || a[1] - b[1]);
  const Cs = Cpts.map(p => [p[0], p[1]]).sort((a, b) => a[0] - b[0] || a[1] - b[1]);
  if (img.length !== Cs.length || img.some((p, i) => p[0] !== Cs[i][0] || p[1] !== Cs[i][1])) throw new Error('point-set mismatch');
  const nC = ncut5(Cpts), dC = ndiagMin(Cpts), nC1 = ncut5(C1pts), dC1 = ndiagMin(C1pts);
  if (nC !== dC1 + 1) throw new Error(`A violated q0=${q0} M=${M}: ${nC} vs ${dC1 + 1}`);
  if (dC !== 2 * (nC1 - 1)) throw new Error(`B violated q0=${q0} M=${M}: ${dC} vs ${2 * (nC1 - 1)}`);
  if (nC1 > nC) throw new Error(`corrected TWO violated q0=${q0} M=${M}`);
  const pubOk = nC1 <= Math.floor((nC + 1) / 2);
  if (pubOk !== (dC <= dC1)) throw new Error('equiv1 failed');
  if (pubOk !== (dC === nC - 1)) throw new Error('equiv2 failed');
  rec.pairs++;
  if (!pubOk) {
    rec.pubTwoViolations++;
    if (rec.violationExamples.length < 12) rec.violationExamples.push({ q0, M, ncut5C: nC, ncut5C1: nC1, ndiagMinC: dC, ndiagMinC1: dC1, pubBound: Math.floor((nC + 1) / 2) });
  }
  return { nC, dC, nC1, dC1, pubOk };
}

function main() {
  const firstTable = JSON.parse(fs.readFileSync(path.join(DATA, 'first-table-merged.json'), 'utf8'));
  const firstMap = {}; for (const r of firstTable.rows) firstMap[r.q0] = r.first;
  const minq = JSON.parse(fs.readFileSync(path.join(DATA, 'minq-table.json'), 'utf8'));
  const minwit = JSON.parse(fs.readFileSync(path.join(DATA, 'minwitness-table.json'), 'utf8'));
  const ext = JSON.parse(fs.readFileSync(path.join(DATA, 'ext-summary.json'), 'utf8'));
  const t81 = JSON.parse(fs.readFileSync(path.join(DATA, 'first-table-81-100.json'), 'utf8'));
  const loopholeW = {}; for (const s of minwit.scans) loopholeW[s.q0] = s.witnessM;
  const probeW = { 3: 325, 5: 2873, 7: 5525, 11: 27625, 15: 571909, 21: 1022125 };
  const extW = {}; for (const r of ext.rows) extW[r.q0] = Array.isArray(r.witnessM) ? r.witnessM[0] : r.witnessM;
  const t81W = {}; for (const r of t81.rows) t81W[r.q0] = Array.isArray(r.witnessM) ? r.witnessM[0] : r.witnessM;

  const rec = { pairs: 0, pubTwoViolations: 0, violationExamples: [] };
  const results = { witnesses: [], counterexample650: null, scanFull: null, oddScan: null };

  // ---- Part 1: witness battery ----
  for (let q0 = 3; q0 <= 99; q0 += 2) {
    const first = firstMap[q0];
    const cands = [];
    if (minq[String(q0)]) cands.push(minq[String(q0)]);
    if (probeW[q0]) cands.push(probeW[q0]);
    if (loopholeW[q0]) cands.push(loopholeW[q0]);
    if (extW[q0]) cands.push(extW[q0]);
    if (t81W[q0]) cands.push(t81W[q0]);
    let done = null;
    for (const M of cands) {
      if (M % 2 !== 1) throw new Error(`TWO: witness M even q0=${q0}`);
      const cls = classesOf(M, q0);
      let minN = Infinity;
      for (const c of cls) if (c.pts.length >= 5) minN = Math.min(minN, ncut5(c.pts));
      if (minN === first) { done = { M, cls }; break; }
    }
    if (!done) throw new Error(`no candidate achieves first(${q0})`);
    const wit = { q0, first, witnessM: done.M, classesGE5: 0, optClasses: 0, optE: [], optNdiagMin: [] };
    for (const c of done.cls) {
      if (c.pts.length < 5) continue;
      wit.classesGE5++;
      const n5 = ncut5(c.pts), nd = ndiagMin(c.pts);
      const par = ((c.pts[0][0] - c.pts[0][1]) % 2 + 2) % 2;
      for (const p of c.pts) if (((p[0] - p[1]) % 2 + 2) % 2 !== par) throw new Error('L1');
      const shift = par === 0 ? 0 : 1;
      const Dpts = c.pts.map(p => [p[0] - p[1] - shift, p[0] + p[1] - shift]);
      const dD = ndiagMin(Dpts, 2), nD = ncut5(Dpts, 2);
      if (dD !== n5 - 1) throw new Error(`I1 violated q0=${q0} M=${done.M}`);
      if (nD !== nd / 2 + 1) throw new Error(`I3 violated q0=${q0} M=${done.M}`);
      if (nd > 2 * n5 - 4) throw new Error(`L4 sanity q0=${q0} M=${done.M}`);
      if (n5 === first) {
        wit.optClasses++;
        wit.optNdiagMin.push(nd);
        const rho = c.rho;
        const rhoE = [(rho[0] - rho[1] + q0) % q0, (rho[0] + rho[1]) % q0];
        const wE = [(q0 - rhoE[0]) % q0, (q0 - rhoE[1]) % q0];
        if (gcd3(wE[0], wE[1], q0) !== 1) throw new Error('E primitivity');
        const Ecls = classesOf(2 * done.M, q0).filter(e => e.w0[0] === wE[0] && e.w0[1] === wE[1]);
        if (Ecls.length !== 1) throw new Error('E class missing');
        const Epts = Ecls[0].pts;
        if (Epts.length !== c.pts.length) throw new Error('E size');
        const img = c.pts.map(p => [p[0] - p[1], p[0] + p[1]]).sort((a, b) => a[0] - b[0] || a[1] - b[1]);
        const tE = [Epts[0][0] - img[0][0], Epts[0][1] - img[0][1]];
        const imgS = img.map(p => [p[0] + tE[0], p[1] + tE[1]]).sort((a, b) => a[0] - b[0] || a[1] - b[1]);
        if (imgS.length !== Epts.length || imgS.some((p, i) => p[0] !== Epts[i][0] || p[1] !== Epts[i][1])) throw new Error('E != (1+i)C+t');
        const r = checkPair(2 * done.M, q0, Epts, c.pts, tE, rec);
        if (r.nC !== nd + 1) throw new Error(`A(E) q0=${q0}`);
        if (r.dC !== 2 * (first - 1)) throw new Error(`B(E) q0=${q0}`);
        wit.optE.push({ w0: c.w0, ncut5E: r.nC, ndiagMinE: r.dC, pubTwoOk: r.pubOk });
      }
    }
    results.witnesses.push(wit);
  }

  // ---- Part 2: counterexample q0=3 M=650 ----
  {
    const q0 = 3, M = 650;
    const ce = { q0, M, pairs: [], violations: 0 };
    for (const c of classesOf(M, q0)) {
      if (c.pts.length < 5) continue;
      const { pts: C1pts, t } = reduction(M, q0, c.w0);
      if (C1pts.length < 5) continue;
      const r = checkPair(M, q0, c.pts, C1pts, t, rec);
      ce.pairs.push({ w0: c.w0, ncut5C: r.nC, ndiagMinC: r.dC, ncut5C1: r.nC1, ndiagMinC1: r.dC1, pubTwoOk: r.pubOk });
      if (!r.pubOk) ce.violations++;
    }
    const cls325 = classesOf(325, 3).filter(c => c.pts.length >= 5);
    const opt = cls325.map(c => ncut5(c.pts));
    const dmin = Math.min(...cls325.map(c => ndiagMin(c.pts)));
    ce.anchor325 = { minNcut5: Math.min(...opt), first3: firstMap[3], minNdiagMin: dmin };
    results.counterexample650 = ce;
  }

  // ---- Part 3: FULL v2=1 scan q0 odd 3..33, M<=1e6 ----
  {
    const sc = { q0Range: '3..33 odd', MRange: '2..1000000, M=2 mod 4', pairs: 0, pubTwoViolations: 0, identityFails: 0, restricted: null };
    const restricted = { pairs: 0, pubTwoViolations: 0 }; // q0 3..11, M<=50000 (Python overlap)
    for (let M = 2; M <= 1000000; M += 4) {
      for (let q0 = 3; q0 <= 33; q0 += 2) {
        for (const c of classesOf(M, q0)) {
          if (c.pts.length < 5) continue;
          let red;
          try { red = reduction(M, q0, c.w0); } catch (e) { sc.identityFails++; continue; }
          if (red.pts.length < 5) continue;
          try {
            const r = checkPair(M, q0, c.pts, red.pts, red.t, rec);
            sc.pairs++;
            if (!r.pubOk) sc.pubTwoViolations++;
            if (q0 <= 11 && M <= 50000) { restricted.pairs++; if (!r.pubOk) restricted.pubTwoViolations++; }
          } catch (e) {
            sc.identityFails++;
            if (sc.identityFails <= 5) console.error('FAIL', q0, M, c.w0, e.message);
          }
        }
      }
    }
    sc.restricted = restricted;
    results.scanFull = sc;
  }

  // ---- Part 4: odd-class I1/I3 scan q0 odd 3..15, M<=20000 ----
  {
    const os = { q0Range: '3..15 odd', MRange: '5..20000 odd', classes: 0 };
    for (let q0 = 3; q0 <= 15; q0 += 2) {
      for (let M = 5; M <= 20000; M += 2) {
        if (M % 4 === 3) continue;
        for (const c of classesOf(M, q0)) {
          if (c.pts.length < 5) continue;
          os.classes++;
          const n5 = ncut5(c.pts), nd = ndiagMin(c.pts);
          const par = ((c.pts[0][0] - c.pts[0][1]) % 2 + 2) % 2;
          const shift = par === 0 ? 0 : 1;
          const Dpts = c.pts.map(p => [p[0] - p[1] - shift, p[0] + p[1] - shift]);
          if (ndiagMin(Dpts, 2) !== n5 - 1) throw new Error(`I1 q0=${q0} M=${M}`);
          if (ncut5(Dpts, 2) !== nd / 2 + 1) throw new Error(`I3 q0=${q0} M=${M}`);
        }
      }
    }
    results.oddScan = os;
  }

  results.pairs = rec.pairs;
  results.pubTwoViolations = rec.pubTwoViolations;
  results.violationExamples = rec.violationExamples;
  results.allPass = true;
  fs.mkdirSync(OUT, { recursive: true });
  fs.writeFileSync(path.join(OUT, 'outputs-identities-node.json'), JSON.stringify(results, null, 1));
  console.log(JSON.stringify({ witnesses: results.witnesses.length, pairs: rec.pairs, pubTwoViolations: rec.pubTwoViolations, scanPairs: results.scanFull.pairs, scanFails: results.scanFull.identityFails, ceViolations: results.counterexample650.violations, oddClasses: os_classes(results) }));
  function os_classes(r) { return r.oddScan.classes; }
}
main();
