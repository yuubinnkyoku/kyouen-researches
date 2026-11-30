#!/usr/bin/env node
// K1447 probe: even-characteristic (char 2) per-arc u-histogram of 4-arcs,
// completing the two-parity pair-count dichotomy started in K1446.
//
// Theorems under test (char 2, all q = 2^h):
//   (F2) per-arc histogram over S-avoiding lines is exactly
//        held=3 (u=3): 1 (the diagonal line delta(S)),
//        held=1 (u=5): 3(q-2),
//        held=0 (u=6): (q-2)(q-4),
//        held=2 (u=4): 0 (K1445 Thm D).
//   (G)  N_quad(q) = (q^2+q+1)(q^2+q)q^2(q-1)^2/24 (ordered-arc route, char-free).
//   (H2) even-q pair counts T3 = N_quad, T4 = 0, T5 = 3(q-2)N, T6 = (q-2)(q-4)N.
//   (D2) with K1446 (odd: T3=0, T4=3N, T5=3(q-3)N, T6=(q-3)^2N) the
//        (4-arc, line) u-census is closed for BOTH parities:
//        T3 vanishes iff q odd, T4 vanishes iff q even.
//
// Deterministic: LCG fixed seed, phased (p1..p4 + merge) to fit command timeouts.

'use strict';
const fs = require('fs');
const path = require('path');
const OUTDIR = path.join(__dirname, 'out');
try { fs.mkdirSync(OUTDIR, { recursive: true }); } catch (e) {}

// ---------- deterministic LCG ----------
let _lcgState = 0x12345678 >>> 0;
function lcg() {
  _lcgState = (Math.imul(_lcgState, 1103515245) + 12345) >>> 0;
  return _lcgState >>> 8; // 24-bit
}
function lcgBelow(n) { return lcg() % n; }

// ---------- field constructions ----------
function isPrime(n) {
  if (n < 2) return false;
  for (let d = 2; d * d <= n; d++) if (n % d === 0) return false;
  return true;
}
function isPrimePowerOdd(q) {
  for (let p = 3; p * p <= q; p += 2) {
    if (q % p === 0) {
      let m = q; while (m % p === 0) m /= p;
      return m === 1 && isPrime(p);
    }
  }
  return isPrime(q);
}

// Odd fields: prime q -> ints mod q; q = p^2 -> a + b*t with t^2 = nr (nonresidue mod p).
function makeOddField(q) {
  if (isPrime(q)) {
    const p = q;
    const add = (a, b) => (a + b) % p;
    const mul = (a, b) => (a * b) % p;
    const invTab = new Int32Array(p).fill(-1);
    for (let x = 1; x < p; x++) { for (let y = 1; y < p; y++) if (mul(x, y) === 1) { invTab[x] = y; break; } }
    for (let x = 1; x < p; x++) if (invTab[x] < 0) throw new Error('inv fail');
    return { q, p, sq: false, add, sub: (a, b) => (a + (p - b)) % p, mul, neg: (a) => (p - a) % p, inv: (a) => invTab[a], zero: 0, one: 1 };
  }
  const p = Math.round(Math.sqrt(q));
  if (p * p !== q || !isPrime(p)) throw new Error('unsupported q ' + q);
  const sqSet = new Set();
  for (let x = 1; x < p; x++) sqSet.add((x * x) % p);
  let nr = 1;
  while (sqSet.has(nr)) nr++;
  const dec = (e) => [e % p, Math.floor(e / p)];
  const enc = (a, b) => a + b * p;
  const add = (a, b) => { const [a1, b1] = dec(a), [a2, b2] = dec(b); return enc((a1 + a2) % p, (b1 + b2) % p); };
  const sub = (a, b) => { const [a1, b1] = dec(a), [a2, b2] = dec(b); return enc((a1 + p - a2) % p, (b1 + p - b2) % p); };
  const mul = (a, b) => {
    const [a1, b1] = dec(a), [a2, b2] = dec(b);
    return enc((a1 * a2 + nr * b1 * b2) % p, (a1 * b2 + b1 * a2) % p);
  };
  const neg = (a) => { const [a1, b1] = dec(a); return enc((p - a1) % p, (p - b1) % p); };
  const invTab = new Int32Array(q).fill(-1);
  for (let x = 1; x < q; x++) { for (let y = 1; y < q; y++) if (mul(x, y) === 1) { invTab[x] = y; break; } }
  for (let x = 1; x < q; x++) if (invTab[x] < 0) throw new Error('inv fail');
  return { q, p, nr, sq: true, add, sub, mul, neg, inv: (a) => invTab[a], zero: 0, one: 1 };
}

// Even fields: GF(2^h), elements = carry-less ints, add = xor.
const IRRED = { 4: 0b111, 8: 0b1011, 16: 0b10011, 32: 0b100101 };
function makeEvenField(q) {
  const mod = IRRED[q];
  const h = Math.round(Math.log2(q));
  const add = (a, b) => (a ^ b);
  const mul = (a, b) => {
    let r = 0, x = a, m = b;
    while (m) {
      if (m & 1) r ^= x;
      m >>>= 1;
      x <<= 1;
      if (x & (1 << h)) x ^= mod;
    }
    return r >>> 0;
  };
  const invTab = new Int32Array(q).fill(-1);
  for (let x = 1; x < q; x++) { for (let y = 1; y < q; y++) if (mul(x, y) === 1) { invTab[x] = y; break; } }
  for (let x = 1; x < q; x++) if (invTab[x] < 0) throw new Error('inv fail even ' + q);
  return { q, add, sub: add, mul, neg: (a) => a, inv: (a) => invTab[a], zero: 0, one: 1 };
}

// ---------- PG(2,q) precomputation ----------
function buildPG(F) {
  const q = F.q;
  const key = (t) => t[0] + ',' + t[1] + ',' + t[2];
  const map = new Map();
  const triples = [];
  const canonTriple = (t) => {
    let nz = -1;
    for (let i = 0; i < 3; i++) if (t[i] !== 0) { nz = i; break; }
    if (nz < 0) return null;
    const w = F.inv(t[nz]);
    return [F.mul(t[0], w), F.mul(t[1], w), F.mul(t[2], w)];
  };
  for (let a = 0; a < q; a++) for (let b = 0; b < q; b++) for (let c = 0; c < q; c++) {
    const cc = canonTriple([a, b, c]);
    if (!cc) continue;
    const k = key(cc);
    if (!map.has(k)) { map.set(k, triples.length); triples.push(cc); }
  }
  const v = triples.length;
  if (v !== q * q + q + 1) throw new Error('point count ' + v);

  const cross = (u, w) => [
    F.sub(F.mul(u[1], w[2]), F.mul(u[2], w[1])),
    F.sub(F.mul(u[2], w[0]), F.mul(u[0], w[2])),
    F.sub(F.mul(u[0], w[1]), F.mul(u[1], w[0])),
  ];

  const pairLine = [];
  for (let i = 0; i < v; i++) pairLine.push(new Int32Array(v).fill(-1));
  const lineXline = [];
  for (let i = 0; i < v; i++) lineXline.push(new Int32Array(v).fill(-1));

  const inc = [];
  for (let l = 0; l < v; l++) inc.push(new Uint8Array(v));
  for (let l = 0; l < v; l++) {
    const L = triples[l];
    for (let pt = 0; pt < v; pt++) {
      const P = triples[pt];
      if (F.add(F.add(F.mul(L[0], P[0]), F.mul(L[1], P[1])), F.mul(L[2], P[2])) === 0) inc[l][pt] = 1;
    }
  }
  for (let i = 0; i < v; i++) for (let j = 0; j < v; j++) {
    if (i === j) continue;
    const k = key(canonTriple(cross(triples[i], triples[j])));
    const li = map.get(k);
    if (li === undefined) throw new Error('pair line missing');
    pairLine[i][j] = li;
  }
  for (let i = 0; i < v; i++) {
    for (let j = i + 1; j < v; j++) {
      const k = key(canonTriple(cross(triples[i], triples[j])));
      const pi = map.get(k);
      if (pi === undefined) throw new Error('intersection missing');
      lineXline[i][j] = pi; lineXline[j][i] = pi;
    }
  }
  return { F, q, v, triples, map, key, cross, canonTriple, pairLine, lineXline, inc };
}

// ---------- per-arc computation ----------
function diagPoints(pg, p1, p2, p3, p4) {
  const l12 = pg.pairLine[p1][p2], l34 = pg.pairLine[p3][p4];
  const l13 = pg.pairLine[p1][p3], l24 = pg.pairLine[p2][p4];
  const l14 = pg.pairLine[p1][p4], l23 = pg.pairLine[p2][p3];
  return {
    d1: pg.lineXline[l12][l34],
    d2: pg.lineXline[l13][l24],
    d3: pg.lineXline[l14][l23],
  };
}
function isArc(pg, p) {
  for (let a = 0; a < 4; a++) for (let b = a + 1; b < 4; b++) for (let c = b + 1; c < 4; c++) {
    const l = pg.pairLine[p[a]][p[b]];
    if (pg.inc[l][p[c]]) return false;
  }
  return true;
}
// full sweep over all lines: histogram of #held over S-avoiding lines + u-direct check
function sweep(pg, p, d) {
  const hist = [0, 0, 0, 0];
  let uMatch = true;
  let totalAvoid = 0;
  const s01 = pg.pairLine[p[0]][p[1]], s02 = pg.pairLine[p[0]][p[2]], s03 = pg.pairLine[p[0]][p[3]];
  const s12 = pg.pairLine[p[1]][p[2]], s13 = pg.pairLine[p[1]][p[3]], s23 = pg.pairLine[p[2]][p[3]];
  const d1 = d.d1, d2 = d.d2, d3 = d.d3;
  const p0 = p[0], p1 = p[1], p2 = p[2], p3 = p[3];
  for (let l = 0; l < pg.v; l++) {
    const incL = pg.inc[l];
    if (incL[p0] || incL[p1] || incL[p2] || incL[p3]) continue;
    totalAvoid++;
    let held = 0;
    if (incL[d1]) held++;
    if (incL[d2]) held++;
    if (incL[d3]) held++;
    hist[held]++;
    // u-direct: distinct intersection points of the 6 secants with l
    const x1 = pg.lineXline[s01][l], x2 = pg.lineXline[s02][l], x3 = pg.lineXline[s03][l];
    const x4 = pg.lineXline[s12][l], x5 = pg.lineXline[s13][l], x6 = pg.lineXline[s23][l];
    let n = 1;
    if (x2 !== x1) n++;
    if (x3 !== x1 && x3 !== x2) n++;
    if (x4 !== x1 && x4 !== x2 && x4 !== x3) n++;
    if (x5 !== x1 && x5 !== x2 && x5 !== x3 && x5 !== x4) n++;
    if (x6 !== x1 && x6 !== x2 && x6 !== x3 && x6 !== x4 && x6 !== x5) n++;
    if (n !== 6 - held) uMatch = false;
  }
  return { hist, uMatch, totalAvoid };
}

// ---------- checks ----------
function mkCheck(id, desc, pass, payload) {
  return { id, desc, pass: !!pass, payload: payload === undefined ? null : payload };
}

// ---------- phase 1/2: exhaustive even q (arcs + full sweep) ----------
function exhaustiveEven(q, doSweep) {
  const F = makeEvenField(q);
  const pg = buildPG(F);
  const v = pg.v;
  const Nform = (q * q + q + 1) * (q * q + q) * q * q * (q - 1) * (q - 1) / 24;
  let nArcs = 0;
  let badDist = 0, badCollin = 0, badDelta = 0, badSideAvoid = 0;
  let histAll = true;
  const expectH3 = 1, expectH1 = 3 * (q - 2), expectH0 = (q - 2) * (q - 4);
  let t3 = 0, t5 = 0, t6 = 0;
  let uMatchAll = true;
  const avoidPerArc = q * q - 3 * q + 3;

  for (let p1 = 0; p1 < v; p1++) {
    for (let p2 = p1 + 1; p2 < v; p2++) {
      const l12 = pg.pairLine[p1][p2];
      for (let p3 = p2 + 1; p3 < v; p3++) {
        if (pg.inc[l12][p3]) continue;
        const l13 = pg.pairLine[p1][p3], l23 = pg.pairLine[p2][p3];
        for (let p4 = p3 + 1; p4 < v; p4++) {
          if (pg.inc[l12][p4] || pg.inc[l13][p4] || pg.inc[l23][p4]) continue;
          nArcs++;
          const d = diagPoints(pg, p1, p2, p3, p4);
          if (d.d1 === d.d2 || d.d1 === d.d3 || d.d2 === d.d3) badDist++;
          const delta = pg.pairLine[d.d1][d.d2];
          if (!pg.inc[delta][d.d3]) badCollin++;          // K1445 Thm D
          if (pg.inc[delta][p1] || pg.inc[delta][p2] || pg.inc[delta][p3] || pg.inc[delta][p4]) badDelta++;
          if (doSweep) {
            const sw = sweep(pg, [p1, p2, p3, p4], d);
            if (!sw.uMatch) uMatchAll = false;
            if (sw.hist[3] !== expectH3 || sw.hist[2] !== 0 || sw.hist[1] !== expectH1 || sw.hist[0] !== expectH0) histAll = false;
            if (sw.totalAvoid !== avoidPerArc) histAll = false;
            t3 += sw.hist[3]; t5 += sw.hist[1]; t6 += sw.hist[0];
          }
        }
      }
    }
  }
  const N = Nform;
  return {
    q, n_arcs: nArcs, n_arcs_expected: N, arcs_match: nArcs === N,
    bad_distinct: badDist, bad_collinear: badCollin, bad_delta_avoid: badDelta,
    full_sweep: doSweep,
    sweep_histogram_const: doSweep ? histAll : null,
    u_direct_match: doSweep ? uMatchAll : null,
    T3: doSweep ? t3 : null, T5: doSweep ? t5 : null, T6: doSweep ? t6 : null,
    T3_expected: N, T5_expected: 3 * (q - 2) * N, T6_expected: (q - 2) * (q - 4) * N,
    avoid_per_arc: avoidPerArc,
  };
}

// ---------- phase 3: sampled even sweep ----------
function sampledEven(q, nSamples) {
  const F = makeEvenField(q);
  const pg = buildPG(F);
  const v = pg.v;
  const expectH3 = 1, expectH1 = 3 * (q - 2), expectH0 = (q - 2) * (q - 4);
  const avoidPerArc = q * q - 3 * q + 3;
  let good = 0, bad = 0, uBad = 0, collinBad = 0, deltaBad = 0, tries = 0;
  while (good < nSamples && tries < nSamples * 200) {
    tries++;
    const a = lcgBelow(v), b = lcgBelow(v), c = lcgBelow(v), e = lcgBelow(v);
    if (a === b || a === c || a === e || b === c || b === e || c === e) continue;
    const pts = [a, b, c, e];
    if (!isArc(pg, pts)) continue;
    const d = diagPoints(pg, a, b, c, e);
    const delta = pg.pairLine[d.d1][d.d2];
    if (!pg.inc[delta][d.d3]) collinBad++;
    if (pg.inc[delta][a] || pg.inc[delta][b] || pg.inc[delta][c] || pg.inc[delta][e]) deltaBad++;
    const sw = sweep(pg, pts, d);
    if (sw.hist[3] === expectH3 && sw.hist[2] === 0 && sw.hist[1] === expectH1 && sw.hist[0] === expectH0 && sw.totalAvoid === avoidPerArc) {
      good++;
      if (!sw.uMatch) uBad++;
    } else bad++;
  }
  return { q, samples: good, bad_histogram: bad, u_direct_mismatch: uBad,
           diag_collinear_bad: collinBad, delta_avoid_bad: deltaBad };
}

// ---------- phase 4: closed forms and the two-parity table ----------
function polyMulK(a, b) {
  const r = new Array(a.length + b.length - 1).fill(0);
  for (let i = 0; i < a.length; i++) for (let j = 0; j < b.length; j++) r[i + j] += a[i] * b[j];
  return r;
}
function polyAdd(a, b) {
  const n = Math.max(a.length, b.length);
  const r = new Array(n).fill(0);
  for (let i = 0; i < a.length; i++) r[i] += a[i];
  for (let i = 0; i < b.length; i++) r[i] += b[i];
  return r;
}
function closedFormsTwoParity() {
  // identity: 1 + 3(q-2) + (q-2)(q-4) == q^2 - 3q + 3  (exact integer coefficients)
  // direct construction:
  const t1 = [1];
  const t2 = [-6, 3];                 // 3(q-2)
  const t3p = [8, -6, 1];             // (q-2)(q-4) = q^2-6q+8
  const lhsSum = polyAdd(polyAdd(t1, t2), t3p);
  const rhs = [3, -3, 1];             // q^2-3q+3
  const identity = lhsSum.length === rhs.length && lhsSum.every((x, i) => x === rhs[i]);
  const table = [];
  const primePowers = [];
  for (let q = 4; q <= 64; q++) {
    let p = null;
    for (let c = 2; c * c <= q; c++) if (q % c === 0) { p = c; break; }
    if (p === null) { if (q >= 5 && isPrime(q)) primePowers.push(q); continue; }
    let m = q; while (m % p === 0) m /= p;
    if (m === 1 && (p === 2 || isPrime(p))) primePowers.push(q);
  }
  for (const q of primePowers) {
    const Q = BigInt(q);
    const num = (Q * Q + Q + 1n) * (Q * Q + Q) * Q * Q * (Q - 1n) * (Q - 1n);
    if (num % 24n !== 0n) throw new Error('non-integer N at q=' + q);
    const N = num / 24n;
    const even = Q % 2n === 0n;
    const T3 = even ? N : 0n;
    const T4 = even ? 0n : 3n * N;
    const T5 = even ? 3n * (Q - 2n) * N : 3n * (Q - 3n) * N;
    const T6 = even ? (Q - 2n) * (Q - 4n) * N : (Q - 3n) * (Q - 3n) * N;
    const sum = T3 + T4 + T5 + T6;
    const expectSum = (Q * Q - 3n * Q + 3n) * N;
    table.push({ q, parity: even ? 'even' : 'odd', N: N.toString(),
                 T3: T3.toString(), T4: T4.toString(), T5: T5.toString(), T6: T6.toString(),
                 sum_check: sum === expectSum });
  }
  return { identity_histogram: identity, table,
           all_sum_check: table.every((e) => e.sum_check),
           odd_rows_match_k1446: table.filter((e) => e.parity === 'odd' && [3, 5, 7, 9, 11, 13].includes(e.q))
             .every((e) => {
               const k1446T4 = { 3: '702', 5: '46500', 7: '703836', 9: '5307120', 11: '26553450', 13: '101316852' }[e.q];
               return e.T4 === k1446T4;
             }) };
}

// ---------- phase drivers ----------
function phaseP1() {
  const checks = [];
  const r = exhaustiveEven(4, true);
  checks.push(mkCheck('E1-4', 'q=4 exhaustive: N=2520 == N_quad(q) closed form', r.arcs_match, { n: r.n_arcs, expected: r.n_arcs_expected }));
  checks.push(mkCheck('E2-4', 'q=4 exhaustive: diagonal points distinct & collinear (K1445 Thm D) & delta avoids S', r.bad_distinct === 0 && r.bad_collinear === 0 && r.bad_delta_avoid === 0, r));
  checks.push(mkCheck('E3-4', 'q=4 exhaustive full sweep: per-arc histogram {h3:1, h2:0, h1:6, h0:0} + u=6-held', r.sweep_histogram_const && r.u_direct_match, { T3: r.T3, T5: r.T5, T6: r.T6 }));
  checks.push(mkCheck('E4-4', 'q=4 totals: T3=N=2520, T5=3(q-2)N=15120, T6=(q-2)(q-4)N=0', r.T3 === r.T3_expected && r.T5 === r.T5_expected && r.T6 === r.T6_expected, { T3: r.T3, T5: r.T5, T6: r.T6 }));
  return { checks, data: { exhaustive_sweep: [r] } };
}
function phaseP2() {
  const checks = [];
  const r = exhaustiveEven(8, true);
  checks.push(mkCheck('E1-8', 'q=8 exhaustive: N=686784 == N_quad(q) closed form', r.arcs_match, { n: r.n_arcs, expected: r.n_arcs_expected }));
  checks.push(mkCheck('E2-8', 'q=8 exhaustive: diagonal facts (distinct / collinear / delta avoids S)', r.bad_distinct === 0 && r.bad_collinear === 0 && r.bad_delta_avoid === 0, r));
  checks.push(mkCheck('E3-8', 'q=8 exhaustive full sweep: per-arc histogram {h3:1, h2:0, h1:18, h0:24} + u=6-held', r.sweep_histogram_const && r.u_direct_match, { T3: r.T3, T5: r.T5, T6: r.T6 }));
  checks.push(mkCheck('E4-8', 'q=8 totals: T3=N, T5=3(q-2)N, T6=(q-2)(q-4)N', r.T3 === r.T3_expected && r.T5 === r.T5_expected && r.T6 === r.T6_expected, { T3: r.T3, T5: r.T5, T6: r.T6 }));
  return { checks, data: { exhaustive_sweep_q8: r } };
}
function phaseP3() {
  const checks = [];
  const samp = [];
  for (const [q, n] of [[16, 20000], [32, 10000]]) {
    const r = sampledEven(q, n);
    samp.push(r);
    checks.push(mkCheck('E5-' + q, 'q=' + q + ' sampled: histogram {1, 0, 3(q-2), (q-2)(q-4)} + collinearity + delta-avoid + u=6-held', r.bad_histogram === 0 && r.u_direct_mismatch === 0 && r.diag_collinear_bad === 0 && r.delta_avoid_bad === 0, r));
  }
  return { checks, data: { sampled_sweep: samp } };
}
function phaseP4() {
  const checks = [];
  const cf = closedFormsTwoParity();
  checks.push(mkCheck('E6a', 'polynomial identity: 1 + 3(q-2) + (q-2)(q-4) == q^2-3q+3 (exact integer coefficients)', cf.identity_histogram, null));
  checks.push(mkCheck('E6b', 'two-parity table: T3+T4+T5+T6 == (q^2-3q+3)N for all prime powers q<=64 (both parities)', cf.all_sum_check, cf.table.length));
  checks.push(mkCheck('E6c', 'odd rows of the two-parity table reproduce K1446 T4 values (702/46500/703836/5307120/26553450/101316852)', cf.odd_rows_match_k1446, null));
  return { checks, data: { closed_form: cf } };
}

// ---------- main dispatch ----------
const PHASES = { p1: phaseP1, p2: phaseP2, p3: phaseP3, p4: phaseP4 };
function main() {
  const arg = process.argv[2] || 'p1';
  if (arg === 'merge') {
    const checks = [];
    const data = {};
    const order = ['p1', 'p2', 'p3', 'p4'];
    const dataKey = { p1: 'phase1', p2: 'phase2', p3: 'phase3', p4: 'phase4' };
    for (const ph of order) {
      const part = JSON.parse(fs.readFileSync(path.join(OUTDIR, 'part_' + ph + '.json'), 'utf8'));
      for (const c of part.checks) checks.push(c);
      data[dataKey[ph]] = part.data;
    }
    const allPass = checks.every((c) => c.pass);
    const out = {
      kit: 'K1447',
      generated_by: 'probe_k1447.js (phased)',
      deterministic: 'LCG seed 0x12345678, fixed iteration orders, no Date/random in data paths',
      all_pass: allPass,
      n_checks: checks.length,
      checks,
      data,
    };
    fs.writeFileSync(path.join(OUTDIR, 'probe_k1447.json'), JSON.stringify(out, null, 1) + '\n');
    process.stdout.write('K1447 probe merge: ' + checks.length + ' checks, all_pass=' + allPass + '\n');
    if (!allPass) process.exitCode = 1;
    return;
  }
  if (PHASES[arg]) {
    const r = PHASES[arg]();
    fs.writeFileSync(path.join(OUTDIR, 'part_' + arg + '.json'), JSON.stringify(r, null, 1) + '\n');
    const ok = r.checks.every((c) => c.pass);
    process.stdout.write('phase ' + arg + ': ' + r.checks.length + ' checks, all_pass=' + ok + '\n');
    if (!ok) process.exitCode = 1;
    return;
  }
  throw new Error('unknown phase ' + arg);
}
main();
