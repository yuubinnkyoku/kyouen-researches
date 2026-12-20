'use strict';
// prescan10.js — s=10 ep<0 (phi in (pi/21, pi/20)) q0 rank prescan (fast lane s11, 0500z second task)
// Enumerates all C(26,5)=65,780 5-sets of model_points(6,A,B) at every s=10 ep<0 spot
// (B<=BMAX), identifies the below-boxq0 achieved values as atom-linear forms
// (exact BigInt), counts rank / distinct totals, detects conditional (crossing)
// values and refines their crossings in float. K2689 observed rank >= 23 for s=10.
const { model_points, box5, cipow } = require('./model.js');

const K = 6; // s=10 -> k=6, M = N^6, atoms r=1..6 (f_{2r}, g_{2r}) + const
const NA = 2 * K + 1; // 13
function atomName(i) {
  if (i === NA - 1) return '1';
  const r = Math.floor(i / 2) + 1;
  return (i % 2 === 0 ? 'f' : 'g') + (2 * r);
}
function atomsInt(A, B) {
  const N = BigInt(A * A + B * B);
  const z = [BigInt(A), BigInt(B)];
  const out = [];
  for (let r = 1; r <= K; r++) {
    const [re, im] = cipow(z, 2 * r);
    let np = 1n; for (let i = 0; i < K - r; i++) np *= N;
    out.push(np * (im - re)); // f_{2r}
    out.push(np * (re + im)); // g_{2r}
  }
  let nk = 1n; for (let i = 0; i < K; i++) nk *= N;
  out.push(nk);
  return out;
}
function boxq0Int(A, B) { // g_{s+2} + g_2 = g12 + g2 (K=6)
  const N = BigInt(A * A + B * B);
  const z = [BigInt(A), BigInt(B)];
  const z12 = cipow(z, 12), z2 = cipow(z, 2);
  let n5 = 1n; for (let i = 0; i < K - 1; i++) n5 *= N;
  return (z12[1] + z12[0]) + n5 * (z2[1] + z2[0]);
}
function buildCandidates() {
  const cands = [];
  for (let p = 0; p < NA; p++) for (const s of [1, -1]) {
    const c = new Array(NA).fill(0); c[p] = 2 * s;
    cands.push({ c, name: (s > 0 ? '2+' : '2-') + atomName(p) });
  }
  for (let p = 0; p < NA; p++) for (let q = p + 1; q < NA; q++)
    for (const sp of [1, -1]) for (const sq of [1, -1]) {
      const c = new Array(NA).fill(0); c[p] = sp; c[q] = sq;
      cands.push({ c, name: (sp > 0 ? '+' : '-') + atomName(p) + (sq > 0 ? '+' : '-') + atomName(q) });
    }
  return cands;
}
function gcd(a, b) { while (b) { const t = a % b; a = b; b = t; } return a; }

// float trig value of a coefficient vector at phi
function trigVal(cvec, phi) {
  let v = 0;
  for (let i = 0; i < NA - 1; i++) {
    const r = Math.floor(i / 2) + 1;
    const s = Math.sin(2 * r * phi), co = Math.cos(2 * r * phi);
    v += cvec[i] * (i % 2 === 0 ? s - co : s + co);
  }
  v += cvec[NA - 1];
  return v;
}

function main() {
  const BMAX = parseInt(process.argv[2] || '30');  const tLo = 1 / Math.tan(Math.PI / 20), tHi = 1 / Math.tan(Math.PI / 21); // (6.3138, 6.6342)
  const cands = buildCandidates();
  const spots = [];
  for (let B = 1; B <= BMAX; B++) {
    for (let A = Math.ceil(tLo * B); A <= Math.floor(tHi * B); A++) {
      if (gcd(A, B) !== 1) continue;
      const z10 = cipow([BigInt(A), BigInt(B)], 10);
      if (z10[0] <= 0n) continue; // ep<0 <=> Re(z^10) > 0
      const phi = Math.atan(B / A);
      if (!(phi > Math.PI / 21 && phi < Math.PI / 20)) continue;
      spots.push({ A, B, t: A / B });
    }
  }
  const perSpot = [];
  const formMatches = new Map(); // formName -> {cvec, count}
  const valueForms = new Map(); // spotKey -> Map(valueStr -> [formNames])
  for (const sp of spots) {
    const pts = model_points(K, sp.A, sp.B);
    const n = pts.length; // 26
    const bq0 = boxq0Int(sp.A, sp.B);
    // enumerate all 5-subsets
    const vals = new Map(); // valueStr -> count
    let below = 0, q0count = 0;
    const idx = [0, 0, 0, 0, 0];
    for (let a = 0; a < n - 4; a++) for (let b = a + 1; b < n - 3; b++)
      for (let c = b + 1; c < n - 2; c++) for (let d = c + 1; d < n - 1; d++)
        for (let e = d + 1; e < n; e++) {
          const v = box5(pts, [a, b, c, d, e]);
          const vs = v.toString();
          const cnt = (vals.get(vs) || 0) + 1;
          vals.set(vs, cnt);
          if (v === bq0) q0count++;
        }
    // distinct values vs bq0
    const belowVals = [], aboveVals = [];
    for (const [vs, cnt] of vals) {
      const v = BigInt(vs);
      if (v < bq0) belowVals.push({ v, cnt }); else if (v > bq0) aboveVals.push({ v, cnt });
    }
    // identify below values via candidate forms (exact)
    const atoms = atomsInt(sp.A, sp.B);
    const candVal = new Map(); // valueStr -> [names]
    for (const cd of cands) {
      let v = 0n;
      for (let i = 0; i < NA; i++) v += BigInt(cd.c[i]) * atoms[i];
      const vs = v.toString();
      if (!candVal.has(vs)) candVal.set(vs, []);
      candVal.get(vs).push(cd.name);
    }
    const ident = [];
    const unident = [];
    for (const { v } of belowVals) {
      const vs = v.toString();
      const names = candVal.get(vs) || [];
      if (names.length) ident.push({ v: vs, forms: names });
      else unident.push(vs);
    }
    for (const it of ident) for (const nm of it.forms) {
      if (!formMatches.has(nm)) formMatches.set(nm, 0);
      formMatches.set(nm, formMatches.get(nm) + 1);
    }
    perSpot.push({
      A: sp.A, B: sp.B, t: sp.t,
      distinctTotal: vals.size, below: belowVals.length, rank: belowVals.length + 1,
      q0count, unidentified: unident.length,
      belowForms: ident.map((x) => x.forms[0]).sort(),
      belowFormsAll: ident.map((x) => x.forms.join('|')).sort(),
    });
  }
  // aggregate: forms present at every spot vs conditional
  const always = [], conditional = [];
  for (const [nm, cnt] of formMatches) (cnt === spots.length ? always : conditional).push({ name: nm, count: cnt });
  always.sort((x, y) => x.name < y.name ? -1 : 1);
  conditional.sort((x, y) => x.count - y.count);

  // rank distribution
  const rankDist = new Map();
  for (const p of perSpot) rankDist.set(p.rank, (rankDist.get(p.rank) || 0) + 1);

  const out = {
    generated: new Date().toISOString(),
    window: { tLo, tHi, phiLo: 'pi/21', phiHi: 'pi/20' },
    spots: spots.length, BMAX,
    rankDistribution: [...rankDist.entries()].map(([r, c]) => ({ rank: r, count: c })).sort((a, b) => a.rank - b.rank),
    distinctTotalInvariant: new Set(perSpot.map((p) => p.distinctTotal)).size === 1,
    distinctTotal: perSpot.length ? perSpot[0].distinctTotal : null,
    unidentifiedTotal: perSpot.reduce((a, p) => a + p.unidentified, 0),
    alwaysForms: always.map((x) => x.name),
    conditionalForms: conditional,
    perSpot: perSpot.map((p) => ({ A: p.A, B: p.B, t: p.t, rank: p.rank, below: p.below, belowForms: p.belowForms })),
  };

  // ---------- crossing scan (float dense) + integer polynomial prescan ----------
  // values of interest: all below-set forms (always + conditional) + boxq0
  const formCvec = new Map();
  for (const cd of cands) formCvec.set(cd.name, cd.c);
  const boxq0Name = '+g12+g2';
  const boxq0Cvec = new Array(NA).fill(0);
  boxq0Cvec[2 * (K - 1) + 1] = 1; // g12: idx 2*(6-1)+1 = 11
  boxq0Cvec[2 * (1 - 1) + 1] = 1; // g2: idx 1
  formCvec.set(boxq0Name, boxq0Cvec);
  const names = [...always.map((x) => x.name), ...conditional.map((x) => x.name), boxq0Name];

  // dense scan for order flips
  const NS = 4000;
  const ts = [];
  for (let i = 0; i <= NS; i++) ts.push(tLo + (tHi - tLo) * i / NS);
  const valsAt = (t) => {
    const phi = Math.atan(1 / t);
    return names.map((nm) => trigVal(formCvec.get(nm), phi));
  };
  const v0 = valsAt(ts[0]);
  const crossings = [];
  for (let i = 0; i < names.length; i++) for (let j = i + 1; j < names.length; j++) {
    let prev = v0[i] - v0[j]; const flips = [];
    for (let k = 1; k <= NS; k++) {
      const vk = valsAt(ts[k]);
      const d = vk[i] - vk[j];
      if ((prev < 0) !== (d < 0) && prev !== 0) flips.push(ts[k]);
      prev = d;
    }
    if (flips.length) crossings.push({ pair: [names[i], names[j]], count: flips.length, tApprox: flips });
  }
  // refine each crossing by float bisection (first flip of each pair)
  for (const cr of crossings) {
    const [ni, nj] = cr.pair;
    const f = (t) => { const phi = Math.atan(1 / t); return trigVal(formCvec.get(ni), phi) - trigVal(formCvec.get(nj), phi); };
    let lo = cr.tApprox[0] - (tHi - tLo) / NS, hi = cr.tApprox[0];
    if (lo < tLo) lo = tLo;
    for (let it = 0; it < 80; it++) {
      const mid = (lo + hi) / 2;
      if ((f(mid) < 0) === (f(lo) < 0)) lo = mid; else hi = mid;
    }
    cr.tRefined = (lo + hi) / 2;
  }
  // dedup crossings whose difference functions are identical (A-B == C-D as cvecs)
  const dkey = (ni, nj) => {
    const d = formCvec.get(ni).map((x, k2) => x - formCvec.get(nj)[k2]);
    let flip = 1; for (const x of d) { if (x !== 0) { flip = x > 0 ? 1 : -1; break; } }
    return d.map((x) => x * flip).join(',');
  };
  const seenD = new Map();
  const dedup = [];
  for (const cr of crossings) {
    const key = dkey(cr.pair[0], cr.pair[1]);
    if (seenD.has(key)) { seenD.get(key).dupOf.push(cr.pair[0] + ' x ' + cr.pair[1]); continue; }
    const entry = { pair: cr.pair[0] + ' x ' + cr.pair[1], dkey: key, dupOf: [], tRefined: cr.tRefined };
    seenD.set(key, entry); dedup.push(entry);
  }
  dedup.sort((a, b) => a.tRefined - b.tRefined);
  for (const e of dedup) {
    e.boundary = (Math.abs(e.tRefined - tLo) < 1e-4) || (Math.abs(e.tRefined - tHi) < 1e-4);
  }
  out.crossings = dedup.map((e) => ({ pair: e.pair, duplicates: e.dupOf, tRefined: e.tRefined, boundary: e.boundary }));
  out.crossingCount = { labeled: crossings.length, distinct: dedup.length, interior: dedup.filter((e) => !e.boundary).length, boundary: dedup.filter((e) => e.boundary).length };

  // ---------- integer polynomial prescan: P(t) = (1+t^2)^6 * (v_i - v_j), deg<=12 ----------
  const trim = (a) => { let n = a.length; while (n > 0 && a[n - 1] === 0n) n--; return a.slice(0, n); };
  const padd = (a, b) => { const n = Math.max(a.length, b.length), r = new Array(n).fill(0n);
    for (let i = 0; i < a.length; i++) r[i] += a[i]; for (let i = 0; i < b.length; i++) r[i] += b[i]; return trim(r); };
  const psub = (a, b) => { const n = Math.max(a.length, b.length), r = new Array(n).fill(0n);
    for (let i = 0; i < a.length; i++) r[i] += a[i]; for (let i = 0; i < b.length; i++) r[i] -= b[i]; return trim(r); };
  const pmul = (a, b) => { if (!a.length || !b.length) return [];
    const r = new Array(a.length + b.length - 1).fill(0n);
    for (let i = 0; i < a.length; i++) for (let j = 0; j < b.length; j++) r[i + j] += a[i] * b[j];
    return trim(r); };
  const pscale = (a, k) => trim(a.map((c) => c * k));
  const onePt2 = [1n, 0n, 1n];
  const pow1Pt2 = (k) => { let r = [1n]; for (let i = 0; i < k; i++) r = pmul(r, onePt2); return r; };
  const cmul = (a, b) => ({ re: psub(pmul(a.re, b.re), pmul(a.im, b.im)), im: padd(pmul(a.re, b.im), pmul(a.im, b.re)) });
  const W2 = { re: [-1n, 0n, 1n], im: [0n, 2n] };
  const cpowCache = [null, W2];
  const cpow = (r) => { if (cpowCache[r]) return cpowCache[r]; let w = W2;
    for (let k = 2; k <= r; k++) w = cmul(w, W2); cpowCache[r] = w; return w; };
  const fNum = (r) => psub(cpow(r).im, cpow(r).re);
  const gNum = (r) => padd(cpow(r).im, cpow(r).re);
  // P for a cvec difference (d = cvec_i - cvec_j over atoms), K=6
  function Pof(d) {
    let acc = [];
    for (let i = 0; i < NA; i++) {
      if (d[i] === 0) continue;
      let num, k;
      if (i === NA - 1) { num = [BigInt(d[i])]; k = K; }
      else {
        const rr = Math.floor(i / 2) + 1;
        num = pscale(i % 2 === 0 ? fNum(rr) : gNum(rr), BigInt(d[i]));
        k = K - rr;
      }
      acc = padd(acc, pmul(num, pow1Pt2(k)));
    }
    return acc;
  }
  // exact spot check: P(A/B)*B^12 === integer value difference
  const pdeg = (a) => a.length - 1;
  function PevalRat(p, An, Bd) { const d = pdeg(p); let s = 0n;
    for (let i = 0; i <= d; i++) s += p[i] * An ** BigInt(i) * Bd ** BigInt(d - i); return s; }
  const spotChecks = [];
  let spotBad = 0;
  for (const cr of crossings.slice(0, 12)) {
    const [ni, nj] = cr.pair;
    const di = formCvec.get(ni), dj = formCvec.get(nj);
    const d = di.map((x, k2) => x - dj[k2]);
    const P = Pof(d);
    for (const sp of spots.slice(0, 6)) {
      const atoms = atomsInt(sp.A, sp.B);
      let vi = 0n, vj = 0n;
      for (let k2 = 0; k2 < NA; k2++) { vi += BigInt(di[k2]) * atoms[k2]; vj += BigInt(dj[k2]) * atoms[k2]; }
      const pv = PevalRat(P, BigInt(sp.A), BigInt(sp.B));
      if (pv !== vi - vj) spotBad++;
    }
  }
  out.polySpotCheck = { pairsChecked: Math.min(crossings.length, 12), spotsPerPair: Math.min(spots.length, 6), mismatches: spotBad };

  // pairwise gcd among crossing polynomials (coincidence prescan)
  const bg = (a, b) => { while (b) { const t = a % b; a = b; b = t; } return a < 0n ? -a : a; };
  const content = (a) => { let g = 0n; for (const c of a) g = bg(g, c < 0n ? -c : c); return g || 1n; };
  const pp = (a) => { const g = content(a); return a.map((c) => c / g); };
  const pdivmod = (a, b) => { const db = pdeg(b), lcb = b[db]; let r = trim(a.slice());
    while (r.length && pdeg(r) >= db) { const dr = pdeg(r), sh = dr - db, coef = r[dr];
      const nr = pscale(r, lcb); for (let i = 0; i <= db; i++) nr[i + sh] -= coef * b[i]; r = trim(nr); } return r; };
  const pgcd = (a, b) => { a = pp(a); b = pp(b); if (!a.length) return b; if (!b.length) return a;
    while (b.length > 0) { const r = pdivmod(a, b); if (!r.length) return b; a = b; b = pp(r); } return a; };
  const crossPolys = dedup.map((e) => {
    const d = e.dkey.split(',').map(Number);
    return { pair: e.pair, tRefined: e.tRefined, boundary: e.boundary, P: Pof(d) };
  });
  // reduced polys: divide out all (1+t^2) artifacts
  for (const c of crossPolys) {
    let p = c.P.slice(), m = 0;
    for (;;) { const r = pdivmod(p, onePt2); if (r.length === 0 && pdeg(p) >= 2) {
      const d = pdeg(p); const q = new Array(d - 1).fill(0n);
      const pc = p.slice();
      for (let i = d; i >= 2; i--) { q[i - 2] = pc[i]; pc[i - 2] -= pc[i]; }
      p = trim(q); m++;
    } else break; }
    c.onePt2Power = m; c.reduced = p;
  }
  out.crossingPolys = crossPolys.map((c) => ({
    pair: c.pair, tRefined: c.tRefined, boundary: c.boundary,
    deg: pdeg(c.P), onePt2Power: c.onePt2Power, reducedDeg: pdeg(c.reduced),
    reducedCoeffs: c.reduced.map(String),
  }));
  // pairwise gcd among REDUCED polys of distinct crossings (real coincidence prescan)
  const gcdTable = [];
  for (let i = 0; i < crossPolys.length; i++) for (let j2 = i + 1; j2 < crossPolys.length; j2++) {
    const gg = pgcd(crossPolys[i].reduced, crossPolys[j2].reduced);
    if (pdeg(gg) >= 1) gcdTable.push({
      pairA: crossPolys[i].pair, tA: crossPolys[i].tRefined,
      pairB: crossPolys[j2].pair, tB: crossPolys[j2].tRefined,
      gcdDeg: pdeg(gg), gcdCoeffs: gg.map(String),
      samePoint: Math.abs(crossPolys[i].tRefined - crossPolys[j2].tRefined) < 1e-9,
    });
  }
  out.crossingPolyGcdReduced = gcdTable;

  console.log(JSON.stringify(out, null, 1));
}
main();
