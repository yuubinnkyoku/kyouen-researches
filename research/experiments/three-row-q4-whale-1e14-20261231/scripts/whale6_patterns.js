// whale6_patterns.js — pattern-enumeration of the 17-progression body of search6@Smax.
//
// PURPOSE. search6 (K8270 engine) enumerates candidates s<=Smax with p^6 | s^2+8 over
// split primes p<=1e4 (plus gap primes (1e4,pbound] via gap6_check.js). At Smax=1e14
// the 17-progression alone holds ~8.29M candidates ("the whale"). This script verifies
// the whale body for a target mult set WITHOUT factoring all 8.29M candidates:
// every span s with mult=m and v_17(s^2+8)=e in {6..9} realizes an S=0 pattern P of m
// (multiset of split exponents, prod(f+1)=2m) with e as one of its entries. We enumerate,
// per (m,P,e): the remaining entries f>=2 get enumerated split primes q>=41 (q^f | s^2+8,
// progression s = +-r_q mod q^f), the remaining 1-entries stay free (they only lower the
// bound B via R_min = prod of the smallest split primes >=41 raised to the free
// exponents). The CRT of 17^e and all enumerated q^f gives a modulus
// A = 17^e * prod(q_i^f_i); every span of the case lies in one of the 2^(j+1) sign
// classes, so we walk s0, s0+A, ... <= Smax (or just s0 when A > Smax) and fully factor
// each candidate with the engine's factorS. Hits = spans whose computed mult is in the
// target set. Coverage: every span with mult=m and v_17 in {6..9} is walked in its own
// (m,P,e) case, so "no hits" certifies the 17-progression body exhaustively.
// Spans with v_17>=10 are covered by the published scan_10@1e17 (17 <= pbound_10).
//
// Modes:
//   node whale6_patterns.js cases <Smax> <multsCsv>          — print the case list
//   node whale6_patterns.js run <Smax> <multsCsv> <outFile>  — full enumeration
//   node whale6_patterns.js selftest                         — unit checks
'use strict';
const { patternsOf, henselRoot, factorS, multFromFac } = require('./first_occurrence.js');

const TARGET_EXP = [6, 7, 8, 9];
const TUPLE_BUDGET = 3_000_000; // per-case tuple budget before demoting an exponent

// ---------- split prime sieve ----------
function sieveSplit(B) {
  const sieve = new Uint8Array(B + 1).fill(1); sieve[0] = sieve[1] = 0;
  for (let i = 2; i * i <= B; i++) if (sieve[i]) for (let j = i * i; j <= B; j += i) sieve[j] = 0;
  const out = []; for (let i = 41; i <= B; i++) if (sieve[i] && i % 8 === 1) out.push(i);
  return out; // 17 excluded by starting at 41
}

// ---------- integer helpers ----------
function isqrt(n) { // BigInt floor sqrt
  if (n < 2n) return n;
  let x = n, y = (x + 1n) / 2n;
  while (y < x) { x = y; y = (x + n / x) / 2n; }
  return x;
}
function iroot(n, k) { // BigInt floor k-th root
  if (n < 2n) return n;
  let x = BigInt(Math.floor(Math.pow(Number(n), 1 / k))) + 2n;
  while (x ** BigInt(k) > n) x--;
  while ((x + 1n) ** BigInt(k) <= n) x++;
  return x;
}
function modinv(a, m) { // BigInt, gcd(a,m)=1
  let [old_r, r] = [a % m, m], [old_s, s] = [1n, 0n];
  while (r !== 0n) { const q = old_r / r; [old_r, r] = [r, old_r - q * r]; [old_s, s] = [s, old_s - q * s]; }
  return ((old_s % m) + m) % m;
}

// ---------- case construction ----------
// Returns cases: {m, fs (pattern), e, enumFs (desc), freeFs, Rmin, B, note}
function buildCases(mults, Smax) {
  const Sb = BigInt(Smax);
  const nMax = Sb * Sb + 8n;
  const cases = [];
  for (const m of mults) {
    const pats = patternsOf(m).filter(p => p.S === null); // S=0 side only
    for (const pat of pats) {
      const fs = pat.fs.slice();
      const es = [...new Set(fs.filter(f => TARGET_EXP.includes(f)))];
      if (es.length === 0) continue; // no entry in {6..9} -> 17 cannot sit at 6..9
      for (const e of es) {
        const rest = fs.slice(); rest.splice(rest.indexOf(e), 1);
        // demotion: start with all f>=2 entries enumerated; demote the smallest
        // enumerated exponent to free while the tuple estimate exceeds the budget.
        let enumFs = rest.filter(f => f >= 2).sort((a, b) => b - a);
        let freeFs = rest.filter(f => f === 1);
        for (;;) {
          const { Rmin, B } = boundsFor(enumFs, freeFs, e, nMax);
          const est = estimateTuples(enumFs, B);
          if (est <= TUPLE_BUDGET || enumFs.length === 0) {
            cases.push({ m, fs: fs.slice().sort((a, b) => b - a), e, enumFs, freeFs, Rmin, B, est });
            break;
          }
          // demote the smallest enumerated exponent (last in desc order)
          const f = enumFs.pop(); freeFs.push(f);
        }
      }
    }
  }
  return cases;
}
function boundsFor(enumFs, freeFs, e, nMax) {
  // R_min: free entries sorted desc by exponent get the smallest split primes (41,73,89,...)
  const small = [41n, 73n, 89n, 97n, 113n, 193n, 233n, 241n];
  const sorted = freeFs.slice().sort((a, b) => b - a);
  let Rmin = 1n;
  for (let i = 0; i < sorted.length; i++) Rmin *= small[i] ** BigInt(sorted[i]);
  const B = nMax / (17n ** BigInt(e) * Rmin);
  return { Rmin, B };
}
function estimateTuples(enumFs, B) {
  // rough count: pi_{1 mod 8}(x) ~ x/(4 ln x); recursive with running product
  const ln = (n) => Math.log(Math.max(2, Number(n)));
  let count = 0;
  const rec = (idx, prod) => {
    if (idx === enumFs.length) { count++; return; }
    const f = BigInt(enumFs[idx]);
    const lim = iroot(B / prod, Number(f)); // max q for this entry
    if (lim < 41n) return;
    count += Math.floor(Number(lim) / (4 * ln(lim)));
    // upper-ish estimate: assume the remaining entries can still pick ~half the range
    if (idx + 1 < enumFs.length) rec(idx + 1, prod * 41n ** f);
  };
  if (enumFs.length === 0) return 1;
  rec(0, 1n);
  return count;
}

// ---------- enumeration ----------
function runCases(cases, mults, Smax, outFile) {
  const Sb = BigInt(Smax);
  const targets = new Set(mults);
  // sieve bound: max possible enumerated prime over all cases
  let sieveB = 1000n;
  for (const c of cases) {
    for (let i = 0; i < c.enumFs.length; i++) {
      const others = c.enumFs.reduce((a, f, j) => (j === i ? a : a * 41n ** BigInt(f)), 1n);
      const q = iroot(c.B / others, c.enumFs[i]);
      if (q > sieveB) sieveB = q;
    }
  }
  const SPL = sieveSplit(Number(sieveB * 11n / 10n));
  console.log(`sieve: split primes (1 mod 8, excl 17) up to ${sieveB * 11n / 10n}: ${SPL.length}`);
  const rootCache = new Map();
  const getRoot = (p, k) => { const key = p + ',' + k; let r = rootCache.get(key); if (!r) { r = henselRoot(Number(p), k); rootCache.set(key, r); } return r; };

  const factored = new Map(); // s -> mult (dedupe across cases)
  const hits = [];
  let totalTuples = 0, totalWalked = 0, totalPruned = 0, totalClasses = 0;
  const t0 = Date.now();

  for (const c of cases) {
    const t1 = Date.now();
    let tuples = 0, walked = 0, pruned = 0, classes = 0;
    const mods = [], roots = [];
    const e17 = 17n ** BigInt(c.e);
    mods.push(e17); roots.push([getRoot(17n, c.e), e17 - getRoot(17n, c.e)]);
    const checkSpan = (s) => {
      if (s < 3n || s > Sb) return;
      if (factored.has(s)) return;
      const si = Number(s);
      let info;
      try { info = factorS(si); } catch (err) { console.error(`FACTOR FAIL s=${s}: ${err.message}`); process.exit(1); }
      const { mult } = multFromFac(info.fac);
      factored.set(s, mult);
      if (targets.has(mult)) hits.push({ s: si, mult, D: mult === 0 ? info.n : undefined });
      walked++;
    };
    // recursive tuple enumeration + CRT walk
    const enumRec = (idx, used, prod, cls) => {
      // cls: array of {s, M} partial CRT classes (over 17^e and primes chosen so far)
      if (idx === c.enumFs.length) {
        tuples++; totalTuples++;
        for (const cl of cls) {
          classes++; totalClasses++;
          if (cl.M > Sb) { if (cl.s <= Sb) checkSpan(cl.s); else pruned++; }
          else { for (let s = cl.s; s <= Sb; s += cl.M) checkSpan(s); }
        }
        return;
      }
      const f = BigInt(c.enumFs[idx]);
      const sameGroup = idx > 0 && c.enumFs[idx] === c.enumFs[idx - 1];
      const lim = iroot(c.B / prod, Number(f));
      let start = lowerBound(SPL, 41);
      if (sameGroup) start = used.lastIdx + 1;
      for (let i = start; i < SPL.length; i++) {
        const q = BigInt(SPL[i]);
        if (q > lim) break;
        if (used.set.has(SPL[i])) continue;
        const qf = q ** f;
        const r = getRoot(q, Number(f));
        const r2 = qf - r;
        // extend CRT classes
        const newCls = [];
        let inv = null;
        for (const cl of cls) {
          if (inv === null) inv = modinv(cl.M % qf, qf);
          for (const rt of [r, r2]) {
            let t = ((rt - cl.s) % qf + qf) % qf;
            t = (t * inv) % qf;
            const s2 = cl.s + t * cl.M;
            if (s2 > Sb) { pruned++; continue; } // s only grows: class dead
            newCls.push({ s: s2, M: cl.M * qf });
          }
        }
        used.set.add(SPL[i]);
        const saveLast = used.lastIdx;
        used.lastIdx = i;
        enumRec(idx + 1, used, prod * qf, newCls);
        used.set.delete(SPL[i]);
        used.lastIdx = saveLast;
      }
    };
    const used0 = { set: new Set(), lastIdx: -1 };
    const cls0 = [];
    for (const rt of roots[0]) { if (rt >= 3n && rt <= Sb) cls0.push({ s: rt, M: e17 }); }
    enumRec(0, used0, 1n, cls0);
    totalWalked += walked; totalPruned += pruned;
    console.log(`case m=${c.m} P={${c.fs.join(',')}} e=${c.e} enum={${c.enumFs.join(',')}} free={${c.freeFs.join(',')}} B=${c.B} tuples=${tuples} classes=${classes} walked=${walked} pruned=${pruned} hits=${hits.length} [${((Date.now() - t1) / 1000).toFixed(1)}s]`);
  }
  console.log(`\nTOTAL tuples=${totalTuples} classes=${totalClasses} factored=${factored.size} pruned=${totalPruned} hits=${hits.length} elapsed=${((Date.now() - t0) / 1000).toFixed(1)}s`);
  // dump found spans (all factored, with mult) for cross-checks
  const fs = require('fs');
  const lines = ['s\tmult'];
  for (const [s, mult] of [...factored].sort((a, b) => (a[0] < b[0] ? -1 : 1))) lines.push(`${s}\t${mult}`);
  fs.writeFileSync(outFile, lines.join('\n') + '\n');
  console.log(`wrote ${outFile} (${factored.size} factored spans)`);
  if (hits.length) {
    console.log('HITS:');
    for (const h of hits) console.log(`  s=${h.s} mult=${h.mult}`);
  } else {
    console.log('NO HITS: the 17-progression body contains no span with mult in {' + mults.join(',') + '} up to Smax=' + Smax);
  }
  return { hits, factored };
}
function lowerBound(arr, v) { let lo = 0, hi = arr.length; while (lo < hi) { const mid = (lo + hi) >> 1; if (arr[mid] < v) lo = mid + 1; else hi = mid; } return lo; }

// ---------- CLI ----------
const mode = process.argv[2];
if (mode === 'selftest') {
  // unit: known span s=146335776, mult=14, s^2+8 = 2^3*17^6*73*1519129 (pattern {6,1,1}, 17 at 6)
  const { fac } = factorS(146335776);
  const info = multFromFac(fac);
  console.log('selftest span:', info.mult === 14 ? 'mult=14 OK' : 'FAIL mult=' + info.mult);
  // case construction sanity for m=35
  const cs = buildCases([35], 1e14);
  for (const c of cs) console.log(`m=35 case P={${c.fs.join(',')}} e=${c.e} enum={${c.enumFs.join(',')}} free={${c.freeFs.join(',')}} B=${c.B}`);
  // CRT unit: s=146335776 must be reconstructible: 17^6 progression root
  const r = henselRoot(17, 6);
  const M = 17n ** 6n;
  console.log('selftest 17^6 root r =', r.toString(), 'span mod M =', (146335776n % M).toString(), 'match r/-r:', (146335776n % M) === r || (M - (146335776n % M)) === r ? 'OK' : 'FAIL');
  process.exit(0);
}
const Smax = Number(process.argv[3]);
const mults = process.argv[4].split(',').map(Number);
if (mode === 'cases') {
  const cs = buildCases(mults, Smax);
  for (const c of cs) console.log(`m=${c.m} P={${c.fs.join(',')}} e=${c.e} enum={${c.enumFs.join(',')}} free={${c.freeFs.join(',')}} Rmin=${c.Rmin} B=${c.B} est=${c.est}`);
  console.log(`${cs.length} cases`);
} else if (mode === 'run') {
  const outFile = process.argv[5];
  runCases(buildCases(mults, Smax), mults, Smax, outFile);
} else {
  console.log('usage: node whale6_patterns.js cases|run|selftest ...');
}
