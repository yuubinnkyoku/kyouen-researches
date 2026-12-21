#!/usr/bin/env node
// scan4q_parity.js — parity-split variant of scan4q.js (88a2d108…).
// 高速レーン s11 (0420z part4): winner-parity / achiever-pattern extension to M <= 4e8.
// Tracks, per target q0, TWO sectors separately:
//   v0 = odd M (Mv = m), v1 = Mv = 2m (v2(M)=1),
// each with minM (smallest M with a primitive >=5 class in that sector),
// best (min ncut5 class in that sector), nPrimGe5, and (if --firsts given)
// achieves (number of primitive >=5 classes in that sector with ncut5 == first(q0)).
// Same F-walk, same class grouping, same ncut5 as scan4q.js; only the
// per-target state is split by parity.
//
// Enumerates F = {2^s * m : s in {0,1}, all odd prime factors of m are 1 mod 4}
// up to bound b (slab [mlo, mhi]), builds the full rep set of each M from the
// factorization (Gauss-integer products of Cornacchia base reps), groups reps
// by residue mod each target q0, and for every primitive class with >= 5 reps
// computes the exact class ncut5 (points (z+w0)/q0, w0 = -r mod q0).
//
// Unit-orbit lemma filter (minprod): a primitive class with >= 5 points at any
// q0 >= 3 has 4 distinct unit-image classes of the same size, so r2(M) = 4*prod
// >= 20, i.e. prod = prod(e_i + 1) >= 5. M with prod < 5 are skipped.
// K2560 (first-witness in F, universal) + the scaling lemma (minM has no 3mod4
// factor; v2(M) >= 2 classes are never primitive mod 4|q0) make the F scan
// exhaustive for first-witnesses AND minM at 4|q0 targets.
//
// Usage: node scan4q_parity.js --b 400000000 --targets 4,8,...,64 \
//          [--mlo 1] [--mhi b] [--minprod 5] --corn cache.bin \
//          [--firsts firsts.json] --json out.json
'use strict';

function parseArgs() {
  const a = { mlo: 1, mhi: null, corn: null, json: null, targets: null, b: null, minprod: 5, firsts: null };
  const argv = process.argv.slice(2);
  for (let i = 0; i < argv.length; i++) {
    if (argv[i] === '--b') a.b = parseInt(argv[++i], 10);
    else if (argv[i] === '--mlo') a.mlo = parseInt(argv[++i], 10);
    else if (argv[i] === '--mhi') a.mhi = parseInt(argv[++i], 10);
    else if (argv[i] === '--corn') a.corn = argv[++i];
    else if (argv[i] === '--json') a.json = argv[++i];
    else if (argv[i] === '--targets') a.targets = argv[++i].split(',').map(Number);
    else if (argv[i] === '--minprod') a.minprod = parseInt(argv[++i], 10);
    else if (argv[i] === '--firsts') a.firsts = argv[++i];
    else throw new Error('unknown arg ' + argv[i]);
  }
  if (!a.b || !a.targets || !a.json || !a.corn) throw new Error('need --b --targets --corn --json');
  if (!a.mhi || a.mhi > a.b) a.mhi = a.b;
  return a;
}

// ---------- exact mulmod (p < 2^31) ----------
function mulmod(a, b, p) {
  const b1 = Math.floor(b / 0x8000), b0 = b % 0x8000;
  return (((a * b1) % p) * 0x8000 + a * b0) % p;
}

function sqrtModP(a, p) {
  if (p === 2) return a % 2;
  a = ((a % p) + p) % p;
  if (a === 0) return 0;
  const pow = (x, e) => { let r = 1; x %= p; while (e) { if (e & 1) r = mulmod(r, x, p); x = mulmod(x, x, p); e >>= 1; } return r; };
  if (pow(a, (p - 1) / 2) !== 1) return null;
  if (p % 4 === 3) return pow(a, (p + 1) / 4);
  let q = p - 1, s = 0;
  while (q % 2 === 0) { q /= 2; s++; }
  let z = 2;
  while (pow(z, (p - 1) / 2) !== p - 1) z++;
  let c = pow(z, q), x = pow(a, (q + 1) / 2), t = pow(a, q), m = s;
  let guard = 0;
  while (t !== 1) {
    let i = 0, t2 = t;
    while (t2 !== 1) { t2 = mulmod(t2, t2, p); i++; }
    let b = c;
    for (let j = 0; j < m - i - 1; j++) b = mulmod(b, b, p);
    x = mulmod(x, b, p);
    t = mulmod(t, mulmod(b, b, p), p);
    c = mulmod(b, b, p);
    m = i;
    if (++guard > 40) throw new Error('tonelli non-convergence p=' + p);
  }
  return x;
}

function isqrt(n) { let m = Math.round(Math.sqrt(n)); while (m * m > n) m--; while ((m + 1) * (m + 1) <= n) m++; return m; }

function cornacchia(p) {
  const s = sqrtModP(p - 1, p);
  if (s === null) throw new Error('cornacchia fail ' + p);
  let r0 = p, r1 = s % p;
  const lim = isqrt(p);
  let guard = 0;
  while (r1 > lim) { const t = r0 % r1; r0 = r1; r1 = t; if (++guard > 200 || r1 === 0) throw new Error('euclid ' + p); }
  const y2 = p - r1 * r1, y = isqrt(y2);
  if (r1 * r1 + y * y !== p) throw new Error('cornacchia bad ' + p);
  return [r1, y];
}

// ---------- ncut5 ----------
function spanOf(pts, idx) {
  let minx = Infinity, maxx = -Infinity, miny = Infinity, maxy = -Infinity;
  for (let k = 0; k < 5; k++) {
    const p = pts[idx[k]];
    if (p[0] < minx) minx = p[0];
    if (p[0] > maxx) maxx = p[0];
    if (p[1] < miny) miny = p[1];
    if (p[1] > maxy) maxy = p[1];
  }
  return Math.max(maxx - minx, maxy - miny);
}

function ncut5Comb(pts, n) {
  let best = Infinity, bestSet = null;
  const c = [0, 1, 2, 3, 4];
  let done = false;
  while (!done) {
    const sp = spanOf(pts, c);
    if (sp < best) { best = sp; bestSet = c.slice(); if (sp === 0) break; }
    let i = 4;
    while (i >= 0 && c[i] === n - 5 + i) i--;
    if (i < 0) break;
    c[i]++;
    for (let j = i + 1; j < 5; j++) c[j] = c[j - 1] + 1;
  }
  return { span: best, subset: bestSet.slice() };
}

function feasibleSpan(pts, s) {
  const n = pts.length;
  const byX = pts.map((p, i) => i).sort((a, b) => pts[a][0] - pts[b][0] || pts[a][1] - pts[b][1]);
  for (let i = 0; i < n; i++) {
    const xi = pts[byX[i]][0];
    let j = i;
    const slab = [];
    while (j < n && pts[byX[j]][0] - xi <= s) { slab.push(pts[byX[j]]); j++; }
    if (slab.length < 5) { if (j === n) break; continue; }
    slab.sort((a, b) => a[1] - b[1] || a[0] - b[0]);
    let lo = 0;
    for (let hi = 0; hi < slab.length; hi++) {
      while (slab[hi][1] - slab[lo][1] > s) lo++;
      if (hi - lo + 1 >= 5) return true;
    }
  }
  return false;
}

function extractSubset(pts, s) {
  const n = pts.length;
  const byX = pts.map((p, i) => i).sort((a, b) => pts[a][0] - pts[b][0] || pts[a][1] - pts[b][1]);
  for (let i = 0; i < n; i++) {
    const xi = pts[byX[i]][0];
    let j = i; const slab = [];
    while (j < n && pts[byX[j]][0] - xi <= s) { slab.push(byX[j]); j++; }
    if (slab.length < 5) { if (j === n) break; continue; }
    const slabPts = slab.map(k => pts[k]);
    slabPts.sort((a, b) => a[1] - b[1] || a[0] - b[0]);
    let lo = 0;
    for (let hi = 0; hi < slabPts.length; hi++) {
      while (slabPts[hi][1] - slabPts[lo][1] > s) lo++;
      if (hi - lo + 1 >= 5) return slabPts.slice(lo, lo + 5);
    }
  }
  throw new Error('extractSubset inconsistent');
}

function ncut5(pts) {
  const n = pts.length;
  if (n < 5) return null;
  if (n <= 24) return ncut5Comb(pts, n);
  let lo = 0, hi = 0;
  for (const p of pts) { lo = Math.min(lo, p[0], p[1]); hi = Math.max(hi, p[0], p[1]); }
  let a = 0, b = hi - lo;
  if (!feasibleSpan(pts, b)) throw new Error('ncut5 infeasible at max');
  while (a < b) {
    const m = (a + b) >> 1;
    if (feasibleSpan(pts, m)) b = m; else a = m + 1;
  }
  return { span: a, subset: extractSubset(pts, a).map(p => pts.indexOf(p)) };
}

// ---------- main ----------
function main() {
  const t0 = Date.now();
  const A = parseArgs();
  const b = A.b, mlo = A.mlo, mhi = A.mhi;
  const targets = A.targets;
  const fs = require('fs');
  let firsts = {};
  if (A.firsts) firsts = JSON.parse(fs.readFileSync(A.firsts, 'utf8'));

  // primes + cornacchia base reps: flat binary cache (p, x, y) uint32 LE each.
  // Loaded path reads directly through a DataView (no big JS arrays).
  let dv = null, nPr = 0;
  if (fs.existsSync(A.corn)) {
    const buf = fs.readFileSync(A.corn);
    dv = new DataView(buf.buffer, buf.byteOffset, buf.byteLength);
    nPr = Math.floor(buf.byteLength / 12);
  } else {
    // build: odd sieve, then cornacchia, then write cache
    const half = b >> 1;
    const comp = new Uint8Array(half + 1);
    for (let i = 3; i * i <= b; i += 2) {
      if (!comp[i >> 1]) for (let j = i * i; j <= b; j += 2 * i) comp[j >> 1] = 1;
    }
    const plist = [];
    for (let i = 5; i <= b; i += 4) if (!comp[i >> 1]) plist.push(i);
    const buf = Buffer.alloc(plist.length * 12);
    for (let i = 0; i < plist.length; i++) {
      const [x, y] = cornacchia(plist[i]);
      buf.writeUInt32LE(plist[i], i * 12);
      buf.writeUInt32LE(x, i * 12 + 4);
      buf.writeUInt32LE(y, i * 12 + 8);
    }
    fs.writeFileSync(A.corn, buf);
    dv = new DataView(buf.buffer, buf.byteOffset, buf.byteLength);
    nPr = plist.length;
  }
  const primeAt = (i) => dv.getUint32(i * 12, true);
  const baseXAt = (i) => dv.getUint32(i * 12 + 4, true);
  const baseYAt = (i) => dv.getUint32(i * 12 + 8, true);

  const st = {};
  for (const q of targets) st[q] = {
    v0: { minM: null, best: null, nPrimGe5: 0, achieves: 0 },
    v1: { minM: null, best: null, nPrimGe5: 0, achieves: 0 },
  };

  const repsOf = (repList, s2) => {
    const out = new Set();
    for (let ri = 0; ri < repList.length; ri += 2) {
      let u = repList[ri], v = repList[ri + 1];
      if (s2 === 1) { const nu = u - v; v = u + v; u = nu; }
      for (let k = 0; k < 8; k++) {
        let a, bb;
        if (k < 4) { a = (k & 1) ? -u : u; bb = (k & 2) ? -v : v; }
        else { const w = (k & 1) ? -v : v; const z2 = (k & 2) ? -u : u; a = w; bb = z2; }
        out.add((a + 40000) * 100000 + (bb + 40000));
      }
    }
    const res = [];
    for (const k of out) {
      res.push(Math.floor(k / 100000) - 40000, (k % 100000) - 40000);
    }
    return res; // flat [x0,y0,x1,y1,...]
  };

  const processM = (M, repList, prod) => {
    if (prod < A.minprod) return;
    for (let s2 = 0; s2 <= 1; s2++) {
      const Mv = s2 === 0 ? M : 2 * M;
      if (Mv > mhi || Mv < mlo) continue;
      const reps = repsOf(repList, s2);
      const nr = reps.length / 2;
      for (const q of targets) {
        const groups = new Map();
        for (let i = 0; i < nr; i++) {
          let x = reps[2 * i], y = reps[2 * i + 1];
          const rx = ((x % q) + q) % q, ry = ((y % q) + q) % q;
          const key = rx * q + ry;
          let g = groups.get(key);
          if (!g) { g = []; groups.set(key, g); }
          g.push(x, y);
        }
        const S = st[q][s2 === 0 ? 'v0' : 'v1'];
        for (const [key, gz] of groups) {
          if (gz.length < 10) continue; // <5 reps
          const rx = Math.floor(key / q), ry = key % q;
          let g1 = rx, g2 = ry;
          while (g2) { const t = g1 % g2; g1 = g2; g2 = t; }
          let qq = q, d = g1;
          while (qq % d) { const t = qq % d; qq = d; d = t; }
          if (d !== 1) continue;
          const w0x = (q - rx) % q, w0y = (q - ry) % q;
          const np = gz.length / 2;
          const pts = new Array(np);
          for (let i = 0; i < np; i++) pts[i] = [(gz[2 * i] + w0x) / q, (gz[2 * i + 1] + w0y) / q];
          const r5 = ncut5(pts);
          if (r5 === null) continue;
          const n5 = r5.span + 1;
          if (S.minM === null || Mv < S.minM) S.minM = Mv;
          S.nPrimGe5++;
          if (firsts[q] !== undefined && n5 === firsts[q]) S.achieves++;
          if (S.best === null || n5 < S.best.ncut5) {
            S.best = {
              M: Mv, ncut5: n5, span: r5.span, residue: [rx, ry], w0: [w0x, w0y],
              classSize: np, subset: r5.subset.map(i => pts[i]),
              points: np <= 300 ? pts : null,
            };
          }
        }
      }
    }
  };

  let visited = 0, visitedProc = 0;
  const rec = (pi, m, repList, prod) => {
    if (m > mhi) return;
    visited++;
    const inRange = (m >= mlo) || (2 * m >= mlo && 2 * m <= mhi);
    if (prod >= A.minprod && inRange) { processM(m, repList, prod); visitedProc++; }
    for (let ni = pi; ni < nPr; ni++) {
      const p = primeAt(ni);
      if (p > mhi / m) break;
      const x = baseXAt(ni), y = baseYAt(ni);
      let pe = p, e = 1;
      while (m * pe <= mhi) {
        const powP = [[1, 0]], powM = [[1, 0]];
        for (let k = 1; k <= e; k++) {
          const a1 = powP[k - 1];
          powP.push([a1[0] * x - a1[1] * y, a1[0] * y + a1[1] * x]);
          const b1 = powM[k - 1];
          powM.push([b1[0] * x + b1[1] * y, -b1[0] * y + b1[1] * x]);
        }
        const rl = repList.length / 2;
        const newRepList = new Array(rl * (e + 1) * 2);
        let w = 0;
        for (let r = 0; r < rl; r++) {
          const u = repList[2 * r], v = repList[2 * r + 1];
          for (let a = 0; a <= e; a++) {
            const c1 = powP[a][0], d1 = powP[a][1];
            const ru = u * c1 - v * d1, rv = u * d1 + v * c1;
            const c2 = powM[e - a][0], d2 = powM[e - a][1];
            newRepList[w++] = ru * c2 - rv * d2;
            newRepList[w++] = ru * d2 + rv * c2;
          }
        }
        rec(ni + 1, m * pe, newRepList, prod * (e + 1));
        pe *= p; e++;
      }
    }
  };
  rec(0, 1, [1, 0], 1);

  const out = {
    b: b, mlo: mlo, mhi: mhi, targets: targets, visitedF: visited,
    visitedProc: visitedProc, minprod: A.minprod,
    secs: Math.round((Date.now() - t0) / 100) / 10,
    st: {},
  };
  for (const q of targets) {
    out.st[q] = {
      first: firsts[q] !== undefined ? firsts[q] : null,
      v0: { minM: st[q].v0.minM, bestNcut5: st[q].v0.best ? st[q].v0.best.ncut5 : null,
            bestM: st[q].v0.best ? st[q].v0.best.M : null, nPrimGe5: st[q].v0.nPrimGe5,
            achieves: st[q].v0.achieves },
      v1: { minM: st[q].v1.minM, bestNcut5: st[q].v1.best ? st[q].v1.best.ncut5 : null,
            bestM: st[q].v1.best ? st[q].v1.best.M : null, nPrimGe5: st[q].v1.nPrimGe5,
            achieves: st[q].v1.achieves },
    };
  }
  fs.writeFileSync(A.json, JSON.stringify(out, null, 1) + '\n');
  process.stdout.write(JSON.stringify({
    mlo: mlo, mhi: mhi, visitedF: visited, visitedProc: visitedProc,
    res: Object.fromEntries(targets.map(q => [q, {
      v0: { minM: st[q].v0.minM, bestNcut5: st[q].v0.best ? st[q].v0.best.ncut5 : null, nPrimGe5: st[q].v0.nPrimGe5, achieves: st[q].v0.achieves },
      v1: { minM: st[q].v1.minM, bestNcut5: st[q].v1.best ? st[q].v1.best.ncut5 : null, nPrimGe5: st[q].v1.nPrimGe5, achieves: st[q].v1.achieves },
    }])),
    firsts: firsts,
    secs: out.secs,
  }) + '\n');
}
main();
