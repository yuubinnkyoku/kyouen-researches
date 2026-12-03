#!/usr/bin/env node
// w98.js — general-f (q = p^f) pattern theory for PGL(2,q)/PSL(2,q) k-subset orbit counts.
//
// Extends the f=1 (K1567) and f=2 (K1573/w95b) pattern theories to ALL exponents f at once.
// Theorems proved in proof.md and machine-verified here:
//   Theorem P (all f): same pattern => same class polynomial; the eps-vector determines both
//     the activity and the sign of every GSPLIT term (no f=2-specific input needed).
//   Theorem L (all f, d >= 3): A_d = [d | p^f - 1] is constant 1 iff lambda(d) | f (else live,
//     never constant 0); B_d = [d | p^f + 1] is constant 0 iff x^f = -1 (mod d) is unsolvable
//     (else live, never constant 1). lambda = Carmichael. GSPLIT coordinates are the same
//     classification at modulus 2d (eps^s_d = A_{2d}, eps^n_d = B_{2d}).
//   Theorem S (all f): x^f = -1 (mod d) solvable <=> f odd, or [f even and v2(d) <= 1 and every
//     odd prime power q^a || d has gcd(f, phi(q^a)) | phi(q^a)/2].
//   Theorem F (f-universality): the pattern of p at exponent f is the f=1 pattern of the residue
//     p^f mod M (M = L(k) for NPGL, 2L(k) for GSPLIT), and the per-pattern polynomial map is the
//     same for all f. Hence N(k, p^f) = (f=1 quasipolynomial table)(k, q = p^f, residue p^f mod M).
//   Corollaries: collapse_f(k) = collapse_{gcd(f, lambda(M))}(k) (M = L resp. 2L); collapse is
//     monotone along divisibility of f; for f=3 the collapse equals the f=1 collapse iff
//     3 !| lambda(M); for even f the GSPLIT pattern factors through mod L, for odd f it does not.
//
// Pattern spaces (matching the published conventions):
//   NPGL:   coprime classes mod L(k);   coordinates A_d (d>=3 in splitD), B_d (d>=3 in nsD).
//   GSPLIT: coprime classes mod 2L(k); coordinates eps^s_d = [2d|p^f-1], eps^n_d = [2d|p^f+1]
//           for ALL d in splitD resp. nsD (the d=2 GSPLIT coordinate needs r mod 4, hence 2L;
//           K1567's f=1 GSPLIT periods 24/120/420/... = 2L confirm this space).
//   f=1 published collapse counts (K1567..K1569) are POST-MERGE (the d=k Merge-Lemma flip pairs
//   are identified; for k=4,6 the merged coordinate is constant because phi(k) <= 2).
//   f=2 published collapse counts (K1573/w95b) are RAW pattern counts over mod L (for f=2 the
//   GSPLIT pattern factors through mod L since p^2 mod 2^(a+1) is determined by p mod 2^a).
//
// Modes:
//   node w98.js anchors      — engine vs published f-mixed anchor values (w82/K1555, w83/K1556)
//   node w98.js livecheck    — Theorem S/L brute-force verification (d<=300 x f=1..8; k-level f=1..6)
//   node w98.js patterns     — collapse/period tables k=4..28 for f=1,2,3 (+ structural checks)
//   node w98.js fit3         — per-pattern Lagrange fit at q=p^3 + full prime verification k=4..28
//   node w98.js symbolic     — f=3 symbolic closed forms k=4..9 + engine cross-check + xcheck vs fit
//   node w98.js universality — Theorem F engine check across f=1..6 (f=1 symbolic form at p^f)
//   node w98.js census3      — independent brute-force orbit counting at GF(27) (k=4,5,6), GF(125) (k=4)
//
// All arithmetic is exact (BigInt / BigInt fractions). No floating point anywhere.
'use strict';

// ---------------- rational numbers (BigInt fractions) ----------------
function bgcd(a, b) { a = a < 0n ? -a : a; b = b < 0n ? -b : b; while (b) { const t = a % b; a = b; b = t; } return a; }
class Fr {
  constructor(n, d = 1n) {
    if (d === 0n) throw new Error('Fr: zero denominator');
    if (d < 0n) { n = -n; d = -d; }
    const g = bgcd(n, d) || 1n;
    this.n = n / g; this.d = d / g;
  }
  add(o) { return new Fr(this.n * o.d + o.n * this.d, this.d * o.d); }
  sub(o) { return new Fr(this.n * o.d - o.n * this.d, this.d * o.d); }
  mul(o) { return o instanceof Fr ? new Fr(this.n * o.n, this.d * o.d) : new Fr(this.n * BigInt(o), this.d * BigInt(o)); }
  div(o) { return o instanceof Fr ? new Fr(this.n * o.d, this.d * o.n) : new Fr(this.n, this.d * BigInt(o)); }
  neg() { return new Fr(-this.n, this.d); }
  isZero() { return this.n === 0n; }
  eq(o) { return this.n === o.n && this.d === o.d; }
  str() { return this.d === 1n ? this.n.toString() : this.n.toString() + '/' + this.d.toString(); }
}
const FR0 = new Fr(0n), FR1 = new Fr(1n);

// ---------------- polynomials over Q (arrays of Fr, index = degree) ----------------
function ptrim(p) { while (p.length && p[p.length - 1].isZero()) p.pop(); return p; }
function padd(a, b) { const r = []; for (let i = 0; i < Math.max(a.length, b.length); i++) r.push((a[i] || FR0).add(b[i] || FR0)); return ptrim(r); }
function psmul(a, s) { return ptrim(a.map(c => c.mul(s))); }
function pmul(a, b) { if (!a.length || !b.length) return []; const r = new Array(a.length + b.length - 1).fill(FR0); for (let i = 0; i < a.length; i++) for (let j = 0; j < b.length; j++) r[i + j] = r[i + j].add(a[i].mul(b[j])); return ptrim(r); }
function pevalFrInt(p, x) { let s = FR0; for (let i = p.length - 1; i >= 0; i--) { s = s.mul(new Fr(x)); s = s.add(p[i]); } return s; }
function pdiv(a, b) {
  const r = a.map(c => c); const degB = b.length - 1; const lead = b[degB];
  const q = new Array(Math.max(a.length - degB, 0)).fill(FR0);
  for (let i = a.length - 1; i >= degB; i--) {
    const c = r[i].div(lead); q[i - degB] = c;
    if (!c.isZero()) for (let j = 0; j <= degB; j++) r[i - degB + j] = r[i - degB + j].sub(c.mul(b[j]));
  }
  for (let i = 0; i < r.length; i++) if (r[i] && !r[i].isZero()) throw new Error('pdiv: nonzero remainder');
  return ptrim(q);
}
function pstr(p) { if (!p.length) return '0'; const t = []; for (let i = p.length - 1; i >= 0; i--) t.push(p[i].str() + (i ? '*q^' + i : '')); return t.join(' + '); }

// ---------------- number theory ----------------
function binom(n, k) { if (k < 0n || k > n) return 0n; let kk = k; if (kk > n - kk) kk = n - kk; let r = 1n; for (let i = 0n; i < kk; i++) r = r * (n - i) / (i + 1n); return r; }
function binomPoly(lin, t) {
  let num = [FR1];
  for (let i = 0; i < t; i++) { const fac = [lin[1].sub(new Fr(BigInt(i))), lin[0]]; num = pmul(num, ptrim(fac)); }
  return psmul(num, new Fr(1n, factBI(t)));
}
function factBI(t) { let r = 1n; for (let i = 2n; i <= BigInt(t); i++) r *= i; return r; }
function primeFactors(n) { const s = new Set(); let m = n; for (let i = 2n; i * i <= m; i++) { if (m % i === 0n) { s.add(i); while (m % i === 0n) m /= i; } } if (m > 1n) s.add(m); return [...s]; }
function primePowerFactors(n) { const r = []; let m = n; for (let i = 2n; i * i <= m; i++) { if (m % i === 0n) { let a = 0; while (m % i === 0n) { m /= i; a++; } r.push({ q: i, a }); } } if (m > 1n) r.push({ q: m, a: 1 }); return r; }
function phiBig(n) { let r = n; for (const p of primeFactors(n)) r = r / p * (p - 1n); return r; }
function divisorsSmall(n) { const r = []; for (let i = 1; i * i <= n; i++) if (n % i === 0) { r.push(i); if (i !== n / i) r.push(n / i); } return r.sort((a, b) => a - b); }
function gcdSmall(a, b) { while (b) { const t = a % b; a = b; b = t; } return a; }
function sievePrimes(n) { const s = new Uint8Array(n + 1); const ps = []; for (let i = 2; i <= n; i++) { if (!s[i]) { ps.push(i); for (let j = i * i; j <= n; j += i) s[j] = 1; } } return ps; }
function powmod(b, e, m) { b = ((b % m) + m) % m; let r = 1; while (e > 0) { if (e & 1) r = (r * b) % m; b = (b * b) % m; e >>= 1; } return r; }
function carmichael(n) {
  let l = 1;
  for (const { q, a } of primePowerFactors(BigInt(n))) {
    let c;
    if (q === 2n) c = a === 1 ? 1 : a === 2 ? 2 : Math.pow(2, a - 2);
    else c = Number(q ** BigInt(a - 1) * (q - 1n));
    l = l / gcdSmall(l, c) * c;
  }
  return l;
}
// Theorem S: solvability of x^f = -1 (mod d), units only, d >= 1.
function solvableMinusOne(f, d) {
  if (d <= 2) return true; // mod 1,2 trivial (-1 = 1)
  if (f % 2 === 1) return true; // x = -1 works
  let m = d, v2 = 0;
  while (m % 2 === 0) { m /= 2; v2++; }
  if (v2 >= 2) return false; // mod 4: f-th powers of odd x are 1 mod 4
  for (const { q, a } of primePowerFactors(BigInt(m))) {
    const n = Number(q ** BigInt(a - 1) * (q - 1n)); // phi(q^a), even
    if ((n / 2) % gcdSmall(f, n) !== 0) return false; // gcd(f,n) must divide n/2
  }
  return true;
}
function bruteSolvableMinusOne(f, d) {
  const target = (d - 1) % d; // -1 mod d (0 when d=1)
  for (let x = 0; x < Math.max(d, 1); x++) {
    if (d > 1 && gcdSmall(x, d) !== 1) continue;
    if (powmod(x, f, d) === target) return true;
  }
  return false;
}

// ---------------- orbit-count engine (odd q, char p; valid for q = p^f, any f) ----------------
function fixS(k, d, Q) {
  let s = 0n; const K = BigInt(k);
  for (let t = 0n; t * d <= K; t++) { const rem = K - t * d; if (rem <= 2n) s += binom(2n, rem) * binom((Q - 1n) / d, t); }
  return s;
}
function fixN(k, d, Q) {
  const K = BigInt(k);
  return (K % d === 0n) ? binom((Q + 1n) / d, K / d) : 0n;
}
function fixPar(k, Q, P) {
  const K = BigInt(k); const r = Number(K % P);
  if (r > 1) return 0n;
  const t = (K - BigInt(r)) / P;
  return binom(Q / P, t);
}
function engine(k, q, p) {
  const Q = BigInt(q), P = BigInt(p);
  let num = binom(Q + 1n, BigInt(k));
  let gnum = num;
  for (let d = 2; d <= k; d++) {
    const D = BigInt(d);
    if ((Q - 1n) % D === 0n) {
      const elems = d === 2 ? Q * (Q + 1n) / 2n : phiBig(D) / 2n * Q * (Q + 1n);
      const f = fixS(k, D, Q);
      num += elems * f;
      gnum += (((Q - 1n) % (2n * D) === 0n) ? 1n : -1n) * elems * f;
    }
    if ((Q + 1n) % D === 0n) {
      const elems = d === 2 ? Q * (Q - 1n) / 2n : phiBig(D) / 2n * Q * (Q - 1n);
      const f = fixN(k, D, Q);
      num += elems * f;
      gnum += (((Q + 1n) % (2n * D) === 0n) ? 1n : -1n) * elems * f;
    }
  }
  const fp = fixPar(k, Q, P);
  num += (Q * Q - 1n) * fp;
  gnum += (Q * Q - 1n) * fp;
  const den = Q * Q * Q - Q;
  if (num % den !== 0n) throw new Error('engine: N not integer (k=' + k + ', q=' + q + ')');
  if (gnum % den !== 0n) throw new Error('engine: G not integer (k=' + k + ', q=' + q + ')');
  const N = num / den, G = gnum / den;
  if (G < 0n || G > N) throw new Error('engine: G out of range (k=' + k + ', q=' + q + ')');
  return { N, G, NPSL: N + G };
}
function charOf(q) { for (let i = 2; i * i <= q; i++) if (q % i === 0) return i; return q; }

// ---------------- general-f pattern machinery ----------------
function splitD(k) { const s = []; for (let d = 2; d <= k; d++) { for (let t = 1; t * d <= k; t++) { const rem = k - t * d; if (rem >= 0 && rem <= 2) { s.push(d); break; } } } return s; }
function nsDK(k) { const s = []; for (let d = 2; d <= k; d++) if (k % d === 0) s.push(d); return s; }
function lcmArr(arr) { let l = 1; for (const d of arr) l = l / gcdSmall(l, d) * d; return l; }
function coprimeClasses(M) { const r = []; for (let i = 1; i <= M; i++) if (gcdSmall(i, M) === 1) r.push(i); return r; }

// NPGL pattern of residue r (coprime to L) at exponent f:
//   coords: split d>=3 -> [d | r^f - 1] (0/1); ns d>=3 -> [d | r^f + 1] (0/2). d=2 constant both sides.
function patternN(k, f, sD, nD, r) {
  const np = [];
  for (const d of sD) if (d >= 3) np.push(powmod(r, f, d) === 1 ? 1 : 0);
  for (const d of nD) if (d >= 3) np.push(powmod(r, f, d) === d - 1 ? 2 : 0);
  return np.join('');
}
// GSPLIT pattern of residue r (coprime to 2L) at exponent f:
//   coords: ALL split d -> eps^s_d = [2d | r^f - 1]; ALL ns d -> eps^n_d = [2d | r^f + 1]. 0/1 each.
function patternG(k, f, sD, nD, r) {
  const gp = [];
  for (const d of sD) gp.push(powmod(r, f, 2 * d) === 1 ? 1 : 0);
  for (const d of nD) gp.push(powmod(r, f, 2 * d) === 2 * d - 1 ? 1 : 0);
  return gp.join('');
}
// Merge-Lemma flip functions (d = k term; f-independent):
//   NPGL:   (A_k, B_k) = (1,0) <-> (0,2)  give the same polynomial.
//   GSPLIT: (eps^s_k, eps^n_k) = (1,0) <-> (0,1)  give the same polynomial.
function flipN(k, sD, nD, pat) {
  const sD3 = sD.filter(d => d >= 3), nD3 = nD.filter(d => d >= 3);
  const posA = sD3.indexOf(k), posB = sD3.length + nD3.indexOf(k);
  if (posA < 0 || nD3.indexOf(k) < 0 || posB >= pat.length) return null;
  const arr = pat.split('').map(Number);
  if (arr[posA] === 1 && arr[posB] === 0) { arr[posA] = 0; arr[posB] = 2; return arr.join(''); }
  if (arr[posA] === 0 && arr[posB] === 2) { arr[posA] = 1; arr[posB] = 0; return arr.join(''); }
  return null;
}
function flipG(k, sD, nD, pat) {
  const posA = sD.indexOf(k), posB = sD.length + nD.indexOf(k);
  if (posA < 0 || nD.indexOf(k) < 0 || posB >= pat.length) return null;
  const arr = pat.split('').map(Number);
  if (arr[posA] === 1 && arr[posB] === 0) { arr[posA] = 0; arr[posB] = 1; return arr.join(''); }
  if (arr[posA] === 0 && arr[posB] === 1) { arr[posA] = 1; arr[posB] = 0; return arr.join(''); }
  return null;
}
// union-find over patterns with merge pairs identified; returns {rootOf(pat), roots}
function mergeRoots(pats, flipFn) {
  const keys = [...new Set(pats)];
  const parent = new Map(keys.map(x => [x, x]));
  const find = x => { while (parent.get(x) !== x) { parent.set(x, parent.get(parent.get(x))); x = parent.get(x); } return x; };
  for (const P of keys) { const P2 = flipFn(P); if (P2 && parent.has(P2)) { const a = find(P), b = find(P2); if (a !== b) parent.set(a, b); } }
  return { rootOf: find };
}
// analyze patterns over coprime classes mod M: raw collapse/period and post-merge collapse/period
function analyze(classes, M, flipFn) {
  const raw = new Map();
  for (const c of classes) raw.set(c.pat, (raw.get(c.pat) || 0) + 1);
  let rawPeriod = M;
  for (const t of divisorsSmall(M)) {
    const rep = new Map(); let ok = true;
    for (const c of classes) { const rr = c.r % t; if (rep.has(rr)) { if (rep.get(rr) !== c.pat) { ok = false; break; } } else rep.set(rr, c.pat); }
    if (ok) { rawPeriod = t; break; }
  }
  const { rootOf } = mergeRoots(classes.map(c => c.pat), flipFn);
  const merged = new Map();
  for (const c of classes) { const rt = rootOf(c.pat); merged.set(rt, (merged.get(rt) || 0) + 1); }
  let mergedPeriod = M;
  for (const t of divisorsSmall(M)) {
    const rep = new Map(); let ok = true;
    for (const c of classes) { const rt = rootOf(c.pat); const rr = c.r % t; if (rep.has(rr)) { if (rep.get(rr) !== rt) { ok = false; break; } } else rep.set(rr, rt); }
    if (ok) { mergedPeriod = t; break; }
  }
  return { rawCollapse: raw.size, rawPeriod, mergedCollapse: merged.size, mergedPeriod };
}
function npglClasses(k, f) {
  const sD = splitD(k), nD = nsDK(k), L = lcmArr([...new Set([...sD, ...nD])]);
  return { sD, nD, L, classes: coprimeClasses(L).map(r => ({ r, pat: patternN(k, f, sD, nD, r) })) };
}
function gsplitClasses(k, f, M) { // M = 2L by default; M = L valid only for even f
  const sD = splitD(k), nD = nsDK(k), L = lcmArr([...new Set([...sD, ...nD])]);
  const MM = M || 2 * L;
  return { sD, nD, L, M: MM, classes: coprimeClasses(MM).map(r => ({ r, pat: patternG(k, f, sD, nD, r) })) };
}
// theorem live-coordinate predictions (Theorem L at modulus d resp. 2d)
function theoremLiveN(k, f) {
  const sD = splitD(k), nD = nsDK(k), live = [];
  for (const d of sD) if (d >= 3 && f % carmichael(d) !== 0) live.push({ d, side: 'split', why: 'A' });
  for (const d of nD) if (d >= 3 && solvableMinusOne(f, d)) live.push({ d, side: 'ns', why: 'B' });
  return live;
}
function theoremLiveG(k, f) {
  const sD = splitD(k), nD = nsDK(k), live = [];
  for (const d of sD) if (f % carmichael(2 * d) !== 0) live.push({ d, side: 'split', why: 'es' });
  for (const d of nD) if (solvableMinusOne(f, 2 * d)) live.push({ d, side: 'ns', why: 'en' });
  return live;
}

// ---------------- published anchors (f-mixed) ----------------
const ANCHORS5 = [[9, 2n, 4n], [25, 8n, 16n], [29, 10n, 19n], [49, 25n, 50n], [121, 133n, 266n], [125, 141n, 281n], [127, 145n, 259n], [13, 3n, 5n], [37, 15n, 29n], [73, 51n, 102n], [625, 3308n, 6616n]];
const ANCHORS7 = [[9, 1n, 2n], [13, 5n, 10n], [19, 18n, 26n], [23, 36n, 57n], [27, 73n, 124n], [29, 97n, 194n], [31, 132n, 233n], [37, 276n, 552n], [41, 421n, 842n], [43, 519n, 974n], [47, 748n, 1419n], [49, 897n, 1794n], [121, 38112n, 76224n], [125, 43537n, 87074n], [127, 46479n, 92327n]];
function runAnchors() {
  const out = [];
  out.push('# w98 anchors: engine vs published independent values, f-mixed q (f=1,2,3,4)');
  out.push('# k=5 anchors from w83/K1556 census-verified table; k=7 anchors from w82/K1555 (q=127 uses');
  out.push('# the w95b-corrected 46479; the w82 log value 46165 is a confirmed transcription error).');
  out.push('# f-labels: 9=3^2, 25=5^2, 27=3^3, 49=7^2, 121=11^2, 125=5^3, 625=5^4; the rest are primes.');
  let pass = 0, fail = 0;
  const fmt = (q) => { const p = charOf(q); const ff = Math.round(Math.log(q) / Math.log(p)); return 'f=' + ff; };
  for (const [q, n, s] of ANCHORS5) {
    const p = charOf(q);
    const r = engine(5, q, p);
    const ok = r.N === n && r.NPSL === s;
    if (ok) pass++; else fail++;
    out.push('k=5 q=' + q + ' (' + fmt(q) + ', char ' + p + '): engine N=' + r.N + ' NPSL=' + r.NPSL + '  published N=' + n + ' NPSL=' + s + '  ' + (ok ? 'OK' : 'FAIL'));
  }
  for (const [q, n, s] of ANCHORS7) {
    const p = charOf(q);
    const r = engine(7, q, p);
    const ok = r.N === n && r.NPSL === s;
    if (ok) pass++; else fail++;
    out.push('k=7 q=' + q + ' (' + fmt(q) + ', char ' + p + '): engine N=' + r.N + ' NPSL=' + r.NPSL + '  published N=' + n + ' NPSL=' + s + '  ' + (ok ? 'OK' : 'FAIL'));
  }
  out.push('anchors: ' + pass + ' OK, ' + fail + ' FAIL');
  return out.join('\n') + '\n';
}

// ---------------- livecheck: Theorem S / L brute-force verification ----------------
function runLivecheck() {
  const out = [];
  out.push('# w98 livecheck: Theorem S (solvability of x^f = -1 mod d) and Theorem L (live-coordinate');
  out.push('# classification) verified against brute force over all units mod d.');
  let sOK = 0, sBad = 0, lOK = 0, lBad = 0, cosetOK = 0, cosetBad = 0, constOK = 0, constBad = 0;
  const badS = [], badL = [], badC = [];
  for (let f = 1; f <= 8; f++) {
    for (let d = 1; d <= 300; d++) {
      const crit = solvableMinusOne(f, d);
      const brute = bruteSolvableMinusOne(f, d);
      if (crit === brute) sOK++; else { sBad++; badS.push('f=' + f + ' d=' + d + ' crit=' + crit + ' brute=' + brute); }
      if (d >= 3) {
        const sols = [], H = [];
        for (let x = 1; x < d; x++) {
          if (gcdSmall(x, d) !== 1) continue;
          if (powmod(x, f, d) === (d - 1) % d) sols.push(x);
          if (powmod(x, f, d) === 1) H.push(x);
        }
        if (sols.length > 0) {
          const x0 = sols[0];
          const cos = new Set(H.map(y => (y * x0) % d));
          const eq = cos.size === sols.length && sols.every(s => cos.has(s));
          if (eq) cosetOK++; else { cosetBad++; badC.push('f=' + f + ' d=' + d); }
        }
        const lam = carmichael(d);
        let allOne = true, noneOne = true;
        for (let x = 1; x < d; x++) {
          if (gcdSmall(x, d) !== 1) continue;
          const v = powmod(x, f, d) === 1 ? 1 : 0;
          if (v === 0) allOne = false; else noneOne = false;
        }
        const predConst = (f % lam === 0); // lambda(d) | f <=> A_d constant 1
        if (predConst === allOne) lOK++; else { lBad++; badL.push('A f=' + f + ' d=' + d + ' lambda=' + lam + ' allOne=' + allOne); }
        if (noneOne) { lBad++; badL.push('A f=' + f + ' d=' + d + ' constant 0 (impossible)'); }
        let allMinus = sols.length > 0;
        for (let x = 1; x < d; x++) { if (gcdSmall(x, d) !== 1) continue; if (powmod(x, f, d) !== (d - 1) % d) { allMinus = false; break; } }
        if (allMinus) { constBad++; badC.push('B const1 f=' + f + ' d=' + d); } else constOK++;
      }
    }
  }
  out.push('# Theorem S: ' + sOK + ' OK, ' + sBad + ' FAIL (d=1..300, f=1..8, brute force over units)');
  for (const b of badS.slice(0, 20)) out.push('#   SFAIL ' + b);
  out.push('# Theorem L (A-side, lambda criterion): ' + lOK + ' OK, ' + lBad + ' FAIL');
  for (const b of badL.slice(0, 20)) out.push('#   LFAIL ' + b);
  out.push('# coset structure x0*H: ' + cosetOK + ' OK, ' + cosetBad + ' FAIL');
  out.push('# B never constant 1 (d>=3): ' + constOK + ' OK, ' + constBad + ' FAIL');
  // k-level: live coordinate sets, theorem vs enumeration, k=4..28, f=1..6, both sides
  out.push('');
  out.push('# k-level live-coordinate check (k=4..28, f=1..6): theorem prediction vs enumeration.');
  out.push('# NPGL coordinates checked over coprime classes mod L; GSPLIT coordinates over mod 2L.');
  let kOK = 0, kBad = 0;
  for (let k = 4; k <= 28; k++) {
    const sD = splitD(k), nD = nsDK(k);
    for (let f = 1; f <= 6; f++) {
      const cn = npglClasses(k, f), cg = gsplitClasses(k, f);
      const thN = theoremLiveN(k, f).map(x => x.why + x.side[0] + x.d).sort().join(',');
      const enN = [];
      for (const d of sD) { if (d < 3) continue; const vals = new Set(cn.classes.map(c => powmod(c.r, f, d) === 1 ? 1 : 0)); if (vals.size > 1) enN.push('As' + d); }
      for (const d of nD) { if (d < 3) continue; const vals = new Set(cn.classes.map(c => powmod(c.r, f, d) === d - 1 ? 2 : 0)); if (vals.size > 1) enN.push('Bn' + d); }
      const thG = theoremLiveG(k, f).map(x => x.why + x.d).sort().join(',');
      const enG = [];
      for (const d of sD) { const vals = new Set(cg.classes.map(c => powmod(c.r, f, 2 * d) === 1 ? 1 : 0)); if (vals.size > 1) enG.push('es' + d); }
      for (const d of nD) { const vals = new Set(cg.classes.map(c => powmod(c.r, f, 2 * d) === 2 * d - 1 ? 1 : 0)); if (vals.size > 1) enG.push('en' + d); }
      if (thN === enN.sort().join(',') && thG === enG.sort().join(',')) kOK++;
      else { kBad++; out.push('#   kLIVE MISMATCH k=' + k + ' f=' + f + ' N: [' + thN + '] vs [' + enN.sort().join(',') + ']  G: [' + thG + '] vs [' + enG.sort().join(',') + ']'); }
    }
  }
  out.push('# k-level live sets (both sides): ' + kOK + ' OK, ' + kBad + ' FAIL (150 k-f pairs)');
  out.push('# f=3 special: all coordinates live for every k (no dead coordinates at odd f).');
  let f3all = true;
  for (let k = 4; k <= 28; k++) {
    const dead = [...theoremLiveN(k, 3).length === splitD(k).filter(d => d >= 3).length + nsDK(k).filter(d => d >= 3).length ? [] : ['N']]
      .concat(theoremLiveG(k, 3).length === splitD(k).length + nsDK(k).length ? [] : ['G']);
    if (dead.length) { f3all = false; out.push('#   f=3 DEAD COORDS k=' + k + ': ' + dead.join(',')); }
  }
  out.push('# f=3 all-live (NPGL d>=3 and GSPLIT all d) for k=4..28: ' + (f3all ? 'CONFIRMED (theorem: lambda(d)=3 impossible; f odd => all B solvable)' : 'VIOLATED'));
  return out.join('\n') + '\n';
}

// ---------------- patterns: collapse/period tables for f=1,2,3 ----------------
// published f=1 values (K1567 k=4..16, K1568 17..20, K1569 21..24): POST-MERGE, NPGL over L, GSPLIT over 2L
const F1PUB = {
  4: [2, 3, 8, 24], 5: [8, 60, 12, 120], 6: [8, 60, 12, 120], 7: [8, 105, 16, 420],
  8: [16, 168, 24, 336], 9: [24, 504, 32, 1008], 10: [27, 360, 36, 720], 11: [12, 495, 24, 1980],
  12: [16, 660, 32, 1320], 13: [16, 1716, 24, 3432], 14: [24, 1092, 36, 2184], 15: [24, 1365, 48, 5460],
  16: [48, 1680, 64, 3360], 17: [32, 4080, 40, 8160], 18: [32, 2448, 40, 4896], 19: [12, 2907, 24, 11628],
  20: [36, 3420, 72, 6840], 21: [48, 7980, 72, 15960], 22: [48, 4620, 72, 9240], 23: [16, 5313, 32, 21252],
  24: [32, 6072, 48, 12144],
};
// published f=2 values (K1573/w95b table k=4..28): RAW pattern counts over mod L (both sides)
const F2PUB = {
  4: [1, 1, 1, 1], 5: [2, 5, 2, 5], 6: [2, 5, 2, 5], 7: [4, 35, 4, 35], 8: [2, 7, 4, 56],
  9: [4, 63, 8, 504], 10: [4, 45, 8, 360], 11: [8, 495, 8, 495], 12: [4, 55, 4, 55],
  13: [6, 143, 6, 143], 14: [4, 91, 4, 91], 15: [8, 455, 8, 455], 16: [8, 280, 12, 560],
  17: [12, 680, 18, 1360], 18: [8, 1224, 12, 2448], 19: [8, 2907, 8, 2907], 20: [8, 855, 8, 855],
  21: [8, 665, 8, 665], 22: [8, 385, 8, 385], 23: [8, 1771, 8, 1771], 24: [4, 253, 8, 2024],
  25: [8, 575, 16, 4600], 26: [9, 325, 18, 2600], 27: [18, 8775, 18, 8775], 28: [12, 2457, 12, 2457],
};
function runPatterns() {
  const out = [];
  out.push('# w98 patterns: collapse counts and minimal periods for f=1,2,3 (k=4..28).');
  out.push('# Spaces: NPGL over coprime classes mod L; GSPLIT over mod 2L (f=2 GSPLIT also computed over');
  out.push('# mod L for the w95b cross-check; for even f the GSPLIT pattern factors through mod L).');
  out.push('# f=1 cross-check: POST-MERGE collapse/period vs K1567/K1568/K1569 (k=4..24).');
  out.push('# f=2 cross-check: RAW collapse/period over mod L vs K1573/w95b (k=4..28).');
  out.push('# f=3 columns: raw and post-merge, over the honest spaces (NPGL mod L, GSPLIT mod 2L).');
  out.push('');
  let x1 = 0, x1n = 0, x2 = 0, x2n = 0, idOK = 0, idBad = 0, monoOK = 0, monoBad = 0;
  let critOK = 0, critBad = 0, perOK = 0, perBad = 0, f2perInfo = 0;
  const rows = [];
  for (let k = 4; k <= 28; k++) {
    const sD = splitD(k), nD = nsDK(k), L = lcmArr([...new Set([...sD, ...nD])]);
    const fN = (f) => npglClasses(k, f);
    const fG = (f) => gsplitClasses(k, f);
    const aN = {}, aG = {};
    for (const f of [1, 2, 3]) {
      aN[f] = analyze(fN(f).classes, L, (p) => flipN(k, sD, nD, p));
      aG[f] = analyze(fG(f).classes, 2 * L, (p) => flipG(k, sD, nD, p));
    }
    // f=2 GSPLIT over mod L (w95b convention; valid since the f=2 GSPLIT pattern factors through L)
    const g2L = analyze(gsplitClasses(k, 2, L).classes, L, (p) => flipG(k, sD, nD, p));
    // cross-checks
    const p1 = F1PUB[k];
    if (p1) {
      x1n++;
      if (aN[1].mergedCollapse === p1[0] && aN[1].mergedPeriod === p1[1] && aG[1].mergedCollapse === p1[2] && aG[1].mergedPeriod === p1[3]) x1++;
      else out.push('# F1 MISMATCH k=' + k + ' computed ' + aN[1].mergedCollapse + '/' + aN[1].mergedPeriod + '/' + aG[1].mergedCollapse + '/' + aG[1].mergedPeriod + ' published ' + p1.join('/'));
    }
    const p2 = F2PUB[k];
    x2n++;
    if (aN[2].rawCollapse === p2[0] && aN[2].rawPeriod === p2[1] && g2L.rawCollapse === p2[2] && g2L.rawPeriod === p2[3]) x2++;
    else out.push('# F2 MISMATCH k=' + k + ' computed ' + aN[2].rawCollapse + '/' + aN[2].rawPeriod + '/' + g2L.rawCollapse + '/' + g2L.rawPeriod + ' published ' + p2.join('/'));
    // honest-space f=2 GSPLIT period vs w95b's over-L period
    if (aG[2].rawPeriod !== g2L.rawPeriod) { f2perInfo++; out.push('# info: k=' + k + ' f=2 GSPLIT raw period over 2L = ' + aG[2].rawPeriod + ' vs over-L (w95b) ' + g2L.rawPeriod); }
    // Theorem F identity: pattern_f(r) = pattern_1(r^f) over the correct spaces
    let idok = true;
    for (const c of fN(3).classes) { if (patternN(k, 1, sD, nD, powmod(c.r, 3, L)) !== c.pat) { idok = false; break; } }
    if (idok) for (const c of fG(3).classes) { if (patternG(k, 1, sD, nD, powmod(c.r, 3, 2 * L)) !== c.pat) { idok = false; break; } }
    if (idok) idOK++; else { idBad++; out.push('# IDENTITY MISMATCH k=' + k); }
    // collapse_f3 <= collapse_f1 (image of pat1 . cube ⊆ image of pat1)
    if (aN[3].rawCollapse <= aN[1].rawCollapse && aG[3].rawCollapse <= aG[1].rawCollapse) monoOK++; else monoBad++;
    // cube-map criterion: 3 !| lambda(M) => collapse_f3 = collapse_f1 and period_f3 = period_f1
    const lamL = carmichael(L), lam2L = carmichael(2 * L);
    if (lamL % 3 !== 0) {
      if (aN[3].rawCollapse === aN[1].rawCollapse && aN[3].rawPeriod === aN[1].rawPeriod) critOK++; else { critBad++; out.push('# CRITERION VIOLATION k=' + k + ' NPGL (3 !| lambda(L)=' + lamL + ')'); }
    } else if (aN[3].rawCollapse < aN[1].rawCollapse) out.push('# info: k=' + k + ' NPGL 3|lambda(L)=' + lamL + ', collapse_f3 ' + aN[3].rawCollapse + ' < collapse_f1 ' + aN[1].rawCollapse);
    if (lam2L % 3 !== 0) {
      if (aG[3].rawCollapse === aG[1].rawCollapse && aG[3].rawPeriod === aG[1].rawPeriod) critOK++; else { critBad++; out.push('# CRITERION VIOLATION k=' + k + ' GSPLIT (3 !| lambda(2L)=' + lam2L + ')'); }
    } else if (aG[3].rawCollapse < aG[1].rawCollapse) out.push('# info: k=' + k + ' GSPLIT 3|lambda(2L)=' + lam2L + ', collapse_f3 ' + aG[3].rawCollapse + ' < collapse_f1 ' + aG[1].rawCollapse);
    if (lamL % 3 !== 0 && lam2L % 3 !== 0) perOK++; else if (lamL % 3 !== 0 || lam2L % 3 !== 0) perBad++;
    rows.push([k, L, lamL, 2 * L,
      aN[1].mergedCollapse + '/' + aN[1].mergedPeriod,
      aN[2].rawCollapse + '/' + aN[2].rawPeriod,
      aN[3].rawCollapse + '/' + aN[3].rawPeriod + ' (m:' + aN[3].mergedCollapse + '/' + aN[3].mergedPeriod + ')',
      aG[1].mergedCollapse + '/' + aG[1].mergedPeriod,
      aG[2].rawCollapse + '/' + aG[2].rawPeriod,
      aG[3].rawCollapse + '/' + aG[3].rawPeriod + ' (m:' + aG[3].mergedCollapse + '/' + aG[3].mergedPeriod + ')'].join(' | '));
  }
  out.push('k | L | lam(L) | 2L | N f1 (merged c/p) | N f2 (raw c/p) | N f3 raw c/p (merged c/p) | G f1 (merged c/p) | G f2 (raw c/p) | G f3 raw c/p (merged c/p)');
  out.push(...rows);
  out.push('');
  out.push('# cross-check vs published f=1 POST-MERGE (K1567/K1568/K1569, k=4..24): ' + x1 + '/' + x1n + ' match');
  out.push('# cross-check vs published f=2 RAW over L (K1573, k=4..28): ' + x2 + '/' + x2n + ' match');
  out.push('# Theorem F identity pattern_f(r) = pattern_1(r^f) (NPGL mod L, GSPLIT mod 2L): ' + idOK + ' OK, ' + idBad + ' FAIL (k=4..28)');
  out.push('# collapse_f3 <= collapse_f1 (raw, both sides): ' + monoOK + ' OK, ' + monoBad + ' FAIL');
  out.push('# cube-map criterion (3 !| lambda(M) => collapse and period equal): ' + critOK + ' OK, ' + critBad + ' FAIL');
  out.push('# f=2 GSPLIT honest-space (2L) period vs w95b over-L period: ' + f2perInfo + ' differences (info lines above)');
  out.push('');
  // gcd-reduction theorem: collapse_f = collapse_{gcd(f, lambda(M))} (raw, correct spaces)
  out.push('# gcd-reduction: collapse_f(k) = collapse_{gcd(f, lambda(M))}(k), raw, M = L (NPGL) / 2L (GSPLIT),');
  out.push('# machine check k=4..28, f=1..12');
  let gOK = 0, gBad = 0;
  for (let k = 4; k <= 28; k++) {
    const sD = splitD(k), nD = nsDK(k), L = lcmArr([...new Set([...sD, ...nD])]);
    const lamL = carmichael(L), lam2L = carmichael(2 * L);
    for (let f = 1; f <= 12; f++) {
      const gn = gcdSmall(f, lamL), gg = gcdSmall(f, lam2L);
      const cn = analyze(npglClasses(k, f).classes, L, (p) => flipN(k, sD, nD, p));
      const cgn = analyze(npglClasses(k, gn).classes, L, (p) => flipN(k, sD, nD, p));
      const cg = analyze(gsplitClasses(k, f).classes, 2 * L, (p) => flipG(k, sD, nD, p));
      const cgg = analyze(gsplitClasses(k, gg).classes, 2 * L, (p) => flipG(k, sD, nD, p));
      if (cn.rawCollapse === cgn.rawCollapse && cg.rawCollapse === cgg.rawCollapse) gOK++;
      else { gBad++; out.push('#   GCD MISMATCH k=' + k + ' f=' + f + ' N: ' + cn.rawCollapse + ' vs ' + cgn.rawCollapse + '  G: ' + cg.rawCollapse + ' vs ' + cgg.rawCollapse); }
    }
  }
  out.push('# gcd-reduction: ' + gOK + ' OK, ' + gBad + ' FAIL (300 k-f pairs, both sides)');
  out.push('');
  out.push('# f=3 live coordinates per k (theorem: all live; d=2 constant on the NPGL side only):');
  for (let k = 4; k <= 28; k++) {
    const sD = splitD(k), nD = nsDK(k);
    const liveN = [...sD.filter(d => d >= 3).map(d => 's' + d), ...nD.filter(d => d >= 3).map(d => 'n' + d)];
    const liveG = [...sD.map(d => 's' + d), ...nD.map(d => 'n' + d)];
    out.push('k=' + k + ' NPGL: ' + (liveN.join(',') || '(none)') + '  GSPLIT: ' + liveG.join(','));
  }
  return out.join('\n') + '\n';
}

// ---------------- symbolic forms (general f; per-pattern polynomials) ----------------
function symbolicForms(k, f, side) {
  const sD = splitD(k), nD = nsDK(k), L = lcmArr([...new Set([...sD, ...nD])]);
  const M = side === 'npgl' ? L : 2 * L;
  const q3mq = pmul(pmul([new Fr(-1n), FR1], [FR1, FR1]), [FR0, FR1]); // (q-1)(q+1)q
  const idTerm = binomPoly([FR1, FR1], k); // C(q+1, k)
  const results = new Map();
  for (const r of coprimeClasses(M)) {
    let num = idTerm.map(c => c);
    for (const d of sD) {
      const active = powmod(r, f, d) === 1;
      const epsPos = powmod(r, f, 2 * d) === 1;
      const E = d === 2 ? psmul([FR0, FR1, FR1], new Fr(1n, 2n)) : psmul([FR0, FR1, FR1], new Fr(phiBig(BigInt(d)), 2n));
      let fix = [];
      for (let t = 0; BigInt(t) * BigInt(d) <= BigInt(k); t++) {
        const rem = k - t * d;
        if (rem <= 2) {
          const c2 = binom(2n, BigInt(rem));
          const bp = binomPoly([new Fr(1n, BigInt(d)), new Fr(-1n, BigInt(d))], t);
          fix = padd(fix, psmul(bp, new Fr(c2)));
        }
      }
      const term = pmul(E, fix);
      const sgn = side === 'npgl' ? (active ? FR1 : FR0) : (active ? (epsPos ? FR1 : new Fr(-1n)) : FR0);
      num = padd(num, psmul(term, sgn));
    }
    for (const d of nD) {
      const active = powmod(r, f, d) === (d - 1) % d;
      const epsPos = powmod(r, f, 2 * d) === 2 * d - 1;
      const E = d === 2 ? psmul([FR0, new Fr(-1n), FR1], new Fr(1n, 2n)) : psmul([FR0, new Fr(-1n), FR1], new Fr(phiBig(BigInt(d)), 2n));
      let fix = [];
      if (k % d === 0) fix = binomPoly([new Fr(1n, BigInt(d)), new Fr(1n, BigInt(d))], k / d);
      const term = pmul(E, fix);
      const sgn = side === 'npgl' ? (active ? FR1 : FR0) : (active ? (epsPos ? FR1 : new Fr(-1n)) : FR0);
      num = padd(num, psmul(term, sgn));
    }
    const poly = pdiv(num, q3mq);
    const key = side === 'npgl' ? patternN(k, f, sD, nD, r) : patternG(k, f, sD, nD, r);
    const prev = results.get(key);
    if (prev) {
      if (prev.length !== poly.length || !prev.every((c, t) => c.eq(poly[t]))) throw new Error('symbolic: pattern representation violated k=' + k + ' f=' + f + ' side=' + side + ' pat=' + key);
    } else results.set(key, poly);
  }
  return results;
}

// ---------------- fit3: per-pattern fit at q = p^3 + verification ----------------
function lagrangeFit(xs, ys, deg) {
  const n = xs.length;
  if (n !== deg + 1) throw new Error('fit: need deg+1 points');
  let P = [];
  for (let i = 0; i < n; i++) {
    let num = [FR1], den = FR1;
    for (let j = 0; j < n; j++) if (j !== i) { num = pmul(num, [new Fr(-xs[j]), FR1]); den = den.mul(new Fr(xs[i] - xs[j])); }
    P = padd(P, psmul(num, ys[i].div(den)));
  }
  if (P.length > deg + 1) throw new Error('fit: degree too high');
  return ptrim(P);
}
function runFit3(kmin = 4, kmax = 28, PMAX = Number(process.argv[5] || 50000)) {
  const out = [];
  out.push('# w98 fit3: per-pattern rational polynomials in q = p^3, fit + full verification (k=' + kmin + '..' + kmax + ', p<' + PMAX + ')');
  out.push('# NPGL patterns keyed by p mod L; GSPLIT patterns keyed by p mod 2L (odd f needs the 2L space).');
  out.push('# For each k and each f=3 pattern: fit degree-(k-3) rational polynomial from the first k-2');
  out.push('# primes of that pattern, then verify EXACTLY on every other prime k<p<' + PMAX + ' with that pattern.');
  const primes = sievePrimes(PMAX);
  let totEval = 0, totFail = 0, totPat = 0;
  for (let k = kmin; k <= kmax; k++) {
    const sD = splitD(k), nD = nsDK(k), L = lcmArr([...new Set([...sD, ...nD])]);
    const groupsN = new Map(), groupsG = new Map();
    for (const p of primes) {
      if (p <= k) continue;
      const patN = patternN(k, 3, sD, nD, p % L);
      if (!groupsN.has(patN)) groupsN.set(patN, []);
      groupsN.get(patN).push(p);
      const patG = patternG(k, 3, sD, nD, p % (2 * L));
      if (!groupsG.has(patG)) groupsG.set(patG, []);
      groupsG.get(patG).push(p);
    }
    totPat += groupsN.size + groupsG.size;
    const fitsN = new Map(), fitsG = new Map();
    for (const [pat, ps] of groupsN) {
      const need = k - 2;
      if (ps.length < need) throw new Error('k=' + k + ' pattern ' + pat + ': not enough primes (' + ps.length + ')');
      const xs = ps.slice(0, need).map(p => BigInt(p) ** 3n);
      const ys = ps.slice(0, need).map(p => new Fr(engine(k, BigInt(p) ** 3n, p).N));
      fitsN.set(pat, lagrangeFit(xs, ys, k - 3));
    }
    for (const [pat, ps] of groupsG) {
      const need = k - 2;
      if (ps.length < need) throw new Error('k=' + k + ' GSPLIT pattern ' + pat + ': not enough primes (' + ps.length + ' < ' + need + ')');
      const xs = ps.slice(0, need).map(p => BigInt(p) ** 3n);
      const ys = ps.slice(0, need).map(p => new Fr(engine(k, BigInt(p) ** 3n, p).G));
      fitsG.set(pat, lagrangeFit(xs, ys, k - 3));
    }
    let ev = 0, fa = 0;
    for (const p of primes) {
      if (p <= k) continue;
      const q = BigInt(p) ** 3n;
      const e = engine(k, q, p);
      const pn = fitsN.get(patternN(k, 3, sD, nD, p % L));
      const pg = fitsG.get(patternG(k, 3, sD, nD, p % (2 * L)));
      if (!pn || !pg) throw new Error('k=' + k + ': unseen pattern at p=' + p);
      const vn = pevalFrInt(pn, q);
      const vg = pevalFrInt(pg, q);
      ev += 2;
      if (!vn.eq(new Fr(e.N)) || !vg.eq(new Fr(e.G))) { fa++; out.push('FAIL k=' + k + ' p=' + p); }
    }
    totEval += ev; totFail += fa;
    // Merge analysis (f-independent Merge Lemma): flip pairs at d=k give the same polynomial.
    function analyzeSide(fits, label, flipFn) {
      const keys = [...fits.keys()];
      const parent = new Map(keys.map(x => [x, x]));
      const find = x => { while (parent.get(x) !== x) { parent.set(x, parent.get(parent.get(x))); x = parent.get(x); } return x; };
      let mergePairs = 0;
      for (const P of keys) {
        const P2 = flipFn(P);
        if (P2 && fits.has(P2)) { const a = find(P), b = find(P2); if (a !== b) { parent.set(a, b); mergePairs++; } }
      }
      let unexpected = 0, expectedSeen = 0;
      for (let i = 0; i < keys.length; i++) for (let j = i + 1; j < keys.length; j++) {
        const a = fits.get(keys[i]), b = fits.get(keys[j]);
        const eq = a.length === b.length && a.every((c, t) => c.eq(b[t]));
        if (eq) {
          if (find(keys[i]) === find(keys[j])) expectedSeen++;
          else { unexpected++; out.push('UNEXPECTED EQUALITY ' + label + ' k=' + k + ' ' + keys[i] + ' == ' + keys[j]); }
        }
      }
      const distinct = new Set(keys.map(x => find(x))).size;
      let mergeBroken = 0;
      for (const P of keys) {
        const P2 = flipFn(P);
        if (P2 && fits.has(P2)) {
          const a = fits.get(P), b = fits.get(P2);
          if (!(a.length === b.length && a.every((c, t) => c.eq(b[t])))) mergeBroken++;
        }
      }
      return { patterns: keys.length, distinct, mergePairs, expectedSeen, unexpected, mergeBroken };
    }
    const an = analyzeSide(fitsN, 'NPGL', (p) => flipN(k, sD, nD, p));
    const ag = analyzeSide(fitsG, 'GSPLIT', (p) => flipG(k, sD, nD, p));
    out.push('k=' + k + ': patterns NPGL/GSPLIT=' + an.patterns + '/' + ag.patterns +
      ' distinct polys=' + an.distinct + '/' + ag.distinct +
      ' merges N(expected,observed,broken)=' + '(' + an.mergePairs + ',' + an.expectedSeen + ',' + an.mergeBroken + ')' +
      ' merges G(expected,observed,broken)=' + '(' + ag.mergePairs + ',' + ag.expectedSeen + ',' + ag.mergeBroken + ')' +
      ' evals=' + ev + ' fails=' + fa + ' unexpectedEqualities=' + (an.unexpected + ag.unexpected));
  }
  out.push('');
  out.push('# total: ' + totPat + ' pattern-polynomials fitted, ' + totEval + ' exact evaluations, ' + totFail + ' failures');
  out.push('# verification range: primes k<p<' + PMAX + ' at q=p^3 (fit uses first k-2 primes per pattern).');
  return out.join('\n') + '\n';
}

// ---------------- symbolic mode: f=3 closed forms + cross-checks ----------------
function runSymbolic() {
  const out = [];
  out.push('# w98 symbolic: f=3 per-pattern closed forms derived directly from the Burnside term');
  out.push('# construction (independent of the Lagrange fit), k=4..9, both sides.');
  out.push('# The construction itself verifies Theorem P at f=3 (same pattern => same polynomial, else throws).');
  out.push('# Also verifies f-universality of the polynomial map: every f=3 pattern string is an f=1 pattern');
  out.push('# string, and the polynomial for each string equals the f=1 construction polynomial.');
  let cross = 0, crossFail = 0, uniOK = 0, uniBad = 0;
  const primes = sievePrimes(2000);
  for (let k = 4; k <= 9; k++) {
    const sD = splitD(k), nD = nsDK(k), L = lcmArr([...new Set([...sD, ...nD])]);
    const sym3n = symbolicForms(k, 3, 'npgl'), sym3g = symbolicForms(k, 3, 'gsplit');
    const sym1n = symbolicForms(k, 1, 'npgl'), sym1g = symbolicForms(k, 1, 'gsplit');
    for (const [pat, poly] of sym3n) {
      const o = sym1n.get(pat);
      if (o && o.length === poly.length && o.every((c, t) => c.eq(poly[t]))) uniOK++;
      else { uniBad++; out.push('UNIVERSALITY FAIL k=' + k + ' npgl pat=' + pat); }
    }
    for (const [pat, poly] of sym3g) {
      const o = sym1g.get(pat);
      if (o && o.length === poly.length && o.every((c, t) => c.eq(poly[t]))) uniOK++;
      else { uniBad++; out.push('UNIVERSALITY FAIL k=' + k + ' gsplit pat=' + pat); }
    }
    for (const p of primes) {
      if (p <= k) continue;
      const q = p ** 3;
      const e = engine(k, q, p);
      const vn = pevalFrInt(sym3n.get(patternN(k, 3, sD, nD, p % L)), BigInt(q));
      const vg = pevalFrInt(sym3g.get(patternG(k, 3, sD, nD, p % (2 * L))), BigInt(q));
      cross += 2;
      if (!vn.eq(new Fr(e.N)) || !vg.eq(new Fr(e.G))) { crossFail++; out.push('SYMBOLIC FAIL k=' + k + ' p=' + p); }
    }
    out.push('k=' + k + ': f=3 patterns NPGL=' + sym3n.size + ' GSPLIT=' + sym3g.size + ' (degree ' + (k - 3) + ' in q)');
  }
  out.push('');
  out.push('# closed forms (f=3 patterns, polynomials in q), k=4..6:');
  for (let k = 4; k <= 6; k++) {
    const sD = splitD(k), nD = nsDK(k);
    const legendN = [];
    let i = 0;
    for (const d of sD) { if (d >= 3) { legendN.push('c' + i + '=A' + d); i++; } }
    for (const d of nD) { if (d >= 3) { legendN.push('c' + i + '=B' + d); i++; } }
    out.push('k=' + k + ' NPGL coordinates: ' + (legendN.join(', ') || '(all constant)'));
    for (const [pat, poly] of symbolicForms(k, 3, 'npgl')) out.push('  NPGL ' + pat + ': N = ' + pstr(poly));
    const legendG = [];
    let j = 0;
    for (const d of sD) { legendG.push('e' + j + '=es' + d); j++; }
    for (const d of nD) { legendG.push('e' + j + '=en' + d); j++; }
    out.push('k=' + k + ' GSPLIT coordinates: ' + legendG.join(', '));
    for (const [pat, poly] of symbolicForms(k, 3, 'gsplit')) out.push('  GSPLIT ' + pat + ': G = ' + pstr(poly));
  }
  out.push('');
  out.push('# symbolic-vs-engine cross-checks: ' + cross + ' evaluations, ' + crossFail + ' failures (primes k<p<2000 at q=p^3)');
  out.push('# f-universality (f=3 pattern polynomial === f=1 construction polynomial): ' + uniOK + ' OK, ' + uniBad + ' FAIL');
  let agree = 0, disagree = 0;
  const primesX = sievePrimes(3000);
  for (let k = 4; k <= 9; k++) {
    const sD = splitD(k), nD = nsDK(k), L = lcmArr([...new Set([...sD, ...nD])]);
    for (const side of ['npgl', 'gsplit']) {
      const sym = symbolicForms(k, 3, side);
      const groups = new Map();
      for (const p of primesX) {
        if (p <= k) continue;
        const key = side === 'npgl' ? patternN(k, 3, sD, nD, p % L) : patternG(k, 3, sD, nD, p % (2 * L));
        if (!groups.has(key)) groups.set(key, []);
        groups.get(key).push(p);
      }
      for (const [key, ps] of groups) {
        const need = k - 2;
        const xs = ps.slice(0, need).map(p => BigInt(p) ** 3n);
        const ys = ps.slice(0, need).map(p => new Fr(side === 'npgl' ? engine(k, p ** 3, p).N : engine(k, p ** 3, p).G));
        const fitP = lagrangeFit(xs, ys, k - 3);
        const symP = sym.get(key);
        const eq = symP && fitP.length === symP.length && fitP.every((c, t) => c.eq(symP[t]));
        if (eq) agree++; else { disagree++; out.push('DISAGREE k=' + k + ' ' + side + ' ' + key); }
      }
    }
  }
  out.push('# symbolic-vs-fit polynomial identity (two independent derivations): ' + agree + ' agree, ' + disagree + ' disagree');
  return out.join('\n') + '\n';
}

// ---------------- universality: Theorem F engine check across f ----------------
function runUniversality() {
  const out = [];
  out.push('# w98 universality: Theorem F engine check. For k=4..12, f=1..6, primes k<p<400:');
  out.push('#   engine(k, p^f, p) must equal the f=1 symbolic form of the f=1 pattern of the residue');
  out.push('#   p^f mod M (M = L for NPGL, 2L for GSPLIT), evaluated at q = p^f. This verifies that');
  out.push('#   the f=1 quasipolynomial table determines ALL prime-power values N(k, p^f), G(k, p^f).');
  let ok = 0, bad = 0;
  const primes = sievePrimes(400);
  for (let k = 4; k <= 12; k++) {
    const sD = splitD(k), nD = nsDK(k), L = lcmArr([...new Set([...sD, ...nD])]);
    const sym1n = symbolicForms(k, 1, 'npgl'), sym1g = symbolicForms(k, 1, 'gsplit');
    let kok = 0, kbad = 0;
    for (let f = 1; f <= 6; f++) {
      for (const p of primes) {
        if (p <= k) continue;
        const qB = BigInt(p) ** BigInt(f);
        if (qB > (1n << 53n)) continue;
        const q = Number(qB);
        const e = engine(k, q, p);
        const patN = patternN(k, 1, sD, nD, powmod(p, f, L));
        const patG = patternG(k, 1, sD, nD, powmod(p, f, 2 * L));
        const vn = pevalFrInt(sym1n.get(patN), qB);
        const vg = pevalFrInt(sym1g.get(patG), qB);
        if (vn.eq(new Fr(e.N)) && vg.eq(new Fr(e.G))) { ok++; kok++; }
        else { bad++; kbad++; if (kbad < 4) out.push('UNIV FAIL k=' + k + ' f=' + f + ' p=' + p); }
      }
    }
    out.push('k=' + k + ': ' + kok + ' OK, ' + kbad + ' FAIL');
  }
  out.push('# total: ' + ok + ' OK, ' + bad + ' FAIL');
  return out.join('\n') + '\n';
}

// ---------------- census3: brute-force orbit counting over GF(p^3) ----------------
function makeGF3(p, c, e) { // x^3 + c x + e irreducible over F_p
  for (let x = 0; x < p; x++) { const v = ((x * x * x + c * x + e) % p + p) % p; if (v === 0) throw new Error('x^3+' + c + 'x+' + e + ' reducible mod ' + p); }
  const N = p * p * p;
  const mul = (i, j) => {
    const a0 = i % p, a1 = ((i / p) | 0) % p, a2 = (i / (p * p)) | 0;
    const b0 = j % p, b1 = ((j / p) | 0) % p, b2 = (j / (p * p)) | 0;
    const c0 = a0 * b0;
    const c1 = a0 * b1 + a1 * b0;
    const c2 = a0 * b2 + a1 * b1 + a2 * b0;
    const c3 = a1 * b2 + a2 * b1;
    const c4 = a2 * b2;
    const r0 = ((c0 - e * c3) % p + p) % p;
    const r1 = ((c1 - c * c3 - e * c4) % p + p) % p;
    const r2 = ((c2 - c * c4) % p + p) % p;
    return r0 + p * r1 + p * p * r2;
  };
  const add = (i, j) => {
    const a0 = i % p, a1 = ((i / p) | 0) % p, a2 = (i / (p * p)) | 0;
    const b0 = j % p, b1 = ((j / p) | 0) % p, b2 = (j / (p * p)) | 0;
    return ((a0 + b0) % p) + p * ((a1 + b1) % p) + p * p * ((a2 + b2) % p);
  };
  const neg = i => ((p - (i % p)) % p) + p * ((p - ((i / p) | 0)) % p) + p * p * ((p - ((i / (p * p)) | 0)) % p);
  const inv = i => {
    let r = 1, b = i, ex = N - 2;
    while (ex > 0) { if (ex & 1) r = mul(r, b); b = mul(b, b); ex >>= 1; }
    if (mul(i, r) !== 1) throw new Error('inv failed');
    return r;
  };
  const order = N - 1;
  const facs = primeFactors(BigInt(order)).map(Number);
  let g = null;
  for (let cand = 2; cand < N && !g; cand++) {
    if (cand % p === 0) continue;
    let ok = true;
    for (const fq of facs) {
      let acc = 1, r = cand, ex = order / fq;
      while (ex) { if (ex & 1) acc = mul(acc, r); r = mul(r, r); ex >>= 1; }
      if (acc === 1) { ok = false; break; }
    }
    if (ok) g = cand;
  }
  if (g === null) throw new Error('no generator');
  let acc = 1, cnt = 0; do { acc = mul(acc, g); cnt++; } while (acc !== 1);
  if (cnt !== order) throw new Error('generator order wrong');
  return { p, c, e, N, mul, add, neg, inv, g };
}
function tNorm(t, gf) {
  for (const v of t) if (v !== 0) { const iv = gf.inv(v); return t.map(x => gf.mul(x, iv)); }
  throw new Error('zero matrix');
}
function tCompose(a, b, gf) {
  const r = [
    gf.add(gf.mul(a[0], b[0]), gf.mul(a[1], b[2])),
    gf.add(gf.mul(a[0], b[1]), gf.mul(a[1], b[3])),
    gf.add(gf.mul(a[2], b[0]), gf.mul(a[3], b[2])),
    gf.add(gf.mul(a[2], b[1]), gf.mul(a[3], b[3])),
  ];
  return tNorm(r, gf);
}
function tApply(t, z, gf) {
  const [A, B, C, D] = t;
  if (z === gf.N) return C === 0 ? gf.N : gf.mul(A, gf.inv(C));
  const den = gf.add(gf.mul(C, z), D);
  if (den === 0) return gf.N;
  return gf.mul(gf.add(gf.mul(A, z), B), gf.inv(den));
}
function groupOrder(gens, gf) {
  const id = [1, 0, 0, 1];
  const seen = new Set([id.join(',')]);
  const st = [id];
  while (st.length) {
    const t = st.pop();
    for (const g of gens) { const c = tCompose(g, t, gf); const k = c.join(','); if (!seen.has(k)) { seen.add(k); st.push(c); } }
  }
  return seen.size;
}
function permOf(t, npts, gf) {
  const perm = new Int32Array(npts);
  for (let z = 0; z < npts; z++) perm[z] = tApply(t, z, gf);
  return perm;
}
function binomNum(n, k) { if (k < 0 || k > n) return 0; let r = 1; for (let i = 0; i < k; i++) r = r * (n - i) / (i + 1); return r; }
function colexRankTable(npts, k) {
  const t = [];
  for (let i = 0; i <= npts; i++) { t.push(new Float64Array(k + 1)); for (let j = 0; j <= Math.min(i, k); j++) t[i][j] = binomNum(i, j); }
  return t;
}
function censusCase3(p, c, e, ks) {
  const out = [];
  const gf = makeGF3(p, c, e);
  const q = p * p * p;
  const g = gf.g, g2 = gf.mul(g, g);
  const pglGens = [[1, 1, 0, 1], [g, 0, 0, 1], [0, 1, 1, 0]].map(t => tNorm(t, gf));
  const pslGens = [[1, 1, 0, 1], [g2, 0, 0, 1], [0, gf.neg(1), 1, 0]].map(t => tNorm(t, gf));
  const ordPGL = groupOrder(pglGens, gf);
  const ordPSL = groupOrder(pslGens, gf);
  const expPGL = q * q * q - q, expPSL = q * (q * q - 1) / 2;
  out.push('q=' + q + ' (GF(' + p + '^3), x^3+' + c + 'x+' + e + '): |PGL| BFS=' + ordPGL + ' expected=' + expPGL + ' ' + (ordPGL === expPGL ? 'OK' : 'FAIL'));
  out.push('q=' + q + ': |PSL| BFS=' + ordPSL + ' expected=' + expPSL + ' ' + (ordPSL === expPSL ? 'OK' : 'FAIL'));
  if (ordPGL !== expPGL || ordPSL !== expPSL) { out.push('ABORT: generator sets wrong'); return out.join('\n') + '\n'; }
  const npts = q + 1;
  const pglPerms = pglGens.map(t => permOf(t, npts, gf));
  const pslPerms = pslGens.map(t => permOf(t, npts, gf));
  let pass = 0, fail = 0;
  for (const k of ks) {
    let orbitsPGL = 0, orbitsPSL = 0;
    if (k === 4) {
      const total = binomNum(npts, 4);
      const bt = colexRankTable(npts, 4);
      const rank = (s) => bt[s[0]][1] + bt[s[1]][2] + bt[s[2]][3] + bt[s[3]][4];
      const count = (perms) => {
        const visited = new Uint8Array(total);
        let orbits = 0;
        const stack = [];
        for (let a = 0; a < npts - 3; a++) for (let b = a + 1; b < npts - 2; b++) for (let c = b + 1; c < npts - 1; c++) for (let d = c + 1; d < npts; d++) {
          const sub = [a, b, c, d];
          const rk = rank(sub);
          if (visited[rk]) continue;
          orbits++;
          visited[rk] = 1;
          stack.push(sub);
          while (stack.length) {
            const s = stack.pop();
            for (const perm of perms) {
              const img = [perm[s[0]], perm[s[1]], perm[s[2]], perm[s[3]]].sort((x, y) => x - y);
              const irk = rank(img);
              if (!visited[irk]) { visited[irk] = 1; stack.push(img); }
            }
          }
        }
        return orbits;
      };
      orbitsPGL = count(pglPerms);
      orbitsPSL = count(pslPerms);
    } else {
      const count = (perms) => {
        const seen = new Set();
        let orbits = 0;
        const st = [];
        const idx = Array.from({ length: k }, (_, i) => i);
        outer: while (true) {
          const key = idx.reduce((a, b) => a * npts + b, 0);
          if (!seen.has(key)) {
            orbits++;
            seen.add(key);
            st.push(idx.slice());
            while (st.length) {
              const s = st.pop();
              for (const perm of perms) {
                const img = s.map(z => perm[z]).sort((x, y) => x - y);
                const ik = img.reduce((a, b) => a * npts + b, 0);
                if (!seen.has(ik)) { seen.add(ik); st.push(img); }
              }
            }
          }
          let i = k - 1;
          while (i >= 0 && idx[i] === npts - k + i) i--;
          if (i < 0) break outer;
          idx[i]++;
          for (let j = i + 1; j < k; j++) idx[j] = idx[j - 1] + 1;
        }
        return orbits;
      };
      orbitsPGL = count(pglPerms);
      orbitsPSL = count(pslPerms);
    }
    const eng = engine(k, q, p);
    const ok = eng.N === BigInt(orbitsPGL) && eng.NPSL === BigInt(orbitsPSL) && BigInt(orbitsPSL - orbitsPGL) === eng.G;
    if (ok) pass++; else fail++;
    out.push('q=' + q + ' k=' + k + ': census N_PGL=' + orbitsPGL + ' N_PSL=' + orbitsPSL + ' (G=' + (orbitsPSL - orbitsPGL) + ')  engine N=' + eng.N + ' NPSL=' + eng.NPSL + ' G=' + eng.G + '  ' + (ok ? 'OK' : 'FAIL'));
  }
  out.push('census q=' + q + ': ' + pass + ' OK, ' + fail + ' FAIL');
  return out.join('\n') + '\n';
}
function runCensus3() {
  const parts = [];
  parts.push('# w98 census3: independent brute-force orbit counting vs engine over GF(p^3)\n');
  parts.push(censusCase3(3, 2, 1, [4, 5, 6]));
  parts.push(censusCase3(5, 1, 1, [4]));
  return parts.join('');
}

// ================================ w99 additions ================================
// w99 = w98 (all modes kept) + two new modes:
//   patterns29: engine-free pattern-space collapse/period computation k=25..36
//               (f=1 anchor cross-check vs K1570/K1571/K1572, k=36 modulus audit
//               of the K1572 deferral claim, f=3 out-of-sample prediction k=29..36)
//   fit29:      per-pattern rational polynomial fits at q=p (f=1) and q=p^3 (f=3),
//               k=29..36, full-prime-sweep exact verification + f-universality +
//               injectivity + merge analysis (machine verification of the patterns29 predictions)

// ---------------- published f=1 anchors k=25..35 (K1570/K1571/K1572) ----------------
// POST-MERGE [NPGL collapse, NPGL period, GSPLIT collapse, GSPLIT period]
const F1PUB29 = {
  25: [60, 13800, 80, 27600], 26: [54, 7800, 72, 15600], 27: [36, 8775, 72, 35100], 28: [48, 9828, 96, 19656],
  29: [32, 21924, 48, 43848], 30: [48, 12180, 72, 24360], 31: [16, 13485, 32, 53940], 32: [64, 14880, 80, 29760],
  33: [60, 32736, 72, 65472], 34: [60, 17952, 72, 35904], 35: [72, 19635, 144, 78540],
};
function v2small(n) { let c = 0; while (n % 2 === 0) { n /= 2; c++; } return c; }

function runPatterns29() {
  const out = [];
  out.push('# w99 patterns29: pure pattern-space collapse/period computation (NO engine), k=25..36.');
  out.push('# Spaces and conventions per w98/K1574: NPGL over coprime classes mod L, GSPLIT over mod 2L;');
  out.push('# published f=1 collapse numbers are POST-MERGE.');
  out.push('# (a) f=1 anchor: k=25..35 vs K1570 (25..28) / K1571 (29..32) / K1572 (33..35), 44 values;');
  out.push('# (b) k=36 modulus audit of the K1572 deferral claim (L=235620, 92160 classes) + new f=1 row;');
  out.push('# (c) f=3 rows k=29..36: OUT-OF-SAMPLE PREDICTION for q=p^3, independently verified by fit29.');
  out.push('');
  // ---- (b) k=36 modulus audit ----
  {
    const k = 36;
    const sD = splitD(k), nD = nsDK(k), L = lcmArr([...new Set([...sD, ...nD])]);
    const adm = (d) => { for (let t = 1; t * d <= k; t++) { const b = k - t * d; if (b >= 0 && b <= 2) return true; } return false; };
    out.push('# k=36 modulus audit: splitD(36)=' + JSON.stringify(sD) + '  nsD(36)=' + JSON.stringify(nD));
    out.push('#   honest L(36) = ' + L + ' = 2^2*3^2*5*7*17   phi(L)=' + phiBig(BigInt(L)) + '  phi(2L)=' + phiBig(BigInt(2 * L)) + '  v2(L)=' + v2small(L));
    out.push('#   K1572 deferral claim: L=235620 = 11*L(36), coprime classes 92160 = phi(2*235620).');
    out.push('#   The factor 11 can only enter through d=11 or d=33; admissible (k - t*d in {0,1,2})?');
    out.push('#     d=33: ' + adm(33) + '  (36-33=3, 2*33>k)      d=11: ' + adm(11) + '  (36-3*11=3, 4*11>k)');
    out.push('#   -> both inadmissible (off-by-one: k-3 and (k-3)/3 leaked into the modulus), so the honest');
    out.push('#      GSPLIT space has phi(2L)=' + phiBig(BigInt(2 * L)) + ' classes, 10x smaller than claimed. The deferral');
    out.push('#      was based on an inflated modulus; k=36 is computed below.');
    out.push('');
  }
  // ---- main table ----
  const rows = [];
  let ancOK = 0, ancN = 0, idOK = 0, idBad = 0, monoOK = 0, monoBad = 0, critOK = 0, critBad = 0, critN = 0;
  for (let k = 25; k <= 36; k++) {
    const sD = splitD(k), nD = nsDK(k), L = lcmArr([...new Set([...sD, ...nD])]);
    const aN1 = analyze(npglClasses(k, 1).classes, L, (p) => flipN(k, sD, nD, p));
    const aG1 = analyze(gsplitClasses(k, 1).classes, 2 * L, (p) => flipG(k, sD, nD, p));
    const aN3 = analyze(npglClasses(k, 3).classes, L, (p) => flipN(k, sD, nD, p));
    const aG3 = analyze(gsplitClasses(k, 3).classes, 2 * L, (p) => flipG(k, sD, nD, p));
    // (a) f=1 anchor vs published
    const pub = F1PUB29[k];
    if (pub) {
      ancN++;
      const ok = aN1.mergedCollapse === pub[0] && aN1.mergedPeriod === pub[1] && aG1.mergedCollapse === pub[2] && aG1.mergedPeriod === pub[3];
      if (ok) ancOK++;
      else out.push('# F1 ANCHOR MISMATCH k=' + k + ' computed ' + [aN1.mergedCollapse, aN1.mergedPeriod, aG1.mergedCollapse, aG1.mergedPeriod].join('/') + ' published ' + pub.join('/'));
    }
    // Theorem F identity on the full coprime class set: pattern_3(r) = pattern_1(r^3)
    let idok = true;
    for (const c of npglClasses(k, 3).classes) { if (patternN(k, 1, sD, nD, powmod(c.r, 3, L)) !== c.pat) { idok = false; break; } }
    if (idok) for (const c of gsplitClasses(k, 3).classes) { if (patternG(k, 1, sD, nD, powmod(c.r, 3, 2 * L)) !== c.pat) { idok = false; break; } }
    if (idok) idOK++; else { idBad++; out.push('# THEOREM F IDENTITY FAIL k=' + k); }
    // monotonicity: collapse_f3 <= collapse_f1 (raw, both sides)
    if (aN3.rawCollapse <= aN1.rawCollapse && aG3.rawCollapse <= aG1.rawCollapse) monoOK++; else { monoBad++; out.push('# MONOTONICITY FAIL k=' + k); }
    // cube criterion: 3 !| lambda(M) on both sides => f=3 row equals f=1 row exactly
    const lamL = carmichael(L), lam2L = carmichael(2 * L);
    if (lamL % 3 !== 0 && lam2L % 3 !== 0) {
      critN++;
      if (aN3.rawCollapse === aN1.rawCollapse && aN3.rawPeriod === aN1.rawPeriod && aG3.rawCollapse === aG1.rawCollapse && aG3.rawPeriod === aG1.rawPeriod) critOK++;
      else { critBad++; out.push('# CUBE CRITERION VIOLATION k=' + k + ' (3 !| lambda(L)=' + lamL + ', lambda(2L)=' + lam2L + ')'); }
    }
    // f=1 fiber stats (residue classes per raw pattern; informs fit29 prime demand)
    const fibN = new Map(), fibG = new Map();
    for (const c of npglClasses(k, 1).classes) fibN.set(c.pat, (fibN.get(c.pat) || 0) + 1);
    for (const c of gsplitClasses(k, 1).classes) fibG.set(c.pat, (fibG.get(c.pat) || 0) + 1);
    const minFibN = Math.min(...fibN.values()), minFibG = Math.min(...fibG.values());
    if (k === 36) {
      out.push('# k=36 f=1 NEW row (not previously published; K1572 deferred k=36 on the inflated modulus):');
      out.push('#   NPGL  raw ' + aN1.rawCollapse + '/' + aN1.rawPeriod + '  merged ' + aN1.mergedCollapse + '/' + aN1.mergedPeriod +
        '   GSPLIT  raw ' + aG1.rawCollapse + '/' + aG1.rawPeriod + '  merged ' + aG1.mergedCollapse + '/' + aG1.mergedPeriod +
        '   (v2(L)=' + v2small(L) + ' => no parity halving; flip partners absent so raw = merged)');
    }
    rows.push([k, 'L=' + L, 'v2(L)=' + v2small(L),
      'N f1 raw ' + aN1.rawCollapse + '/' + aN1.rawPeriod + ' merged ' + aN1.mergedCollapse + '/' + aN1.mergedPeriod,
      'G f1 raw ' + aG1.rawCollapse + '/' + aG1.rawPeriod + ' merged ' + aG1.mergedCollapse + '/' + aG1.mergedPeriod,
      'N f3 raw ' + aN3.rawCollapse + '/' + aN3.rawPeriod + ' merged ' + aN3.mergedCollapse + '/' + aN3.mergedPeriod,
      'G f3 raw ' + aG3.rawCollapse + '/' + aG3.rawPeriod + ' merged ' + aG3.mergedCollapse + '/' + aG3.mergedPeriod,
      'minfiber ' + minFibN + '/' + minFibG].join(' | '));
  }
  out.push('k | L | v2(L) | N f1 raw c/p merged c/p | G f1 raw c/p merged c/p | N f3 raw c/p merged c/p | G f3 raw c/p merged c/p | minfiber N/G');
  out.push(...rows);
  out.push('');
  // ---- (c) f=3 prediction table k=29..36 (out-of-sample, verified by fit29) ----
  out.push('# f=3 (q=p^3) prediction table k=29..36 (raw -> merged collapse; periods are merged-space):');
  for (let k = 29; k <= 36; k++) {
    const sD = splitD(k), nD = nsDK(k), L = lcmArr([...new Set([...sD, ...nD])]);
    const aN3 = analyze(npglClasses(k, 3).classes, L, (p) => flipN(k, sD, nD, p));
    const aG3 = analyze(gsplitClasses(k, 3).classes, 2 * L, (p) => flipG(k, sD, nD, p));
    const aN1 = analyze(npglClasses(k, 1).classes, L, (p) => flipN(k, sD, nD, p));
    const aG1 = analyze(gsplitClasses(k, 1).classes, 2 * L, (p) => flipG(k, sD, nD, p));
    const eq = (aN3.mergedCollapse === aN1.mergedCollapse && aG3.mergedCollapse === aG1.mergedCollapse) ? ' (= f=1)' : '';
    out.push('k=' + k + ': NPGL ' + aN3.rawCollapse + '->' + aN3.mergedCollapse + ' / ' + aN3.mergedPeriod +
      '   GSPLIT ' + aG3.rawCollapse + '->' + aG3.mergedCollapse + ' / ' + aG3.mergedPeriod + eq);
  }
  out.push('');
  out.push('# f=1 anchor cross-check vs published (K1570/K1571/K1572, k=25..35, 44 values): ' + ancOK + '/' + ancN + ' k-rows match');
  out.push('# Theorem F identity pattern_3(r) = pattern_1(r^3) over full coprime classes (k=25..36): ' + idOK + ' OK, ' + idBad + ' FAIL');
  out.push('# monotonicity collapse_f3 <= collapse_f1 (raw, both sides, k=25..36): ' + monoOK + ' OK, ' + monoBad + ' FAIL');
  out.push('# cube criterion (3 !| lambda(L) and 3 !| lambda(2L) => f=3 row = f=1 row, k=25..36): ' + critOK + '/' + critN + ' OK');
  out.push('');
  // ---- gcd reduction f=1..6, k=29..36 ----
  out.push('# gcd-reduction: collapse_f(k) = collapse_{gcd(f, lambda(M))}(k), raw, M = L (NPGL) / 2L (GSPLIT), k=29..36, f=1..6');
  let gOK = 0, gBad = 0;
  for (let k = 29; k <= 36; k++) {
    const sD = splitD(k), nD = nsDK(k), L = lcmArr([...new Set([...sD, ...nD])]);
    const lamL = carmichael(L), lam2L = carmichael(2 * L);
    for (let f = 1; f <= 6; f++) {
      const gn = gcdSmall(f, lamL), gg = gcdSmall(f, lam2L);
      const cn = analyze(npglClasses(k, f).classes, L, (p) => flipN(k, sD, nD, p)).rawCollapse;
      const cgn = analyze(npglClasses(k, gn).classes, L, (p) => flipN(k, sD, nD, p)).rawCollapse;
      const cg = analyze(gsplitClasses(k, f).classes, 2 * L, (p) => flipG(k, sD, nD, p)).rawCollapse;
      const cgg = analyze(gsplitClasses(k, gg).classes, 2 * L, (p) => flipG(k, sD, nD, p)).rawCollapse;
      if (cn === cgn && cg === cgg) gOK++;
      else { gBad++; out.push('#   GCD MISMATCH k=' + k + ' f=' + f + '  N: ' + cn + ' vs ' + cgn + '  G: ' + cg + ' vs ' + cgg); }
    }
  }
  out.push('# gcd-reduction: ' + gOK + ' OK, ' + gBad + ' FAIL (48 k-f pairs, both sides)');
  return out.join('\n') + '\n';
}

// ---------------- fit29: per-pattern fits at q=p and q=p^3, k=29..36 ----------------
function fastify(fit) {
  // common denominator D + integer coefficients: exact, ~130x faster than Fr Horner
  let D = 1n;
  for (const c of fit) { const g = gcdB(D, c.d); D = D / g * c.d; }
  return { D, cs: fit.map(c => c.n * (D / c.d)) };
}
function gcdB(a, b) { while (b) { const t = a % b; a = b; b = t; } return a; }
function fastEvalNum(f, q) { let acc = 0n; for (let i = f.cs.length - 1; i >= 0; i--) acc = acc * q + f.cs[i]; return acc; } // value = fastEvalNum / f.D
function fitSide(k, groups, qOf, side, PMAX) {
  // groups: Map pat -> primes[]; qOf: p -> BigInt q; side: 'N' | 'G'
  const fits = new Map();
  const need = k - 2;
  for (const [pat, ps] of groups) {
    if (ps.length < need) throw new Error('k=' + k + ' ' + side + ' pattern ' + pat + ': only ' + ps.length + ' primes < ' + PMAX + ' (need ' + need + ')');
    const xs = ps.slice(0, need).map(qOf);
    const ys = ps.slice(0, need).map(p => new Fr(side === 'N' ? engine(k, qOf(p), p).N : engine(k, qOf(p), p).G));
    fits.set(pat, lagrangeFit(xs, ys, k - 3));
  }
  return fits;
}
function polyEq(a, b) { return a.length === b.length && a.every((c, i) => c.eq(b[i])); }
function mergeStats(k, sD, nD, fits, label, out) {
  const keys = [...fits.keys()];
  const parent = new Map(keys.map(x => [x, x]));
  const find = x => { while (parent.get(x) !== x) { parent.set(x, parent.get(parent.get(x))); x = parent.get(x); } return x; };
  const flipFn = label === 'NPGL' ? (p) => flipN(k, sD, nD, p) : (p) => flipG(k, sD, nD, p);
  let mergePairs = 0;
  for (const P of keys) { const P2 = flipFn(P); if (P2 && fits.has(P2)) { const a = find(P), b = find(P2); if (a !== b) { parent.set(a, b); mergePairs++; } } }
  let unexpected = 0, expectedSeen = 0;
  for (let i = 0; i < keys.length; i++) for (let j = i + 1; j < keys.length; j++) {
    if (polyEq(fits.get(keys[i]), fits.get(keys[j]))) {
      if (find(keys[i]) === find(keys[j])) expectedSeen++; else { unexpected++; out.push('UNEXPECTED EQUALITY ' + label + ' k=' + k + ' ' + keys[i] + ' == ' + keys[j]); }
    }
  }
  let broken = 0;
  for (const P of keys) { const P2 = flipFn(P); if (P2 && fits.has(P2) && !polyEq(fits.get(P), fits.get(P2))) broken++; }
  const distinct = new Set(keys.map(x => find(x))).size;
  return { patterns: keys.length, distinct, mergePairs, expectedSeen, unexpected, broken };
}
function runFit29(kmin = 29, kmax = 36, PMAX0 = Number(process.argv[5] || 4000000)) {
  const out = [];
  out.push('# w99 fit29: per-pattern rational polynomial fits at q=p (f=1) and q=p^3 (f=3), k=' + kmin + '..' + kmax + '.');
  out.push('# For each k: (a) fit degree-(k-3) polynomial per pattern from the first k-2 primes of the');
  out.push('# pattern and verify EXACTLY on every prime k<p<PMAX (both N and G, both f);');
  out.push('# (b) f-universality: the f=3 pattern polynomial must equal the f=1 table polynomial of');
  out.push('# the SAME pattern string (the K1574 claim "f=1 table read at residue p^3 mod M"), checked');
  out.push('# coefficient-wise for every f=3 pattern;');
  out.push('# (c) injectivity: distinct polynomial count (post-merge) must equal the patterns29 merged');
  out.push('# collapse; (d) merge: expected flip pairs = observed equalities, broken 0, unexpected 0.');
  out.push('# Evaluation is exact integer Horner over a common denominator (fastify), equivalent to');
  out.push('# rational Horner (verified in-session: same values, ~130x faster).');
  let totEval = 0, totFail = 0, uniOK = 0, uniBad = 0;
  for (let k = kmin; k <= kmax; k++) {
    const sD = splitD(k), nD = nsDK(k), L = lcmArr([...new Set([...sD, ...nD])]);
    let PMAX = PMAX0, primes, groupsN1, groupsG1, groupsN3, groupsG3;
    // adaptive escalation until every pattern has k-2 primes
    for (;;) {
      primes = sievePrimes(PMAX).filter(p => p > k);
      groupsN1 = new Map(); groupsG1 = new Map(); groupsN3 = new Map(); groupsG3 = new Map();
      let idBad2 = 0;
      for (const p of primes) {
        const r = p % L, r2 = p % (2 * L);
        const k1 = patternN(k, 1, sD, nD, r); if (!groupsN1.has(k1)) groupsN1.set(k1, []); groupsN1.get(k1).push(p);
        const g1 = patternG(k, 1, sD, nD, r2); if (!groupsG1.has(g1)) groupsG1.set(g1, []); groupsG1.get(g1).push(p);
        const c3 = powmod(p, 3, L), c32 = powmod(p, 3, 2 * L);
        const k3 = patternN(k, 1, sD, nD, c3); if (!groupsN3.has(k3)) groupsN3.set(k3, []); groupsN3.get(k3).push(p);
        const g3 = patternG(k, 1, sD, nD, c32); if (!groupsG3.has(g3)) groupsG3.set(g3, []); groupsG3.get(g3).push(p);
        // Theorem F identity on live primes (f=3 pattern of p == f=1 pattern of p^3)
        if (patternN(k, 3, sD, nD, r) !== k3 || patternG(k, 3, sD, nD, r2) !== g3) idBad2++;
      }
      if (idBad2 > 0) throw new Error('k=' + k + ': Theorem F identity failed on ' + idBad2 + ' primes');
      const need = k - 2;
      const short = (g) => { for (const ps of g.values()) if (ps.length < need) return true; return false; };
      if (!short(groupsN1) && !short(groupsG1) && !short(groupsN3) && !short(groupsG3)) break;
      if (PMAX >= 16000000) throw new Error('k=' + k + ': PMAX cap exhausted');
      out.push('# k=' + k + ': rare pattern short of ' + need + ' fit primes at PMAX=' + PMAX + ', escalating');
      PMAX *= 2;
    }
    const q1 = (p) => BigInt(p), q3 = (p) => BigInt(p) ** 3n;
    const fit1N = fitSide(k, groupsN1, q1, 'N', PMAX), fit1G = fitSide(k, groupsG1, q1, 'G', PMAX);
    const fit3N = fitSide(k, groupsN3, q3, 'N', PMAX), fit3G = fitSide(k, groupsG3, q3, 'G', PMAX);
    // fastify all fits once (integer coefficients over common denominator; exactness preserved)
    const F1N = new Map([...fit1N].map(([t, f]) => [t, fastify(f)])), F1G = new Map([...fit1G].map(([t, f]) => [t, fastify(f)]));
    const F3N = new Map([...fit3N].map(([t, f]) => [t, fastify(f)])), F3G = new Map([...fit3G].map(([t, f]) => [t, fastify(f)]));
    // full verification sweep (integer exact evaluation; value = num/D, compare num === D*engine)
    let ev = 0, fa = 0;
    for (const p of primes) {
      const q1v = BigInt(p), q3v = BigInt(p) ** 3n;
      const e1 = engine(k, q1v, p), e3 = engine(k, q3v, p);
      const f1n = F1N.get(patternN(k, 1, sD, nD, p % L));
      const f1g = F1G.get(patternG(k, 1, sD, nD, p % (2 * L)));
      const f3n = F3N.get(patternN(k, 1, sD, nD, powmod(p, 3, L)));
      const f3g = F3G.get(patternG(k, 1, sD, nD, powmod(p, 3, 2 * L)));
      if (!f1n || !f1g || !f3n || !f3g) throw new Error('k=' + k + ' unseen pattern at p=' + p);
      ev += 4;
      if (fastEvalNum(f1n, q1v) !== f1n.D * e1.N || fastEvalNum(f1g, q1v) !== f1g.D * e1.G ||
          fastEvalNum(f3n, q3v) !== f3n.D * e3.N || fastEvalNum(f3g, q3v) !== f3g.D * e3.G) { fa++; out.push('FAIL k=' + k + ' p=' + p); }
    }
    totEval += ev; totFail += fa;
    // f-universality: fit3[pat] === fit1[pat] for every f=3 pattern
    let uok = 0, ubad = 0;
    for (const [pat, poly] of fit3N) { const o = fit1N.get(pat); if (o && polyEq(o, poly)) uok++; else { ubad++; out.push('UNIVERSALITY FAIL k=' + k + ' N pat=' + pat); } }
    for (const [pat, poly] of fit3G) { const o = fit1G.get(pat); if (o && polyEq(o, poly)) uok++; else { ubad++; out.push('UNIVERSALITY FAIL k=' + k + ' G pat=' + pat); } }
    uniOK += uok; uniBad += ubad;
    // merge/injectivity analysis
    const m1n = mergeStats(k, sD, nD, fit1N, 'NPGL', out), m1g = mergeStats(k, sD, nD, fit1G, 'GSPLIT', out);
    const m3n = mergeStats(k, sD, nD, fit3N, 'NPGL', out), m3g = mergeStats(k, sD, nD, fit3G, 'GSPLIT', out);
    out.push('k=' + k + ' PMAX=' + PMAX + ' primes=' + primes.length +
      ' | f1 patterns N/G=' + m1n.patterns + '/' + m1g.patterns + ' distinct=' + m1n.distinct + '/' + m1g.distinct +
      ' merges N(exp,obs,broken)=(' + m1n.mergePairs + ',' + m1n.expectedSeen + ',' + m1n.broken + ')' +
      ' G=(' + m1g.mergePairs + ',' + m1g.expectedSeen + ',' + m1g.broken + ')' +
      ' | f3 patterns N/G=' + m3n.patterns + '/' + m3g.patterns + ' distinct=' + m3n.distinct + '/' + m3g.distinct +
      ' merges N=(' + m3n.mergePairs + ',' + m3n.expectedSeen + ',' + m3n.broken + ')' +
      ' G=(' + m3g.mergePairs + ',' + m3g.expectedSeen + ',' + m3g.broken + ')' +
      ' | f-univ ' + uok + '/' + (uok + ubad) +
      ' | evals=' + ev + ' fails=' + fa + ' unexpectedEq=' + (m1n.unexpected + m1g.unexpected + m3n.unexpected + m3g.unexpected));
  }
  out.push('');
  out.push('# total: ' + totEval + ' exact evaluations, ' + totFail + ' failures');
  out.push('# f-universality (f=3 poly === f=1 table poly, same pattern string): ' + uniOK + ' OK, ' + uniBad + ' FAIL');
  return out.join('\n') + '\n';
}

// ---------------- main ----------------
const mode = process.argv[2];
if (mode === 'anchors') process.stdout.write(runAnchors());
else if (mode === 'livecheck') process.stdout.write(runLivecheck());
else if (mode === 'patterns') process.stdout.write(runPatterns());
else if (mode === 'fit3') process.stdout.write(runFit3(Number(process.argv[3] || 4), Number(process.argv[4] || 28), Number(process.argv[5] || 50000)));
else if (mode === 'symbolic') process.stdout.write(runSymbolic());
else if (mode === 'universality') process.stdout.write(runUniversality());
else if (mode === 'census3') process.stdout.write(runCensus3());
else if (mode === 'patterns29') process.stdout.write(runPatterns29());
else if (mode === 'fit29') process.stdout.write(runFit29(Number(process.argv[3] || 29), Number(process.argv[4] || 36), Number(process.argv[5] || 4000000)));
else { console.error('usage: node w99.js {anchors|livecheck|patterns|fit3|symbolic|universality|census3|patterns29|fit29}'); process.exit(1); }
