#!/usr/bin/env node
// census_witness_slack.js — 2026-12-17 0715z session
// Strengthened-lemma census on the witness battery:
//   for every class C (>=5 pts) of the 49 published witness M's (odd q0=3..99):
//     slack(C) := 2*ncut5(C) - 4 - ndiagMin(C)   (L4: >=0, strengthened: >=4)
//   and for the doubling image D = S(C):
//     ncut5(D) = ndiagMin(C)/2 + 1   (L3)
//     ndiagMin(D) = ncut5(C) - 1     (I1)
//     slack(D) = 2*ncut5(D) - 4 - ndiagMin(D) = ncut5(C) - 5 - slack(C)  (formula check)
//   Optimal classes (ncut5 = first(q0)) with slack >= 4 give
//     first(2q0) <= ncut5(D) <= first(q0) - 3
//   which extends the published -3 observation (25/25 for q0<=50, where
//   first(2q0) is known) to ALL odd q0 <= 99.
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
    pts.sort((a, b) => a[0] - b[0] || a[1] - b[1]);
    res.push({ rho, w0: [wx, wy], pts, rs });
  }
  return res;
}
function minSpan(pts, metric) {
  const n = pts.length;
  if (n < 5) return null;
  const arr = metric === 'uv' ? pts.map(p => [p[0] - p[1], p[0] + p[1]]) : pts.map(p => [p[0], p[1]]);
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
const ncut5 = (pts, s) => { const v = minSpan(pts, 'xy'); return v === null ? null : v / (s || 1) + 1; };
const ndiagMin = (pts, s) => { const v = minSpan(pts, 'uv'); return v === null ? null : v / (s || 1); };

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

  const slackHist = {};
  const slack4 = [];
  const slackDHist = {};
  let classes = 0, optClasses = 0, optGE4 = 0, minSlack = Infinity, minSlackD = Infinity;
  const witnesses = [];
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
      const cls = classesOf(M, q0);
      let minN = Infinity;
      for (const c of cls) if (c.pts.length >= 5) minN = Math.min(minN, ncut5(c.pts));
      if (minN === first) { done = { M, cls }; break; }
    }
    if (!done) throw new Error(`no witness q0=${q0}`);
    let wOpt = 0, wMinSlack = Infinity, wNcut5Dmax = 0, wNcut5Dmin = Infinity;
    for (const c of done.cls) {
      if (c.pts.length < 5) continue;
      classes++;
      const n5 = ncut5(c.pts), nd = ndiagMin(c.pts);
      if (nd > 2 * n5 - 4) throw new Error(`L4 violated q0=${q0} M=${done.M}`);
      const slack = 2 * n5 - 4 - nd;
      slackHist[slack] = (slackHist[slack] || 0) + 1;
      if (slack < minSlack) minSlack = slack;
      if (slack === 4) slack4.push({ q0, M: done.M, w0: c.w0, ncut5: n5, ndiagMin: nd });
      // doubling image D (same construction as verify_identities.js, incl. L1)
      const par = ((c.pts[0][0] - c.pts[0][1]) % 2 + 2) % 2;
      for (const p of c.pts) if (((p[0] - p[1]) % 2 + 2) % 2 !== par) throw new Error(`L1 q0=${q0} M=${done.M}`);
      const shift = par === 0 ? 0 : 1;
      // L2 self-contained: D2 = 2*S(z) for the ORIGINAL grid reps z (on circle
      // M, z ~ rho mod q0) is a single class at 2q0 on circle 2M. Residue
      // mod 2q0 computed from z directly (NOT from the w0-translated pts:
      // S does not commute with translation, so residues differ).
      const q2 = 2 * q0;
      let rD = null, sD = null;
      for (const [zx, zy] of c.rs) {
        const r = ((zx - zy) % q2 + q2) % q2, s = ((zx + zy) % q2 + q2) % q2;
        if (rD === null) { rD = r; sD = s; }
        else if (r !== rD || s !== sD) throw new Error(`L2 residue not uniform q0=${q0} M=${done.M}`);
      }
      if (gcd3(rD, sD, q2) !== 1) throw new Error(`L2 D not primitive at 2q0: q0=${q0} M=${done.M} w0=${c.w0} residue=(${rD},${sD})`);
      const Dpts = c.pts.map(p => [p[0] - p[1] - shift, p[0] + p[1] - shift]);
      const nD = ncut5(Dpts, 2), dD = ndiagMin(Dpts, 2);
      if (nD !== nd / 2 + 1) throw new Error('L3');
      if (dD !== n5 - 1) throw new Error('I1');
      const slackD = 2 * nD - 4 - dD;
      const formulaSlackD = n5 - 5 - slack;
      if (slackD !== formulaSlackD) throw new Error(`slackD formula q0=${q0}: ${slackD} vs ${formulaSlackD}`);
      slackDHist[slackD] = (slackDHist[slackD] || 0) + 1;
      if (slackD < minSlackD) minSlackD = slackD;
      if (n5 === first) {
        wOpt++;
        optClasses++;
        if (nD <= first - 3) { optGE4++; } else throw new Error(`strengthened lemma FAILED on optimal class q0=${q0} M=${done.M} w0=${c.w0}: ncut5(D)=${nD} > first-3`);
        if (slack < wMinSlack) wMinSlack = slack;
        if (nD > wNcut5Dmax) wNcut5Dmax = nD;
        if (nD < wNcut5Dmin) wNcut5Dmin = nD;
      }
    }
    witnesses.push({ q0, first, witnessM: done.M, optClasses: wOpt, minSlackOpt: wMinSlack, maxNcut5D: wNcut5Dmax, minNcut5D: wNcut5Dmin });
  }
  const result = {
    classesGE5: classes, optClasses,
    l2UniformPrimitiveClasses: classes,
    slackHistogram: slackHist, minSlack,
    slack4Cases: slack4,
    slackDHistogram: slackDHist, minSlackD,
    strengthenedLemmaOptimal: optClasses === optGE4,
    minus3EstablishedFor: 'all odd q0 in 3..99 (upper bound first(2q0) <= first(q0)-3)',
    witnesses, allPass: true
  };
  fs.mkdirSync(OUT, { recursive: true });
  fs.writeFileSync(path.join(OUT, 'outputs-census-witness-slack.json'), JSON.stringify(result, null, 1));
  console.log(JSON.stringify({ classes, optClasses, minSlack, minSlackD, slack4: slack4.length, strengthenedLemmaOptimal: optClasses === optGE4 }));
}
main();
