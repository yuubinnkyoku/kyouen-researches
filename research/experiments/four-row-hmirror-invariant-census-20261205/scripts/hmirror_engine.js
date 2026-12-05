// hmirror_engine.js — H-invariant (horizontal-mirror-fixed) maximal-safe
// census on the 4 x m board for q = 6 and q = 7.
//
// H = horizontal mirror (x, y) -> (x, 3 - y).  An H-fixed stone set is
// exactly a pair of column subsets (A, B):
//     rows 0,3 = A,  rows 1,2 = B,   Sigma = 2 * (|A| + |B|)  (always even).
// Safety (q-levels, same as the published search_mu{4,6,7}* lineage):
//   * row cap q-1 (q horizontal collinear stones are the only line win:
//     a non-horizontal line meets 4 horizontal rows in <= 4 < q points),
//   * every catalog circle (>= q board points, Euclidean circles only)
//     holds <= q-1 stones.
// Maximality (published E-characterization, proved in the lineage):
//   maximal safe <=> safe + every empty cell is row-blocked (its row has
//   exactly q-1 stones) or circle-blocked (a catalog circle through the
//   cell holds exactly q-1 stones).
//
// Circle generation is VERBATIM from the published engines
// (search_mu6_census.js, git blob e6dbad579dbcc9ed3c9ddbcbc1e07930f725ea94,
// and its q=7 counterpart search_mu7_census.js): the algebraic key method
// over row pairs, threshold >= q board points.
//
// Modes:
//   calib / hfull <q> <m> [env A_FROM A_TO EXAMPLES=0] / hslow <q> <m> /
//   classify <q> <m> <Ahex> <Bhex> / classifybatch <q> <m> <in> <out> /
//   vr <q> <m> / control
'use strict';
function gcd2(a, b) { a = Math.abs(a); b = Math.abs(b); while (b) { const t = a % b; a = b; b = t; } return a; }
function generateCircles(width, thr) {
  const products = Array.from({ length: 2 * width - 1 }, () => []);
  for (let a = 0; a < width; a++) for (let b = a + 1; b < width; b++) products[a + b].push(a * b);
  const keys = new Set();
  const keyStr = (k) => k.join(',');
  for (let i = 0; i < 4; i++) for (let j = i + 1; j < 4; j++) {
    const h = j - i;
    for (let s = 0; s < 2 * width - 1; s++) {
      for (const pa of products[s]) for (const pb of products[s]) {
        const c = pb - pa - h * (i + j);
        const d = h * pa - h * i * i - c * i;
        const key = [h, -s * h, c, d];
        let g = 0;
        for (const v of key) g = gcd2(g, v);
        for (let idx = 0; idx < 4; idx++) key[idx] = Math.trunc(key[idx] / g);
        keys.add(keyStr(key));
      }
    }
  }
  const out = [];
  for (const ks of keys) {
    const [a, b, c, d] = ks.split(',').map(Number);
    let mask = 0n;
    const points = [];
    for (let y = 0; y < 4; y++) {
      const disc = b * b - 4 * a * (a * y * y + c * y + d);
      if (disc < 0) continue;
      let root = Math.floor(Math.sqrt(disc));
      while ((root + 1) * (root + 1) <= disc) root++;
      while (root * root > disc) root--;
      if (root * root !== disc) continue;
      for (const sign of [-1, 1]) {
        const numerator = -b + sign * root;
        if (numerator % (2 * a) !== 0) continue;
        const x = numerator / (2 * a);
        if (x < 0 || x >= width) continue;
        const k = y * width + x;
        if (((mask >> BigInt(k)) & 1n) === 0n) { mask |= 1n << BigInt(k); points.push(k); }
      }
    }
    if (points.length >= thr) out.push({ mask, points });
  }
  return out;
}
const POP16 = new Uint8Array(1 << 16);
for (let i = 1; i < (1 << 16); i++) POP16[i] = POP16[i >> 1] + (i & 1);
function pc(x) { return POP16[x]; }
function buildCatalog(q, m) {
  const circles = generateCircles(m, q);
  const NC = circles.length;
  const r = [0, 1, 2, 3].map(() => new Int32Array(NC));
  for (let id = 0; id < NC; id++)
    for (const k of circles[id].points) r[(k / m) | 0][id] |= 1 << (k % m);
  return { circles, NC, r, cap: q - 1, m, q };
}
function classifyPair(cat, A, B) {
  const { NC, r, cap, m } = cat;
  const full = (1 << m) - 1;
  if (pc(A) > cap || pc(B) > cap) return { error: 'row cap exceeded' };
  let safe = true, fm0 = 0, fm1 = 0;
  const perCircle = [];
  for (let id = 0; id < NC; id++) {
    const st = pc(A & r[0][id]) + pc(A & r[3][id]) + pc(B & r[1][id]) + pc(B & r[2][id]);
    perCircle.push(st);
    if (st > cap) { safe = false; }
    if (st === cap) { fm0 |= r[0][id]; fm1 |= r[1][id]; }
  }
  const rowBlock0 = pc(A) === cap, rowBlock1 = pc(B) === cap;
  const add0 = rowBlock0 ? [] : [...Array(m)].map((_, x) => x).filter(x => !((A >> x) & 1) && !((fm0 >> x) & 1));
  const add1 = rowBlock1 ? [] : [...Array(m)].map((_, x) => x).filter(x => !((B >> x) & 1) && !((fm1 >> x) & 1));
  return { A: A.toString(16), B: B.toString(16), safe, maximal: safe && add0.length === 0 && add1.length === 0, add0, add1, stones: perCircle };
}
function classifyGeneral(cat, rows) {
  const { cap, m, NC, r } = cat;
  const full = (1 << m) - 1;
  let safe = true;
  const cov = [0, 0, 0, 0];
  for (let id = 0; id < NC; id++) {
    let st = 0;
    for (let y = 0; y < 4; y++) st += pc(rows[y] & r[y][id]);
    if (st > cap) { safe = false; break; }
    if (st === cap) for (let y = 0; y < 4; y++) cov[y] |= r[y][id];
  }
  if (!safe) return { safe: false, maximal: false };
  for (let y = 0; y < 4; y++) {
    if (pc(rows[y]) === cap) continue;
    if (((cov[y] | rows[y]) & full) !== full) return { safe: true, maximal: false };
  }
  return { safe: true, maximal: true };
}
function subsetList(m, maxK) {
  const out = [];
  const rec = (start, rem, cur) => { if (rem === 0) { out.push(cur); return; } for (let x = start; x <= m - rem; x++) rec(x + 1, rem - 1, cur | (1 << x)); };
  for (let k = 0; k <= maxK; k++) rec(0, k, 0);
  return out;
}
function hfull(cat, opts) {
  const { m, cap, NC, r } = cat;
  const full = (1 << m) - 1;
  const subs = subsetList(m, cap);
  const NS = subs.length;
  const aArr = new Int32Array(NS * NC);
  const bArr = new Int32Array(NS * NC);
  for (let i = 0; i < NS; i++) {
    for (let id = 0; id < NC; id++) {
      aArr[i * NC + id] = pc(subs[i] & r[0][id]) + pc(subs[i] & r[3][id]);
      bArr[i * NC + id] = pc(subs[i] & r[1][id]) + pc(subs[i] & r[2][id]);
    }
  }
  const popc = new Int32Array(NS);
  for (let i = 0; i < NS; i++) popc[i] = pc(subs[i]);
  const levels = {};
  const lvl = (s) => {
    const k = String(2 * s);
    if (!levels[k]) levels[k] = { sigma: 2 * s, safe: 0, maximal: 0, minAdd: null, minAddSeen: false, examples: [] };
    return levels[k];
  };
  const aFrom = opts.aFrom || 0, aTo = Math.min(opts.aTo == null ? NS : opts.aTo, NS);
  let pairs = 0, safeTotal = 0, maximalTotal = 0;
  for (let i = aFrom; i < aTo; i++) {
    const A = subs[i], aOff = i * NC, aPop = popc[i];
    for (let j = 0; j < NS; j++) {
      const B = subs[j], bOff = j * NC, bPop = popc[j];
      pairs++;
      let fm0 = 0, fm1 = 0, safe = true;
      for (let id = 0; id < NC; id++) {
        const st = aArr[aOff + id] + bArr[bOff + id];
        if (st > cap) { safe = false; break; }
        if (st === cap) { fm0 |= r[0][id]; fm1 |= r[1][id]; }
      }
      if (!safe) continue;
      safeTotal++;
      const L = lvl(aPop + bPop);
      L.safe++;
      const rowBlock0 = aPop === cap, rowBlock1 = bPop === cap;
      const add0 = rowBlock0 ? 0 : pc(~A & ~fm0 & full);
      const add1 = rowBlock1 ? 0 : pc(~B & ~fm1 & full);
      const add = add0 + add1;
      if (!L.minAddSeen || add < L.minAdd) { L.minAdd = add; L.minAddSeen = true; if (opts.examples) L.examples = []; }
      if (opts.examples && add === L.minAdd && L.examples.length < 5)
        L.examples.push({ A: A.toString(16), B: B.toString(16), add0, add1 });
      if (add === 0) { L.maximal++; maximalTotal++; }
    }
  }
  const levelsOut = {};
  for (const k of Object.keys(levels)) {
    const L = levels[k];
    levelsOut[k] = { sigma: L.sigma, safe: L.safe, maximal: L.maximal, minAdd: L.minAddSeen ? L.minAdd : null, examples: L.examples };
  }
  return { pairs, safeTotal, maximalTotal, levels: levelsOut, aFrom, aTo, NS };
}
function hslow(cat) {
  const { circles, NC, r, cap, m } = cat;
  const full = (1 << m) - 1;
  const subs = subsetList(m, cap);
  const levels = {};
  const lvl = (s) => {
    const k = String(2 * s);
    if (!levels[k]) levels[k] = { sigma: 2 * s, safe: 0, maximal: 0 };
    return levels[k];
  };
  let pairs = 0;
  for (const A of subs) for (const B of subs) {
    pairs++;
    let fm0 = 0, fm1 = 0, safe = true;
    for (let id = 0; id < NC; id++) {
      let st = 0;
      for (const k of circles[id].points) {
        const y = (k / m) | 0;
        const x = 1 << (k % m);
        if (y === 0 || y === 3) { if (A & x) st++; }
        else if (B & x) st++;
      }
      if (st > cap) safe = false; // deliberate: no break
      if (st === cap) {
        for (const k of circles[id].points) {
          const y = (k / m) | 0;
          const x = 1 << (k % m);
          if (y === 0) fm0 |= x; else if (y === 1) fm1 |= x;
        }
      }
    }
    if (!safe) continue;
    const L = lvl(pc(A) + pc(B));
    L.safe++;
    const rowBlock0 = pc(A) === cap, rowBlock1 = pc(B) === cap;
    const add0 = rowBlock0 ? 0 : pc(~A & ~fm0 & full);
    const add1 = rowBlock1 ? 0 : pc(~B & ~fm1 & full);
    if (add0 + add1 === 0) L.maximal++;
  }
  return { pairs, levels };
}
function vrCensus(cat) {
  const { m, cap, NC, r } = cat;
  const full = (1 << m) - 1;
  const V = (mask) => { let v = 0; for (let x = 0; x < m; x++) if (mask & (1 << x)) v |= 1 << (m - 1 - x); return v; };
  const t0 = Date.now();
  const subs = subsetList(m, cap);
  const NS = subs.length;
  const c0Arr = new Int32Array(NS * NC), c1Arr = new Int32Array(NS * NC);
  for (let i = 0; i < NS; i++) {
    const Vm = V(subs[i]);
    for (let id = 0; id < NC; id++) {
      c0Arr[i * NC + id] = pc(subs[i] & r[0][id]) + pc(Vm & r[3][id]);
      c1Arr[i * NC + id] = pc(subs[i] & r[1][id]) + pc(Vm & r[2][id]);
    }
  }
  const r180Levels = {};
  let r180pairs = 0;
  for (let i = 0; i < NS; i++) {
    const r0 = subs[i], Vr0 = V(r0), p0 = pc(r0);
    for (let j = 0; j < NS; j++) {
      const r1 = subs[j], p1 = pc(r1);
      r180pairs++;
      let fm0 = 0, fm1 = 0, fm2 = 0, fm3 = 0, safe = true;
      for (let id = 0; id < NC; id++) {
        const st = c0Arr[i * NC + id] + c1Arr[j * NC + id];
        if (st > cap) { safe = false; break; }
        if (st === cap) { fm0 |= r[0][id]; fm1 |= r[1][id]; fm2 |= r[2][id]; fm3 |= r[3][id]; }
      }
      if (!safe) continue;
      const rows = [r0, r1, V(r1), Vr0];
      let maximal = true;
      for (let y = 0; y < 4 && maximal; y++) {
        if (pc(rows[y]) === cap) continue;
        const fm = [fm0, fm1, fm2, fm3];
        if (((fm[y] | rows[y]) & full) !== full) maximal = false;
      }
      const s = String(2 * (p0 + p1));
      if (!r180Levels[s]) r180Levels[s] = { sigma: 2 * (p0 + p1), safe: 0, maximal: 0 };
      r180Levels[s].safe++;
      if (maximal) r180Levels[s].maximal++;
    }
  }
  const half = Math.ceil(m / 2);
  const pal = [];
  for (let b = 0; b < (1 << half); b++) {
    let v = 0;
    for (let x = 0; x < half; x++) if (b & (1 << x)) { v |= 1 << x; v |= 1 << (m - 1 - x); }
    if (pc(v) <= cap) pal.push(v);
  }
  const NP = pal.length;
  const palC = [];
  for (let y = 0; y < 4; y++) {
    const arr = new Int32Array(NP * NC);
    for (let p = 0; p < NP; p++) for (let id = 0; id < NC; id++) arr[p * NC + id] = pc(pal[p] & r[y][id]);
    palC.push(arr);
  }
  const vLevels = {};
  let vpairs = 0;
  const cnt = new Int32Array(NC);
  const dfsRows = (y, placed) => {
    if (y === 4) {
      let fm0 = 0, fm1 = 0, fm2 = 0, fm3 = 0;
      for (let id = 0; id < NC; id++) if (cnt[id] === cap) { fm0 |= r[0][id]; fm1 |= r[1][id]; fm2 |= r[2][id]; fm3 |= r[3][id]; }
      let maximal = true, sigma = 0;
      for (let yy = 0; yy < 4; yy++) {
        const p = pc(placed[yy]);
        sigma += p;
        if (p === cap) continue;
        const fm = [fm0, fm1, fm2, fm3];
        if (((fm[yy] | placed[yy]) & full) !== full) { maximal = false; break; }
      }
      const s = String(sigma);
      if (!vLevels[s]) vLevels[s] = { sigma, safe: 0, maximal: 0 };
      vLevels[s].safe++;
      if (maximal) vLevels[s].maximal++;
      return;
    }
    for (let p = 0; p < NP; p++) {
      let ok = true;
      for (let id = 0; id < NC; id++) {
        const c = cnt[id] + palC[y][p * NC + id];
        if (c > cap) { ok = false; break; }
      }
      if (!ok) continue;
      for (let id = 0; id < NC; id++) cnt[id] += palC[y][p * NC + id];
      placed[y] = pal[p];
      vpairs++;
      dfsRows(y + 1, placed);
      for (let id = 0; id < NC; id++) cnt[id] -= palC[y][p * NC + id];
    }
  };
  dfsRows(0, [0, 0, 0, 0]);
  return { r180: { pairs: r180pairs, levels: r180Levels }, v: { pairs: vpairs, levels: vLevels }, ms: Date.now() - t0 };
}
function catalogMeta(cat) {
  const { circles, NC, r } = cat;
  let hInv = 0;
  const byPoints = {}, rowPatterns = {};
  for (let id = 0; id < NC; id++) {
    const np = String(circles[id].points.length);
    byPoints[np] = (byPoints[np] || 0) + 1;
    const pat = [0, 1, 2, 3].map(y => pc(r[y][id])).join(',');
    rowPatterns[pat] = (rowPatterns[pat] || 0) + 1;
    if (r[0][id] === r[3][id] && r[1][id] === r[2][id]) hInv++;
  }
  return { NC, hInvCircles: hInv, byPoints, rowPatterns };
}
function calib() {
  const expect6 = { 6: 17, 7: 24, 8: 35, 9: 46, 10: 61, 11: 76, 12: 95, 13: 114, 14: 137, 15: 162, 16: 191 };
  const catalogs = [];
  let ok = true;
  for (let m = 6; m <= 16; m++) {
    const cat = buildCatalog(6, m);
    const good = cat.NC === expect6[m];
    ok = ok && good;
    catalogs.push({ q: 6, m, NC: cat.NC, expect: expect6[m], ok: good, meta: catalogMeta(cat) });
  }
  for (let m = 7; m <= 16; m++) {
    const cat = buildCatalog(7, m);
    const good = cat.NC === m - 3;
    ok = ok && good;
    catalogs.push({ q: 7, m, NC: cat.NC, expect: m - 3, ok: good, meta: catalogMeta(cat) });
  }
  return { calib: ok ? 'PASS' : 'FAIL', catalogs };
}
const mode = process.argv[2];
if (mode === 'calib') {
  const out = calib();
  console.log(JSON.stringify(out));
  process.exit(out.calib === 'PASS' ? 0 : 1);
}
if (mode === 'hfull') {
  const q = parseInt(process.argv[3]), m = parseInt(process.argv[4]);
  const cat = buildCatalog(q, m);
  const opts = {
    aFrom: parseInt(process.env.A_FROM || '0'),
    aTo: process.env.A_TO == null ? null : parseInt(process.env.A_TO),
    examples: process.env.EXAMPLES !== '0'
  };
  const t0 = Date.now();
  const res = hfull(cat, opts);
  console.log(JSON.stringify({ q, m, NC: cat.NC, cap: cat.cap, ...res, ms: Date.now() - t0 }));
  process.exit(0);
}
if (mode === 'hslow') {
  const q = parseInt(process.argv[3]), m = parseInt(process.argv[4]);
  const cat = buildCatalog(q, m);
  const t0 = Date.now();
  const res = hslow(cat);
  console.log(JSON.stringify({ q, m, NC: cat.NC, cap: cat.cap, ...res, ms: Date.now() - t0 }));
  process.exit(0);
}
if (mode === 'classify') {
  const q = parseInt(process.argv[3]), m = parseInt(process.argv[4]);
  const cat = buildCatalog(q, m);
  console.log(JSON.stringify({ q, m, ...classifyPair(cat, parseInt(process.argv[5], 16), parseInt(process.argv[6], 16)) }));
  process.exit(0);
}
if (mode === 'classifybatch') {
  const q = parseInt(process.argv[3]), m = parseInt(process.argv[4]);
  const cat = buildCatalog(q, m);
  const lines = require('fs').readFileSync(process.argv[5], 'utf8').trim().split('\n').filter(Boolean);
  const out = [];
  for (const line of lines) {
    const o = JSON.parse(line);
    const c = classifyPair(cat, parseInt(o.A, 16), parseInt(o.B, 16));
    out.push(JSON.stringify({ A: o.A, B: o.B, safe: c.safe, maximal: c.maximal, add0: c.add0, add1: c.add1 }));
  }
  require('fs').writeFileSync(process.argv[6], out.join('\n') + '\n');
  console.log(JSON.stringify({ n: out.length }));
  process.exit(0);
}
if (mode === 'vr') {
  const q = parseInt(process.argv[3]), m = parseInt(process.argv[4]);
  const cat = buildCatalog(q, m);
  const res = vrCensus(cat);
  console.log(JSON.stringify({ q, m, NC: cat.NC, cap: cat.cap, ...res }));
  process.exit(0);
}
if (mode === 'control') {
  const cat = buildCatalog(7, 7);
  const out = { q7m7_wall_expect_maximal: classifyPair(cat, 0x77, 0x77) };
  out.q7m7_near_wall_not_maximal = classifyPair(cat, 0x6d, 0x6d);
  out.q7m7_small = classifyPair(cat, 0x08, 0x08);
  out.q7m7_tamper_unsafe = classifyPair(cat, 0x7f, 0x7f);
  console.log(JSON.stringify(out));
  process.exit(0);
}
console.error('unknown mode');
process.exit(2);
