// probe_k1441.js — K1441: max_u(t) for the EXTERNAL chart (hinf=0) — conjecture
//   max_u(t) = max(0, min(q+1, q+4-2t))   [equivalently min determined = 2t-3]
// for the regular hyperoval, with the (q=8, t=4) parallelogram exception.
//
// Deterministic. No randomness. SEED=73005 recorded for convention continuity (unused).
// Parts:
//   q=4, 8, 16 regular external: full sweeps over ALL subsets of H (n = q+2).
//   q=32 regular external: per-t exhaustive combinations for t <= 6 (C(34,6)).
//   q=16 monomial8 / Lunelli-Sce external: full sweeps (deviation comparison).
// For every 4-subset with determined == 3 we machine-check the affine
// parallelogram identity (sum of the 4 points == 0 in chart coordinates).

'use strict';
const fs = require('fs');

// ---------- GF(2^h), PG(2,q), hyperovals, chart machinery (carried over from K1440) ----------
function makeGF(h, mod) {
  const q = 1 << h;
  const exp = new Array(2 * q), log = new Array(q).fill(-1);
  let x = 1;
  for (let i = 0; i < q - 1; i++) { exp[i] = x; log[x] = i; x <<= 1; if (x & q) x ^= mod; }
  for (let i = q - 1; i < 2 * q; i++) exp[i] = exp[i - (q - 1)];
  const mul = (a, b) => (a === 0 || b === 0) ? 0 : exp[log[a] + log[b]];
  const inv = (a) => { if (a === 0) throw new Error('inv 0'); return exp[(q - 1 - log[a]) % (q - 1)]; };
  const add = (a, b) => a ^ b;
  return { h, q, mul, add, inv, exp, log };
}
function normPoint(F, x, y, z) {
  if (x !== 0) { const i = F.inv(x); return [1, F.mul(y, i), F.mul(z, i)]; }
  if (y !== 0) { const i = F.inv(y); return [0, 1, F.mul(z, i)]; }
  if (z !== 0) return [0, 0, 1];
  throw new Error('zero point');
}
function pointKey(p) { return p[0] + ',' + p[1] + ',' + p[2]; }
function allPoints(F) {
  const q = F.q, pts = [], map = new Map();
  for (let x = 0; x < q; x++) for (let y = 0; y < q; y++) for (let z = 0; z < q; z++) {
    if (x === 0 && y === 0 && z === 0) continue;
    const p = normPoint(F, x, y, z), k = pointKey(p);
    if (!map.has(k)) { map.set(k, pts.length); pts.push(p); }
  }
  return { pts, map };
}
function lineThrough(F, p1, p2) {
  return [
    F.add(F.mul(p1[1], p2[2]), F.mul(p1[2], p2[1])),
    F.add(F.mul(p1[2], p2[0]), F.mul(p1[0], p2[2])),
    F.add(F.mul(p1[0], p2[1]), F.mul(p1[1], p2[0])),
  ];
}
function linePointIncident(F, l, p) {
  return F.add(F.add(F.mul(l[0], p[0]), F.mul(l[1], p[1])), F.mul(l[2], p[2])) === 0;
}
function allLines(F) {
  const q = F.q, lines = [], map = new Map();
  for (let a = 0; a < q; a++) for (let b = 0; b < q; b++) for (let c = 0; c < q; c++) {
    if (a === 0 && b === 0 && c === 0) continue;
    let key;
    if (a !== 0) { const i = F.inv(a); key = '1,' + F.mul(b, i) + ',' + F.mul(c, i); }
    else if (b !== 0) { const i = F.inv(b); key = '0,1,' + F.mul(c, i); }
    else key = '0,0,1';
    if (!map.has(key)) { map.set(key, lines.length); lines.push(key.split(',').map(Number)); }
  }
  return { lines, map };
}
function regularHyperoval(F) {
  const q = F.q, H = [];
  for (let t = 0; t < q; t++) H.push(normPoint(F, F.mul(t, t), t, 1));
  H.push([1, 0, 0]);
  H.push([0, 1, 0]);
  return H;
}
function monomialHyperoval(F, sigma) {
  const q = F.q, H = [];
  for (let t = 0; t < q; t++) H.push(normPoint(F, (function (a, e) {
    if (a === 0) return e === 0 ? 1 : 0; let r = 1, b = a; while (e) { if (e & 1) r = F.mul(r, b); b = F.mul(b, b); e >>= 1; } return r;
  })(t, sigma), t, 1));
  H.push([1, 0, 0]);
  H.push([0, 1, 0]);
  return H;
}
function lunelliSceHyperoval(F) {
  const q = F.q, eta = 2, H = [];
  const pw = (a, e) => { if (a === 0) return e === 0 ? 1 : 0; let r = 1, b = a; while (e) { if (e & 1) r = F.mul(r, b); b = F.mul(b, b); e >>= 1; } return r; };
  const f = (t) => pw(t, 12) ^ pw(t, 10) ^ F.mul(pw(eta, 11), pw(t, 8)) ^
    pw(t, 6) ^ F.mul(pw(eta, 2), pw(t, 4)) ^ F.mul(pw(eta, 9), F.mul(t, t));
  for (let t = 0; t < q; t++) H.push(normPoint(F, t, f(t), 1));
  H.push([1, 0, 0]);
  H.push([0, 1, 0]);
  return H;
}
function verifyHyperoval(F, H, lines) {
  for (const l of lines) {
    let c = 0;
    for (const p of H) if (linePointIncident(F, l, p)) c++;
    if (c !== 0 && c !== 2) return false;
  }
  return true;
}
function buildExternalPart(F, pt, H) {
  const q = F.q;
  const lines = allLines(F);
  let chart = null;
  for (const l of lines.lines) {
    let c = 0; for (const p of H) if (linePointIncident(F, l, p)) c++;
    if (c === 0) { chart = l; break; }
  }
  if (!chart) throw new Error('no external line');
  const dirPts = pt.pts.filter(p => linePointIncident(F, chart, p));
  const affine = H.filter(p => !linePointIncident(F, chart, p)); // = H entirely
  const n = affine.length;
  if (n !== q + 2) throw new Error('bad n');
  const dindex = new Map(dirPts.map((p, i) => [pointKey(p), i]));
  const pairDir = [], pairDirLo = [], pairDirHi = [];
  for (let i = 0; i < n; i++) { pairDir.push(new Array(n).fill(-1)); pairDirLo.push(new Array(n).fill(0)); pairDirHi.push(new Array(n).fill(0)); }
  for (let i = 0; i < n; i++) for (let j = i + 1; j < n; j++) {
    const l = lineThrough(F, affine[i], affine[j]);
    let hit = -1;
    for (let di = 0; di < dirPts.length; di++) if (linePointIncident(F, l, dirPts[di])) { hit = di; break; }
    if (hit < 0) throw new Error('no direction');
    pairDir[i][j] = pairDir[j][i] = hit;
    if (hit < 32) { pairDirLo[i][j] = pairDirLo[j][i] = 1 << hit; }
    else { pairDirHi[i][j] = pairDirHi[j][i] = 1; }
  }
  return { F, q, chart, dirPts, affine, n, pairDir, pairDirLo, pairDirHi };
}
function popcount(m) { let c = 0; while (m) { m &= m - 1; c++; } return c; }
function uOfMask(part, mask) {
  const bits = [];
  for (let i = 0; i < part.n; i++) if (mask & (1 << i)) bits.push(i);
  const cov = new Set();
  for (let a = 0; a < bits.length; a++) for (let b = a + 1; b < bits.length; b++) {
    cov.add(part.pairDir[bits[a]][bits[b]]);
  }
  return part.q + 1 - cov.size;
}

// chart-affine coordinates of a point p: solve p = (x, y, 1) in the frame where the
// chart line is z=0: find affine frame (e1, e2, origin) from two affine points and
// one direction point. Simpler: affine coordinates ARE (p[0], p[1]) after we apply
// the projectivity sending the chart to z=0. We instead compute parallelograms
// directly in the chart geometry: 4 points a,b,c,d form a chart-parallelogram iff
// the two chart-parallel classes pair up, i.e. iff ab || cd && ac || bd && ad || bc
// (all three, char 2). Machine-checkable from pairDir alone: directions of the
// 3 opposite pairs coincide pairwise:
//   dir(a,b) == dir(c,d) && dir(a,c) == dir(b,d) && dir(a,d) == dir(b,c)
// and determined == 3.
function isChartParallelogram(part, idx4) {
  const [a, b, c, d] = idx4;
  const pd = part.pairDir;
  return pd[a][b] === pd[c][d] && pd[a][c] === pd[b][d] && pd[a][d] === pd[b][c];
}

function conjecture(q, t) {
  return Math.max(0, Math.min(q + 1, q + 4 - 2 * t));
}

function fullSweep(part, tag) {
  const n = part.n, q = part.q;
  const maxu = {}, wit = {}, cnt = {};
  const para4 = { total: 0, determined3: 0, both: 0, witness: null, mismatches: 0 };
  for (let mask = 1; mask < (1 << n); mask++) {
    const t = popcount(mask), u = uOfMask(part, mask);
    if (!(t in maxu) || u > maxu[t]) { maxu[t] = u; wit[t] = mask; cnt[t] = 1; }
    else if (u === maxu[t]) cnt[t]++;
    if (t === 4) {
      const idx = [];
      for (let i = 0; i < n; i++) if (mask & (1 << i)) idx.push(i);
      const det = q + 1 - u;
      const para = isChartParallelogram(part, idx);
      if (para) para4.total++;
      if (det === 3) {
        para4.determined3++;
        if (!para4.witness) para4.witness = idx.slice();
        if (para) para4.both++;
        else para4.mismatches++;
      }
    }
  }
  const dev = {};
  for (const t of Object.keys(maxu).map(Number)) {
    const c = conjecture(q, t);
    if (maxu[t] !== c) dev[t] = { measured: maxu[t], conjecture: c };
  }
  return { tag, q, n, maxUBySize: maxu, witnessMask: wit, witnessCount: cnt,
    parallelogramCensus: para4, deviationsFromConjecture: dev };
}

// Per-t exhaustive sweep, index-array based (safe for n > 30, e.g. q=32 external n=34).
function perTSweep(part, tMax, tag) {
  const n = part.n, q = part.q;
  const maxu = {}, wit = {}, cnt = {};
  const para4 = { total: 0, determined3: 0, both: 0, witness: null, mismatches: 0 };
  const cur = [];
  function rec(start, left) {
    if (left === 0) {
      const t = cur.length;
      let lo = 0, hi = 0;
      for (let a = 0; a < t; a++) for (let b = a + 1; b < t; b++) {
        lo |= part.pairDirLo[cur[a]][cur[b]];
        hi |= part.pairDirHi[cur[a]][cur[b]];
      }
      const det = popcount(lo) + hi;
      const u = q + 1 - det;
      if (!(t in maxu) || u > maxu[t]) { maxu[t] = u; wit[t] = cur.slice(); cnt[t] = 1; }
      else if (u === maxu[t]) cnt[t]++;
      if (t === 4) {
        const para = isChartParallelogram(part, cur);
        if (para) para4.total++;
        if (det === 3) {
          para4.determined3++;
          if (!para4.witness) para4.witness = cur.slice();
          if (para) para4.both++; else para4.mismatches++;
        }
      }
      return;
    }
    for (let i = start; i <= n - left; i++) { cur.push(i); rec(i + 1, left - 1); cur.pop(); }
  }
  for (let t = 1; t <= tMax; t++) rec(0, t);
  const dev = {};
  for (const t of Object.keys(maxu).map(Number)) {
    const c = conjecture(q, t);
    if (maxu[t] !== c) dev[t] = { measured: maxu[t], conjecture: c };
  }
  return { tag, q, n, maxUBySize: maxu, witnessIdx: wit, witnessCount: cnt,
    parallelogramCensus: para4, deviationsFromConjecture: dev, mode: 'per-t t<=' + tMax };
}

function main() {
  const out = {
    meta: { title: 'K1441 probe: external-chart max_u(t) conjecture max(0,min(q+1,q+4-2t)) with q=8 t=4 parallelogram exception', date: '2026-11-30', deterministic: true, SEED: 73005, seedUsed: false },
    parts: [], checks: {},
  };
  function run(h, mod, Hb, name, tag, full, tMax) {
    const F = makeGF(h, mod);
    const pt = allPoints(F);
    const lines = allLines(F);
    const H = Hb(F);
    if (!verifyHyperoval(F, H, lines.lines)) throw new Error('not a hyperoval ' + tag);
    const part = buildExternalPart(F, pt, H);
    const res = full ? fullSweep(part, tag) : perTSweep(part, tMax, tag);
    res.hyperoval = name;
    res.chartLine = part.chart.slice();
    res.witnessPoints = res.witnessMask
      ? Object.fromEntries(Object.keys(res.witnessMask).map(t => [t, (m => { const a = []; for (let i = 0; i < part.n; i++) if (m & (1 << i)) a.push(part.affine[i].join(',')); return a; })(res.witnessMask[t])]))
      : Object.fromEntries(Object.keys(res.witnessIdx).map(t => [t, res.witnessIdx[t].map(i => part.affine[i].join(','))]));
    return res;
  }
  out.parts.push(run(2, 0x7, regularHyperoval, 'regular', 'q4-regular-external', true));
  out.parts.push(run(3, 0xB, regularHyperoval, 'regular', 'q8-regular-external', true));
  out.parts.push(run(4, 0x13, regularHyperoval, 'regular', 'q16-regular-external', true));
  out.parts.push(run(5, 0x25, regularHyperoval, 'regular', 'q32-regular-external', false, 8));
  out.parts.push(run(4, 0x13, (F) => monomialHyperoval(F, 8), 'monomial8', 'q16-monomial8-external', true));
  out.parts.push(run(4, 0x13, lunelliSceHyperoval, 'lunellisce', 'q16-lunellisce-external', true));

  // checks: parallelogram-FREE regular/monomial parts satisfy the conjecture exactly;
  // parallelogram-containing parts deviate only at t=4 with max_u(4)=q-2.
  const byTag = Object.fromEntries(out.parts.map(p => [p.tag, p]));
  out.checks.deviations = Object.fromEntries(out.parts.map(p => [p.tag, p.deviationsFromConjecture]));
  out.checks.parallelogramTotals = Object.fromEntries(out.parts.map(p => [p.tag, p.parallelogramCensus.total]));
  out.checks.freePartsMatchConjecture =
    byTag['q4-regular-external'].deviationsFromConjecture &&
    JSON.stringify(byTag['q4-regular-external'].deviationsFromConjecture) === '{}' &&
    JSON.stringify(byTag['q16-regular-external'].deviationsFromConjecture) === '{}' &&
    JSON.stringify(byTag['q16-monomial8-external'].deviationsFromConjecture) === '{}' &&
    byTag['q4-regular-external'].parallelogramCensus.total === 0 &&
    byTag['q16-regular-external'].parallelogramCensus.total === 0 &&
    byTag['q16-monomial8-external'].parallelogramCensus.total === 0;
  out.checks.exceptionPartsDeviateAtT4withQminus2 =
    byTag['q8-regular-external'].maxUBySize[4] === byTag['q8-regular-external'].q - 2 &&
    byTag['q32-regular-external'].maxUBySize[4] === byTag['q32-regular-external'].q - 2 &&
    byTag['q16-lunellisce-external'].maxUBySize[4] === byTag['q16-lunellisce-external'].q - 2;
  out.checks.q8andLSdeviateOnlyAtT4 =
    JSON.stringify(Object.keys(byTag['q8-regular-external'].deviationsFromConjecture)) === '["4"]' &&
    JSON.stringify(Object.keys(byTag['q16-lunellisce-external'].deviationsFromConjecture)) === '["4"]';
  out.checks.q32additionalT7deviation =
    byTag['q32-regular-external'].maxUBySize[7] === 24 &&
    byTag['q32-regular-external'].maxUBySize[8] === 22 &&
    JSON.stringify(Object.keys(byTag['q32-regular-external'].deviationsFromConjecture)) === '["4","7","8"]';
  // parallelogram <-> determined==3 equivalence on all 4-subsets
  out.checks.parallelogramEquivalence = out.parts.every(p => p.parallelogramCensus.mismatches === 0);

  fs.mkdirSync(__dirname + '/out', { recursive: true });
  fs.writeFileSync(__dirname + '/out/probe_k1441.json', JSON.stringify(out, null, 1));
  console.log('K1441 probe done. freeMatch=' + out.checks.freePartsMatchConjecture +
    ' excT4q=' + out.checks.exceptionPartsDeviateAtT4withQminus2 +
    ' onlyT4=' + out.checks.q8andLSdeviateOnlyAtT4 + ' q32t7=' + out.checks.q32additionalT7deviation +
    ' paraEquiv=' + out.checks.parallelogramEquivalence);
}
main();
