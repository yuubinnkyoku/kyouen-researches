// Family A (Pell) + Family B (j,d) + S0 scan exploration
'use strict';
const fs = require('fs');
const OUT = __dirname + '/';

// ---------- reuse core from explore.js (inlined) ----------
function bisqrt(n) { if (n < 2n) return n; let x = n, y = (x + 1n) / 2n; while (y < x) { x = y; y = (x + n / x) / 2n; } return x; }
let PRIMES = null;
function getPrimes(limit) {
  if (PRIMES && PRIMES[PRIMES.length - 1] >= limit) return PRIMES;
  const comp = new Uint8Array(limit + 1); const out = [];
  for (let i = 2; i <= limit; i++) { if (!comp[i]) { out.push(i); if (i <= limit / i) for (let j = i * i; j <= limit; j += i) comp[j] = 1; } }
  PRIMES = out; return out;
}
function factorize(n) {
  const primes = getPrimes(1000000); const f = new Map(); let N = n;
  for (const p of primes) { if (p * p > N) break; if (N % p === 0) { let e = 0; while (N % p === 0) { N /= p; e++; } f.set(p, e); } }
  if (N > 1) f.set(N, (f.get(N) || 0) + 1);
  return f;
}
function sumSqPrime(p) {
  for (let a = 1; a * a * 2 <= p; a++) { const b2 = p - a * a; const b = Math.round(Math.sqrt(b2)); if (b * b === b2) return [a, b]; }
  for (let a = 0; a * a <= p; a++) { const b2 = p - a * a; const b = Math.round(Math.sqrt(b2)); if (b * b === b2) return [a, b]; }
  throw new Error('sumSqPrime failed ' + p);
}
function gmul(z1, z2) { return [z1[0] * z2[0] - z1[1] * z2[1], z1[0] * z2[1] + z1[1] * z2[0]]; }
function gpow(z, e) { let r = [1, 0]; let b = z; while (e > 0) { if (e & 1) r = gmul(r, b); b = gmul(b, b); e >>= 1; } return r; }
function repsOfM2(m) {
  const f = factorize(m); let D = 1; const p1 = [];
  for (const [p, e] of f) { if (p % 4 === 3) { let q = 1; for (let i = 0; i < e; i++) q *= p; D *= q; } else if (p % 4 === 1) p1.push([p, e]); }
  const parts = [];
  for (const [p, e] of p1) { const [a, b] = sumSqPrime(p); const pi = [a, b], piB = [a, -b]; const ch = []; for (let al = 0; al <= 2 * e; al++) ch.push(gmul(gpow(pi, al), gpow(piB, 2 * e - al))); parts.push(ch); }
  let cur = [[1, 0]];
  for (const ch of parts) { const nx = []; for (const c of cur) for (const h of ch) nx.push(gmul(c, h)); cur = nx; }
  const out = [];
  for (const [x, y] of cur) out.push([Math.abs(D * x), Math.abs(D * y)]);
  return out;
}
function rungsOf(m) {
  const reps = repsOfM2(m); const rungs = new Map(); rungs.set(0, m);
  for (const [x, y] of reps) {
    if (x % 4 === 0 && y % 2 === 1) { if (!rungs.has(x)) rungs.set(x, y); else if (rungs.get(x) !== y) throw new Error('rung mismatch m=' + m); }
    if (y % 4 === 0 && x % 2 === 1) { if (!rungs.has(y)) rungs.set(y, x); else if (rungs.get(y) !== x) throw new Error('rung mismatch m=' + m); }
  }
  return rungs;
}
function pointsOf(m) { const rungs = rungsOf(m); const pts = []; for (const [x, h] of rungs) { if (x === 0) pts.push([0, h], [0, -h]); else pts.push([x, h], [x, -h], [-x, h], [-x, -h]); } return pts; }

// fast W and D via binary search over candidate spans
function WDfast(pts) {
  const n = pts.length;
  if (n < 5) return null;
  const cand = new Set();
  const xs = [], ys = [], us = [], vs = [];
  for (const p of pts) { xs.push(p[0]); ys.push(p[1]); us.push(p[0] - p[1]); vs.push(p[0] + p[1]); }
  for (let i = 0; i < n; i++) for (let j = i + 1; j < n; j++) { cand.add(Math.abs(xs[i] - xs[j])); cand.add(Math.abs(ys[i] - ys[j])); cand.add(Math.abs(us[i] - us[j])); cand.add(Math.abs(vs[i] - vs[j])); }
  const sorted = [...cand].sort((a, b) => a - b);
  // check(T, coordsA, coordsB): exists 5 pts with both ranges <= T ?
  function exists5(ax, ay, T) {
    const idx = ax.map((v, i) => i).sort((a, b) => ax[a] - ax[b]);
    // sliding window over ax
    let lo = 0;
    for (let hi = 0; hi < n; hi++) {
      while (ax[idx[hi]] - ax[idx[lo]] > T) lo++;
      if (hi - lo + 1 >= 5) {
        // within window, need 5 with ay-range <= T: collect and two-pointer on ay
        const w = [];
        for (let i = lo; i <= hi; i++) w.push([ay[idx[i]], idx[i]]);
        w.sort((a, b) => a[0] - b[0]);
        let l2 = 0;
        for (let h2 = 0; h2 < w.length; h2++) {
          while (w[h2][0] - w[l2][0] > T) l2++;
          if (h2 - l2 + 1 >= 5) return true;
        }
      }
    }
    return false;
  }
  function minSpan(ax, ay) {
    let best = sorted[sorted.length - 1];
    if (exists5(ax, ay, 0)) return 0;
    let loI = 0, hiI = sorted.length - 1;
    // find smallest T in sorted with exists5
    if (!exists5(ax, ay, sorted[hiI])) return null;
    while (loI < hiI) { const mid = (loI + hiI) >> 1; if (exists5(ax, ay, sorted[mid])) hiI = mid; else loI = mid + 1; }
    return sorted[loI];
  }
  const W = minSpan(xs, ys);
  const D = minSpan(us, vs);
  return [W, D];
}

// brute force WD for small n (cross-check)
function WDbrute(pts) {
  const n = pts.length; if (n < 5) return null;
  const xs = [], ys = [], us = [], vs = [];
  for (const p of pts) { xs.push(p[0]); ys.push(p[1]); us.push(p[0] - p[1]); vs.push(p[0] + p[1]); }
  let W = Infinity, D = Infinity;
  const c = [0, 1, 2, 3, 4];
  while (true) {
    let a = Infinity, b = -Infinity, d2 = Infinity, e2 = -Infinity, f2 = Infinity, g2 = -Infinity;
    for (let k = 0; k < 5; k++) { const i = c[k]; const x = xs[i], y = ys[i], u = us[i], v = vs[i];
      if (x < a) a = x; if (x > b) b = x; if (y < d2) d2 = y; if (y > e2) e2 = y; if (u < f2) f2 = u; if (u > g2) g2 = u; }
    let vmin = Infinity, vmax = -Infinity;
    for (let k = 0; k < 5; k++) { const v = vs[c[k]]; if (v < vmin) vmin = v; if (v > vmax) vmax = v; }
    const sp = Math.max(b - a, e2 - d2); if (sp < W) W = sp;
    const sr = Math.max(g2 - f2, vmax - vmin); if (sr < D) D = sr;
    let k = 4; while (k >= 0 && c[k] === n - 5 + k) k--; if (k < 0) break;
    c[k]++; for (let j = k + 1; j < 5; j++) c[j] = c[j - 1] + 1;
  }
  return [W, D];
}

// ---------- Pell: solve x^2 - s y^2 = -4, y in [1, ymax], x odd, y odd ----------
// s >= 17: continued fraction convergents. s = 5, 13: seeds + unit orbits.
function pellM4(s, ymax) {
  const sols = [];
  if (s === 5 || s === 13) {
    // fundamental unit
    let u, v;
    if (s === 5) { u = 9n; v = 4n; } else { u = 649n; v = 180n; }
    // seeds: all solutions with 1 <= x + y*sqrt(s) < u + v*sqrt(s): brute force y up to bound
    const yb = Number((u + v * BigInt(Math.round(Math.sqrt(s)) * 1000)) / BigInt(Math.round(Math.sqrt(s)))); // generous
    const ybound = s === 5 ? 12 : 400;
    const seeds = [];
    const Sb = BigInt(s);
    for (let y = 1n; y <= BigInt(ybound); y++) {
      const x2 = Sb * y * y - 4n;
      const x = bisqrt(x2);
      if (x * x === x2) { seeds.push([x, y]); if (x !== 0n) seeds.push([-x, y]); }
    }
    const seen = new Set();
    for (const sd of seeds) {
      // orbit: multiply by unit^n both directions
      let cur = sd;
      for (let dir = 0; dir < 2; dir++) {
        let z = cur;
        while (true) {
          const y = z[1];
          if (y > BigInt(ymax)) break;
          if (y >= 1n && z[0] > 0n) { const key = z[0] + ',' + z[1]; if (!seen.has(key)) { seen.add(key); sols.push([Number(z[0]), Number(z[1])]); } }
          z = dir === 0 ? [z[0] * u + Sb * z[1] * v, z[0] * v + z[1] * u] : [z[0] * u - Sb * z[1] * v, -z[0] * v + z[1] * u];
          if (z[1] <= 0n) break;
        }
      }
    }
    return sols.filter(so => so[0] > 0 && so[0] % 2 === 1 && so[1] % 2 === 1);
  }
  // CF of sqrt(s), BigInt
  const S = BigInt(s);
  const a0 = bisqrt(S);
  let m = 0n, d = 1n, a = a0;
  let p_prev = 1n, p = a0, q_prev = 0n, q = 1n;
  // check convergent a0/1
  if (a0 * a0 - S === -4n && a0 % 2n === 1n) sols.push([Number(a0), 1]);
  const ymaxB = BigInt(ymax);
  let iter = 0;
  while (q <= ymaxB && iter < 200000) {
    const m2 = d * a - m;
    const d2 = (S - m2 * m2) / d;
    const a2 = (a0 + m2) / d2;
    m = m2; d = d2; a = a2;
    const p2 = a * p + p_prev, q2 = a * q + q_prev;
    p_prev = p; q_prev = q; p = p2; q = q2;
    if (q > ymaxB) break;
    if (p * p - S * q * q === -4n && p % 2n === 1n && q % 2n === 1n) sols.push([Number(p), Number(q)]);
    iter++;
  }
  return sols;
}

function squarefree(n) { const f = factorize(n); let s = 1, a = 1; for (const [p, e] of f) { if (e % 2 === 1) s *= p; a *= Math.pow(p, Math.floor(e / 2)); } return [s, a]; }

// ---------- Family A ----------
function familyA(KMAX, MBOUND) {
  const classes = [];
  for (let k = 1; k <= KMAX; k += 2) {
    const N = 4 * k * k + 1;
    const [s, a] = squarefree(N);
    if (s % 8 !== 5) continue; // necessary for odd w
    const emax = Math.floor(MBOUND / (s * a));
    if (emax < 1) continue;
    const sols = pellM4(s, emax);
    for (const [w, e] of sols) {
      if (w % 2 !== 1 || e % 2 !== 1) continue;
      if (w <= 4 * k) continue;
      const m = s * a * e;
      if (m > MBOUND) continue;
      const c = 2 + 2 * k * w, H = w - 4 * k, b = w + 4 * k, sx = 2 * k * w - 2;
      classes.push({ k, w, e, m, s, a, c, H, b, sx });
    }
  }
  return classes;
}

// ---------- main ----------
const mode = process.argv[2];

if (mode === 'famA') {
  const KMAX = parseInt(process.argv[3] || '3000');
  const MBOUND = parseInt(process.argv[4] || '1000000000000');
  const t0 = Date.now();
  const classes = familyA(KMAX, MBOUND);
  console.log('familyA: ' + classes.length + ' classes, k<=' + KMAX + ', m<=' + MBOUND + ' (' + ((Date.now() - t0) / 1000).toFixed(1) + 's)');
  fs.writeFileSync(OUT + 'famA_classes.json', JSON.stringify(classes));
  // analyze each class: rungs, N_beyond, sanity
  const results = [];
  const hist = new Map();
  for (const cl of classes) {
    const rungs = rungsOf(cl.m);
    if (rungs.get(cl.c) !== cl.H) { console.log('ASSERT FAIL c m=' + cl.m); process.exit(1); }
    if (rungs.get(cl.sx) !== cl.b) { console.log('ASSERT FAIL sx m=' + cl.m); process.exit(1); }
    let nb = 0, beyondList = [];
    for (const [x, h] of rungs) if (x > cl.c) { nb++; beyondList.push([x, h]); }
    hist.set(nb, (hist.get(nb) || 0) + 1);
    results.push({ ...cl, nb, beyond: beyondList });
  }
  fs.writeFileSync(OUT + 'famA_results.json', JSON.stringify(results));
  console.log('N_beyond histogram: ' + JSON.stringify([...hist.entries()].sort((x, y) => x[0] - y[0])));
  const cands = results.filter(r => r.nb === 1);
  console.log('candidates (N_beyond=1): ' + cands.length);
  for (const cd of cands) console.log('  m=' + cd.m + ' k=' + cd.k + ' w=' + cd.w + ' 2w=' + (2 * cd.w) + ' beyond=' + JSON.stringify(cd.beyond));
}
