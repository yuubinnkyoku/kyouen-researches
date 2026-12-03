#!/usr/bin/env node
// w95: w92 pattern theory (predict list extended to k=25..28) of the class-polynomial collapse and minimal periods.
//
// Framework (k >= 4, primes p > k):
//   N(p) = U_k(p) + sum_{d in splitD} [d|p-1] A_d(p) + sum_{d in nsD} [d|p+1] B_d(p)
//   (G_split: each term multiplied by eps = 2[2d|p-+1]-1)
//   splitD = {d: exists (d,a,b), d>=2, a>=1, b in {0,1,2}, ad+b=k}
//   nsD    = {d: d | k, d >= 2}
// so the class polynomial for a coprime residue r mod M = 2L(k) is determined
// by the *pattern* = per-d state vector:
//   NPGL  d>=3: state = (A-side active?, B-side active?) restricted to the
//         sides that exist (split-only d: {0,A}; ns-only: {0,B}; both: {0,A,B}),
//         merged d=k (A_k = B_k, observed k=4..16): {0,1},
//         d=2: constant (A_2 always active for odd p, plus B_2 iff 2|k) -> dropped.
//   GSPLIT d=2: {P,M} (r mod 4; eps = +-1),
//         d>=3: {0, A+, A-, B+, B-} restricted to existing sides,
//         merged d=k: {0,+,-}.
// Constant coordinates are dropped. Claims tested against the published
// polynomial-engine values (K1564 k=4..7, K1562 k=8/9, K1565 k=10..13,
// K1566 k=14..16):
//   (i)  distinct class polynomials  = number of distinct patterns,
//   (ii) minimal period (among divisors of M) = minimal T | M such that
//        r = r' mod T implies equal patterns over coprime classes.
// (i) for a k means the pattern partition equals the polynomial partition
// (same-pattern => same-poly is trivial; equal counts force the converse),
// i.e. pattern->poly injectivity is machine-verified for that k.
// (ii) is sound unconditionally (pattern determines poly); equality of the
// minimal T with the published period is the nontrivial check.
'use strict';

const gcd = (a, b) => { while (b) { [a, b] = [b, a % b]; } return a; };
const lcm = (a, b) => (a / gcd(a, b)) * b;
function divisors(n) {
  const ds = [];
  for (let i = 1; i * i <= n; i++) if (n % i === 0) { ds.push(i); if (i !== n / i) ds.push(n / i); }
  return ds.sort((x, y) => x - y);
}

function tableD(k) {
  const split = new Set(), ns = new Set();
  for (let d = 2; d <= k; d++) {
    for (let b = 0; b <= 2; b++) { const r = k - b; if (r >= d && r % d === 0) split.add(d); }
    if (k % d === 0) ns.add(d);
  }
  return { split: [...split].sort((x, y) => x - y), ns: [...ns].sort((x, y) => x - y) };
}

function stateFns(k, splitD, nsD, q) {
  const out = [];
  const D = [...new Set([...splitD, ...nsD])].sort((x, y) => x - y);
  for (const d of D) {
    const hasA = splitD.includes(d), hasB = nsD.includes(d);
    let f;
    if (q === 'npgl') {
      if (d === 2) continue; // A_2 (+ B_2 iff 2|k) always active for odd p
      if (d === k) { // merged: A_k = B_k (observed k=4..16)
        f = (r) => { const m = r % d; return (m === 1 || m === d - 1) ? '1' : '0'; };
      } else {
        f = (r) => {
          const m = r % d;
          if (m === 1 && hasA) return 'A';
          if (m === d - 1 && hasB) return 'B';
          return '0';
        };
      }
    } else { // gsplit
      if (d === 2) {
        f = (r) => (r % 4 === 1 ? 'P' : 'M');
      } else if (d === k) { // merged, eps-signed
        f = (r) => {
          const m = r % d, e = 2 * d;
          if (m === 1) return r % e === 1 ? '+' : '-';
          if (m === d - 1) return r % e === e - 1 ? '+' : '-';
          return '0';
        };
      } else {
        f = (r) => {
          const m = r % d, e = 2 * d;
          if (m === 1 && hasA) return r % e === 1 ? 'A+' : 'A-';
          if (m === d - 1 && hasB) return r % e === e - 1 ? 'B+' : 'B-';
          return '0';
        };
      }
    }
    out.push({ d, f });
  }
  return out;
}

function analyze(k, q) {
  const { split: splitD, ns: nsD } = tableD(k);
  const D = [...new Set([...splitD, ...nsD])];
  const L = D.reduce((x, y) => lcm(x, y), 1);
  const M = 2 * L;
  const classes = [];
  for (let r = 1; r < M; r++) if (gcd(r, M) === 1) classes.push(r);
  let fns = stateFns(k, splitD, nsD, q);
  fns = fns.filter(({ f }) => {
    const v0 = f(classes[0]);
    return classes.some(r => f(r) !== v0);
  });
  const pat = new Map();
  for (const r of classes) pat.set(r, fns.map(({ f }) => f(r)).join(','));
  const distinct = new Set(pat.values()).size;
  let minPeriod = null;
  for (const T of divisors(M)) {
    const seen = new Map();
    let ok = true;
    for (const r of classes) {
      const slot = r % T, p = pat.get(r);
      if (seen.has(slot) && seen.get(slot) !== p) { ok = false; break; }
      seen.set(slot, p);
    }
    if (ok) { minPeriod = T; break; }
  }
  return { k, q, splitD, nsD, L, M, nClasses: classes.length, coords: fns.map(f => f.d), distinct, minPeriod };
}

// published values (distinct polynomials, minimal period) per item
const PUB = {
  4:  { npgl: [2, 3],    gsplit: [8, 24] },     // K1564
  5:  { npgl: [8, 60],   gsplit: [12, 120] },   // K1564
  6:  { npgl: [8, 60],   gsplit: [12, 120] },   // K1564
  7:  { npgl: [8, 105],  gsplit: [16, 420] },   // K1564
  8:  { npgl: [16, 168], gsplit: [24, 336] },    // K1562 (reproduced in K1564)
  9:  { npgl: [24, 504], gsplit: [32, 1008] },  // K1562
  10: { npgl: [27, 360], gsplit: [36, 720] },   // K1565
  11: { npgl: [12, 495], gsplit: [24, 1980] },  // K1565
  12: { npgl: [16, 660], gsplit: [32, 1320] }, // K1565
  13: { npgl: [16, 1716], gsplit: [24, 3432] },// K1565
  14: { npgl: [24, 1092], gsplit: [36, 2184] },// K1566
  15: { npgl: [24, 1365], gsplit: [48, 5460] },// K1566
  16: { npgl: [48, 1680], gsplit: [64, 3360] },// K1566
};

const mode = process.argv[2] || 'check';
if (mode === 'check') {
  let allOK = true;
  console.log('k | q | L | M | classes | coords | patterns | pub distinct | minT | pub period | verdict');
  for (const k of Object.keys(PUB).map(Number)) {
    for (const q of ['npgl', 'gsplit']) {
      const a = analyze(k, q);
      const [pd, pp] = PUB[k][q];
      const ok = a.distinct === pd && a.minPeriod === pp;
      if (!ok) allOK = false;
      console.log(`${k} | ${q} | ${a.L} | ${a.M} | ${a.nClasses} | d=${a.coords.join('/')} | ${a.distinct} | ${pd} | ${a.minPeriod} | ${pp} | ${ok ? 'OK' : '*** MISMATCH ***'}`);
    }
  }
  console.log(allOK ? 'ALL 52 CHECKS PASS (26 distinct + 26 periods, k=4..16)' : 'MISMATCHES FOUND');
} else if (mode === 'predict') {
  console.log('k | q | L | v2(L) | M | classes | coords | patterns | predicted min period');
  for (const k of [25, 26, 27, 28]) {
    for (const q of ['npgl', 'gsplit']) {
      const a = analyze(k, q);
      let n = a.L, v2 = 0; while (n % 2 === 0) { n /= 2; v2++; }
      console.log(`${k} | ${q} | ${a.L} | ${v2} | ${a.M} | ${a.nClasses} | d=${a.coords.join('/')} | ${a.distinct} | ${a.minPeriod}`);
    }
  }
} else if (mode === 'patterns') {
  const k = Number(process.argv[3]), q = process.argv[4] || 'npgl';
  const { split: sD, ns: nD } = tableD(k);
  const D = [...new Set([...sD, ...nD])];
  const L = D.reduce((x, y) => lcm(x, y), 1), M = 2 * L;
  const classes = []; for (let r = 1; r < M; r++) if (gcd(r, M) === 1) classes.push(r);
  let fns = stateFns(k, sD, nD, q);
  fns = fns.filter(({ f }) => { const v0 = f(classes[0]); return classes.some(r => f(r) !== v0); });
  const pats = new Map();
  for (const r of classes) { const p = fns.map(({ f }) => f(r)).join(','); if (!pats.has(p)) pats.set(p, []); pats.get(p).push(r); }
  console.log('=== k=' + k + ' ' + q + ': ' + pats.size + ' patterns (coords d=' + fns.map(f => f.d).join('/') + ', classes mod ' + M + ') ===');
  for (const [p, rs] of pats) console.log('  [' + p + ']  ' + rs.length + ' classes, e.g. r=' + rs.slice(0, 3).join(','));
} else if (mode === 'dump') {
  const k = Number(process.argv[3]), q = process.argv[4];
  console.log(JSON.stringify(analyze(k, q), null, 2));
}
