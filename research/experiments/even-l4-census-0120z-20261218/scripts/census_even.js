#!/usr/bin/env node
// census_even.js — 2026-12-18 0120z session (high-speed lane), even-q0 L4 census.
//
// Machine census of the EVEN-q0 analogue of the K2563 lemmas:
//   E1 (generalized 4|M imprimitivity): for ANY even q0, M ≡ 0 mod 4 admits
//      no primitive class mod q0 (all reps z are even-even, so any residue
//      rho with reps has gcd(rho,q0) >= 2). Direct pass over 4|M, plus the
//      image pass: v2(M)=1 source classes have image reps (1+i)z of 2M with
//      v2=2, so all image residues mod 2q0 are imprimitive.
//   E1img (image primitivity, odd-M sources): every hit image residue of an
//      odd-M primitive class is primitive mod 2q0 (p | q0 dividing both
//      coords of (1+i)z for all class reps would force p | gcd(rho,q0)=1).
//   E2 (image split criterion): for even k and an odd-M primitive k-class C,
//      the (1+i)-image reps split into at most two residue classes mod 2k,
//      and the image class point sets are T(C0) and T(C1)-(1/2,1/2) up to
//      integer translation, where T(x,y)=((x-y)/2,(x+y)/2) and C0/C1 are the
//      parts of C by (Px-Py) parity (K2598's formulation, verified
//      point-set-exactly on every class).
//   L3p (per-part span identity): ncut5(D) = ndiagMin(Cpart)/2 + 1 for each
//      matched image part with >= 5 points.
//   C1 (L4-even conjecture): ndiagMin(C) <= 2*ncut5(C) - 4 for primitive
//      classes of odd M mod even q0 >= 4 with >= 5 points. K2563 proved L4
//      only for odd q0 >= 3; the even-q0 case is open and is a crux of the
//      even-side doubling dichotomy. This census measures it.
//   Sanity anchors: ncut5(C) >= first(q0) and ncut5(D) >= first(2q0) for
//      every census class / admissible image part (first = published
//      certified values), plus min-over-census == first(q0) for small q0
//      whose winner M is inside the census range.
//
// Reused from the published 0530z kit verify_doubling.js (sha256-verified
// blob): reps(), the exact windowed ncut5()/ndiagMin() search (here with an
// added greedy initial bound), gcd3, isqrt. Class grouping is re-derived
// locally (keeps imprimitive residues, unlike classesOf).
'use strict';
const fs = require('fs');

const MUT = {
  spanPlusTwo: process.env.MUT_A === '1',   // MUT-A: ncut5 off-by-one (span+2)
  flipSplit: process.env.MUT_B === '1',    // MUT-B: split parity corrupted
  dropPrim: process.env.MUT_C === '1',     // MUT-C: primitivity filter removed
};

function gcd3(a, b, c) {
  function g(a, b) { a = Math.abs(a); b = Math.abs(b); while (b) { [a, b] = [b, a % b]; } return a; }
  return g(g(a, b), c);
}
function isqrt(n) { if (n < 0) return -1; let r = Math.floor(Math.sqrt(n)); while (r * r > n) r--; while ((r + 1) * (r + 1) <= n) r++; return r; }

// all representations x^2+y^2=M (from 0530z verify_doubling.js)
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

function spanOf(pts) {
  let mn0 = Infinity, mx0 = -Infinity, mn1 = Infinity, mx1 = -Infinity;
  for (const p of pts) {
    if (p[0] < mn0) mn0 = p[0]; if (p[0] > mx0) mx0 = p[0];
    if (p[1] < mn1) mn1 = p[1]; if (p[1] > mx1) mx1 = p[1];
  }
  return Math.max(mx0 - mn0, mx1 - mn1);
}

// greedy initial bound: min span over 5 consecutive points sorted by x and by y
function greedySpan5(pts) {
  let best = Infinity;
  for (const key of [0, 1]) {
    const s = pts.slice().sort((a, b) => a[key] - b[key]);
    for (let i = 0; i + 4 < s.length; i++) {
      const v = spanOf(s.slice(i, i + 5)) + 1;
      if (v < best) best = v;
    }
  }
  return best;
}

// exact ncut5 = min over 5-subsets of max(W,H)+1 (windowed search from 0530z kit + greedy bound)
function ncut5(pts) {
  if (pts.length < 5) return Infinity;
  let best = greedySpan5(pts);
  const n = pts.length;
  const byX = pts.slice().sort((a, b) => a[0] - b[0] || a[1] - b[1]);
  for (let lo = 0; lo < n; lo++) {
    let hi = lo;
    while (hi < n && byX[hi][0] - byX[lo][0] <= best - 1) hi++;
    const win = byX.slice(lo, hi);
    const m = win.length;
    if (m < 5) continue;
    function rec(start, chosen, minx, maxx, miny, maxy) {
      if (chosen === 5) {
        const s = Math.max(maxx - minx, maxy - miny) + 1;
        if (s < best) best = s;
        return;
      }
      if (m - start < 5 - chosen) return;
      for (let i = start; i < m; i++) {
        const p = win[i];
        const nx0 = Math.min(minx, p[0]), nx1 = Math.max(maxx, p[0]);
        const ny0 = Math.min(miny, p[1]), ny1 = Math.max(maxy, p[1]);
        if (Math.max(nx1 - nx0, ny1 - ny0) + 1 >= best) continue;
        rec(i + 1, chosen + 1, nx0, nx1, ny0, ny1);
      }
    }
    rec(0, 0, Infinity, -Infinity, Infinity, -Infinity);
  }
  return MUT.spanPlusTwo ? best + 1 : best; // MUT-A: reported value shifted +1
}

// exact ndiagMin = min over 5-subsets of max(range(x-y), range(x+y))
function ndiagMin(pts) {
  if (pts.length < 5) return Infinity;
  const uv = pts.map(p => [p[0] - p[1], p[0] + p[1]]);
  let best = Infinity;
  for (const key of [0, 1]) {
    const s = uv.slice().sort((a, b) => a[key] - b[key]);
    for (let i = 0; i + 4 < s.length; i++) {
      const v = spanOf(s.slice(i, i + 5));
      if (v < best) best = v;
    }
  }
  const n = uv.length;
  const byU = uv.slice().sort((a, b) => a[0] - b[0] || a[1] - b[1]);
  for (let lo = 0; lo < n; lo++) {
    let hi = lo;
    while (hi < n && byU[hi][0] - byU[lo][0] <= best) hi++;
    const win = byU.slice(lo, hi);
    const m = win.length;
    if (m < 5) continue;
    function rec(start, chosen, minu, maxu, minv, maxv) {
      if (chosen === 5) {
        const s = Math.max(maxu - minu, maxv - minv);
        if (s < best) best = s;
        return;
      }
      if (m - start < 5 - chosen) return;
      for (let i = start; i < m; i++) {
        const p = win[i];
        const nu0 = Math.min(minu, p[0]), nu1 = Math.max(maxu, p[0]);
        const nv0 = Math.min(minv, p[1]), nv1 = Math.max(maxv, p[1]);
        if (Math.max(nu1 - nu0, nv1 - nv0) >= best) continue;
        rec(i + 1, chosen + 1, nu0, nu1, nv0, nv1);
      }
    }
    rec(0, 0, Infinity, -Infinity, Infinity, -Infinity);
  }
  return best;
}

// group reps by residue mod q0, keep ALL residues with primitive flag
function groupAll(rs, q0) {
  const map = new Map();
  for (const [x, y] of rs) {
    const kx = ((x % q0) + q0) % q0, ky = ((y % q0) + q0) % q0;
    const key = kx + ',' + ky;
    if (!map.has(key)) map.set(key, { rho: [kx, ky], reps: [] });
    map.get(key).reps.push([x, y]);
  }
  const out = [];
  for (const { rho, reps: rr } of map.values()) {
    const prim = MUT.dropPrim ? true : gcd3(rho[0], rho[1], q0) === 1; // MUT-C
    const wx = (q0 - rho[0]) % q0, wy = (q0 - rho[1]) % q0;
    const pts = rr.map(([x, y]) => [(x + wx) / q0, (y + wy) / q0]);
    for (const [px, py] of pts) { if (!Number.isInteger(px) || !Number.isInteger(py)) throw new Error('non-integer point q0=' + q0); }
    out.push({ rho, w0: [wx, wy], prim, pts });
  }
  return out;
}

// normalized point set (translation-invariant key) for E2 comparison
function normKey(pts) {
  const s = pts.slice().sort((a, b) => a[0] - b[0] || a[1] - b[1]);
  const bx = s[0][0], by = s[0][1];
  return s.map(p => (p[0] - bx) + ':' + (p[1] - by)).join('|');
}

function main() {
  const t0 = Date.now();
  const dataDir = __dirname + '/../data/';
  const outDir = process.env.OUTDIR || (__dirname + '/../outputs/');
  const firstTab = JSON.parse(fs.readFileSync(dataDir + 'first-even.json', 'utf8')).first;

  const QMAX = parseInt(process.env.QMAX || '64', 10);
  const MMAX = parseInt(process.env.MMAX || '1000000', 10);
  const qList = [];
  for (let q = 4; q <= QMAX; q += 2) qList.push(q);

  const agg = {
    config: { qRange: '4..' + QMAX + ' even', mRange: '5..' + MMAX + ' (M%4!=0)', mut: MUT },
    e1Direct: { mChecked: 0, primitiveClasses: 0, example: null },
    classes: 0, classesOddM: 0, classesV2M1: 0,
    l4even: { checked: 0, violations: 0, minSlack: Infinity, minSlackCase: null, slackHist: {} },
    l4v2m1: { checked: 0, violations: 0, minSlack: Infinity, minSlackCase: null, slackHist: {} },
    e2: { checked: 0, pointSetMatch: 0, sizeMatch: 0, imgPrimFails: 0, fails: [] },
    l3p: { checked: 0, fails: [] },
    e1Image: { checked: 0, allImprimitive: 0, fails: [] },
    sanity: { nGeFirst: 0, nEqFirst: 0, ndGeFirst2: 0, fails: [] },
    imgParts: { partsGE5: 0, minNcut5D: Infinity, minNcut5DCase: null, examples: [] },
    hardCases: [],
    perQ0: {},
    sample: [],
  };
  let sampleCounter = 0;

  // diagnostics for hard cases: span-optimal 5-subset Q* geometry
  function diagOpt(pts) {
    const n = pts.length;
    let best = Infinity, bestQ = null;
    const idx = pts.map((p, i) => i);
    function rec(start, chosen) {
      if (chosen.length === 5) {
        let mnx = Infinity, mxx = -Infinity, mny = Infinity, mxy = -Infinity;
        for (const i of chosen) { const p = pts[i]; if (p[0] < mnx) mnx = p[0]; if (p[0] > mxx) mxx = p[0]; if (p[1] < mny) mny = p[1]; if (p[1] > mxy) mxy = p[1]; }
        const s = Math.max(mxx - mnx, mxy - mny);
        if (s < best) { best = s; bestQ = chosen.slice(); }
        return;
      }
      if (n - start < 5 - chosen.length) return;
      for (let i = start; i < n; i++) { chosen.push(idx[i]); rec(i + 1, chosen); chosen.pop(); }
    }
    rec(0, []);
    const Q = bestQ.map(i => pts[i]);
    let mnx = Infinity, mxx = -Infinity, mny = Infinity, mxy = -Infinity;
    for (const p of Q) { if (p[0] < mnx) mnx = p[0]; if (p[0] > mxx) mxx = p[0]; if (p[1] < mny) mny = p[1]; if (p[1] > mxy) mxy = p[1]; }
    let mnU = Infinity, mxU = -Infinity, mnV = Infinity, mxV = -Infinity;
    for (const p of Q) { const u = p[0] - p[1], v = p[0] + p[1]; if (u < mnU) mnU = u; if (u > mxU) mxU = u; if (v < mnV) mnV = v; if (v > mxV) mxV = v; }
    const has = (x, y) => Q.some(p => p[0] === x && p[1] === y);
    return {
      W: mxx - mnx, H: mxy - mny, ndQ: Math.max(mxU - mnU, mxV - mnV),
      square: (mxx - mnx) === (mxy - mny),
      swNE: has(mnx, mny) && has(mxx, mxy),
      nwSE: has(mnx, mxy) && has(mxx, mny),
    };
  }

  // ---------- Pass 1: E1 direct (M % 4 == 0) ----------
  for (let M = 8; M <= 200000; M += 4) {
    const rs = reps(M);
    if (!rs.length) continue;
    agg.e1Direct.mChecked++;
    for (const q of qList) {
      for (const c of groupAll(rs, q)) {
        if (c.prim) {
          agg.e1Direct.primitiveClasses++;
          if (!agg.e1Direct.example) agg.e1Direct.example = { M, q, rho: c.rho };
        }
      }
    }
  }

  // ---------- Pass 2: main census ----------
  for (let M = 5; M <= MMAX; M++) {
    if (M % 4 === 0 || M % 4 === 3) continue;
    const rs = reps(M);
    if (rs.length < 5) continue;
    for (const q of qList) {
      const first = firstTab[String(q)];
      const first2 = firstTab[String(2 * q)];
      for (const c of groupAll(rs, q)) {
        if (!c.prim || c.pts.length < 5) continue;
        agg.classes++;
        const oddM = M % 2 === 1;
        if (oddM) agg.classesOddM++; else agg.classesV2M1++;
        const n = ncut5(c.pts);
        const nd = ndiagMin(c.pts);
        const slack = 2 * n - 4 - nd;
        if (first !== undefined) {
          if (n >= first) { agg.sanity.nGeFirst++; if (n === first) agg.sanity.nEqFirst++; }
          else agg.sanity.fails.push({ type: 'n<first', q, M, rho: c.rho, n, first });
        }
        const bucket = oddM ? agg.l4even : agg.l4v2m1;
        bucket.checked++;
        if (slack < bucket.minSlack) {
          bucket.minSlack = slack;
          bucket.minSlackCase = { q, M, rho: c.rho, size: c.pts.length, n, nd, slack };
        }
        if (slack < 0) bucket.violations++;
        const sk = String(slack);
        bucket.slackHist[sk] = (bucket.slackHist[sk] || 0) + 1;
        if (((oddM && slack <= 2) || (!oddM && slack < 0)) && agg.hardCases.length < 100) {
          agg.hardCases.push({ q, M, v2: oddM ? 0 : 1, rho: c.rho, size: c.pts.length, n, nd, slack, diag: diagOpt(c.pts) });
        }
        // split parts by (Px-Py) parity
        const par = MUT.flipSplit ? (p => (((p[0] - p[1] + 1) % 2 + 2) % 2)) : (p => (((p[0] - p[1]) % 2 + 2) % 2));
        const C0 = [], C1 = [];
        for (const p of c.pts) (par(p) === 0 ? C0 : C1).push(p);
        // image residues hit by (1+i)z for the reps of THIS class
        const hit = new Map();
        for (const P of c.pts) {
          const zx = q * P[0] - c.w0[0], zy = q * P[1] - c.w0[1];
          if (zx * zx + zy * zy !== M) throw new Error('rep recovery failed q=' + q + ' M=' + M);
          const ax = zx - zy, ay = zx + zy; // (1+i)z, |.|^2 = 2M
          const kx = ((ax % (2 * q)) + 2 * q) % (2 * q), ky = ((ay % (2 * q)) + 2 * q) % (2 * q);
          const key = kx + ',' + ky;
          if (!hit.has(key)) hit.set(key, { rho: [kx, ky], reps: [] });
          hit.get(key).reps.push([ax, ay]);
        }
        const rec = { q, M, v2: oddM ? 0 : 1, rho: c.rho, size: c.pts.length, n, nd, slack, e0: C0.length, e1: C1.length, img: [] };
        if (!oddM) {
          // E1 image: all hit residues imprimitive mod 2q
          agg.e1Image.checked++;
          let allImp = true;
          for (const d of hit.values()) {
            const g = gcd3(d.rho[0], d.rho[1], 2 * q);
            if (g === 1) allImp = false;
            rec.img.push({ rho: d.rho, size: d.reps.length, prim: g === 1 });
          }
          if (allImp) agg.e1Image.allImprimitive++;
          else if (agg.e1Image.fails.length < 10) agg.e1Image.fails.push({ q, M, rho: c.rho });
        } else {
          // E2: image classes = parity parts, point-set exact; image residues primitive
          agg.e2.checked++;
          const expect0 = C0.map(p => [(p[0] - p[1]) / 2, (p[0] + p[1]) / 2]);
          const expect1 = C1.map(p => [(p[0] - p[1] - 1) / 2, (p[0] + p[1] - 1) / 2]);
          for (const p of expect0.concat(expect1)) if (!Number.isInteger(p[0]) || !Number.isInteger(p[1])) throw new Error('E2 integrality q=' + q + ' M=' + M);
          let ok = true;
          const k0 = C0.length ? normKey(expect0) : null;
          const k1 = C1.length ? normKey(expect1) : null;
          for (const d of hit.values()) {
            const g = gcd3(d.rho[0], d.rho[1], 2 * q);
            if (g !== 1) agg.e2.imgPrimFails++;
            const wx = (2 * q - d.rho[0]) % (2 * q), wy = (2 * q - d.rho[1]) % (2 * q);
            const dPts = d.reps.map(([ax, ay]) => [(ax + wx) / (2 * q), (ay + wy) / (2 * q)]);
            for (const p of dPts) if (!Number.isInteger(p[0]) || !Number.isInteger(p[1])) throw new Error('img non-integer q=' + q + ' M=' + M);
            const k = normKey(dPts);
            const match0 = k0 !== null && k === k0, match1 = k1 !== null && k === k1;
            if (!match0 && !match1) ok = false;
            const which = match0 ? 'C0' : (match1 ? 'C1' : 'none');
            rec.img.push({ rho: d.rho, size: dPts.length, prim: g === 1, match: which });
            if (dPts.length >= 5 && which !== 'none') {
              const nD = ncut5(dPts);
              const part = which === 'C0' ? C0 : C1;
              const ndPart = ndiagMin(part);
              agg.l3p.checked++;
              if (nD !== ndPart / 2 + 1) agg.l3p.fails.push({ q, M, rho: c.rho, imgRho: d.rho, nD, ndPart });
              if (first2 !== undefined) {
                if (nD >= first2) agg.sanity.ndGeFirst2++;
                else agg.sanity.fails.push({ type: 'nD<first2', q, M, rho: c.rho, nD, first2 });
              }
              agg.imgParts.partsGE5++;
              if (nD < agg.imgParts.minNcut5D) { agg.imgParts.minNcut5D = nD; agg.imgParts.minNcut5DCase = { q, M, rho: c.rho, imgRho: d.rho, nD, first2 }; }
              if (agg.imgParts.examples.length < 200) agg.imgParts.examples.push({ q, M, rho: c.rho, imgRho: d.rho, size: dPts.length, nD, first2, first });
            }
          }
          const hitSizes = [...hit.values()].map(d => d.reps.length).sort((a, b) => a - b).join(',');
          const expSizes = [C0.length, C1.length].filter(s => s > 0).sort((a, b) => a - b).join(',');
          if (hitSizes === expSizes) agg.e2.sizeMatch++;
          if (ok) agg.e2.pointSetMatch++;
          else if (agg.e2.fails.length < 10) agg.e2.fails.push({ q, M, rho: c.rho, hitSizes, expSizes, img: rec.img });
        }
        const pq = agg.perQ0[q] || (agg.perQ0[q] = { classes: 0, minN: Infinity, minNCase: null, l4minSlack: Infinity, partsGE5: 0 });
        pq.classes++;
        if (n < pq.minN) { pq.minN = n; pq.minNCase = { M, rho: c.rho }; }
        if (oddM && slack < pq.l4minSlack) pq.l4minSlack = slack;
        if (rec.img.some(r => r.size >= 5)) pq.partsGE5++;
        sampleCounter++;
        if (sampleCounter % 997 === 0 && agg.sample.length < 400) {
          agg.sample.push({ q, M, v2: oddM ? 0 : 1, rho: c.rho, w0: c.w0, size: c.pts.length, n, nd, slack, e0: C0.length, e1: C1.length, img: rec.img });
        }
      }
    }
    if (M % 50000 === 1) process.stderr.write('M=' + M + ' classes=' + agg.classes + ' t=' + ((Date.now() - t0) / 1000).toFixed(0) + 's\n');
  }

  agg.runtimeSec = (Date.now() - t0) / 1000;
  fs.writeFileSync(outDir + 'census-even.json', JSON.stringify(agg, null, 1));
  const summary = {
    classes: agg.classes, classesOddM: agg.classesOddM, classesV2M1: agg.classesV2M1,
    l4even: { checked: agg.l4even.checked, violations: agg.l4even.violations, minSlack: agg.l4even.minSlack, minSlackCase: agg.l4even.minSlackCase },
    l4v2m1: { checked: agg.l4v2m1.checked, violations: agg.l4v2m1.violations, minSlack: agg.l4v2m1.minSlack },
    e1Direct: agg.e1Direct,
    e1Image: { checked: agg.e1Image.checked, allImprimitive: agg.e1Image.allImprimitive, fails: agg.e1Image.fails.length },
    e2: { checked: agg.e2.checked, pointSetMatch: agg.e2.pointSetMatch, sizeMatch: agg.e2.sizeMatch, imgPrimFails: agg.e2.imgPrimFails, fails: agg.e2.fails.length },
    l3p: { checked: agg.l3p.checked, fails: agg.l3p.fails.length },
    sanity: { nGeFirst: agg.sanity.nGeFirst, nEqFirst: agg.sanity.nEqFirst, ndGeFirst2: agg.sanity.ndGeFirst2, fails: agg.sanity.fails.length },
    imgParts: { partsGE5: agg.imgParts.partsGE5, minNcut5D: agg.imgParts.minNcut5D, minCase: agg.imgParts.minNcut5DCase },
    runtimeSec: agg.runtimeSec,
  };
  fs.writeFileSync(outDir + 'census-even-summary.json', JSON.stringify(summary, null, 1));
  console.log(JSON.stringify(summary));
}
main();
