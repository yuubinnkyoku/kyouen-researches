'use strict';
// W(3,q) symplectic GQ blocking-set study — combined kit (model A/B, exact DFS, SA, LNS, structure).
// Usage: node w37kit.js <mode> [args...]
//   models / exact <q> <K> / w5check / sa <q> <k> <seed> <ms> / lns <q> <seed> <ms> <rMin> <rMax> <ckpt>
//   plane <q> / verifyset <q> <json-set> / structure <q> <json-set>
const fs = require('fs');
function makeField(q) {
  const inv = new Int32Array(q);
  for (let i = 1; i < q; i++) for (let j = 1; j < q; j++) if ((i * j) % q === 1) { inv[i] = j; break; }
  return { q, mul: (a, b) => (a * b) % q, add: (a, b) => (a + b) % q, sub: (a, b) => (a - b + q) % q, inv: (a) => inv[a], neg: (a) => (a === 0 ? 0 : q - a) };
}
function fA(F, u, v) {
  return F.add(F.sub(F.mul(u[0], v[1]), F.mul(u[1], v[0])), F.sub(F.mul(u[2], v[3]), F.mul(u[3], v[2])));
}
const AB = [[1, 1, 0, 0], [0, 1, 1, 0], [0, 0, 1, 1], [1, 0, 0, 2]];
function fB_q7(F, u, v) {
  const au = [0, 0, 0, 0], av = [0, 0, 0, 0];
  for (let i = 0; i < 4; i++) { let s1 = 0, s2 = 0; for (let j = 0; j < 4; j++) { s1 = F.add(s1, F.mul(AB[i][j], u[j])); s2 = F.add(s2, F.mul(AB[i][j], v[j])); } au[i] = s1; av[i] = s2; }
  return fA(F, au, av);
}
function buildPoints(F, last) {
  const q = F.q, pts = [], seen = new Set();
  for (let a = 0; a < q; a++) for (let b = 0; b < q; b++) for (let c = 0; c < q; c++) for (let d = 0; d < q; d++) {
    if (!a && !b && !c && !d) continue;
    const v = [a, b, c, d];
    let lead = last ? 3 : 0;
    while (v[lead] === 0) lead += last ? -1 : 1;
    const s = F.inv(v[lead]);
    const key = v.map((x) => F.mul(x, s)).join(',');
    if (!seen.has(key)) { seen.add(key); pts.push(v.map((x) => F.mul(x, s))); }
  }
  return pts;
}
function buildModel(q, which) {
  const F = makeField(q);
  const form = which === 'B' ? fB_q7 : fA;
  const pts = buildPoints(F, which === 'B');
  const idx = new Map();
  pts.forEach((p, i) => idx.set(p.join(','), i));
  const canon = (w) => { let lead = 0; while (w[lead] === 0) lead++; const s = F.inv(w[lead]); return w.map((x) => F.mul(x, s)); };
  const canonB = (w) => { let lead = 3; while (w[lead] === 0) lead--; const s = F.inv(w[lead]); return w.map((x) => F.mul(x, s)); };
  const canonFn = which === 'B' ? canonB : canon;
  const lineSet = new Set(); const lines = [];
  for (let i = 0; i < pts.length; i++) for (let j = i + 1; j < pts.length; j++) {
    if (form(F, pts[i], pts[j]) !== 0) continue;
    const members = new Set();
    for (let a = 0; a < q; a++) for (let b = 0; b < q; b++) {
      if (!a && !b) continue;
      const w = [0, 0, 0, 0];
      for (let t = 0; t < 4; t++) w[t] = F.add(F.mul(a, pts[i][t]), F.mul(b, pts[j][t]));
      if (w.every((x) => x === 0)) continue;
      members.add(idx.get(canonFn(w).join(',')));
    }
    const u = [...members].sort((x, y) => x - y);
    const key = u.join(' ');
    if (!lineSet.has(key)) { lineSet.add(key); lines.push(u); }
  }
  return { F, q, which, pts, idx, lines };
}
function ptIdx(m, v) {
  let lead = 0; while (v[lead] === 0) lead++;
  const s = m.F.inv(v[lead]);
  return m.idx.get(v.map((x) => m.F.mul(x, s)).join(','));
}
function existsHitting(lines, n, K, budgetMs) {
  const L = lines.length;
  const cover = new Int32Array(L);
  const inSet = new Uint8Array(n);
  const ptLines = Array.from({ length: n }, () => []);
  lines.forEach((ln, li) => ln.forEach((p) => ptLines[p].push(li)));
  let nodes = 0, timedOut = false;
  const t0 = Date.now();
  function rec(count) {
    if (timedOut) return false;
    if (++nodes % 0x2000 === 0 && Date.now() - t0 > budgetMs) { timedOut = true; return false; }
    let bLi = -1, bLen = 1e9;
    for (let li = 0; li < L; li++) {
      if (cover[li] > 0) continue;
      let len = 0;
      for (const p of lines[li]) if (!inSet[p]) len++;
      if (len < bLen) { bLen = len; bLi = li; if (len === 0) break; }
    }
    if (bLi === -1) return true;
    if (bLen === 0) return false;
    if (count + 1 > K) return false;
    for (const p of lines[bLi]) {
      if (inSet[p]) continue;
      inSet[p] = 1; for (const li of ptLines[p]) cover[li]++;
      const r = rec(count + 1);
      if (r) return true;
      inSet[p] = 0; for (const li of ptLines[p]) cover[li]--;
    }
    return false;
  }
  const found = rec(0);
  const witness = [];
  for (let i = 0; i < n; i++) if (inSet[i]) witness.push(i);
  return { found, nodes, timedOut, witness: found ? witness : null };
}
function existsBlocking(m, K, budgetMs) { return existsHitting(m.lines, m.pts.length, K, budgetMs); }
function rng(seed) {
  let a = seed >>> 0;
  return function () {
    a |= 0; a = (a + 0x6D2B79F5) | 0;
    let t = Math.imul(a ^ (a >>> 15), 1 | a);
    t = (t + Math.imul(t ^ (t >>> 7), 61 | t)) ^ t;
    return ((t ^ (t >>> 14)) >>> 0) / 4294967296;
  };
}
function sa(m, k, seed, ms) {
  const n = m.pts.length, L = m.lines.length;
  const ptLines = Array.from({ length: n }, () => []);
  m.lines.forEach((ln, li) => ln.forEach((p) => ptLines[p].push(li)));
  const linePts = m.lines;
  const rand = rng(seed);
  const cover = new Int32Array(L);
  const inSet = new Uint8Array(n);
  const uncArr = new Int32Array(L), posInUnc = new Int32Array(L).fill(-1);
  let uncLen = 0, size = 0;
  const t0 = Date.now();
  function markUncov(li) { if (posInUnc[li] === -1) { posInUnc[li] = uncLen; uncArr[uncLen++] = li; } }
  function markCov(li) { const p = posInUnc[li]; if (p !== -1) { const last = uncArr[--uncLen]; uncArr[p] = last; posInUnc[last] = p; posInUnc[li] = -1; } }
  function add(p) { inSet[p] = 1; size++; for (const li of ptLines[p]) if (cover[li]++ === 0) markCov(li); }
  function rem(p) { inSet[p] = 0; size--; for (const li of ptLines[p]) if (--cover[li] === 0) markUncov(li); }
  for (let li = 0; li < L; li++) { posInUnc[li] = uncLen; uncArr[uncLen++] = li; }
  while (uncLen > 0) {
    let bestP = -1, bestGain = -1;
    const start = Math.floor(rand() * n);
    for (let c = 0; c < n; c++) { const p = (start + c) % n; if (inSet[p]) continue; let g = 0; for (const li of ptLines[p]) if (posInUnc[li] !== -1) g++; if (g > bestGain || (g === bestGain && rand() < 0.25)) { bestGain = g; bestP = p; } }
    add(bestP);
  }
  let changed = true;
  while (changed) {
    changed = false;
    for (let p = 0; p < n && size > k; p++) { if (!inSet[p]) continue; rem(p); if (uncLen > 0) add(p); else changed = true; }
  }
  while (size > k) { let p; do { p = Math.floor(rand() * n); } while (!inSet[p]); rem(p); }
  while (size < k) { let p; do { p = Math.floor(rand() * n); } while (inSet[p]); add(p); }
  let bestUncovered = uncLen, bestSet = null, T = 2.0, iters = 0, accepts = 0;
  while (uncLen > 0 && Date.now() - t0 < ms) {
    iters++;
    if ((iters & 0xfff) === 0) T = Math.max(0.03, T * 0.99975);
    let p; do { p = Math.floor(rand() * n); } while (!inSet[p]);
    const before0 = uncLen;
    rem(p);
    let x;
    if (uncLen > 0 && rand() < 0.85) {
      const li = uncArr[Math.floor(rand() * uncLen)];
      const cands = linePts[li];
      x = cands[Math.floor(rand() * cands.length)];
      if (inSet[x]) x = -1;
    }
    if (x === -1 || x === undefined) { do { x = Math.floor(rand() * n); } while (inSet[x]); }
    add(x);
    const d = uncLen - before0;
    if (d <= 0 || rand() < Math.exp(-d / T)) {
      accepts++;
      if (uncLen < bestUncovered) { bestUncovered = uncLen; bestSet = []; for (let i = 0; i < n; i++) if (inSet[i]) bestSet.push(i); }
    } else { rem(x); add(p); }
  }
  if (uncLen === 0) { bestUncovered = 0; bestSet = []; for (let i = 0; i < n; i++) if (inSet[i]) bestSet.push(i); }
  return { k, bestUncovered, iters, accepts, bestSet, ms: Date.now() - t0 };
}
function lns(m, seed, ms, rMin, rMax, ckptPath) {
  const rand = rng(seed);
  const n = m.pts.length;
  const ptLines = Array.from({ length: n }, () => []);
  m.lines.forEach((ln, li) => ln.forEach((p) => ptLines[p].push(li)));
  const cover = new Int32Array(m.lines.length);
  const inSet = new Uint8Array(n);
  function add(p) { inSet[p] = 1; for (const li of ptLines[p]) cover[li]++; }
  function rem(p) { inSet[p] = 0; for (const li of ptLines[p]) cover[li]--; }
  function uncovered() { const r = []; for (let li = 0; li < cover.length; li++) if (cover[li] === 0) r.push(li); return r; }
  let best;
  if (ckptPath && fs.existsSync(ckptPath)) {
    try {
      const ck = JSON.parse(fs.readFileSync(ckptPath, 'utf8'));
      if (ck.best && ck.best.length) { best = ck.best; ck.best.forEach((p) => add(p)); if (uncovered().length !== 0) throw new Error('ckpt not blocking'); }
    } catch (e) { best = null; }
  }
  if (!best || uncovered().length !== 0) {
    cover.fill(0); inSet.fill(0);
    while (uncovered().length > 0) {
      let bestP = -1, bestGain = -1;
      const start = Math.floor(rand() * n);
      for (let c = 0; c < n; c++) { const p = (start + c) % n; if (inSet[p]) continue; let g = 0; for (const li of ptLines[p]) if (cover[li] === 0) g++; if (g > bestGain || (g === bestGain && rand() < 0.25)) { bestGain = g; bestP = p; } }
      add(bestP);
    }
    let changed = true;
    while (changed) { changed = false; for (let p = 0; p < n; p++) { if (!inSet[p]) continue; rem(p); if (uncovered().length > 0) add(p); else changed = true; } }
    best = []; for (let i = 0; i < n; i++) if (inSet[i]) best.push(i);
    if (ckptPath) fs.writeFileSync(ckptPath, JSON.stringify({ best }));
  }
  const t0 = Date.now();
  let iters = 0, shrinks = 0, repairFails = 0;
  while (Date.now() - t0 < ms) {
    iters++;
    const picks = [];
    const pickSet = new Set();
    const r = rMin + Math.floor(rand() * (rMax - rMin + 1));
    if (best.length <= r) continue;
    while (pickSet.size < r) { const p = best[Math.floor(rand() * best.length)]; if (!pickSet.has(p)) { pickSet.add(p); picks.push(p); } }
    for (const p of picks) rem(p);
    const U = uncovered().map((li) => m.lines[li]);
    if (U.length === 0) { for (const p of picks) add(p); continue; }
    const res = existsHitting(U, n, r - 1, 1500);
    if (res.found) {
      for (const h of res.witness) if (!inSet[h]) add(h);
      let ch2 = true;
      while (ch2) { ch2 = false; for (let p = 0; p < n; p++) { if (!inSet[p]) continue; rem(p); if (uncovered().length > 0) add(p); else ch2 = true; } }
      const sz = []; for (let i = 0; i < n; i++) if (inSet[i]) sz.push(i);
      if (sz.length < best.length) {
        best = sz; shrinks++;
        console.log(`[seed ${seed}] iter ${iters}: shrink to ${best.length}`);
        if (ckptPath) fs.writeFileSync(ckptPath, JSON.stringify({ best }));
      }
    } else { repairFails++; for (const p of picks) add(p); }
  }
  return { bestSize: best.length, iters, shrinks, repairFails, ms: Date.now() - t0, best };
}
function planesOf(m) {
  const F = m.F, q = F.q, planes = [], seen = new Set();
  for (let a = 0; a < q; a++) for (let b = 0; b < q; b++) for (let c = 0; c < q; c++) for (let d = 0; d < q; d++) {
    if (!a && !b && !c && !d) continue;
    const v = [a, b, c, d];
    let lead = 0; while (v[lead] === 0) lead++;
    const s = F.inv(v[lead]);
    const key = v.map((x) => F.mul(x, s)).join(',');
    if (seen.has(key)) continue;
    seen.add(key);
    const mem = [];
    m.pts.forEach((p, pi) => { let t = 0; for (let i = 0; i < 4; i++) t = F.add(t, F.mul(v[i], p[i])); if (t === 0) mem.push(pi); });
    planes.push({ fn: v, mem });
  }
  return planes;
}
function radicalOfPlane(F, fn) {
  const r = [fn[1], F.neg(fn[0]), fn[3], F.neg(fn[2])];
  let lead = 0; while (r[lead] === 0) lead++;
  const s = F.inv(r[lead]);
  return r.map((x) => F.mul(x, s));
}
const mode = process.argv[2];
if (mode === 'models') {
  const out = [];
  for (const q of [3, 5, 7]) {
    const m = buildModel(q, 'A');
    const deg = new Array(m.pts.length).fill(0);
    for (const L of m.lines) for (const p of L) deg[p]++;
    const coll = Array.from({ length: m.pts.length }, () => new Set());
    for (const L of m.lines) for (const a of L) for (const b of L) if (a !== b) coll[a].add(b);
    let srgOK = true;
    const step = q === 3 ? 1 : Math.floor(m.pts.length / 5);
    for (let i = 0; i < m.pts.length; i += step) {
      if (coll[i].size !== q * (q + 1)) { srgOK = false; break; }
      const it = coll[i].values(); const a = it.next().value;
      let lam = 0; for (const x of coll[a]) if (coll[i].has(x)) lam++;
      let mu = -1;
      for (let j = 0; j < m.pts.length; j++) { if (j === i || coll[i].has(j)) continue; let c = 0; for (const x of coll[j]) if (coll[i].has(x)) c++; mu = c; break; }
      if (lam !== q - 1 || mu !== q + 1) { srgOK = false; break; }
    }
    out.push({ q, which: 'A', pts: m.pts.length, lines: m.lines.length, ok: m.pts.length === (q + 1) * (q * q + 1) && m.lines.length === (q + 1) * (q * q + 1) && m.lines.every((L) => L.length === q + 1) && deg.every((d) => d === q + 1) && srgOK });
  }
  const mB = buildModel(7, 'B');
  const mA7 = buildModel(7, 'A');
  const degB = new Array(mB.pts.length).fill(0);
  for (const L of mB.lines) for (const p of L) degB[p]++;
  const map = mB.pts.map((u) => {
    const au = [0, 0, 0, 0];
    for (let i = 0; i < 4; i++) { let s = 0; for (let j = 0; j < 4; j++) s = mB.F.add(s, mB.F.mul(AB[i][j], u[j])); au[i] = s; }
    return ptIdx(mA7, au);
  });
  const setOfLines = new Set(mA7.lines.map((L) => L.join(' ')));
  let iso = true;
  for (const L of mB.lines) { const img = L.map((p) => map[p]).sort((a, b) => a - b).join(' '); if (!setOfLines.has(img)) { iso = false; break; } }
  out.push({ q: 7, which: 'B', pts: mB.pts.length, lines: mB.lines.length, ok: degB.every((d) => d === 8) && mB.lines.every((L) => L.length === 8) && iso });
  console.log(JSON.stringify(out));
} else if (mode === 'exact') {
  const q = +process.argv[3], K = +process.argv[4];
  const m = buildModel(q, 'A');
  const r = existsBlocking(m, K, +process.argv[5] || 120000);
  console.log(JSON.stringify({ q, K, found: r.found, nodes: r.nodes, timedOut: r.timedOut, witness: r.witness }));
} else if (mode === 'w5check') {
  const m = buildModel(5, 'A');
  const W = [1, 7, 14, 19, 20, 24, 35, 39, 44, 47, 49, 57, 62, 67, 69, 72, 73, 85, 90, 95, 99, 103, 108, 112, 113, 123, 125, 131, 141];
  const S = new Set(W);
  const hist = {}; let unc = 0;
  for (const L of m.lines) { const c = L.filter((p) => S.has(p)).length; if (!c) unc++; hist[c] = (hist[c] || 0) + 1; }
  console.log(JSON.stringify({ blocking: unc === 0, hist, size: W.length }));
} else if (mode === 'sa') {
  const q = +process.argv[3], k = +process.argv[4], seed = +process.argv[5], ms = +process.argv[6];
  const m = buildModel(q, 'A');
  const r = sa(m, k, seed, ms);
  console.log(JSON.stringify({ q, k, seed, bestUncovered: r.bestUncovered, iters: r.iters, ms: r.ms, set: r.bestSet }));
} else if (mode === 'lns') {
  const q = +process.argv[3], seed = +process.argv[4], ms = +process.argv[5], rMin = +process.argv[6], rMax = +process.argv[7];
  const ckpt = process.argv[8];
  const m = buildModel(q, 'A');
  const r = lns(m, seed, ms, rMin, rMax, ckpt);
  console.log('LNS-RESULT ' + JSON.stringify({ q, seed, rMin, rMax, bestSize: r.bestSize, iters: r.iters, shrinks: r.shrinks, repairFails: r.repairFails, ms: r.ms, best: r.best }));
} else if (mode === 'plane') {
  const q = +process.argv[3];
  const m = buildModel(q, 'A');
  const planes = planesOf(m);
  const pl = planes.find((p) => p.fn.join(',') === '1,0,0,0');
  const R = ptIdx(m, radicalOfPlane(m.F, [1, 0, 0, 0]));
  const B = pl.mem.filter((p) => p !== R);
  const S = new Set(B);
  const hist = {}; let unc = 0;
  for (const L of m.lines) { const c = L.filter((p) => S.has(p)).length; if (!c) unc++; hist[c] = (hist[c] || 0) + 1; }
  const res = { q, planeSize: pl.mem.length, radicalIdx: R, B: B.length, blocking: unc === 0, unc, hist };
  if (q === 7) {
    const mB = buildModel(7, 'B');
    const mA7 = buildModel(7, 'A');
    const map = mB.pts.map((u) => {
      const au = [0, 0, 0, 0];
      for (let i = 0; i < 4; i++) { let s = 0; for (let j = 0; j < 4; j++) s = mB.F.add(s, mB.F.mul(AB[i][j], u[j])); au[i] = s; }
      return ptIdx(mA7, au);
    });
    const rev = new Array(400).fill(-1);
    map.forEach((a, b) => { rev[a] = b; });
    const Sb = new Set(B.map((a) => rev[a]));
    let uncB = 0; const histB = {};
    for (const L of mB.lines) { const c = L.filter((p) => Sb.has(p)).length; if (!c) uncB++; histB[c] = (histB[c] || 0) + 1; }
    res.modelB = { unc: uncB, blocking: uncB === 0, hist: histB };
  }
  console.log(JSON.stringify(res));
} else if (mode === 'verifyset') {
  const q = +process.argv[3];
  const set = JSON.parse(process.argv[4]);
  const m = buildModel(q, 'A');
  const S = new Set(set);
  const hist = {}; let unc = 0;
  for (const L of m.lines) { const c = L.filter((p) => S.has(p)).length; if (!c) unc++; hist[c] = (hist[c] || 0) + 1; }
  const res = { q, size: set.length, blocking: unc === 0, unc, hist };
  if (q === 7) {
    const mB = buildModel(7, 'B');
    const mA7 = buildModel(7, 'A');
    const map = mB.pts.map((u) => {
      const au = [0, 0, 0, 0];
      for (let i = 0; i < 4; i++) { let s = 0; for (let j = 0; j < 4; j++) s = mB.F.add(s, mB.F.mul(AB[i][j], u[j])); au[i] = s; }
      return ptIdx(mA7, au);
    });
    const rev = new Array(400).fill(-1);
    map.forEach((a, b) => { rev[a] = b; });
    const Sb = new Set(set.map((a) => rev[a]));
    let uncB = 0; const histB = {};
    for (const L of mB.lines) { const c = L.filter((p) => Sb.has(p)).length; if (!c) uncB++; histB[c] = (histB[c] || 0) + 1; }
    res.modelB = { blocking: uncB === 0, unc: uncB, hist: histB };
  }
  console.log(JSON.stringify(res));
} else if (mode === 'structure') {
  const q = +process.argv[3];
  const set = JSON.parse(process.argv[4]);
  const m = buildModel(q, 'A');
  const S = new Set(set);
  const planes = planesOf(m);
  const stats = planes.map((pl) => ({ size: pl.mem.filter((p) => S.has(p)).length, rad: ptIdx(m, radicalOfPlane(m.F, pl.fn)) }));
  const hist = {}; let unc = 0;
  for (const L of m.lines) { const c = L.filter((p) => S.has(p)).length; if (!c) unc++; hist[c] = (hist[c] || 0) + 1; }
  const histPlane = {};
  for (const s of stats) histPlane[s.size] = (histPlane[s.size] || 0) + 1;
  console.log(JSON.stringify({ q, size: set.length, blocking: unc === 0, hist, planeSizeHist: histPlane, topPlanes: stats.slice().sort((a, b) => b.size - a.size).slice(0, 3).map((s) => s.size) }));
}
module.exports = { makeField, buildModel, existsHitting, existsBlocking, sa, lns, planesOf, radicalOfPlane, ptIdx, rng, fA };
