#!/usr/bin/env node
// K1446 probe: odd-characteristic u-histogram of 4-arcs (complete quadrangles).
//
// Definitions (inherited from K1444/K1445, char-free):
//   S = 4 points, no 3 collinear (a 4-arc / complete quadrangle).
//   l = a line avoiding S ("chart line").
//   Diagonal points D1 = P1P2 cap P3P4, D2 = P1P3 cap P2P4, D3 = P1P4 cap P2P3.
//   #held(S,l) = #{Di incident with l}; u(S,l) = number of distinct points
//   l cap (secant of S) over the 6 secants = 6 - #held (each held diagonal
//   point identifies exactly two secants at one point of l).
//
// Theorems under test (odd q; char 2 handled as contrast):
//   (F) per-arc histogram over S-avoiding lines is exactly
//       held=2: 3, held=1: 3(q-3), held=0: (q-3)^2.
//   (G) N_quad(q) = (q^2+q+1)(q^2+q)q^2(q-1)^2/24  [ordered-arc route]
//       = q^2(q^3-1) C(q+1,4)/(q-2)  [conic route].
//   (H) T4(q) = 3 N_quad(q) (u=4 pairs), T5 = 3(q-3)N, T6 = (q-3)^2 N.
//       T4(5)=46500, T4(7)=703836 (K1445 published contrast values).
//   (I) dichotomy: char 2 => held in {0,1,3} (u=4 impossible, K1445 Thm D);
//       odd => held in {0,1,2} with the histogram (F).
//
// Deterministic: LCG with fixed seed, fixed iteration orders, no Date/random
// in any data path. Phases (p1..p6) run separately to fit command timeouts;
// `merge` assembles out/probe_k1446.json deterministically.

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

// ---------- phase 1: exhaustive q=3,5,7 (arcs + full sweep) ----------
function exhaustiveOdd(q, doSweep) {
  const F = makeOddField(q);
  const pg = buildPG(F);
  const v = pg.v;
  const Nform = (q * q + q + 1) * (q * q + q) * q * q * (q - 1) * (q - 1) / 24;
  let nArcs = 0;
  let badDist = 0, badCollin = 0, badSide = 0;
  let histAll = true;
  const expectH2 = 3, expectH1 = 3 * (q - 3), expectH0 = (q - 3) * (q - 3);
  let t4 = 0, t5 = 0, t6 = 0;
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
          const dl = pg.pairLine[d.d1][d.d2];
          if (pg.inc[dl][d.d3]) badCollin++;
          const s12 = dl, s13 = pg.pairLine[d.d1][d.d3], s23 = pg.pairLine[d.d2][d.d3];
          if (pg.inc[s12][p1] || pg.inc[s12][p2] || pg.inc[s12][p3] || pg.inc[s12][p4] ||
              pg.inc[s13][p1] || pg.inc[s13][p2] || pg.inc[s13][p3] || pg.inc[s13][p4] ||
              pg.inc[s23][p1] || pg.inc[s23][p2] || pg.inc[s23][p3] || pg.inc[s23][p4]) badSide++;
          if (doSweep) {
            const sw = sweep(pg, [p1, p2, p3, p4], d);
            if (!sw.uMatch) uMatchAll = false;
            if (sw.hist[2] !== expectH2 || sw.hist[1] !== expectH1 || sw.hist[0] !== expectH0) histAll = false;
            if (sw.totalAvoid !== avoidPerArc) histAll = false;
            t4 += sw.hist[2]; t5 += sw.hist[1]; t6 += sw.hist[0];
          }
        }
      }
    }
  }
  const N = Nform;
  return {
    q, n_arcs: nArcs, n_arcs_expected: N, arcs_match: nArcs === N,
    bad_distinct: badDist, bad_noncollinear: badCollin, bad_side_avoid: badSide,
    full_sweep: doSweep,
    sweep_histogram_const: doSweep ? histAll : null,
    u_direct_match: doSweep ? uMatchAll : null,
    T4: doSweep ? t4 : null, T5: doSweep ? t5 : null, T6: doSweep ? t6 : null,
    T4_expected: 3 * N, T5_expected: 3 * (q - 3) * N, T6_expected: (q - 3) * (q - 3) * N,
    avoid_per_arc: avoidPerArc,
  };
}

// ---------- phase 2: exhaustive arc count + facts, q=9,11 ----------
function exhaustiveFacts(q) {
  const F = makeOddField(q);
  const pg = buildPG(F);
  const v = pg.v;
  const Nform = (q * q + q + 1) * (q * q + q) * q * q * (q - 1) * (q - 1) / 24;
  let nArcs = 0, badDist = 0, badCollin = 0, badSide = 0;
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
          const dl = pg.pairLine[d.d1][d.d2];
          if (pg.inc[dl][d.d3]) badCollin++;
          const s12 = dl, s13 = pg.pairLine[d.d1][d.d3], s23 = pg.pairLine[d.d2][d.d3];
          if (pg.inc[s12][p1] || pg.inc[s12][p2] || pg.inc[s12][p3] || pg.inc[s12][p4] ||
              pg.inc[s13][p1] || pg.inc[s13][p2] || pg.inc[s13][p3] || pg.inc[s13][p4] ||
              pg.inc[s23][p1] || pg.inc[s23][p2] || pg.inc[s23][p3] || pg.inc[s23][p4]) badSide++;
        }
      }
    }
  }
  return { q, n_arcs: nArcs, n_arcs_expected: Nform, arcs_match: nArcs === Nform,
           bad_distinct: badDist, bad_noncollinear: badCollin, bad_side_avoid: badSide };
}

// ---------- phase 3: sampled sweep ----------
function sampledSweep(q, nSamples) {
  const F = makeOddField(q);
  const pg = buildPG(F);
  const v = pg.v;
  const expectH2 = 3, expectH1 = 3 * (q - 3), expectH0 = (q - 3) * (q - 3);
  const avoidPerArc = q * q - 3 * q + 3;
  let good = 0, bad = 0, uBad = 0, tries = 0;
  while (good < nSamples && tries < nSamples * 200) {
    tries++;
    const a = lcgBelow(v), b = lcgBelow(v), c = lcgBelow(v), e = lcgBelow(v);
    if (a === b || a === c || a === e || b === c || b === e || c === e) continue;
    const pts = [a, b, c, e];
    if (!isArc(pg, pts)) continue;
    const d = diagPoints(pg, a, b, c, e);
    const sw = sweep(pg, pts, d);
    if (sw.hist[2] === expectH2 && sw.hist[1] === expectH1 && sw.hist[0] === expectH0 && sw.totalAvoid === avoidPerArc) {
      good++;
      if (!sw.uMatch) uBad++;
    } else bad++;
  }
  return { q, samples: good, bad_histogram: bad, u_direct_mismatch: uBad };
}

// ---------- phase 4: conic route (q=5,7) ----------
function conicRoute(q, nArcSamples) {
  const F = makeOddField(q);
  const pg = buildPG(F);
  const v = pg.v;
  // symmetric 3x3 matrix M = [[m0,m1,m2],[m1,m3,m4],[m2,m4,m5]]
  // conic: P^T M P = m0 X^2 + m3 Y^2 + m5 Z^2 + 2 m1 XY + 2 m2 XZ + 2 m4 YZ = 0
  const conics = [];
  const seen = new Set();
  const det3 = (m) => {
    // det = m0(m3 m5 - m4^2) - m1(m1 m5 - m4 m2) + m2(m1 m4 - m3 m2)
    const t1 = F.mul(m[0], F.sub(F.mul(m[3], m[5]), F.mul(m[4], m[4])));
    const t2 = F.mul(m[1], F.sub(F.mul(m[1], m[5]), F.mul(m[4], m[2])));
    const t3 = F.mul(m[2], F.sub(F.mul(m[1], m[4]), F.mul(m[3], m[2])));
    return F.sub(F.add(t1, t3), t2);
  };
  let raw = [0, 0, 0, 0, 0, 0];
  for (let i0 = 0; i0 < q; i0++) { raw[0] = i0;
    for (let i1 = 0; i1 < q; i1++) { raw[1] = i1;
      for (let i2 = 0; i2 < q; i2++) { raw[2] = i2;
        for (let i3 = 0; i3 < q; i3++) { raw[3] = i3;
          for (let i4 = 0; i4 < q; i4++) { raw[4] = i4;
            for (let i5 = 0; i5 < q; i5++) { raw[5] = i5;
              let nz = -1;
              for (let i = 0; i < 6; i++) if (raw[i] !== 0) { nz = i; break; }
              if (nz < 0) continue;
              const w = F.inv(raw[nz]);
              const m = [F.mul(raw[0], w), F.mul(raw[1], w), F.mul(raw[2], w), F.mul(raw[3], w), F.mul(raw[4], w), F.mul(raw[5], w)];
              const k = m.join(',');
              if (seen.has(k)) continue;
              seen.add(k);
              if (det3(m) !== 0) conics.push(m);
            }
          }
        }
      }
    }
  }
  const conicCountExpected = q * q * (q * q * q - 1);
  // incidence bitmap per conic over all points
  const two = F.add(F.one, F.one);
  const conicInc = conics.map((m) => {
    const row = new Uint8Array(v);
    for (let pt = 0; pt < v; pt++) {
      const P = pg.triples[pt];
      let s = 0;
      s = F.add(s, F.mul(m[0], F.mul(P[0], P[0])));
      s = F.add(s, F.mul(m[3], F.mul(P[1], P[1])));
      s = F.add(s, F.mul(m[5], F.mul(P[2], P[2])));
      s = F.add(s, F.mul(two, F.mul(m[1], F.mul(P[0], P[1]))));
      s = F.add(s, F.mul(two, F.mul(m[2], F.mul(P[0], P[2]))));
      s = F.add(s, F.mul(two, F.mul(m[4], F.mul(P[1], P[2]))));
      if (s === 0) row[pt] = 1;
    }
    return row;
  });
  let goodArcs = 0, badArcs = 0, tries = 0;
  while (goodArcs < nArcSamples && tries < nArcSamples * 500) {
    tries++;
    const a = lcgBelow(v), b = lcgBelow(v), c = lcgBelow(v), e = lcgBelow(v);
    if (a === b || a === c || a === e || b === c || b === e || c === e) continue;
    const pts = [a, b, c, e];
    if (!isArc(pg, pts)) continue;
    let cnt = 0;
    for (let ci = 0; ci < conicInc.length; ci++) {
      const row = conicInc[ci];
      if (row[a] && row[b] && row[c] && row[e]) cnt++;
    }
    if (cnt === q - 2) goodArcs++; else badArcs++;
  }
  const conicN = conics.length * binom(q + 1, 4) / (q - 2);
  const Nform = (q * q + q + 1) * (q * q + q) * q * q * (q - 1) * (q - 1) / 24;
  return { q, conics: conics.length, conics_expected: conicCountExpected,
           conics_match: conics.length === conicCountExpected,
           arcs_through_ok: goodArcs, arcs_through_bad: badArcs,
           N_conic_route: conicN, N_ordered_route: Nform, N_match: conicN === Nform };
}
function binom(n, k) { let r = 1; for (let i = 0; i < k; i++) r = r * (n - i) / (i + 1); return r; }

// ---------- phase 5: char2 contrast (sampled) ----------
function char2Sample(q, nSamples) {
  const F = makeEvenField(q);
  const pg = buildPG(F);
  const v = pg.v;
  let good = 0, bad = 0, collinBad = 0, held2 = 0, uBad = 0, tries = 0;
  while (good < nSamples && tries < nSamples * 200) {
    tries++;
    const a = lcgBelow(v), b = lcgBelow(v), c = lcgBelow(v), e = lcgBelow(v);
    if (a === b || a === c || a === e || b === c || b === e || c === e) continue;
    const pts = [a, b, c, e];
    if (!isArc(pg, pts)) continue;
    const d = diagPoints(pg, a, b, c, e);
    const dl = pg.pairLine[d.d1][d.d2];
    if (!pg.inc[dl][d.d3]) collinBad++;
    const sw = sweep(pg, pts, d);
    if (sw.hist[2] !== 0) held2++;
    if (sw.hist[3] + sw.hist[1] + sw.hist[0] === sw.totalAvoid) good++; else bad++;
    if (!sw.uMatch) uBad++;
  }
  return { q, samples: good, bad: bad, diag_collinear_bad: collinBad, held2_lines: held2, u_direct_mismatch: uBad };
}

// ---------- phase 6: closed forms ----------
function polyMul(a, b) {
  const r = new Array(a.length + b.length - 1).fill(0);
  for (let i = 0; i < a.length; i++) for (let j = 0; j < b.length; j++) r[i + j] += a[i] * b[j];
  return r;
}
function closedForms() {
  const A = [1, 1, 1];        // q^2+q+1
  const B = [0, 1, 1];        // q^2+q
  const C = [0, 0, 1];        // q^2
  const D = [1, -2, 1];       // (q-1)^2
  const E = [-1, 0, 0, 1];    // (q^3-1)
  const Fq = [1, 1];          // (q+1)
  const G = [0, 1];           // q
  const K = [-1, 1];           // (q-1)
  const H = [-2, 1];          // (q-2)
  // ordered route numerator times (q-2):
  const ord = polyMul(polyMul(polyMul(A, B), polyMul(C, D)), H);
  // conic route: (q-2)*24*N_conic = q^2(q^3-1) * (q+1)q(q-1)(q-2)
  const con = polyMul(polyMul(polyMul(polyMul(C, E), Fq), G), polyMul(K, H));
  const identity = ord.length === con.length && ord.every((x, i) => x === con[i]);
  const table = [];
  for (let q = 3; q <= 64; q += 2) {
    if (!isPrimePowerOdd(q)) continue;
    const Q = BigInt(q);
    const num = (Q * Q + Q + 1n) * (Q * Q + Q) * Q * Q * (Q - 1n) * (Q - 1n);
    const ok = num % 24n === 0n;
    const N = num / 24n;
    table.push({ q, N: N.toString(), T4: (3n * N).toString(),
                 T5: (3n * (Q - 3n) * N).toString(), T6: ((Q - 3n) * (Q - 3n) * N).toString(),
                 integer: ok });
  }
  return { identity_routes: identity, table };
}

// ---------- phase drivers ----------
function phaseP1() {
  const ex = [];
  const checks = [];
  for (const q of [3, 5, 7]) {
    const r = exhaustiveOdd(q, true);
    ex.push(r);
    checks.push(mkCheck('C1-' + q, 'exhaustive arc count == closed form N_quad(q)', r.arcs_match, { n: r.n_arcs, expected: r.n_arcs_expected }));
    checks.push(mkCheck('C2-' + q, 'diagonal points distinct & non-collinear & sides avoid vertices (all arcs)', r.bad_distinct === 0 && r.bad_noncollinear === 0 && r.bad_side_avoid === 0, { bad_distinct: r.bad_distinct, bad_noncollinear: r.bad_noncollinear, bad_side_avoid: r.bad_side_avoid }));
    checks.push(mkCheck('C3-' + q, 'per-arc histogram {3, 3(q-3), (q-3)^2} + S-avoiding line count + u=6-held (full sweep, every arc)', r.sweep_histogram_const && r.u_direct_match, { T4: r.T4, T5: r.T5, T6: r.T6 }));
    checks.push(mkCheck('C4-' + q, 'totals T4/T5/T6 == closed forms', r.T4 === r.T4_expected && r.T5 === r.T5_expected && r.T6 === r.T6_expected, { T4: r.T4, T5: r.T5, T6: r.T6 }));
  }
  checks.push(mkCheck('C5', 'T4(5)=46500 and T4(7)=703836 match K1445 published contrast counts', ex[1].T4 === 46500 && ex[2].T4 === 703836, { q5: ex[1].T4, q7: ex[2].T4 }));
  return { checks, data: { exhaustive_sweep: ex, k1445_consistency: { q5: ex[1].T4, q7: ex[2].T4 } } };
}
function phaseP2() {
  const exF = [];
  const checks = [];
  for (const q of [9, 11]) {
    const r = exhaustiveFacts(q);
    exF.push(r);
    checks.push(mkCheck('C6-' + q, 'exhaustive arc count == N_quad(q) + diagonal facts (distinct / non-collinear / sides avoid vertices)', r.arcs_match && r.bad_distinct === 0 && r.bad_noncollinear === 0 && r.bad_side_avoid === 0, r));
  }
  return { checks, data: { exhaustive_facts: exF } };
}
function phaseP3() {
  const samp = [];
  const checks = [];
  const spec = [[9, 20000], [11, 20000], [13, 20000], [17, 5000], [19, 3000], [23, 2000], [25, 2000]];
  for (const [q, n] of spec) {
    const r = sampledSweep(q, n);
    samp.push(r);
    checks.push(mkCheck('C7-' + q, 'sampled per-arc histogram {3, 3(q-3), (q-3)^2} + u=6-held', r.bad_histogram === 0 && r.u_direct_mismatch === 0, r));
  }
  return { checks, data: { sampled_sweep: samp } };
}
function phaseP4() {
  const con = [];
  const checks = [];
  for (const [q, n] of [[5, 500], [7, 200]]) {
    const r = conicRoute(q, n);
    con.push(r);
    checks.push(mkCheck('C8-' + q, 'conic route: #nondegenerate conics == q^2(q^3-1), conics through a 4-arc == q-2, N routes match', r.conics_match && r.arcs_through_bad === 0 && r.N_match, r));
  }
  return { checks, data: { conic_route: con } };
}
function phaseP5() {
  const c2 = [];
  const checks = [];
  for (const q of [4, 8, 16, 32]) {
    const r = char2Sample(q, 5000);
    c2.push(r);
    checks.push(mkCheck('C9-' + q, 'char2: diagonal points collinear 100%, held=2 lines absent, u=6-held (K1445 Thm D re-derivation)', r.diag_collinear_bad === 0 && r.held2_lines === 0 && r.u_direct_mismatch === 0, r));
  }
  return { checks, data: { char2_contrast: c2 } };
}
function phaseP6() {
  const cf = closedForms();
  const checks = [
    mkCheck('C10a', 'polynomial identity: ordered-route numerator x (q-2) == conic-route numerator x (q-2) [exact integer coefficients]', cf.identity_routes, null),
    mkCheck('C10b', 'N_quad(q) integer for all odd prime powers <= 64 (24 | numerator)', cf.table.every((e) => e.integer), cf.table.length),
  ];
  return { checks, data: { closed_form: cf } };
}

// ---------- main dispatch (phases only; no 'all' mode to stay inside timeouts) ----------
const PHASES = { p1: phaseP1, p2: phaseP2, p3: phaseP3, p4: phaseP4, p5: phaseP5, p6: phaseP6 };
function main() {
  const arg = process.argv[2] || 'p1';
  if (arg === 'merge') {
    const checks = [];
    const data = {};
    const order = ['p1', 'p2', 'p3', 'p4', 'p5', 'p6'];
    const dataKey = { p1: 'phase1', p2: 'phase2', p3: 'phase3', p4: 'phase4', p5: 'phase5', p6: 'phase6' };
    for (const ph of order) {
      const part = JSON.parse(fs.readFileSync(path.join(OUTDIR, 'part_' + ph + '.json'), 'utf8'));
      for (const c of part.checks) checks.push(c);
      data[dataKey[ph]] = part.data;
    }
    const allPass = checks.every((c) => c.pass);
    const out = {
      kit: 'K1446',
      generated_by: 'probe_k1446.js (phased)',
      deterministic: 'LCG seed 0x12345678, fixed iteration orders, no Date/random in data paths',
      all_pass: allPass,
      n_checks: checks.length,
      checks,
      data,
    };
    fs.writeFileSync(path.join(OUTDIR, 'probe_k1446.json'), JSON.stringify(out, null, 1) + '\n');
    process.stdout.write('K1446 probe merge: ' + checks.length + ' checks, all_pass=' + allPass + '\n');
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
