#!/usr/bin/env node
// verify_doubling.js — 2026-12-17 0530z session (high-speed lane s11)
// Machine verification of the doubling-dichotomy proof lemmas:
//   L1 (uniform parity): for odd M, odd q0, every class C of M mod q0 is
//      entirely inside E={x=y mod 2} or entirely inside O; membership is
//      governed by par(x(w0)+y(w0)).
//   L2 (doubling map): the image class D of 2M mod 2q0 is a single primitive
//      class with |D|=|C|, and pointwise D = S(C) (C in E) or
//      D = S(C)-(1/2,1/2) (C in O), S(x,y)=((x-y)/2,(x+y)/2).
//   L3 (span): ncut5(D) = ndiagMin(C)/2 + 1 where
//      ndiag(Q)=max(range_Q(x-y),range_Q(x+y)).
//   L4 (strict diagonal bound): ndiagMin(C) <= 2*ncut5(C)-4 for any
//      primitive class of odd M mod odd q0>=3 with >=5 points.
//   THM: with an optimal class (ncut5 = first(q0)) this gives
//      first(2q0) <= ncut5(D) <= first(q0)-1.
'use strict';
const fs = require('fs');

function gcd3(a, b, c) {
  function g(a, b) { a = Math.abs(a); b = Math.abs(b); while (b) { [a, b] = [b, a % b]; } return a; }
  return g(g(a, b), c);
}
function isqrt(n) { if (n < 0) return -1; let r = Math.floor(Math.sqrt(n)); while (r * r > n) r--; while ((r + 1) * (r + 1) <= n) r++; return r; }

// all representations x^2+y^2=M
function reps(M) {
  const out = [];
  const r = isqrt(M);
  for (let x = 0; x <= r; x++) {
    const y2 = M - x * x;
    const y = isqrt(y2);
    if (y * y !== y2) continue;
    if (x === 0) { out.push([0, y], [0, -y]); }
    else if (y === 0) { out.push([x, 0], [-x, 0]); }
    else { out.push([x, y], [x, -y], [-x, y], [-x, -y]); }
  }
  return out;
}

// classes of M mod q0 keyed by residue rho=(x mod q0, y mod q0)
function classesOf(M, q0) {
  const map = new Map();
  for (const [x, y] of reps(M)) {
    const kx = ((x % q0) + q0) % q0, ky = ((y % q0) + q0) % q0;
    const key = kx + ',' + ky;
    if (!map.has(key)) map.set(key, { rho: [kx, ky], reps: [] });
    map.get(key).reps.push([x, y]);
  }
  const res = [];
  for (const { rho, reps: rs } of map.values()) {
    const prim = gcd3(rho[0], rho[1], q0) === 1;
    if (!prim) continue;
    const wx = (q0 - rho[0]) % q0, wy = (q0 - rho[1]) % q0; // w0 = -rho mod q0
    const pts = rs.map(([x, y]) => [(x + wx) / q0, (y + wy) / q0]);
    for (const [px, py] of pts) { if (!Number.isInteger(px) || !Number.isInteger(py)) throw new Error('non-integer point'); }
    res.push({ rho, w0: [wx, wy], pts });
  }
  return res;
}

// ncut5 = min over 5-subsets of max(W,H)+1, exact windowed enumeration
function ncut5(pts) {
  if (pts.length < 5) return Infinity;
  const n = pts.length;
  // initial bound from a few greedy subsets
  let best = Infinity;
  const idx = pts.map((p, i) => [p[0], i]).sort((a, b) => a[0] - b[0]);
  const xs = idx.map(a => a[1]);
  const byX = xs.map(i => pts[i]);
  // windowed exact search: any subset with span<=b has W<=b-1
  for (let lo = 0; lo < n; lo++) {
    let hi = lo;
    while (hi < n && byX[hi][0] - byX[lo][0] <= best - 1) hi++;
    const win = byX.slice(lo, hi);
    if (win.length < 5) continue;
    const m = win.length;
    const c = [];
    function rec(start, chosen) {
      if (chosen.length === 5) {
        let minx = Infinity, maxx = -Infinity, miny = Infinity, maxy = -Infinity;
        for (const p of chosen) { if (p[0] < minx) minx = p[0]; if (p[0] > maxx) maxx = p[0]; if (p[1] < miny) miny = p[1]; if (p[1] > maxy) maxy = p[1]; }
        const s = Math.max(maxx - minx, maxy - miny) + 1;
        if (s < best) best = s;
        return;
      }
      if (m - start < 5 - chosen.length) return;
      for (let i = start; i < m; i++) {
        const p = win[i];
        if (chosen.length > 0) {
          let minx = Infinity, maxx = -Infinity, miny = Infinity, maxy = -Infinity;
          for (const q of chosen) { if (q[0] < minx) minx = q[0]; if (q[0] > maxx) maxx = q[0]; if (q[1] < miny) miny = q[1]; if (q[1] > maxy) maxy = q[1]; }
          const w = Math.max(maxx - minx, Math.abs(p[0] - minx), Math.abs(p[0] - maxx));
          const h = Math.max(maxy - miny, Math.abs(p[1] - miny), Math.abs(p[1] - maxy));
          if (Math.max(w, h) + 1 >= best) continue;
        }
        chosen.push(p); rec(i + 1, chosen); chosen.pop();
      }
    }
    rec(0, []);
  }
  return best;
}

// ndiagMin = min over 5-subsets of max(range(x-y), range(x+y))
function ndiagMin(pts) {
  if (pts.length < 5) return Infinity;
  const uv = pts.map(p => [p[0] - p[1], p[0] + p[1]]);
  const n = uv.length;
  let best = Infinity;
  const order = uv.map((p, i) => [p[0], i]).sort((a, b) => a[0] - b[0]);
  const byU = order.map(a => uv[a[1]]);
  for (let lo = 0; lo < n; lo++) {
    let hi = lo;
    while (hi < n && byU[hi][0] - byU[lo][0] <= best) hi++;
    const win = byU.slice(lo, hi);
    const m = win.length;
    if (m < 5) continue;
    function rec(start, chosen) {
      if (chosen.length === 5) {
        let minu = Infinity, maxu = -Infinity, minv = Infinity, maxv = -Infinity;
        for (const p of chosen) { if (p[0] < minu) minu = p[0]; if (p[0] > maxu) maxu = p[0]; if (p[1] < minv) minv = p[1]; if (p[1] > maxv) maxv = p[1]; }
        const s = Math.max(maxu - minu, maxv - minv);
        if (s < best) best = s;
        return;
      }
      if (m - start < 5 - chosen.length) return;
      for (let i = start; i < m; i++) {
        const p = win[i];
        if (chosen.length > 0) {
          let minu = Infinity, maxu = -Infinity, minv = Infinity, maxv = -Infinity;
          for (const q of chosen) { if (q[0] < minu) minu = q[0]; if (q[0] > maxu) maxu = q[0]; if (q[1] < minv) minv = q[1]; if (q[1] > maxv) maxv = q[1]; }
          const ru = Math.max(maxu - minu, Math.abs(p[0] - minu), Math.abs(p[0] - maxu));
          const rv = Math.max(maxv - minv, Math.abs(p[1] - minv), Math.abs(p[1] - maxv));
          if (Math.max(ru, rv) >= best) continue;
        }
        chosen.push(p); rec(i + 1, chosen); chosen.pop();
      }
    }
    rec(0, []);
  }
  return best;
}

// direct lattice-point scan of the circle |2q0*P - wpp|^2 = 2M
function doubledClassDirect(M, q0, wpp) {
  const cx = wpp[0] / (2 * q0), cy = wpp[1] / (2 * q0);
  const R2 = (2 * M) / (4 * q0 * q0);
  const R = Math.sqrt(R2);
  const pts = [];
  const x0 = Math.floor(cx - R) - 1, x1 = Math.ceil(cx + R) + 1;
  const y0 = Math.floor(cy - R) - 1, y1 = Math.ceil(cy + R) + 1;
  for (let x = x0; x <= x1; x++) for (let y = y0; y <= y1; y++) {
    const zx = 2 * q0 * x - wpp[0], zy = 2 * q0 * y - wpp[1];
    if (zx * zx + zy * zy === 2 * M) pts.push([x, y]);
  }
  pts.sort((a, b) => a[0] - b[0] || a[1] - b[1]);
  return pts;
}

// verify lemmas on one class; returns record; throws on violation
// MUT flags are set by mutations.js for mutation testing; all false in production.
const MUT = { flipParity: false, dropShift: false, noPlusOne: false, swapWpp: false };
function verifyClass(M, q0, w0, pts, opts) {
  const [wx, wy] = w0;
  const rec = { q0, M, w0, size: pts.length };
  if (pts.length < 5) return rec;
  // L1: uniform parity
  const pars = pts.map(p => ((p[0] - p[1]) % 2 + 2) % 2);
  const uniq = [...new Set(pars)];
  if (uniq.length !== 1) throw new Error('L1 violated: mixed parity q0=' + q0 + ' M=' + M);
  let inE = uniq[0] === 0;
  const ruleE = ((wx + wy) % 2 + 2) % 2 === 1;
  if (inE !== ruleE) throw new Error('L1 rule violated q0=' + q0 + ' M=' + M);
  if (MUT.flipParity) inE = !inE; // MUT-1: wrong branch for the doubling map
  rec.parity = inE ? 'E' : 'O';
  // L2: doubled class
  let wpp;
  if (inE) wpp = [wx - wy, wx + wy];
  else wpp = [wx - wy - q0, wx + wy - q0];
  if (MUT.swapWpp) wpp = [wpp[1], wpp[0]]; // MUT-4: swapped components
  if (gcd3(wpp[0], wpp[1], 2 * q0) !== 1) throw new Error('L2 primitivity violated q0=' + q0 + ' M=' + M);
  if (((2 * M - (wpp[0] * wpp[0] + wpp[1] * wpp[1])) % (2 * q0) + 2 * q0) % (2 * q0) !== 0) throw new Error('L2 admissibility violated q0=' + q0);
  const useE = MUT.dropShift ? true : inE; // MUT-2: drop the -(1/2,1/2) shift for O classes
  const dFormula = pts.map(p => useE ? [(p[0] - p[1]) / 2, (p[0] + p[1]) / 2] : [(p[0] - p[1] - 1) / 2, (p[0] + p[1] - 1) / 2]);
  for (const p of dFormula) { if (!Number.isInteger(p[0]) || !Number.isInteger(p[1])) throw new Error('L2 integrality violated q0=' + q0 + ' M=' + M); }
  dFormula.sort((a, b) => a[0] - b[0] || a[1] - b[1]);
  const dDirect = doubledClassDirect(M, q0, wpp);
  const key = p => p[0] + ':' + p[1];
  if (dFormula.length !== dDirect.length || dFormula.some((p, i) => key(p) !== key(dDirect[i]))) {
    throw new Error('L2 point-set mismatch q0=' + q0 + ' M=' + M + ' w0=' + JSON.stringify(w0));
  }
  rec.dSize = dDirect.length;
  if (rec.dSize !== pts.length) throw new Error('L2 size mismatch q0=' + q0);
  // L3+L4
  const n5 = ncut5(pts);
  const nd = ndiagMin(pts);
  rec.ncut5 = n5; rec.ndiagMin = nd;
  const n5D = ncut5(dDirect);
  rec.ncut5D = n5D;
  if (n5D !== nd / 2 + (MUT.noPlusOne ? 0 : 1)) throw new Error('L3 violated: ncut5(D)=' + n5D + ' ndiag/2+1=' + (nd / 2 + 1) + ' q0=' + q0 + ' M=' + M);
  if (nd > 2 * n5 - 4) throw new Error('L4 violated: ndiag=' + nd + ' 2*ncut5-4=' + (2 * n5 - 4) + ' q0=' + q0 + ' M=' + M + ' w0=' + JSON.stringify(w0));
  if (opts && opts.firstQ0 !== undefined) {
    if (n5D > opts.firstQ0 - 1) throw new Error('THM violated: ncut5(D)=' + n5D + ' > first-1=' + (opts.firstQ0 - 1) + ' q0=' + q0);
  }
  return rec;
}

// ---------- main ----------
function main() {
  const dataDir = __dirname + '/../data/';
  const outDir = __dirname + '/../outputs/';
  const firstTable = JSON.parse(fs.readFileSync(dataDir + 'first-table-merged.json', 'utf8'));
  const firstMap = {};
  for (const row of firstTable.rows) firstMap[row.q0] = row.first;
  const minq = JSON.parse(fs.readFileSync(dataDir + 'minq-table.json', 'utf8'));
  const minwit = JSON.parse(fs.readFileSync(dataDir + 'minwitness-table.json', 'utf8'));
  const ext = JSON.parse(fs.readFileSync(dataDir + 'ext-summary.json', 'utf8'));
  const t81 = JSON.parse(fs.readFileSync(dataDir + 'first-table-81-100.json', 'utf8'));

  // witness M candidates per odd q0 3..99
  const loopholeW = {};
  for (const s of minwit.scans) loopholeW[s.q0] = s.witnessM;
  const probeW = { 3: 325, 5: 2873, 7: 5525, 11: 27625, 15: 571909, 21: 1022125 };
  const extW = {}; for (const r of ext.rows) extW[r.q0] = Array.isArray(r.witnessM) ? r.witnessM[0] : r.witnessM;
  const t81W = {}; for (const r of t81.rows) t81W[r.q0] = Array.isArray(r.witnessM) ? r.witnessM[0] : r.witnessM;

  const results = { witnesses: [], dataConsistency: [], smallScan: null, counts: {} };
  let checkedClasses = 0, lemma4Checks = 0;

  // --- Part 1: witness classes for odd q0=3..99 ---
  for (let q0 = 3; q0 <= 99; q0 += 2) {
    const first = firstMap[q0];
    const cands = [];
    if (minq[String(q0)]) cands.push(minq[String(q0)]);
    if (probeW[q0]) cands.push(probeW[q0]);
    if (loopholeW[q0]) cands.push(loopholeW[q0]);
    if (extW[q0]) cands.push(extW[q0]);
    if (t81W[q0]) cands.push(t81W[q0]);
    let done = null;
    const tried = [];
    for (const M of cands) {
      if (M % 2 !== 1) throw new Error('TWO violated: witness M even for odd q0=' + q0 + ' M=' + M);
      tried.push(M);
      const cls = classesOf(M, q0);
      let minN = Infinity; const opt = [];
      for (const c of cls) {
        if (c.pts.length < 5) continue;
        const r = verifyClass(M, q0, c.w0, c.pts, { firstQ0: first });
        checkedClasses++; if (c.pts.length >= 5) lemma4Checks++;
        if (r.ncut5 < minN) { minN = r.ncut5; }
      }
      if (minN === first) { done = { M, minN }; break; }
    }
    if (!done) throw new Error('no candidate witness M achieves first(' + q0 + ')=' + first + ' tried=' + tried);
    // record the optimal classes of the verified witness M
    const cls = classesOf(done.M, q0);
    const optRecs = [];
    for (const c of cls) {
      if (c.pts.length < 5) continue;
      const n5 = ncut5(c.pts), nd = ndiagMin(c.pts), n5D = ncut5(doubledClassDirect(done.M, q0, ((c.w0[0] + c.w0[1]) % 2 === 1) ? [c.w0[0] - c.w0[1], c.w0[0] + c.w0[1]] : [c.w0[0] - c.w0[1] - q0, c.w0[0] + c.w0[1] - q0]));
      if (n5 === first) optRecs.push({ w0: c.w0, size: c.pts.length, ncut5D: n5D, ndiagMin: nd });
    }
    results.witnesses.push({ q0, first, witnessM: done.M, ncut5D_min: Math.min(...optRecs.map(r => r.ncut5D)), first2: firstMap[2 * q0] !== undefined ? firstMap[2 * q0] : null, optClasses: optRecs.length });
    if (firstMap[2 * q0] !== undefined && 2 * q0 <= 100) {
      if (!(firstMap[2 * q0] < first)) throw new Error('data: first(' + (2 * q0) + ') not < first(' + q0 + ')');
      results.dataConsistency.push({ q0, first, first2: firstMap[2 * q0] });
      if (Math.min(...optRecs.map(r => r.ncut5D)) < firstMap[2 * q0]) throw new Error('ncut5(D) < first(2q0) impossible: q0=' + q0);
    }
  }

  // --- Part 2: exhaustive small scan: odd q0 3..25, odd M 5..20000 ---
  let smallClasses = 0, smallL2 = 0;
  const smallFails = [];
  for (let q0 = 3; q0 <= 25; q0 += 2) {
    for (let M = 5; M <= 20000; M += 2) {
      if (M % 4 === 3) continue; // no reps possible (M with 3mod4 prime to odd exponent has no reps) - cheap skip, still checked below via classes
      const cls = classesOf(M, q0);
      for (const c of cls) {
        if (c.pts.length < 5) continue;
        smallClasses++;
        try { verifyClass(M, q0, c.w0, c.pts, {}); smallL2++; }
        catch (e) { smallFails.push({ q0, M, w0: c.w0, err: e.message }); }
      }
    }
  }
  results.smallScan = { q0Range: '3..25 odd', MRange: '5..20000 odd (4k+3 skipped: no reps)', classesGE5: smallClasses, passed: smallL2, fails: smallFails.length };
  if (smallFails.length) { results.smallFailDetails = smallFails.slice(0, 20); throw new Error('small scan failures: ' + smallFails.length); }
  results.counts = { witnessClassesChecked: checkedClasses, lemma4Checks };
  results.allPass = true;
  fs.writeFileSync(outDir + 'outputs-verify.json', JSON.stringify(results, null, 1));
  const sum = { witnesses: results.witnesses.length, exactFirst2: results.witnesses.filter(r => r.first2 !== null && r.ncut5D_min === r.first2).length, smallClasses, allPass: true };
  fs.writeFileSync(outDir + 'outputs-summary.json', JSON.stringify(sum, null, 1));
  console.log(JSON.stringify(sum));
}
if (require.main === module) main();
module.exports = { classesOf, verifyClass, ncut5, ndiagMin, doubledClassDirect, MUT };
