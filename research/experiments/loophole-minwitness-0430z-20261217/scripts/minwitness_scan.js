#!/usr/bin/env node
'use strict';
//
// minwitness_scan.js — 高速レーン 0430z: loophole 8分母の最小 witness M* の決定
//   + 軌道補題（unit orbit freeness ⟹ r2 >= 4m >= 20 for q0 >= 3）の機械検証
//   + q0=1..64 の完全最小 witness 表（54分母は M*=minM、8分母は走査）
//
// 手法: 族 F = {2^s * prod p^e : p ≡ 1 mod 4, s ∈ {0,1}}（K2560 定理: first 達成
//   witness はすべて F に属する）を [minM(q0), witnessM(q0)] で昇順全列挙し、
//   ncut5min(M) を計算、ncut5min(M) == first(q0) を満たす最小の M を M*(q0) とする。
//   prodEE = prod(e+1) = 1 の F メンバーは r2 = 4 < 5 により自明に除外（m >= 5 不可）。
//   prodEE ∈ {2,3,4} も除外せず全数処理し、原始 >=5 類を持つものが 0 件であることを
//   実証的に確認する（軌道補題の走査ドメインでの検証）。
//
// 決定性: 出力 JSON に時刻・乱数・実行時間を含まない。3回実行で byte-identical。
//
const fs = require('fs');

// ---------------- inputs ----------------
const FIRST = JSON.parse(fs.readFileSync(__dirname + '/../inputs/first-table-merged.json', 'utf8'));
const MINQ = JSON.parse(fs.readFileSync(__dirname + '/../inputs/minq-table.json', 'utf8'));
const LOOphole = JSON.parse(fs.readFileSync(__dirname + '/../inputs/loophole-witnesses.json', 'utf8'));

// ---------------- CLI ----------------
const args = process.argv.slice(2);
const flag = (name) => args.includes(name);
const MUT = (flag('--mut-a') ? 'A' : flag('--mut-b') ? 'B' : flag('--mut-c') ? 'C' : flag('--mut-d') ? 'D' : null);
const ONLY = (flag('--only') ? parseInt(args[args.indexOf('--only') + 1], 10) : null);

// ---------------- math utils ----------------
function gcd(a, b) { while (b) { const t = a % b; a = b; b = t; } return Math.abs(a); }

// Cornacchia: solve a^2 + b^2 = p for prime p ≡ 1 mod 4. Deterministic.
const cornCache = new Map();
function cornacchia(p) {
  let hit = cornCache.get(p);
  if (hit) return hit;
  // find x with x^2 ≡ -1 mod p: x = a^((p-1)/4) for the first QNR a
  let x = 0;
  const q = (p - 1) / 4;
  for (let a = 2; a < 100; a++) {
    if (powmod(a, (p - 1) / 2, p) === p - 1) { x = powmod(a, q, p); break; }
  }
  if (x === 0) throw new Error('cornacchia: no QNR found for p=' + p);
  if ((x * x) % p !== p - 1) throw new Error('cornacchia: sqrt(-1) failed for p=' + p);
  // Euclid descent
  let r0 = p, r1 = x;
  while (r1 * r1 >= p) { const t = r0 % r1; r0 = r1; r1 = t; }
  const b2 = p - r1 * r1;
  const b = Math.round(Math.sqrt(b2));
  if (b * b !== b2) throw new Error('cornacchia: no decomposition for p=' + p);
  const res = r1 >= b ? [r1, b] : [b, r1];
  if (res[0] * res[0] + res[1] * res[1] !== p) throw new Error('cornacchia: verify failed p=' + p);
  cornCache.set(p, res);
  return res;
}
function powmod(base, exp, mod) {
  let r = 1, b = base % mod;
  while (exp > 0) { if (exp & 1) r = (r * b) % mod; b = (b * b) % mod; exp = Math.floor(exp / 2); }
  return r;
}
function gmul(z, w) { return [z[0] * w[0] - z[1] * w[1], z[0] * w[1] + z[1] * w[0]]; }

// reps of M = 2^s * prod p^e  (all p ≡ 1 mod 4). Returns array of [x,y], size r2(M).
function genReps(fac, s) {
  let base = [[1, 0]];
  for (const [p, e] of fac) {
    const [a, b] = cornacchia(p);
    const pi = [a, b], pc = [a, -b];
    // powers pi^k and pc^(e-k)
    const powPi = [[1, 0]], powPc = [[1, 0]];
    for (let k = 1; k <= e; k++) powPi[k] = gmul(powPi[k - 1], pi);
    for (let k = 1; k <= e; k++) powPc[k] = gmul(powPc[k - 1], pc);
    const next = [];
    for (const g of base) {
      for (let k = 0; k <= e; k++) next.push(gmul(gmul(g, powPi[k]), powPc[e - k]));
    }
    base = next;
  }
  if (s === 1) base = base.map((g) => [g[0] - g[1], g[0] + g[1]]); // (1+i)
  const out = [];
  const seen = new Set();
  for (const g of base) {
    const [x, y] = g;
    for (const u of [[x, y], [-x, -y], [-y, x], [y, -x]]) {
      const key = u[0] + ',' + u[1];
      if (!seen.has(key)) { seen.add(key); out.push(u); }
    }
  }
  let prodEE = 1;
  for (const [, e] of fac) prodEE *= (e + 1);
  if (out.length !== 4 * prodEE) throw new Error('rep count mismatch: ' + out.length + ' vs r2=' + (4 * prodEE));
  return out;
}

// min L-infinity span of a 5-subset (exact window method)
function minSpan5(pts) {
  const m = pts.length;
  const NEED = MUT === 'C' ? 4 : 5;
  if (m < NEED) return Infinity;
  const P = pts.slice().sort((a, b) => a[0] - b[0] || a[1] - b[1]);
  let best = Infinity;
  for (let i = 0; i < m; i++) {
    for (let j = i; j < m; j++) {
      const wx = P[j][0] - P[i][0];
      if (wx >= best) break;
      const ys = [];
      for (let k = i; k <= j; k++) ys.push(P[k][1]);
      ys.sort((a, b) => a - b);
      for (let k = 0; k + (NEED - 1) < ys.length; k++) {
        const wy = ys[k + (NEED - 1)] - ys[k];
        const cand = wx > wy ? wx : wy;
        if (cand < best) best = cand;
      }
    }
  }
  return best;
}
// reference implementation (published class_check.py style) for self-test
function minSpan5Ref(pts) {
  const m = pts.length; let best = Infinity;
  const idx = Array.from({ length: 5 }, () => 0);
  const rec = (start, depth) => {
    if (depth === 5) {
      let xmin = Infinity, xmax = -Infinity, ymin = Infinity, ymax = -Infinity;
      for (const i of idx) {
        xmin = Math.min(xmin, pts[i][0]); xmax = Math.max(xmax, pts[i][0]);
        ymin = Math.min(ymin, pts[i][1]); ymax = Math.max(ymax, pts[i][1]);
      }
      const s = Math.max(xmax - xmin, ymax - ymin);
      if (s < best) best = s;
      return;
    }
    for (let i = start; i < m; i++) { idx[depth] = i; rec(i + 1, depth + 1); }
  };
  rec(0, 0);
  return best;
}

// ---------------- per-(M, q0) class analysis ----------------
// returns {ncut5min, classes:[{rho,size,ncut5}], primOrbitViolations:[...], r2}
function analyzeClasses(reps, q0) {
  const groups = new Map();
  for (const z of reps) {
    const rx = ((z[0] % q0) + q0) % q0, ry = ((z[1] % q0) + q0) % q0;
    const key = rx * 64 + ry;
    let g = groups.get(key);
    if (!g) { g = { rho: [rx, ry], zs: [] }; groups.set(key, g); }
    g.zs.push(z);
  }
  const classes = [];
  let ncut5min = null;
  const orbit = { checked: 0, violations: [] };
  for (const g of groups.values()) {
    if (g.zs.length < 5) continue;
    const pr = gcd(gcd(g.rho[0], g.rho[1]), q0);
    let primitive = pr === 1;
    if (MUT === 'A') primitive = pr !== 1; // mutation: primitivity inverted
    if (!primitive) continue;
    const w0x = (q0 - g.rho[0]) % q0, w0y = (q0 - g.rho[1]) % q0;
    const pts = g.zs.map((z) => {
      const dx = z[0] + (MUT === 'D' ? -w0x : w0x); // mutation D: shift sign flip
      const dy = z[1] + (MUT === 'D' ? -w0y : w0y);
      if (dx % q0 !== 0 || dy % q0 !== 0) throw new Error('non-integer point: M-class q0=' + q0);
      return [dx / q0, dy / q0];
    });
    let ncut5 = minSpan5(pts) + (MUT === 'B' ? 2 : 1); // mutation B: off-by-one
    if (Number.isNaN(ncut5)) throw new Error('nan ncut5');
    classes.push({ rho: g.rho, size: g.zs.length, ncut5 });
    if (ncut5min === null || ncut5 < ncut5min) ncut5min = ncut5;
    // orbit lemma check: unit orbit of a primitive >=5 class must be 4 distinct
    // primitive classes of equal size (q0 >= 3)
    if (q0 >= 3) {
      orbit.checked++;
      const m = g.zs.length;
      const seenU = new Set();
      for (const u of [[1, 0], [-1, 0], [0, 1], [0, -1]]) {
        const ux = (g.rho[0] * u[0] - g.rho[1] * u[1] + 4 * q0) % q0;
        const uy = (g.rho[0] * u[1] + g.rho[1] * u[0] + 4 * q0) % q0;
        seenU.add(ux * 64 + uy);
      }
      if (seenU.size !== 4) orbit.violations.push({ M: 'ctx', rho: g.rho, kind: 'unit-orbit-size', size: seenU.size });
      for (const key of seenU) {
        const h = groups.get(key);
        if (!h || h.zs.length !== m) orbit.violations.push({ rho: g.rho, kind: 'unit-class-size' });
        else if (gcd(gcd(h.rho[0], h.rho[1]), q0) !== 1) orbit.violations.push({ rho: g.rho, kind: 'unit-class-primitive' });
      }
    }
  }
  return { ncut5min, classes, orbit, r2: reps.length };
}

// ---------------- F enumeration (DFS over 1mod4 primes) ----------------
function sieve1mod4(limit) {
  const n = limit + 1;
  const isC = new Uint8Array(n);
  const ps = [];
  for (let i = 2; i < n; i++) {
    if (!isC[i]) {
      for (let j = 2 * i; j < n; j += i) isC[j] = 1;
      if (i % 4 === 1) ps.push(i);
    }
  }
  return ps;
}

// ---------------- main ----------------
function main() {
  const firstOf = {};
  for (const row of FIRST.rows) firstOf[row.q0] = row.first;
  const minMOf = {};
  for (const [q0, m] of Object.entries(MINQ)) minMOf[parseInt(q0, 10)] = m;
  const loo = {};
  for (const e of LOOphole) loo[e.q0] = e;

  const targets = [9, 21, 25, 41, 46, 47, 53, 63].filter((q) => !ONLY || q === ONLY);
  const scanCfg = targets.map((q) => ({
    q0: q, first: loo[q].first, minM: loo[q].minM, witnessM: loo[q].witnessM,
    nfullStar: loo[q].nfull_star,
  }));
  const HI = Math.max(...scanCfg.map((c) => c.witnessM));
  // visit odd v down to min(minM)/2: even members M=2v of a range can have v < minM
  const LO = Math.floor(Math.min(...scanCfg.map((c) => c.minM)) / 2);

  // per-q0 accumulators
  const acc = {};
  for (const c of scanCfg) {
    acc[c.q0] = {
      ...c, fCount: 0, fCountGE5: 0, primCount: 0, prodBelow5WithPrim: 0, minNcut5: null,
      landscape: [], witnesses: [], orbitChecked: 0, orbitViolations: 0,
    };
  }
  const rangesOf = (M) => scanCfg.filter((c) => M >= c.minM && M <= c.witnessM);

  // sieve + DFS
  const t0 = Date.now();
  const primes1 = sieve1mod4(HI);
  const sieveMs = Date.now() - t0;

  let visited = 0;
  const facStack = [];
  function visit(v) {
    visited++;
    let prodEE = 1;
    for (const [, e] of facStack) prodEE *= (e + 1);
    // M = v (odd) and M = 2v — check which q0 ranges contain them
    for (const s of [0, 1]) {
      const M = s === 0 ? v : 2 * v;
      const rs = rangesOf(M);
      if (rs.length === 0) continue;
      if (prodEE === 1) { for (const c of rs) acc[c.q0].fCount++; continue; } // r2=4<5: trivial
      if (prodEE >= 5) { for (const c of rs) acc[c.q0].fCountGE5++; }
      const reps = genReps(facStack, s);
      for (const c of rs) {
        const A = acc[c.q0];
        A.fCount++;
        const an = analyzeClasses(reps, c.q0);
        A.orbitChecked += an.orbit.checked;
        A.orbitViolations += an.orbit.violations.length;
        if (an.classes.length > 0) {
          A.primCount++;
          if (prodEE < 5) A.prodBelow5WithPrim++;
          if (A.minNcut5 === null || an.ncut5min < A.minNcut5) A.minNcut5 = an.ncut5min;
          const best = an.classes.reduce((a, b) => (a.ncut5 <= b.ncut5 ? a : b));
          A.landscape.push({
            M, prodEE, ncut5min: an.ncut5min, bestRho: best.rho, bestSize: best.size,
            nPrimClasses: an.classes.length,
            classes: an.classes.map((cl) => ({ rho: cl.rho, size: cl.size, ncut5: cl.ncut5 })),
          });
          if (an.ncut5min === c.first) A.witnesses.push(M);
        }
      }
    }
  }
  function rec(idx, val) {
    for (let i = idx; i < primes1.length; i++) {
      const p = primes1[i];
      if (val * p > HI) break;
      let v = val, e = 0;
      for (;;) {
        v *= p; e++;
        if (v > HI) break;
        facStack.push([p, e]);
        if (v >= LO) visit(v);
        rec(i + 1, v);
        facStack.pop();
      }
    }
  }
  rec(0, 1);

  // ---- per-q0 assembly ----
  const out = { meta: { script: 'minwitness_scan.js', session: '2026-12-17 0430z', mutation: MUT || 'none', hi: HI, lo: LO, primes1mod4: primes1.length, visited }, scans: [] };
  for (const c of scanCfg) {
    const A = acc[c.q0];
    A.landscape.sort((a, b) => a.M - b.M);
    A.witnesses.sort((a, b) => a - b);
    const Mstar = A.witnesses.length ? A.witnesses[0] : null;
    // verification: published witness achieves first; minM gives nfull*
    const lm = A.landscape.find((e) => e.M === c.minM);
    const lw = A.landscape.find((e) => e.M === c.witnessM);
    const checks = {
      minM_in_landscape: !!lm,
      minM_ncut5_is_nfullStar: lm ? lm.ncut5min === c.nfullStar : null,
      witnessM_in_landscape: !!lw,
      witnessM_ncut5_is_first: lw ? lw.ncut5min === c.first : null,
      Mstar_le_witnessM: Mstar !== null && Mstar <= c.witnessM,
      no_ncut5_below_first: A.minNcut5 === null || A.minNcut5 >= c.first,
      orbit_violations_zero: A.orbitViolations === 0,
      prodBelow5WithPrim_zero: A.prodBelow5WithPrim === 0,
    };
    let MstarClasses = null;
    if (Mstar !== null) {
      // recompute classes of Mstar for the record
      const fac = factorize(Mstar);
      const reps = genReps(fac.fac, fac.s);
      const an = analyzeClasses(reps, c.q0);
      MstarClasses = an.classes.filter((cl) => cl.ncut5 === c.first);
    }
    out.scans.push({
      q0: c.q0, first: c.first, minM: c.minM, witnessM: c.witnessM, nfullStar: c.nfullStar,
      fCount: A.fCount, fCountGE5: A.fCountGE5, primCount: A.primCount, prodBelow5WithPrim: A.prodBelow5WithPrim,
      minNcut5Observed: A.minNcut5, orbitChecked: A.orbitChecked, orbitViolations: A.orbitViolations,
      Mstar, MstarClasses, witnesses: A.witnesses, landscapeCount: A.landscape.length, checks,
    });
    // landscape to separate file
    const lpath = __dirname + '/../outputs/landscape-q' + c.q0 + '.json';
    fs.writeFileSync(lpath, JSON.stringify(A.landscape));
  }

  // ---- mincheck: q0=1..64, ncut5min(minM) → dichotomy side and M*=minM claim ----
  const mincheck = [];
  const nfullRecomputed = {};
  for (let q0 = 1; q0 <= 64; q0++) {
    let minM = q0 <= 2 ? bruteMinM(q0) : minMOf[q0];
    if (minM === undefined) continue;
    const fac = factorize(minM);
    // F-membership assert (K2560)
    if (fac.s > 1 || fac.fac.some(([p]) => p % 4 !== 1)) throw new Error('minM not in F: q0=' + q0);
    const reps = genReps(fac.fac, fac.s);
    const an = analyzeClasses(reps, q0);
    if (an.classes.length === 0) throw new Error('minM has no primitive >=5 class: q0=' + q0);
    const nfullStar = Math.min(...an.classes.map((cl) => {
      // full bbox of the class
      const g = classPoints(reps, q0, cl.rho);
      const xs = g.map((p) => p[0]), ys = g.map((p) => p[1]);
      return Math.max(Math.max(...xs) - Math.min(...xs), Math.max(...ys) - Math.min(...ys)) + 1;
    }));
    nfullRecomputed[q0] = nfullStar;
    const first = firstOf[q0];
    const side = an.ncut5min === first ? 'first' : an.ncut5min === nfullStar ? 'nfull*' : 'INTERMEDIATE';
    mincheck.push({ q0, first, minM, ncut5min_at_minM: an.ncut5min, nfull_star: nfullStar, side });
  }
  out.mincheck = mincheck;
  // consistency: recomputed nfull* vs published (8 loophole)
  out.nfullStarConsistency = targets.map((q) => ({
    q0: q, published: loo[q].nfull_star, recomputed: nfullRecomputed[q],
    match: loo[q].nfull_star === nfullRecomputed[q],
  }));

  // ---- q0=1,2 ----
  out.small = [];
  for (const q0 of [1, 2]) {
    const minM = bruteMinM(q0);
    const fac = factorize(minM);
    const reps = genReps(fac.fac, fac.s);
    const an = analyzeClasses(reps, q0);
    out.small.push({ q0, minM, ncut5min_at_minM: an.ncut5min, first: firstOf[q0], Mstar: minM, note: 'M* = minM (no smaller M has a primitive >=5 class)' });
  }

  fs.writeFileSync(__dirname + '/../outputs/minwitness-table.json', JSON.stringify(out, null, 1));
  process.stdout.write('done: visited=' + visited + ' sieveMs=' + sieveMs + ' cornCache=' + cornCache.size + '\n');
  for (const s of out.scans) process.stdout.write('q0=' + s.q0 + ' Mstar=' + s.Mstar + ' fCount=' + s.fCount + ' primCount=' + s.primCount + ' landscape=' + s.landscapeCount + ' witnesses=' + s.witnesses.length + ' checks=' + JSON.stringify(s.checks) + '\n');
}

// factorize M into [[p,e],...] + 2-exponent (trial division; M <= 5.2e7)
function factorize(M) {
  let n = M, s = 0;
  while (n % 2 === 0) { n /= 2; s++; }
  const fac = [];
  let d = 3;
  while (d * d <= n) {
    if (n % d === 0) { let e = 0; while (n % d === 0) { n /= d; e++; } fac.push([d, e]); }
    d += 2;
  }
  if (n > 1) fac.push([n, 1]);
  return { fac, s };
}
function classPoints(reps, q0, rho) {
  const w0x = (q0 - rho[0]) % q0, w0y = (q0 - rho[1]) % q0;
  const pts = [];
  for (const z of reps) {
    if (((z[0] % q0) + q0) % q0 !== rho[0] || ((z[1] % q0) + q0) % q0 !== rho[1]) continue;
    pts.push([(z[0] + w0x) / q0, (z[1] + w0y) / q0]);
  }
  return pts;
}
function bruteMinM(q0) {
  for (let M = 1; M <= 100; M++) {
    const fac = factorize(M);
    if (fac.s > 1) continue;
    if (fac.fac.some(([p]) => p % 4 !== 1)) continue;
    const reps = genReps(fac.fac, fac.s);
    const an = analyzeClasses(reps, q0);
    if (an.classes.length > 0) return M;
  }
  throw new Error('bruteMinM failed q0=' + q0);
}

// self-test of minSpan5 vs reference on synthetic point sets
(function selfTest() {
  let cases = 0;
  for (let t = 0; t < 200; t++) {
    const m = 5 + (t % 8);
    const pts = [];
    let seed = t * 2654435761 % 4294967296;
    for (let i = 0; i < m; i++) {
      seed = (seed * 1103515245 + 12345) % 2147483648;
      const x = (seed >> 8) % 40;
      seed = (seed * 1103515245 + 12345) % 2147483648;
      const y = (seed >> 8) % 40;
      pts.push([x, y]);
    }
    const a = minSpan5(pts), b = minSpan5Ref(pts);
    if (a !== b) throw new Error('minSpan5 self-test mismatch: ' + a + ' vs ' + b);
    cases++;
  }
  if (cases !== 200) throw new Error('self-test count');
})();

main();
