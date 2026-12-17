#!/usr/bin/env node
'use strict';
// sqm_census.js â square-M class census over ALL residue classes w0 in [0,q0)^2.
//
// Framework (published: K2554 identity, K2573 strict_two_sqhunt.js, K2575 class map):
//   A class is a triple (q0, m, w0) with w0 = (a,b) in [0,q0)^2 and gcd(a,b,q0) = 1
//   ("primitive": the circumcenter (a/q0, b/q0) has reduced denominator exactly q0).
//   Its point set is  P = { (z + w0)/q0 : z in reps(m^2), z â¡ -w0 (mod q0) },
//   which is exactly the set of lattice points of the circle centered (a/q0, b/q0)
//   with radius m/q0 (M = m^2 = |g|^2 for every generating g â¡ -w0 mod q0; all such
//   g give circles that are integer translates of each other, hence equal spans).
//   ncut5   = minWindow5(P) + 1   (min over 5-subsets of max pairwise Lâ distance, +1)
//   ndiagMin = minWindow5 on 45-degree-rotated coords (published definition).
//   minWindow5 = published binary-search algorithm (byte-equivalent semantics to
//   strict_two_sqhunt.js): minimal w such that 5 points fit in an axis-aligned wÃw
//   window; equivalent to minSpan5 because a 5-subset has max pairwise Chebyshev
//   <= w  iff  its bounding box has both sides <= w.
//
// reps(m^2) is generated INDEPENDENTLY of the published x-scan: Gaussian
// factorization  z = unit Â· 2^e0 Â· Prod(q_j^f_j) Â· Prod_i pi_i^c piÌ_i^(2e_i-c),
// deduplicated, with an assert that the count equals r2(m^2) = 4Â·Prod(2e_i+1).
//
// Census domains:
//   main: q0 in [QMIN,QMAX] (default 1..200), m in [2,MMAX] (default 50000, M<=2.5e9)
//   deep: q0 in DEEP_Q0 (default the 7 open 4|Q targets), m in (MMAX, DEEP_MMAX]
//         (default 200000, M <= 4e10) â certified first(q0) UPPER BOUNDS.
//   K2573 cross-check domain: q0 odd 3..99, m <= 3162 (m^2 <= 1e7), axis classes
//         (w0 on an axis) â must reproduce classes=3608, failures=140, roots=21.
const fs = require('fs');
const path = require('path');

const MMAX = parseInt(process.env.MMAX || '50000', 10);
const QMIN = parseInt(process.env.QMIN || '1', 10);
const QMAX = parseInt(process.env.QMAX || '200', 10);
const DEEP_Q0 = (process.env.DEEP_Q0 || '168,176,180,188,192,196,200').split(',').filter(s => s).map(Number);
const DEEP_MMAX = parseInt(process.env.DEEP_MMAX || '200000', 10);
const OUTDIR = process.env.OUTDIR || 'outputs';
const REFDIR = process.env.REFDIR || '../ref';

function gcd(a, b) { a = Math.abs(a); b = Math.abs(b); while (b) { const t = a % b; a = b; b = t; } return a; }
function modq(v, q) { return ((v % q) + q) % q; }

// ---------- sieve + Gaussian primes ----------
const SIEVE_MAX = Math.max(MMAX, DEEP_MMAX, 3163);
const SPF = new Int32Array(SIEVE_MAX + 1);
for (let i = 2; i <= SIEVE_MAX; i++) {
  if (SPF[i] === 0) { for (let j = i; j <= SIEVE_MAX; j += i) if (SPF[j] === 0) SPF[j] = i; }
}
const GP = new Map(); // p â¡ 1 mod 4 prime -> [a,b], a^2+b^2 = p, a >= b >= 0
for (let p = 5; p <= SIEVE_MAX; p += 4) {
  if (SPF[p] !== p) continue;
  for (let b = 0; 2 * b * b <= p; b++) {
    const s = p - b * b;
    const a = Math.round(Math.sqrt(s));
    if (a * a === s) { GP.set(p, [a, b]); break; }
  }
}
if (!GP.has(5) || !GP.has(13)) throw new Error('GP setup failed');

// ---------- reps of m^2 via Gaussian factorization ----------
function repsOfM2(m) {
  let mm = m;
  let base = 1;                    // 2^e0 * Prod q_j^f_j (q_j â¡ 3 mod 4)
  const splits = [];               // [p, e] for p â¡ 1 mod 4
  while (mm > 1) {
    const p = SPF[mm]; let e = 0;
    while (mm % p === 0) { mm /= p; e++; }
    if (p === 2 || p % 4 === 3) base *= Math.pow(p, e);
    else splits.push([p, e]);
  }
  if (splits.length === 0) return null; // r2 = 4: only (Â±m,0),(0,Â±m) â cannot reach 5 points
  const powLists = splits.map(([p, e]) => {
    const [a, b] = GP.get(p);
    const list = [];
    for (let c = 0; c <= 2 * e; c++) {
      let x = 1, y = 0;
      for (let k = 0; k < c; k++) { const nx = x * a - y * b, ny = x * b + y * a; x = nx; y = ny; }
      const d = 2 * e - c;
      for (let k = 0; k < d; k++) { const nx = x * a + y * b, ny = -x * b + y * a; x = nx; y = ny; } // ÏÌ = (a,-b)
      list.push([x, y]);
    }
    return list;
  });
  let prods = [[1, 0]];
  for (const list of powLists) {
    const next = [];
    for (const [px, py] of prods) for (const [qx, qy] of list) {
      next.push([px * qx - py * qy, px * qy + py * qx]);
    }
    prods = next;
  }
  const seen = new Set(); const reps = [];
  for (const [x0, y0] of prods) {
    const X = x0 * base, Y = y0 * base;
    for (const u of [[1, 0], [0, 1], [-1, 0], [0, -1]]) {
      const zx = X * u[0] - Y * u[1], zy = X * u[1] + Y * u[0];
      const key = zx * 4194304 + zy; // |z| <= m <= 2e5 < 2^22 â unique key
      if (!seen.has(key)) { seen.add(key); reps.push([zx, zy]); }
    }
  }
  const r2 = 4 * powLists.reduce((s, l) => s * l.length, 1);
  if (reps.length !== r2) throw new Error('rep count mismatch m=' + m + ': ' + reps.length + ' vs r2=' + r2);
  return reps;
}

// ---------- published span machinery (verbatim semantics) ----------
function minWindow5(pts) {
  const n = pts.length; if (n < 5) return null;
  const px = pts.slice().sort((p, r) => p[0] - r[0] || p[1] - r[1]);
  const xs = new Array(n); for (let i = 0; i < n; i++) xs[i] = px[i][0];
  let ymin = Infinity, ymax = -Infinity;
  for (const p of pts) { if (p[1] < ymin) ymin = p[1]; if (p[1] > ymax) ymax = p[1]; }
  let lo = 0, hi = Math.max(xs[n - 1] - xs[0], ymax - ymin);
  const ys = new Array(n);
  const check = (w) => {
    let j = 0;
    for (let i = 0; i < n; i++) {
      if (j < i) j = i;
      while (j + 1 < n && xs[j + 1] <= xs[i] + w) j++;
      const k = j - i + 1;
      if (k >= 5) {
        let m = 0;
        for (let t = i; t <= j; t++) ys[m++] = px[t][1];
        const s = ys.slice(0, m).sort((x, y) => x - y);
        for (let t = 0; t + 4 < m; t++) if (s[t + 4] - s[t] <= w) return true;
      }
    }
    return false;
  };
  while (lo < hi) { const mid = (lo + hi) >> 1; if (check(mid)) hi = mid; else lo = mid + 1; }
  return lo;
}
function ndiagMinOf(pts) { return minWindow5(pts.map(p => [p[0] - p[1], p[0] + p[1]])); }

// ---------- published first table (comparison base) ----------
const FIRST = {};
{
  const tbl = JSON.parse(fs.readFileSync(path.join(REFDIR, 'first-table-merged.json'), 'utf8'));
  for (const r of tbl.rows) FIRST[r.q0] = r.first;
  // 4|q0 band 104..164 (K2589 + K2597 + K2588 + K2600) + 172 (K2599) + 184 (1945z kit)
  const ext = {104:128,108:177,112:142,116:150,120:293,124:136,128:168,132:231,136:164,
               140:281,144:226,148:142,152:176,156:257,160:251,164:191,172:220,184:192};
  for (const k in ext) FIRST[k] = ext[k];
  // q0 â¡ 2 mod 4 band 102..198 (K2575)
  const two = {102:102,106:83,110:102,114:95,118:79,122:90,126:124,130:124,134:84,
               138:113,142:85,146:88,150:158,154:130,158:91,162:139,166:106,170:128,
               174:150,178:108,182:142,186:162,190:140,194:113,198:202};
  for (const k in two) FIRST[k] = two[k];
}

// ---------- anchors (published, machine-checkable) ----------
const ANCHORS = {
  q120: { q0: 120, m: 19729, w0: [0, 49], size: 5, ncut5: 293,
          ptsThroughOrigin: [[0,0],[127,60],[-127,60],[146,240],[-146,240]], shift: [0,-164] },
  q30:  { q0: 30, m: 901, w0: [0, 1], size: 5, ncut5: 61,
          ptsThroughOrigin: [[0,0],[26,15],[-26,15],[2,60],[-2,60]], shift: [0,-30] },
};
// K2573 root table (failure-roots.json) is loaded for the cross-check.

// ---------- census ----------
const t0 = Date.now();
const Q0S = []; for (let q = QMIN; q <= QMAX; q++) Q0S.push(q);
const deepSet = new Set(DEEP_Q0.filter(q => q > QMAX || true));
function newRec(q) {
  return { q0: q, best: Infinity, winnerCount: 0, winners: [], classCount: 0,
           axisCount: 0, nonPrim: 0, mRangeHit: { le4e8: 0, to1e9: 0, to2e9: 0, to25e8: 0, gt: 0 } };
}
const results = new Map();
for (const q of Q0S) results.set(q, newRec(q));
for (const q of DEEP_Q0) if (!results.has(q)) results.set(q, newRec(q));

const xcheck = { classes: 0, failures: [] }; // K2573 domain: q0 odd 3..99, m<=3162, axis, primitive
let mScanned = 0, mUsed = 0, classGe5 = 0;

for (let m = 2; m <= DEEP_MMAX; m++) {
  const reps = repsOfM2(m);
  if (!reps || reps.length < 5) continue;
  mUsed++;
  const inMain = m <= MMAX;
  const targets = inMain ? Q0S : DEEP_Q0;
  const M = m * m;
  const mBucket = (mm) => { const MM = mm * mm;
    if (MM <= 4e8) return 'le4e8'; if (MM <= 1e9) return 'to1e9';
    if (MM <= 2e9) return 'to2e9'; if (MM <= 2.5e9) return 'to25e8'; return 'gt'; };
  for (const q0 of targets) {
    const rec = results.get(q0);
    if (!rec) continue;
    // group reps by residue class mod q0
    const groups = new Map();
    for (const z of reps) {
      const k = modq(z[0], q0) * q0 + modq(z[1], q0);
      let g = groups.get(k); if (!g) { g = []; groups.set(k, g); }
      g.push(z);
    }
    for (const [k, zs] of groups) {
      if (zs.length < 5) continue;
      const cx = Math.floor(k / q0), cy = k % q0;
      const w0x = modq(-cx, q0), w0y = modq(-cy, q0);
      const g3 = gcd(gcd(w0x, w0y), q0);
      if (g3 !== 1) { rec.nonPrim++; continue; }
      rec.classCount++;
      rec.mRangeHit[mBucket(m)]++;
      classGe5++;
      const axis = w0x === 0 ? 'c' : (w0y === 0 ? 'd' : null);
      if (axis) rec.axisCount++;
      const pts = zs.map(z => [(z[0] + w0x) / q0, (z[1] + w0y) / q0]);
      const span = minWindow5(pts);
      const ncut5 = span + 1;
      // K2573 cross-check domain
      if (axis && (q0 % 2) === 1 && q0 >= 3 && q0 <= 99 && m <= 3162) {
        xcheck.classes++;
        const nd = ndiagMinOf(pts);
        if (ncut5 === nd + 1) {
          xcheck.failures.push({ q0, M, m, size: zs.length, n: ncut5, d: nd,
                                 w0: [w0x, w0y], type: axis });
        }
      }
      if (ncut5 < rec.best) { rec.best = ncut5; rec.winners = []; rec.winnerCount = 0; }
      if (ncut5 === rec.best) {
        rec.winnerCount++;
        if (rec.winners.length < 40) {
          rec.winners.push({ m, M, w0: [w0x, w0y], size: zs.length, ncut5, span,
                             axis, pts: pts.map(p => [p[0], p[1]]) });
        }
      }
    }
  }
  mScanned++;
}

// ---------- anchors evaluation ----------
function evalAnchor(a) {
  const rec = results.get(a.q0);
  if (!rec) return { skipped: true, reason: 'q0 outside census domain' };
  const cand = rec.winners.find(v => v.m === a.m && v.w0[0] === a.w0[0] && v.w0[1] === a.w0[1]);
  const checks = {
    bestEqualsFirst: rec.best === a.ncut5,
    winnerFound: !!cand,
  };
  if (cand) {
    checks.size = cand.size === a.size;
    checks.ncut5 = cand.ncut5 === a.ncut5;
    // point set vs published through-origin points + shift
    const expect = a.ptsThroughOrigin.map(p => [p[0] + a.shift[0], p[1] + a.shift[1]]);
    const norm = (pp) => pp.map(q => q.join(',')).sort().join(';');
    checks.ptsMatch = norm(cand.pts) === norm(expect);
  }
  return checks;
}
const anchorResults = { q120: evalAnchor(ANCHORS.q120), q30: evalAnchor(ANCHORS.q30) };

// ---------- K2573 root cross-check ----------
// The 2i action (q0, m, w0) -> (q0, 2m, 2i*w0 mod q0) maps classes to classes and
// preserves the failure property (ncut5 -> 2*ncut5-1, ndiag -> 2*ndiag; n = d+1 is
// invariant). Hence every failure orbits back to a unique odd-m failure, and the
// published root table lists, per (q0, m odd), the point-group canonical class
// w0 = (0, b) with minimal b (the orbit {w0, -w0, refl w0, -refl w0} always
// contains such a type-c member). We extract roots the same way.
const rootsPublished = JSON.parse(fs.readFileSync(path.join(REFDIR, 'failure-roots.json'), 'utf8'));
const myFailures = xcheck.failures;
const oddFailures = myFailures.filter(f => f.m % 2 === 1);
const rootMap = new Map(); // key q0*1e7+m -> canonical failure
for (const f of oddFailures) {
  const key = f.q0 * 1e7 + f.m;
  const cur = rootMap.get(key);
  const isC = f.w0[0] === 0;
  if (!cur) { if (isC) rootMap.set(key, f); }
  else if (isC && f.w0[1] < cur.w0[1]) rootMap.set(key, f);
}
const myRoots = Array.from(rootMap.keys()).sort((a, b) => a - b).map(k => {
  const f = rootMap.get(k);
  return { q0: f.q0, M: f.M, m: f.m, size: f.size, n: f.n, d: f.d, w0: f.w0 };
});
const rootMatch = myRoots.length === rootsPublished.roots.length && myRoots.every((r, i) => {
  const p = rootsPublished.roots[i];
  return p.q0 === r.q0 && p.M === r.M && p.m === r.m && p.size === r.size &&
         p.n === r.n && p.d === r.d && p.w0[0] === r.w0[0] && p.w0[1] === r.w0[1];
});

// ---------- comparison table ----------
const perQ0 = {};
for (const q of Array.from(results.keys()).sort((x, y) => x - y)) {
  const rec = results.get(q);
  const first = FIRST[q];
  perQ0[q] = {
    sqMin: rec.best === Infinity ? null : rec.best,
    first: first !== undefined ? first : null,
    firstKnown: first !== undefined,
    equality: (first !== undefined && rec.best === first),
    winnerCount: rec.winnerCount,
    winners: rec.winners,
    classCount: rec.classCount, axisCount: rec.axisCount, nonPrim: rec.nonPrim,
    mRangeHit: rec.mRangeHit,
  };
}

// ---------- consistency assertions ----------
const violations = [];
for (const q of Object.keys(perQ0)) {
  const r = perQ0[q];
  if (r.firstKnown && r.sqMin !== null && r.sqMin < r.first) violations.push({ q0: +q, sqMin: r.sqMin, first: r.first });
}
// open 4|Q targets must have NO square-M class with M <= 4e8 (published nPrimGe5=0)
const openNoHit = {};
for (const q of DEEP_Q0) {
  const r = perQ0[q];
  openNoHit[q] = r.mRangeHit.le4e8 === 0;
}

const out = {
  meta: {
    script: 'sqm_census.js',
    params: { MMAX, QMIN, QMAX, DEEP_Q0, DEEP_MMAX },
    elapsedMs: null,
    mScanned, mUsed, classGe5,
    framework: 'class (q0,m,w0): pts=(z+w0)/q0 for reps z of m^2 with zâ¡-w0 mod q0; primitive gcd(w0,q0)=1; ncut5=minWindow5+1',
    firstTableSources: 'ref/first-table-merged.json (q0<=100) + K2589/K2597/K2588/K2600 (4|q0 104..164) + K2599 (172) + 1945z kit (184) + K2575 (2mod4 102..198)',
  },
  anchors: anchorResults,
  xcheckK2573: {
    domain: 'q0 odd 3..99, m<=3162 (m^2<=1e7), axis classes, primitive',
    classes: xcheck.classes,
    publishedClasses: 3608,
    classesMatch: xcheck.classes === 3608,
    failureCount: myFailures.length,
    publishedFailures: 140,
    failuresMatch: myFailures.length === 140,
    rootCount: myRoots.length,
    publishedRootCount: rootsPublished.rootOrbits,
    rootMatch,
    roots: myRoots,
    failures: myFailures,
  },
  consistency: { sqMinBelowFirst: violations, openNoHitBelow4e8: openNoHit },
  perQ0,
};
out.meta.elapsedMs = Date.now() - t0;
fs.mkdirSync(OUTDIR, { recursive: true });
fs.writeFileSync(path.join(OUTDIR, 'census.json'), JSON.stringify(out));
// compact summary for console
const eq = Object.entries(perQ0).filter(([q, r]) => r.equality).map(([q]) => +q);
console.log(JSON.stringify({
  elapsedMs: out.meta.elapsedMs, mScanned, classGe5,
  anchors: anchorResults,
  xcheck: { classes: xcheck.classes, classesMatch: xcheck.classes === 3608,
            failures: myFailures.length, failuresMatch: myFailures.length === 140,
            rootCount: myRoots.length, rootMatch },
  sqMinBelowFirst: violations,
  openNoHitBelow4e8: openNoHit,
  equalityQ0: eq,
}, null, 1));
