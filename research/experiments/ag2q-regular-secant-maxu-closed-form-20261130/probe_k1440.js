// probe_k1440.js — K1440: closed form of max_u(t) for the regular-hyperoval secant chart
//
// Setting (identical to K1437/K1439): PG(2,q), q even, hyperoval H, chart ℓ∞,
// hinf = |H∩ℓ∞| ∈ {0,2}, S ⊆ H∖ℓ∞ with |S| = t, u(S) = #{d ∈ ℓ∞ : no secant of S
// passes through d}. This probe measures max_u(t) = max over |S|=t of u(S).
//
// T1 (reduction): for the regular hyperoval (conic ∪ nucleus) with secant chart
//   z=0 in the normal form H = {(t²,t,1)} ∪ {(1,0,0),(0,1,0)}, affine points are
//   parametrized by T = {t} ⊆ GF(q); determined directions = {1/(a+b) : a,b ∈ T,
//   a ≠ b} so u(S) = q+1 − |(T+T)∖{0}| = q+2 − |T+T|. Machine-checked per subset.
// T2 (min-sumset in F_2^h): min |T+T| over |T|=t is 2^⌈log2 t⌉ (Kneser induction,
//   see PROOF.md). Brute-force checked: h=2,3,4 exhaustive; h=5 for t ≤ 8.
// C1 (corollary): max_u(t) = q+2 − 2^⌈log2 t⌉ (regular secant chart, 1 ≤ t ≤ q).
//
// Fully deterministic. No randomness. SEED=73004 recorded for convention continuity (unused).

'use strict';
const fs = require('fs');

// ---------- GF(2^h) arithmetic (carried over from the published K1439 probe byte-for-byte) ----------
function makeGF(h, mod) {
  const q = 1 << h;
  const exp = new Array(2 * q), log = new Array(q).fill(-1);
  let x = 1;
  for (let i = 0; i < q - 1; i++) { exp[i] = x; log[x] = i; x <<= 1; if (x & q) x ^= mod; }
  for (let i = q - 1; i < 2 * q; i++) exp[i] = exp[i - (q - 1)];
  const mul = (a, b) => (a === 0 || b === 0) ? 0 : exp[log[a] + log[b]];
  const inv = (a) => { if (a === 0) throw new Error('inv 0'); return exp[(q - 1 - log[a]) % (q - 1)]; };
  const add = (a, b) => a ^ b;
  return { h, q, mul, add, inv, exp, log,
    pow: (a, e) => {
      if (a === 0) return e === 0 ? 1 : 0;
      let r = 1, base = a, ee = e;
      while (ee > 0) { if (ee & 1) r = mul(r, base); base = mul(base, base); ee >>= 1; }
      return r; } };
}

// ---------- PG(2,q) points / lines (carried over from the published K1439 probe) ----------
function normPoint(F, x, y, z) {
  const [a, b, c] = [x, y, z];
  if (a !== 0) { const i = F.inv(a); return [1, F.mul(b, i), F.mul(c, i)]; }
  if (b !== 0) { const i = F.inv(b); return [0, 1, F.mul(c, i)]; }
  if (c !== 0) return [0, 0, 1];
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
function normLineKey(F, l) {
  const [a, b, c] = l;
  if (a !== 0) { const i = F.inv(a); return '1,' + F.mul(b, i) + ',' + F.mul(c, i); }
  if (b !== 0) { const i = F.inv(b); return '0,1,' + F.mul(c, i); }
  return '0,0,1';
}
function allLines(F, pt) {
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

// ---------- hyperovals (carried over from the published K1439 probe) ----------
function regularHyperoval(F) {
  const q = F.q, H = [];
  for (let t = 0; t < q; t++) H.push(normPoint(F, F.mul(t, t), t, 1));
  H.push([1, 0, 0]);
  H.push([0, 1, 0]);
  return H;
}
function monomialHyperoval(F, sigma) {
  const q = F.q, H = [];
  for (let t = 0; t < q; t++) H.push(normPoint(F, F.pow(t, sigma), t, 1));
  H.push([1, 0, 0]);
  H.push([0, 1, 0]);
  return H;
}
function lunelliSceHyperoval(F) {
  const q = F.q, eta = 2, H = [];
  const f = (t) => F.pow(t, 12) ^ F.pow(t, 10) ^ F.mul(F.pow(eta, 11), F.pow(t, 8)) ^
    F.pow(t, 6) ^ F.mul(F.pow(eta, 2), F.pow(t, 4)) ^ F.mul(F.pow(eta, 9), F.mul(t, t));
  for (let t = 0; t < q; t++) H.push(normPoint(F, t, f(t), 1));
  H.push([1, 0, 0]);
  H.push([0, 1, 0]);
  return H;
}
function verifyHyperoval(F, H, lines) {
  const counts = [];
  for (const l of lines) {
    let c = 0;
    for (const p of H) if (linePointIncident(F, l, p)) c++;
    counts.push(c);
  }
  const bad = counts.filter(c => c !== 0 && c !== 2).length;
  return { ok: bad === 0, nLines: lines.length };
}

// ---------- chart + u(S) machinery (carried over, extended for max_u bookkeeping) ----------
function buildPart(F, pt, H, chartLine) {
  const q = F.q;
  const hinfPts = H.filter(p => linePointIncident(F, chartLine, p));
  const hinf = hinfPts.length;
  if (hinf !== 0 && hinf !== 2) throw new Error('bad hinf ' + hinf);
  const dirPts = pt.pts.filter(p => linePointIncident(F, chartLine, p));
  if (dirPts.length !== q + 1) throw new Error('bad #directions');
  const affine = H.filter(p => !linePointIncident(F, chartLine, p));
  const n = affine.length;
  if (n !== q + 2 - hinf) throw new Error('bad n');
  const pairDir = [];
  for (let i = 0; i < n; i++) { pairDir.push(new Array(n).fill(-1)); }
  for (let i = 0; i < n; i++) for (let j = i + 1; j < n; j++) {
    const l = lineThrough(F, affine[i], affine[j]);
    const isect = dirPts.findIndex(d => linePointIncident(F, l, d));
    if (isect < 0) throw new Error('parallel?');
    pairDir[i][j] = pairDir[j][i] = isect;
  }
  return { F, q, hinf, dirPts, affine, n, pairDir, chartLine };
}

function popcount(m) { let c = 0; while (m) { m &= m - 1; c++; } return c; }

// u(S) for a subset given as an array of affine indices (bitmask directions in two words).
function uOfMask(part, mask) {
  const { pairDir, n } = part;
  const bits = [];
  for (let i = 0; i < n; i++) if (mask & (1 << i)) bits.push(i);
  const covered = new Set();
  for (let a = 0; a < bits.length; a++) for (let b = a + 1; b < bits.length; b++) {
    covered.add(pairDir[bits[a]][bits[b]]);
  }
  return part.q + 1 - covered.size;
}

// u(S) for a subset given as an index array (used when n > 30).
function uOfIdx(part, idx) {
  const { pairDir } = part;
  const covered = new Set();
  for (let a = 0; a < idx.length; a++) for (let b = a + 1; b < idx.length; b++) {
    covered.add(pairDir[idx[a]][idx[b]]);
  }
  return part.q + 1 - covered.size;
}

// Full sweep over ALL nonempty subsets: per-t max_u, witnesses, and (for the
// regular secant chart) the per-subset T1 reduction check.
function sweepFull(part, opts) {
  const { n, q } = part;
  const maxu = {}, wit = {}, cnt = {}, hist = {};
  let reduction = null;
  if (opts && opts.checkReduction) reduction = { checked: 0, mismatches: 0 };
  for (let mask = 1; mask < (1 << n); mask++) {
    const t = popcount(mask), u = uOfMask(part, mask);
    const h = (hist[t] = hist[t] || {});
    h[u] = (h[u] || 0) + 1;
    if (!(t in maxu) || u > maxu[t]) { maxu[t] = u; wit[t] = mask; cnt[t] = 1; }
    else if (u === maxu[t]) cnt[t]++;
    if (reduction) {
      // T = set of y-coordinates of the affine points in S (parabola x = t² normal form:
      // affine points are (t², t, 1), parametrized by the SECOND coordinate).
      const T = [];
      for (let i = 0; i < n; i++) if (mask & (1 << i)) T.push(part.params[i]);
      const sumset = new Set();
      for (let a = 0; a < T.length; a++) for (let b = 0; b < T.length; b++) sumset.add(T[a] ^ T[b]);
      const uPred = q + 2 - sumset.size;
      reduction.checked++;
      if (uPred !== u) reduction.mismatches++;
    }
  }
  return { maxu, witnessMask: wit, witnessCount: cnt, hist, reduction };
}

// Per-t exhaustive max_u for large n (combinations), used for q=32 secant chart.
function sweepPerT(part, tMax) {
  const n = part.n;
  const idx = [];
  function rec(start, left, cur) {
    if (left === 0) { idx.push(cur.slice()); return; }
    for (let i = start; i <= n - left; i++) { cur.push(i); rec(i + 1, left - 1, cur); cur.pop(); }
  }
  const maxu = {}, wit = {}, cnt = {};
  for (let t = 1; t <= tMax; t++) {
    idx.length = 0;
    rec(0, t, []);
    let best = -1, w = null, c = 0;
    for (const s of idx) {
      const u = uOfIdx(part, s);
      if (u > best) { best = u; w = s.slice(); c = 1; }
      else if (u === best) c++;
    }
    maxu[t] = best; wit[t] = w; cnt[t] = c;
  }
  return { maxu, witnessIdx: wit, witnessCount: cnt, nCombinations: idx.length === 0 ? null : undefined };
}

// ---------- T2: minimum sumset size in F_2^h ----------
function minSumsetExhaustive(h) {
  // all T with 0 ∈ T (translation invariance of T+T), full range of t.
  const q = 1 << h;
  const best = {}; // t -> {min, witness}
  const others = q - 1;
  const total = 1 << others;
  const mark = new Uint8Array(q);
  for (let m = 0; m < total; m++) {
    const T = [0];
    for (let i = 0; i < others; i++) if (m & (1 << i)) T.push(i + 1);
    const t = T.length;
    mark.fill(0);
    let size = 0;
    for (let a = 0; a < t; a++) for (let b = 0; b < t; b++) {
      const s = T[a] ^ T[b];
      if (!mark[s]) { mark[s] = 1; size++; }
    }
    if (!(t in best) || size < best[t].min) best[t] = { min: size, witness: T.slice() };
  }
  return best;
}
function minSumsetPerT(h, tMax) {
  // for larger h: per-t combinations with 0 ∈ T (translation-normalized).
  const q = 1 << h;
  const best = {};
  const elems = []; for (let i = 1; i < q; i++) elems.push(i);
  const mark = new Uint8Array(q);
  function combos(start, left, cur, cb) {
    if (left === 0) { cb(cur); return; }
    for (let i = start; i <= elems.length - left; i++) { cur.push(elems[i]); combos(i + 1, left - 1, cur, cb); cur.pop(); }
  }
  for (let t = 1; t <= tMax; t++) {
    let min = Infinity, w = null;
    if (t === 1) { best[1] = { min: 1, witness: [0] }; continue; }
    combos(0, t - 1, [], (T0) => {
      const T = [0].concat(T0);
      mark.fill(0);
      let size = 0;
      for (let a = 0; a < t; a++) for (let b = 0; b < t; b++) {
        const s = T[a] ^ T[b];
        if (!mark[s]) { mark[s] = 1; size++; }
      }
      if (size < min) { min = size; w = T.slice(); }
    });
    best[t] = { min, witness: w };
  }
  return best;
}
function closedFormMin(t) { // 2^ceil(log2 t); t = 1 -> 1
  if (t <= 1) return 1;
  let k = 0; while ((1 << k) < t) k++;
  return 1 << k;
}
function constructionCheck(h) {
  // achieving construction A ∪ (x + B) for every 2 ≤ t ≤ q, machine-verified.
  const q = 1 << h;
  const res = {};
  for (let t = 2; t <= q; t++) {
    const k = Math.floor(Math.log2(t));
    const A = []; for (let i = 0; i < (1 << k); i++) A.push(i); // subspace spanned by e_1..e_k
    const r = t - (1 << k);
    const B = []; for (let i = 0; i < r; i++) B.push(i);        // r points inside A
    const x = 1 << (h - 1);                                      // e_h ∉ A (h ≥ k+1)
    const T = A.concat(B.map(b => x ^ b));
    const set = new Set();
    for (const a of T) for (const b of T) set.add(a ^ b);
    res[t] = { size: set.size, want: closedFormMin(t), ok: set.size === closedFormMin(t) };
  }
  return res;
}

// ---------- C1 check helpers ----------
function c1(q, t) { return q + 2 - closedFormMin(t); }

// ---------- run ----------
function runSecantRegular(h, mod, tag, tMaxOrNull) {
  const F = makeGF(h, mod);
  const pt = allPoints(F);
  const lines = allLines(F, pt);
  const H = regularHyperoval(F);
  const v = verifyHyperoval(F, H, lines.lines);
  if (!v.ok) throw new Error('not a hyperoval ' + tag);
  const chartLine = [0, 0, 1];
  const part = buildPart(F, pt, H, chartLine);
  // Machine-resolve the parabola parameter of every affine point: the raw point
  // (t², t, 1) normalizes (normPoint) to (1, 1/t, 1/t²) for t ≠ 0 and (0,0,1) for t = 0.
  const paramOf = new Map();
  for (let t = 0; t < F.q; t++) {
    const key = pointKey(normPoint(F, F.mul(t, t), t, 1));
    paramOf.set(key, t);
  }
  const params = part.affine.map(p => paramOf.get(pointKey(p)));
  if (params.some(v => v === undefined) || new Set(params).size !== part.n) {
    throw new Error('parameter resolution failed ' + tag);
  }
  part.params = params;
  const full = part.n <= 20;
  let sw, mode;
  if (full) {
    sw = sweepFull(part, { checkReduction: true });
    mode = 'full-sweep';
  } else {
    sw = sweepPerT(part, tMaxOrNull);
    mode = 'per-t-combinations(t<=' + tMaxOrNull + ')';
    // reduction check on the enumerated t values
    const reduction = { checked: 0, mismatches: 0 };
    for (const t of Object.keys(sw.witnessIdx).map(Number)) {
      const s = sw.witnessIdx[t];
      const T = s.map(i => part.params[i]);
      const set = new Set();
      for (let a = 0; a < T.length; a++) for (let b = 0; b < T.length; b++) set.add(T[a] ^ T[b]);
      if (F.q + 2 - set.size !== sw.maxu[t]) throw new Error('reduction mismatch on witness');
      reduction.checked++;
    }
    sw.reduction = reduction;
  }
  const c1table = {};
  let c1ok = true;
  for (const t of Object.keys(sw.maxu).map(Number)) {
    const pred = c1(F.q, t);
    c1table[t] = pred;
    if (sw.maxu[t] !== pred) c1ok = false;
  }
  return {
    tag, q: F.q, hinf: part.hinf, nAffine: part.n, mode, chart: 'secant(z=0)',
    hyperovalCheck: v, maxUBySize: sw.maxu, witnessMask: sw.witnessMask || null,
    witnessIdx: sw.witnessIdx || null, witnessCount: sw.witnessCount, histBySize: sw.hist || null,
    reductionCheck: sw.reduction, c1Predicted: c1table, c1AllMatch: c1ok,
    witnessPoints: sw.witnessMask ? Object.fromEntries(Object.keys(sw.witnessMask).map(t => [t,
      (function (m) { const a = []; for (let i = 0; i < part.n; i++) if (m & (1 << i)) a.push(part.affine[i].join(',')); return a; })(sw.witnessMask[t])]))
      : Object.fromEntries(Object.keys(sw.witnessIdx).map(t => [t, sw.witnessIdx[t].map(i => part.affine[i].join(','))])),
  };
}

function runOther(h, mod, Hbuilder, hname, chartKind, tag) {
  const F = makeGF(h, mod);
  const pt = allPoints(F);
  const lines = allLines(F, pt);
  const H = Hbuilder(F);
  const v = verifyHyperoval(F, H, lines.lines);
  if (!v.ok) throw new Error('not a hyperoval ' + tag);
  let chartLine;
  if (chartKind === 'secant') chartLine = [0, 0, 1];
  else {
    chartLine = null;
    for (const l of lines.lines) {
      let c = 0; for (const p of H) if (linePointIncident(F, l, p)) c++;
      if (c === 0) { chartLine = l; break; }
    }
    if (!chartLine) throw new Error('no external line ' + tag);
  }
  const part = buildPart(F, pt, H, chartLine);
  const sw = sweepFull(part, {});
  return {
    tag, q: F.q, hinf: part.hinf, nAffine: part.n, hyperoval: hname,
    chart: chartKind, hyperovalCheck: v,
    maxUBySize: sw.maxu, witnessCount: sw.witnessCount,
    witnessPoints: Object.fromEntries(Object.keys(sw.witnessMask).map(t => [t,
      (function (m) { const a = []; for (let i = 0; i < part.n; i++) if (m & (1 << i)) a.push(part.affine[i].join(',')); return a; })(sw.witnessMask[t])])),
  };
}

function main() {
  const out = {
    meta: {
      title: 'K1440 probe: max_u(t) closed form q+2-2^ceil(log2 t) (regular secant chart), T1 reduction, T2 min-sumset in F_2^h',
      date: '2026-11-30', deterministic: true, SEED: 73004, seedUsed: false,
    },
    parts: [], sumset: {}, construction: {}, checks: {},
  };

  // --- regular secant chart: q = 4, 8, 16 full sweeps; q = 32 per-t (t <= 7) ---
  out.parts.push(runSecantRegular(2, 0x7, 'q4-regular-secant', null));
  out.parts.push(runSecantRegular(3, 0xB, 'q8-regular-secant', null));
  out.parts.push(runSecantRegular(4, 0x13, 'q16-regular-secant', null));
  out.parts.push(runSecantRegular(5, 0x25, 'q32-regular-secant', 7));

  // --- other published configurations, max_u tables only [EXHAUSTIVE data] ---
  out.parts.push(runOther(2, 0x7, regularHyperoval, 'regular', 'external', 'q4-regular-external'));
  out.parts.push(runOther(3, 0xB, regularHyperoval, 'regular', 'external', 'q8-regular-external'));
  out.parts.push(runOther(4, 0x13, regularHyperoval, 'regular', 'external', 'q16-regular-external'));
  out.parts.push(runOther(4, 0x13, (F) => monomialHyperoval(F, 8), 'monomial8', 'secant', 'q16-monomial8-secant'));
  out.parts.push(runOther(4, 0x13, (F) => monomialHyperoval(F, 8), 'monomial8', 'external', 'q16-monomial8-external'));
  out.parts.push(runOther(4, 0x13, lunelliSceHyperoval, 'lunellisce', 'secant', 'q16-lunellisce-secant'));
  out.parts.push(runOther(4, 0x13, lunelliSceHyperoval, 'lunellisce', 'external', 'q16-lunellisce-external'));

  // --- T2: minimum sumset size in F_2^h ---
  out.sumset.h2 = minSumsetExhaustive(2);
  out.sumset.h3 = minSumsetExhaustive(3);
  out.sumset.h4 = minSumsetExhaustive(4);
  out.sumset.h5_t1to8 = minSumsetPerT(5, 8);
  let t2ok = true;
  for (const [hk, table] of Object.entries(out.sumset)) {
    for (const [t, e] of Object.entries(table)) {
      if (e.min !== closedFormMin(Number(t))) t2ok = false;
    }
  }
  out.checks.t2AllMatchClosedForm = t2ok;

  // --- achieving construction for all t in F_2^5 (q=32) and F_2^4 ---
  out.construction.h5 = constructionCheck(5);
  out.construction.h4 = constructionCheck(4);
  let consOk = true;
  for (const [hk, table] of Object.entries(out.construction)) {
    for (const [t, e] of Object.entries(table)) if (!e.ok) consOk = false;
  }
  out.checks.constructionAllAchieve = consOk;

  // --- C1 global check over the regular secant parts ---
  out.checks.c1AllParts = out.parts.filter(p => p.tag.includes('regular-secant')).every(p => p.c1AllMatch);

  fs.writeFileSync(__dirname + '/out/probe_k1440.json', JSON.stringify(out, null, 1));
  console.log('K1440 probe done. c1AllParts=' + out.checks.c1AllParts +
    ' t2=' + out.checks.t2AllMatchClosedForm + ' cons=' + out.checks.constructionAllAchieve);
}

fs.mkdirSync(__dirname + '/out', { recursive: true });
main();
