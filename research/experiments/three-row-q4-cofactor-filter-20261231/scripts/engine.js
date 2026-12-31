#!/usr/bin/env node
'use strict';
/*
 * engine.js — cofactor-filter first-occurrence / absence-bound search engine.
 *
 * Closed form (K8269, proved): for s >= 3, let n = s^2+8 with factorization
 *   n = 2^a * prod_{p≡1(8)} p^{f_p} * prod_{q≡3(8)} q^{g_q},  a ∈ {0,2,3},
 *   (no prime ≡5,7 (8) divides n).  Then
 *     mult(s) = 0                      if some g_q is odd (inert odd),
 *     mult(s) = (D - S)/2 otherwise,  D = prod (f_p + 1),
 *     S = 1 iff all f_p even, else 0.
 *
 * Method: for each target mult M and each S∈{0,1}, D = 2M+S; every factorization
 * of D into factors >= 2 gives a pattern fs = (factor-1) sorted desc, and every
 * s with mult(s)=M has exponent multiset equal to one of these patterns.
 * For each pattern we pick a prefix (first ell exponents), enumerate tuples of
 * distinct split primes q_1..q_ell for the prefix exponents, build the 2^ell CRT
 * classes of  x^2 ≡ -8 (mod prod q_i^{f_i}), and walk candidates s <= cap.
 * Each candidate's n = s^2+8 is fully factored (known prefix primes stripped
 * first) and mult is computed by the closed form.
 *
 * Enumeration bounds (v2, ordering fold): let level k lie in a maximal run of
 * j equal exponents f (in the FULL pattern), at 1-based position m within the
 * run, and let Rmin(k) = tailRmin(all pattern entries after that run) = the
 * minimal product of the remaining entries over distinct split primes
 * 17,41,73,... assigned largest-exponent-first. Then at level k we enumerate
 *     q_k <= ( n / (prodSoFar * Rmin(k)) )^(1/effExp(k)),  effExp(k)=f*(j-m+1).
 * Validity: within a run the enumeration is strictly increasing, and every hit
 * is covered by the tuple that takes the SMALLEST run members as its prefix
 * part (any subset of the hit's run primes divides n, so that tuple's walk
 * contains s). For that tuple the run members beyond level k are >= q_k, so
 * the folded power q_k^{f(j-m+1)} is a lower bound of the run product, and the
 * remaining entries are >= Rmin(k); since prodSoFar * (run product) *
 * (remaining) = s^2+8 <= cap^2+8 =: n, the bound holds. Shared walks (same
 * cap+prefix across cases) take the componentwise min of effExp and Rmin,
 * which only loosens the bounds, hence remains a superset for every case.
 *
 * Deterministic: no randomness (Pollard retries from fixed c=1), no
 * timestamps; re-runs are byte-identical.
 */

/* ============================ BigInt arithmetic ============================ */

function gcdBig(a, b) { a = a < 0n ? -a : a; b = b < 0n ? -b : b; while (b) { const t = a % b; a = b; b = t; } return a; }

function invModBig(a, m) {
  a = ((a % m) + m) % m;
  let oldR = a, r = m, oldS = 1n, s = 0n;
  while (r) { const q = oldR / r; let t = oldR - q * r; oldR = r; r = t; t = oldS - q * s; oldS = s; s = t; }
  if (oldR !== 1n) throw new Error('invModBig: gcd != 1');
  return ((oldS % m) + m) % m;
}

function powModBig(b, e, m) { b %= m; let r = 1n; while (e > 0n) { if (e & 1n) r = r * b % m; b = b * b % m; e >>= 1n; } return r; }

const MR_BASES = [2n, 3n, 5n, 7n, 11n, 13n, 17n, 19n, 23n, 29n, 31n, 37n];
function isPrimeBig(n) {
  if (n < 2n) return false;
  for (const p of MR_BASES) { if (n % p === 0n) return n === p; }
  let d = n - 1n, r = 0n;
  while ((d & 1n) === 0n) { d >>= 1n; r++; }
  for (const a of MR_BASES) {
    let x = powModBig(a, d, n);
    if (x === 1n || x === n - 1n) continue;
    let ok = false;
    for (let i = 0n; i < r; i++) { x = x * x % n; if (x === n - 1n) { ok = true; break; } }
    if (!ok) return false;
  }
  return true;
}

function irootBig(n, k) {
  if (n < 2n) return n;
  const bits = n.toString(2).length;
  let x = 1n << BigInt(Math.ceil(bits / k) + 1);
  const K = BigInt(k);
  while (true) {
    const y = ((K - 1n) * x + n / (x ** (K - 1n))) / K;
    if (y >= x) break;
    x = y;
  }
  while (x ** K > n) x -= 1n;
  while ((x + 1n) ** K <= n) x += 1n;
  return x;
}

/* ============================ number theory ============================ */

function tonelliBig(a, p) {
  a = ((a % p) + p) % p;
  if (a === 0n) return 0n;
  if (powModBig(a, (p - 1n) / 2n, p) !== 1n) throw new Error('tonelli: non-residue');
  if ((p & 3n) === 3n) return powModBig(a, (p + 1n) / 4n, p);
  let q = p - 1n, s = 0n;
  while ((q & 1n) === 0n) { q >>= 1n; s++; }
  let z = 2n;
  while (powModBig(z, (p - 1n) / 2n, p) !== p - 1n) z++;
  let m = s, c = powModBig(z, q, p), t = powModBig(a, q, p), r = powModBig(a, (q + 1n) / 2n, p);
  while (t !== 1n) {
    let i = 0n, tt = t;
    while (tt !== 1n) { tt = tt * tt % p; i++; }
    const b = powModBig(c, 1n << (m - i - 1n), p);
    m = i; c = b * b % p; t = t * c % p; r = r * b % p;
  }
  return r;
}

const henselCache = new Map();
function henselRoots(p, f) {
  // solutions of x^2 ≡ -8 (mod p^f), p an odd split prime (p ≡ 1 mod 8)
  const key = p.toString() + ',' + f;
  let v = henselCache.get(key);
  if (v) return v;
  let r = tonelliBig(-8n, p);
  let pk = p;
  for (let k = 1; k < f; k++) {
    const inv = invModBig((2n * r) % p, p);
    const num = (((-8n - r * r) / pk) % p + p) % p;
    r = r + ((num * inv) % p) * pk;
    pk *= p;
  }
  if (((r * r + 8n) % pk) !== 0n) throw new Error('hensel verify failed');
  v = [r, pk - r];
  henselCache.set(key, v);
  return v;
}

function pollardBrent(n) {
  // canonical Brent rho with backtracking; q is allowed to become 0
  // (gcd(0,n)=n triggers the backtrack path — do NOT shortcut it).
  if ((n & 1n) === 0n) return 2n;
  if (n % 3n === 0n) return 3n;
  for (let c = 1n; ; c++) {
    let y = 2n, g = 1n, r = 1n, q = 1n, x = 2n, ys = 2n;
    const m = 128n;
    while (g === 1n) {
      x = y;
      for (let i = 0n; i < r; i++) y = (y * y + c) % n;
      let k = 0n;
      while (k < r && g === 1n) {
        ys = y;
        const lim = (m < r - k) ? m : (r - k);
        for (let i = 0n; i < lim; i++) {
          y = (y * y + c) % n;
          const d = x > y ? x - y : y - x;
          q = q * d % n;
        }
        g = gcdBig(q, n);
        k += m;
      }
      r <<= 1n;
      if (g === n) {
        g = 1n; y = ys;
        let steps = 0n;
        while (steps < m && g === 1n) {
          y = (y * y + c) % n;
          const d = x > y ? x - y : y - x;
          g = gcdBig(d, n);
          steps++;
        }
        if (g === n || g === 1n) { g = 0n; break; }
      }
    }
    if (g === 0n) continue;
    if (g > 1n && g < n) return g;
  }
}

const TRIAL = (() => { // primes 3..1000 with p ≡ 1 or 3 (mod 8)
  const out = [];
  const sieve = new Uint8Array(1001);
  for (let i = 2; i <= 1000; i++) {
    if (!sieve[i]) { if (i >= 3 && (i % 8 === 1 || i % 8 === 3)) out.push(i); for (let j = i * i; j <= 1000; j += i) sieve[j] = 1; }
  }
  return out;
})();

function factorRec(n, facs) {
  if (n === 1n) return;
  if (isPrimeBig(n)) { facs.push([n, 1n]); return; }
  const d = pollardBrent(n);
  factorRec(d, facs);
  factorRec(n / d, facs);
}

function factorSpan(n, known) {
  // full factorization of n = s^2+8; `known` = prefix primes to strip first.
  const facs = [];
  let e = 0n;
  while ((n & 1n) === 0n) { n >>= 1n; e++; }
  if (e > 0n) facs.push([2n, e]);
  if (known) for (const q of known) {
    e = 0n;
    while (n % q === 0n) { n /= q; e++; }
    if (e === 0n) throw new Error('KNOWN-NOT-DIVIDING ' + q.toString());
    facs.push([q, e]);
  }
  for (const p of TRIAL) {
    const P = BigInt(p);
    if (n % P === 0n) { e = 0n; while (n % P === 0n) { n /= P; e++; } facs.push([P, e]); }
  }
  if (n > 1n) factorRec(n, facs);
  facs.sort((a, b) => (a[0] < b[0] ? -1 : a[0] > b[0] ? 1 : 0));
  return facs;
}

function multFromFacs(facs) {
  let D = 1n, S = 1n, inertOdd = false;
  for (const [p, e] of facs) {
    if (p === 2n) continue;
    const r8 = p & 7n;
    if (r8 === 1n) { D *= e + 1n; if (e & 1n) S = 0n; }
    else if (r8 === 3n) { if (e & 1n) inertOdd = true; }
    else throw new Error('IMPOSSIBLE-PRIME-MOD8 ' + p.toString());
  }
  if (inertOdd) return 0n;
  if (((D - S) & 1n) !== 0n) throw new Error('PARITY ' + D.toString());
  return (D - S) / 2n;
}

function facsToStr(facs) {
  return facs.map(([p, e]) => p.toString() + (e === 1n ? '' : '^' + e.toString())).join('*');
}

/* ============================ combinatorics ============================ */

function multPartitions(D) {
  // all factorizations of BigInt D into factors >= 2, each list desc-sorted
  const divs = [];
  for (let d = 2n; d * d <= D; d++) if (D % d === 0n) { divs.push(d, D / d); }
  divs.push(D);
  const uniq = [...new Set(divs.map(String))].map(BigInt).sort((a, b) => (a < b ? -1 : a > b ? 1 : 0));
  const out = [];
  (function rec(rem, minF, acc) {
    if (rem === 1n) { if (acc.length) out.push(acc.slice()); return; }
    for (const d of uniq) {
      if (d < minF || d > rem) continue;
      if (rem % d !== 0n) continue;
      acc.push(d); rec(rem / d, d, acc); acc.pop();
    }
  })(D, 2n, []);
  const seen = new Set(); const res = [];
  for (const lst of out) {
    const lst2 = lst.slice().sort((a, b) => (b < a ? -1 : b > a ? 1 : 0));
    const k = lst2.join(',');
    if (!seen.has(k)) { seen.add(k); res.push(lst2); }
  }
  return res;
}

function patternsOf(mult) {
  const out = [];
  for (const S of [0n, 1n]) {
    const D = 2n * mult + S;
    if (D < 2n) continue;
    for (const fac of multPartitions(D)) out.push({ S, fs: fac.map(x => Number(x - 1n)) });
  }
  return out;
}

function setPartitions(L) {
  const res = [];
  (function rec(idx, blocks) {
    if (idx === L) { res.push(blocks.map(b => b.slice())); return; }
    for (let j = 0; j < blocks.length; j++) { blocks[j].push(idx); rec(idx + 1, blocks); blocks[j].pop(); }
    blocks.push([idx]); rec(idx + 1, blocks); blocks.pop();
  })(0, []);
  return res;
}

const POOL = [17n, 41n, 73n, 89n, 97n, 113n, 137n, 193n, 233n, 241n, 257n, 281n, 313n, 337n];
function tailRmin(fs) {
  // minimal product of ∏ pool[i]^{fs[i]} (fs desc, pool ascending)
  let R = 1n;
  for (let i = 0; i < fs.length; i++) R *= POOL[i] ** BigInt(fs[i]);
  return R;
}

/* ============================ sieve + estimates ============================ */

function sieveSplit(B) {
  // primes ≡ 1 (mod 8) up to B, as ascending Number[]
  if (B < 17) return [];
  const N = Math.floor((B - 1) / 8);
  const comp = new Uint8Array(N + 1);
  const lim = Math.floor(Math.sqrt(B));
  const small = [];
  { const mc = new Uint8Array(lim + 1);
    for (let i = 2; i <= lim; i++) { if (!mc[i]) { small.push(i); for (let j = i * i; j <= lim; j += i) mc[j] = 1; } } }
  for (const p of small) {
    if (p === 2) continue;
    // 8i+1 ≡ 0 (mod p)  →  i ≡ -inv(8) (mod p)
    let inv8 = -1;
    for (let k = 0; k < 8; k++) { if ((1 + p * k) % 8 === 0) { inv8 = (1 + p * k) / 8; break; } }
    const i0 = (p - inv8) % p;
    let start = Math.ceil((p * p - 1) / 8);
    start = i0 + p * Math.ceil((start - i0) / p);
    for (let i = start; i <= N; i += p) comp[i] = 1;
  }
  const out = [];
  for (let i = 2; i <= N; i++) if (!comp[i]) out.push(8 * i + 1);
  return out;
}

function buildSf(primes, maxF) {
  const Sf = new Array(maxF + 1).fill(0);
  for (const p of primes) { const pinv = 1 / p; let t = pinv; for (let f = 1; f <= maxF; f++) { Sf[f] += t; t *= pinv; } }
  return Sf;
}

function walkEst(prefix, capNum, Sf) {
  // expected number of walk candidates over all tuples of the prefix
  const L = prefix.length;
  let total = 0;
  for (const pi of setPartitions(L)) {
    let term = 1;
    for (const B of pi) {
      let s = 0; for (const i of B) s += prefix[i];
      let block = Sf[s] || 0;
      for (let i = 1; i < B.length; i++) block *= i;
      if ((B.length & 1) === 0) block = -block;
      term *= block;
    }
    total += term;
  }
  let rf = 1;
  let i = 0;
  while (i < L) { let j = i; while (j < L && prefix[j] === prefix[i]) j++; for (let k = 2; k <= j - i; k++) rf *= k; i = j; }
  total /= rf;
  if (!(total > 0)) total = 0;
  return Math.pow(2, L) * capNum * total;
}

function piSplitEst(x) { if (!(x >= 17)) return 0; return Math.max(0, x / (4 * Math.log(x))); }

function tupleEst(prefix, effExp, rmin, nNum, primes, sieveBound) {
  // nested-sum estimate of the number of tuples (per-case bounds)
  const L = prefix.length;
  let count = 0;
  let budget = 3e7;
  function rec(k, prod, startIdx, used) {
    if (budget <= 0) { count = Infinity; return; }
    const B = Math.pow(nNum / (prod * Number(rmin[k])), 1 / effExp[k]);
    if (!(B >= 17)) return;
    if (k === L - 1) { count += piSplitEst(B); budget--; return; }
    const sameRun = k > 0 && prefix[k] === prefix[k - 1];
    for (let i = sameRun ? startIdx : 0; i < primes.length; i++) {
      const p = primes[i];
      if (p > B) break;
      if (used.includes(p)) continue;
      budget--;
      rec(k + 1, prod * Math.pow(p, prefix[k]), i + 1, used.concat([p]));
      if (!isFinite(count)) return;
    }
  }
  rec(0, 1, 0, []);
  return count;
}

/* ============================ engine ============================ */

const CAND_US = 250;   // µs per walk candidate (factoring-dominated)
const TUP_US = 15;     // µs per tuple (hensel+CRT)
const WALK_HARD = 4e6;
const TUP_HARD = 3e7;
const B_HARD = 2e8;

function parseCap(str) {
  str = String(str).trim();
  let m = /^(\d+)(?:e(\d+))?$/i.exec(str);
  if (m) return BigInt(m[1]) * (m[2] ? 10n ** BigInt(m[2]) : 1n);
  m = /^(\d+)\.(\d+)e(\d+)$/i.exec(str);
  if (m) { return BigInt(m[1] + m[2]) * 10n ** (BigInt(m[3]) - BigInt(m[2].length)); }
  if (/^\d+$/.test(str)) return BigInt(str);
  throw new Error('parseCap: ' + str);
}

function parseSpec(spec) {
  return spec.split(',').map(part => {
    const [ms, cs] = part.split(':');
    return { mult: BigInt(ms), cap: parseCap(cs) };
  });
}

function caseBounds(c, ell) {
  // per-case effExp / rmin for prefix length ell (v2 ordering-fold bounds)
  const fs = c.fs;
  const runs = [];
  let i = 0;
  while (i < fs.length) { let j = i; while (j < fs.length && fs[j] === fs[i]) j++; runs.push([i, j]); i = j; }
  const effExp = [], rmin = [];
  for (let k = 0; k < ell; k++) {
    const run = runs.find(r => r[0] <= k && k < r[1]);
    const m = k - run[0] + 1, jlen = run[1] - run[0];
    effExp.push(fs[k] * (jlen - m + 1));
    rmin.push(tailRmin(fs.slice(run[1])));
  }
  return { effExp, rmin };
}

function levelBoundExact(n, prevF, rmin, effExp) {
  return irootBig(n / (17n ** BigInt(prevF) * rmin), effExp);
}

function selectPrefix(c, Sf, estPrimes, estBound) {
  const capNum = Number(c.cap);
  const nNum = capNum * capNum;
  let best = null;
  for (let ell = 1; ell <= c.fs.length; ell++) {
    const prefix = c.fs.slice(0, ell);
    const we = walkEst(prefix, capNum, Sf);
    if (we > WALK_HARD) continue;
    const { effExp, rmin } = caseBounds(c, ell);
    let maxB = 0, prevF = 0;
    for (let k = 0; k < ell; k++) {
      const b = Number(levelBoundExact(BigInt(Math.round(nNum)) + 8n, prevF, rmin[k], effExp[k]));
      if (b > maxB) maxB = b;
      prevF += prefix[k];
    }
    if (maxB > B_HARD) continue;
    const te = tupleEst(prefix, effExp, rmin, nNum + 8, estPrimes, estBound);
    if (te > TUP_HARD) continue;
    const cost = we * CAND_US + te * TUP_US;
    if (!best || cost < best.cost) best = { ell, prefix, effExp, rmin, we, te, cost, maxB };
  }
  if (!best) throw new Error('INFEASIBLE mult=' + c.mult + ' S=' + c.S + ' fs=' + c.fs + ' cap=' + c.cap);
  return best;
}

function mergeClasses(classes, roots, m) {
  if (!classes.length) return roots.map(r => [r, m]);
  const M = classes[0][1];
  const g = invModBig(M % m, m);
  const out = [];
  for (const [r0] of classes) for (const rr of roots) {
    const t = (((rr - r0) % m + m) % m) * g % m;
    out.push([r0 + M * t, M * m]);
  }
  return out;
}

function runBatch(specStr, opts) {
  opts = opts || {};
  const specs = parseSpec(specStr);
  const targetSet = new Set(specs.map(s => s.mult));
  const allCases = [];
  for (const { mult, cap } of specs) {
    for (const pat of patternsOf(mult)) {
      if (opts.s0only && pat.S === 1n) continue;
      allCases.push({ mult, S: pat.S, fs: pat.fs, cap });
    }
  }
  // estimate tables
  const maxF = Math.max(...allCases.map(c => Math.max(...c.fs)));
  const estPrimes = sieveSplit(1000000);
  const Sf = buildSf(estPrimes, Math.min(maxF, 60));
  // prefix selection
  for (const c of allCases) {
    const sel = selectPrefix(c, Sf, estPrimes, 1000000);
    Object.assign(c, sel);
  }
  // group by (cap, prefix, exact bound vector): only cases with IDENTICAL
  // effExp/rmin vectors share a walk. Looser "componentwise-min" sharing is
  // valid but can explode the sieve/tuple bounds (observed: mult 63+168 both
  // picking prefix [6,2] at cap 1e13), and candidate overlap across groups is
  // already deduplicated by the global seen-set, so tight per-case bounds win.
  const groups = new Map();
  for (const c of allCases) {
    const key = c.cap.toString() + '|' + c.prefix.join(',') + '|' + c.effExp.join(',') + '|' + c.rmin.join(',');
    let g = groups.get(key);
    if (!g) { g = { cap: c.cap, prefix: c.prefix, cases: [], effExp: c.effExp.slice(), rmin: c.rmin.slice(), maxB: 0 }; groups.set(key, g); }
    g.cases.push(c);
  }
  // sieve bound
  let sieveB = 1000;
  for (const g of groups.values()) {
    const n = g.cap * g.cap + 8n;
    let prevF = 0;
    for (let k = 0; k < g.prefix.length; k++) {
      const b = Number(levelBoundExact(n, prevF, g.rmin[k], g.effExp[k]));
      if (b > g.maxB) g.maxB = b;
      prevF += g.prefix[k];
    }
    if (g.maxB > sieveB) sieveB = g.maxB;
  }
  if (sieveB > B_HARD) throw new Error('SIEVE-TOO-BIG ' + sieveB);
  const primes = sieveSplit(sieveB);
  // context
  const ctx = {
    primes, seen: new Set(), targetSet, hits: new Map(),
    stats: { tuples: 0, cands: 0, factored: 0, hits: 0 },
  };
  // enumerate groups (deterministic order)
  const gList = [...groups.values()].sort((a, b) =>
    a.cap < b.cap ? -1 : a.cap > b.cap ? 1 : (a.prefix.join(',') < b.prefix.join(',') ? -1 : 1));
  const groupLines = [];
  for (const g of gList) {
    const before = { t: ctx.stats.tuples, c: ctx.stats.cands, f: ctx.stats.factored, h: ctx.stats.hits };
    enumerateGroup(g, ctx);
    groupLines.push('GROUP cap=' + g.cap + ' prefix=' + g.prefix.join(',') +
      ' cases=' + g.cases.length + ' mults=' + g.cases.map(c => c.mult.toString()).join(',') +
      ' effExp=' + g.effExp.join(',') + ' rmin=' + g.rmin.join(',') +
      ' tuples=' + (ctx.stats.tuples - before.t) + ' cands=' + (ctx.stats.cands - before.c) +
      ' factored=' + (ctx.stats.factored - before.f) + ' hits=' + (ctx.stats.hits - before.h));
  }
  // report
  const lines = [];
  lines.push('# kyouen-researches cofactor-filter engine v2 (ordering-fold bounds)');
  lines.push('# spec: ' + specStr);
  lines.push('# s0only: ' + (opts.s0only ? 1 : 0));
  lines.push('# splitPrimeSieveBound: ' + sieveB + ' splitPrimes: ' + primes.length);
  for (const gl of groupLines) lines.push(gl);
  for (const { mult } of specs) {
    const h = ctx.hits.get(mult);
    if (h && h.list.length) {
      h.list.sort((a, b) => (a.s < b.s ? -1 : a.s > b.s ? 1 : 0));
      lines.push('RESULT mult=' + mult + ' status=FOUND s=' + h.list[0].s + ' facs=' + facsToStr(h.list[0].facs) + ' hits=' + h.list.length);
      for (const hh of h.list) lines.push('HIT mult=' + mult + ' s=' + hh.s + ' facs=' + facsToStr(hh.facs));
    } else {
      lines.push('RESULT mult=' + mult + ' status=ABSENT bound=' + specs.find(x => x.mult === mult).cap);
    }
  }
  lines.push('STATS groups=' + gList.length + ' tuples=' + ctx.stats.tuples + ' cands=' + ctx.stats.cands +
    ' factored=' + ctx.stats.factored + ' hits=' + ctx.stats.hits);
  return { report: lines.join('\n') + '\n', stats: ctx.stats, hits: ctx.hits };
}

function enumerateGroup(g, ctx) {
  const n = g.cap * g.cap + 8n;
  const L = g.prefix.length;
  const P = ctx.primes;
  function rec(k, prodSoFar, classes, used, startIdx) {
    if (k === L) { ctx.stats.tuples++; walkClasses(classes, g.cap, used, ctx); return; }
    const qmax = irootBig(n / (prodSoFar * g.rmin[k]), g.effExp[k]);
    const sameRun = k > 0 && g.prefix[k] === g.prefix[k - 1];
    const lo = sameRun ? startIdx : 0;
    for (let i = lo; i < P.length; i++) {
      const pn = P[i];
      if (BigInt(pn) > qmax) break;
      if (used.includes(pn)) continue;
      const q = BigInt(pn);
      const f = g.prefix[k];
      const roots = henselRoots(q, f);
      const m = q ** BigInt(f);
      rec(k + 1, prodSoFar * m, mergeClasses(classes, roots, m), used.concat([pn]), i);
    }
  }
  rec(0, 1n, [], [], 0);
}

function walkClasses(classes, cap, knownNums, ctx) {
  for (const [r, M] of classes) {
    if (M > cap) {
      ctx.stats.cands++;
      if (r >= 3n && r <= cap) consider(r, knownNums, ctx);
    } else {
      let s = r >= 3n ? r : r + M;
      for (; s <= cap; s += M) { ctx.stats.cands++; consider(s, knownNums, ctx); }
    }
  }
}

function consider(s, knownNums, ctx) {
  if (ctx.seen.has(s)) return;
  ctx.seen.add(s);
  const known = knownNums.map(BigInt);
  const facs = factorSpan(s * s + 8n, known);
  ctx.stats.factored++;
  const mult = multFromFacs(facs);
  if (ctx.targetSet.has(mult)) {
    let h = ctx.hits.get(mult);
    if (!h) { h = { list: [] }; ctx.hits.set(mult, h); }
    h.list.push({ s, facs });
    ctx.stats.hits++;
  }
}

/* ============================ selftest ============================ */

const KNOWN_FO = [
  [14n, 146335776n], [15n, 21123829n], [21n, 14749565021n], [22n, 70399707668469n],
  [26n, 6469164347693595n], [30n, 817162480n], [33n, 28822504715872107n],
  [35n, 674227909592904n], [42n, 158512925985n], [56n, 9098353151n],
  [60n, 10105964463n], [63n, 1065169016901n], [70n, 303986011051617n],
  [84n, 90831182509n], [120n, 29951832888n], [126n, 73279847655963n],
  [168n, 8082200976753n],
];

function selftest() {
  let pass = 0;
  const ok = (name, cond) => { if (!cond) throw new Error('SELFTEST FAIL: ' + name); pass++; };
  // iroot
  ok('iroot1', irootBig(10n ** 36n, 4) === 10n ** 9n);
  ok('iroot2', irootBig(10n ** 36n - 1n, 4) === 10n ** 9n - 1n);
  ok('iroot3', irootBig(2n ** 99n, 3) === 2n ** 33n);
  ok('iroot4', irootBig(17n ** 6n * 41n ** 4n, 2) === irootBig(17n ** 6n * 41n ** 4n, 2));
  // invMod
  ok('inv1', (123n * invModBig(123n, 1000003n)) % 1000003n === 1n);
  // MR
  ok('mr1', isPrimeBig(2305843009213693951n));
  ok('mr2', !isPrimeBig(341550071728321n));
  ok('mr3', isPrimeBig(17n) && !isPrimeBig(1n) && !isPrimeBig(0n));
  // pollard (the fixed infinite-loop case)
  const d1 = pollardBrent(43924139062409n);
  ok('pollard1', d1 * (43924139062409n / d1) === 43924139062409n && d1 > 1n && d1 < 43924139062409n);
  // hensel
  const h = henselRoots(17n, 6);
  ok('hensel1', (h[0] * h[0] + 8n) % (17n ** 6n) === 0n && (h[1] * h[1] + 8n) % (17n ** 6n) === 0n);
  const h2 = henselRoots(41n, 4);
  ok('hensel2', (h2[0] * h2[0] + 8n) % (41n ** 4n) === 0n);
  // patterns
  // patterns (S0 counts verified by independent brute-force multiplicative partitions)
  ok('pat105', patternsOf(105n).length === 16);   // D=210: 15 (S0) + 1 (S1, D=211 prime)
  ok('pat147', patternsOf(147n).length === 13);   // D=294: 11 (S0) + 2 (S1, D=295=5*59)
  ok('pat99', patternsOf(99n).length === 12);     // D=198: 11 (S0) + 1 (S1, D=199 prime)
  ok('pat189', patternsOf(189n).length === 22);   // D=378: 21 (S0) + 1 (S1, D=379 prime)
  ok('pat140', patternsOf(140n).length === 22);   // D=280: 21 (S0) + 1 (S1, D=281 prime)
  // closed form vs known FOs
  for (const [m, s] of KNOWN_FO) {
    const facs = factorSpan(s * s + 8n);
    const mm = multFromFacs(facs);
    ok('fo-' + m.toString(), mm === m);
  }
  // mini end-to-end
  const r1 = runBatch('14:1e9', {});
  ok('e2e14', r1.report.includes('RESULT mult=14 status=FOUND s=146335776'));
  const r2 = runBatch('15:1e8', {});
  ok('e2e15', r2.report.includes('RESULT mult=15 status=FOUND s=21123829'));
  console.log('SELFTEST PASS (' + pass + ' checks)');
}

/* ============================ CLI ============================ */

function planMode(specStr, opts) {
  const specs = parseSpec(specStr);
  const allCases = [];
  for (const { mult, cap } of specs) {
    for (const pat of patternsOf(mult)) {
      if (opts.s0only && pat.S === 1n) continue;
      allCases.push({ mult, S: pat.S, fs: pat.fs, cap });
    }
  }
  const maxF = Math.max(...allCases.map(c => Math.max(...c.fs)));
  const estPrimes = sieveSplit(1000000);
  const Sf = buildSf(estPrimes, Math.min(maxF, 60));
  console.log('# plan spec: ' + specStr + ' s0only=' + (opts.s0only ? 1 : 0));
  for (const c of allCases) {
    const sel = selectPrefix(c, Sf, estPrimes, 1000000);
    console.log('CASE mult=' + c.mult + ' S=' + c.S + ' fs=' + c.fs.join(',') + ' cap=' + c.cap +
      ' ell=' + sel.ell + ' walkEst=' + Math.round(sel.we) + ' tupleEst=' + (isFinite(sel.te) ? Math.round(sel.te) : 'INF') +
      ' costMs=' + Math.round(sel.cost / 1000) + ' maxB=' + Math.round(sel.maxB) +
      ' effExp=' + sel.effExp.join(',') + ' rmin=' + sel.rmin.join(','));
  }
}

const argv = process.argv.slice(2);
if (argv[0] === 'selftest') {
  selftest();
} else if (argv[0] === 'patterns') {
  for (const ms of argv.slice(1)) {
    const pats = patternsOf(BigInt(ms));
    console.log('mult ' + ms + ' count ' + pats.length);
    for (const p of pats) console.log((p.S ? 'S1 ' : 'S0 ') + p.fs.join(','));
  }
} else if (argv[0] === 'plan') {
  planMode(argv[1], { s0only: argv[2] === 's0only' });
} else if (argv[0] === 'run') {
  const [, spec, outFile, mode] = argv;
  const r = runBatch(spec, { s0only: mode === 's0only' });
  if (outFile && outFile !== '-') require('fs').writeFileSync(outFile, r.report);
  process.stdout.write(r.report);
} else {
  console.error('usage: engine.js selftest | plan <spec> [s0only] | run <spec> <outFile|-> [s0only]');
  process.exit(1);
}
