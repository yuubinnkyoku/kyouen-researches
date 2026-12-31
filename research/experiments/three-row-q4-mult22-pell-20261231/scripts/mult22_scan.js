// mult22_scan.js — exhaustive scan for mult=22 spans (D=44/S=0 or D=45/S=1).
//
// mult(s) = (D-S)/2 = 22  ⟺  (D,S) ∈ {(44,0),(45,1)} (K8269 closed form).
//   D=45 (S=1, all split exponents even), exponent multisets with prod(f+1)=45:
//     {44}, {14,2}, {8,4}, {4,2,2}
//   D=44 (S=0, some odd), prod(f+1)=44=4*11:
//     {43}, {21,1}, {10,3}, {10,1,1}
// Every mult=22 span realizes one of these 8 split-valuation multisets exactly;
// the walks below cover each as a superset and evaluate exact mult per member.
//
// Walks (Smax <= 1e15 keeps s < 2^53 for the Number residue pass):
//   {4,2,2}: 2-prime walk mod p^4*q^2 over split p <= PB4=(Nmax/(17^2*41^2))^(1/4),
//            split q <= min(1e5, (Nmax/p^4)^(1/4)); the third prime r (exp 2) is
//            found by the small-prime pass (r <= B_PASS) or the cofactor square
//            test (r > B_PASS: cofactor/2^a must be a perfect square; sound
//            because D_partial is a multiple of 15 and 15 does not divide 44,
//            and D=45 forces all cofactor exponents even).
//            q in (1e5, (Nmax/p^4)^(1/4)]: walk if p^4*q^2 <= Smax (from
//            Smax ~ 8.4e14 on, p=17), else root checks (M > Smax).
//   {8,4}:   walk mod p^8*q^4 (root checks only at these Smax).
//   {14,2}:  walk mod p^14*q^2 (root checks only; sieveB covers the q bound
//            isqrt(Nmax/17^14) via QB14).
//   {21,1}:  root checks (17^21*q > Nmax at Smax<=1e15 leaves p=17, q<17: empty
//            at 1e13; checked generically anyway).
//   {10,3},{10,1,1}: walk mod p^10 (p <= (Nmax/17^3)^(1/10)), q,r via pass or
//            FULL cofactor factorization (sound: D_partial >= 11 can reach 44).
//   {43},{44}: p^43,p^44 <= Nmax impossible for split p>=17 at Smax<=1e15
//            (checked generically).
//
// Rejections are sound: D only grows (abort D_partial > 45), inert p=3(8) with
// odd exponent => mult=0, cofactor non-square => mult != 22 for the D=45 walks
// (argument above), and for the p^10 walk the cofactor is fully factored.
//
// Modes:
//   gates            — G1 (evaluate vs factorS/multFromFac on random s + known
//                      spans), G2 (3-prime raw subset of 2-prime raw), G3 (CRT
//                      roundtrips on sample members)
//   scan <Smax> [pmin] [pmax] [smin] [Sbound] — run all walks for p in
//                      [pmin,pmax), s in [smin, Smax]; sieve/p-bounds from
//                      Sbound (defaults to Smax; pass the FULL Smax for
//                      s-cells so every cell sees the identical pair set);
//                      report + hits JSON to stdout
//   selftest         — tiny end-to-end run at Smax=1e7 (expect 0 hits)

'use strict';
const { factorS, multFromFac, henselRoot } = require('./first_occurrence.js');
const { verifySpanBig } = require('./combo_verify_big.js');

function sievePrimes(B) {
  const comp = new Uint8Array(B + 1);
  const primes = [];
  for (let i = 2; i <= B; i++) if (!comp[i]) { primes.push(i); for (let j = i * i; j <= B && j >= 0; j += i) comp[j] = 1; }
  return primes;
}
const B_PASS = 10000;
const PASS_PRIMES = sievePrimes(B_PASS).filter(p => p % 8 === 1 || p % 8 === 3);

function bigInv(a, m) {
  let [old_r, r] = [((a % m) + m) % m, m];
  let [old_s, s] = [1n, 0n];
  while (r !== 0n) { const q = old_r / r; [old_r, r] = [r, old_r - q * r]; [old_s, s] = [s, old_s - q * s]; }
  return ((old_s % m) + m) % m;
}
function crt2(a1, m1, a2, m2) {
  const M = m1 * m2;
  let t = ((a2 - a1) * bigInv(m1 % m2, m2)) % m2;
  if (t < 0n) t += m2;
  return (a1 + m1 * t) % M;
}
function isqrtBig(n) {
  if (n < 2n) return n;
  let x = BigInt(Math.floor(Math.sqrt(Number(n))));
  while (true) { const y = (x + n / x) >> 1n; if (y >= x) break; x = y; }
  while (x * x > n) x -= 1n;
  while ((x + 1n) * (x + 1n) <= n) x += 1n;
  return x;
}
function bigPowmod(b, e, m) { b = ((b % m) + m) % m; let r = 1n; while (e > 0n) { if (e & 1n) r = (r * b) % m; b = (b * b) % m; e >>= 1n; } return r; }
function isPrimeBig(n) {
  if (n < 2n) return false;
  for (const p of [2n, 3n, 5n, 7n, 11n, 13n, 17n, 19n, 23n, 29n, 31n, 37n]) { if (n % p === 0n) return n === p; }
  let d = n - 1n, r = 0n;
  while (d % 2n === 0n) { d /= 2n; r++; }
  for (const a of [2n, 3n, 5n, 7n, 11n, 13n, 17n, 19n, 23n, 29n, 31n, 37n]) {
    let x = bigPowmod(a, d, n);
    if (x === 1n || x === n - 1n) continue;
    let ok = false;
    for (let i = 0n; i < r - 1n; i++) { x = (x * x) % n; if (x === n - 1n) { ok = true; break; } }
    if (!ok) return false;
  }
  return true;
}
function bigGcd(a, b) { while (b) { const t = a % b; a = b; b = t; } return a < 0n ? -a : a; }
function pollardRho(n) {
  if (n % 2n === 0n) return 2n;
  if (n % 3n === 0n) return 3n;
  for (let c = 1n; c < 3000n; c++) {
    let x = 2n, y = 2n, d = 1n;
    const f = (v) => ((v * v) % n + c) % n;
    let prod = 1n, count = 0, restarted = false;
    while (d === 1n) {
      for (let i = 0; i < 128; i++) {
        x = f(x); y = f(f(y));
        const diff = x > y ? x - y : y - x;
        if (diff === 0n) { restarted = true; break; }
        prod = (prod * diff) % n;
        if (++count === 64) { d = bigGcd(prod, n); prod = 1n; count = 0; }
      }
      if (restarted) break;
      if (d === 1n && count !== 0) { d = bigGcd(prod, n); prod = 1n; count = 0; }
    }
    if (d !== n && d !== 1n) return d;
  }
  throw new Error('rho failed ' + n.toString());
}
function factorBig(m) {
  const out = [];
  const stack = [m];
  while (stack.length) {
    let v = stack.pop();
    if (v === 1n) continue;
    if (isPrimeBig(v)) { out.push(v); continue; }
    const d = pollardRho(v);
    stack.push(d, v / d);
  }
  return out.sort((a, b) => (a < b ? -1 : a > b ? 1 : 0));
}
function factorWithTrial(m, trial) {
  let rest = m;
  const out = [];
  for (const p of trial) {
    const pb = BigInt(p);
    if (pb * pb > rest) break;
    while (rest % pb === 0n) { out.push(pb); rest /= pb; }
  }
  if (rest > 1n) {
    if (isPrimeBig(rest)) out.push(rest);
    else for (const f of factorBig(rest)) out.push(f);
  }
  return out.sort((a, b) => (a < b ? -1 : a > b ? 1 : 0));
}

// exact mult evaluation of s (Number, s < 2^53), full factorization of s^2+8.
// Returns { mult, D, S, fac } with fac = [[p,e],...] of s^2+8.
function evaluateFull(s) {
  const n = BigInt(s) * BigInt(s) + 8n;
  let rest = n, v2 = 0n;
  while (rest % 2n === 0n) { rest /= 2n; v2++; }
  const fac = [];
  if (v2 > 0n) fac.push([2n, v2]);
  for (const p of PASS_PRIMES) {
    if (rest % BigInt(p) === 0n) {
      let e = 0n;
      while (rest % BigInt(p) === 0n) { rest /= BigInt(p); e++; }
      fac.push([BigInt(p), e]);
    }
  }
  if (rest > 1n) {
    for (const f of factorWithTrial(rest, PASS_PRIMES)) {
      const last = fac[fac.length - 1];
      if (last && last[0] === f) last[1]++;
      else fac.push([f, 1n]);
    }
  }
  fac.sort((a, b) => (a[0] < b[0] ? -1 : a[0] > b[0] ? 1 : 0));
  const { mult, D, S } = multFromFac(fac.map(([p, e]) => [p, Number(e)]));
  return { mult, D, S, fac, n };
}

// fast mult=22 test for D=45-family walks ({4,2,2},{8,4},{14,2}) and D=44 {21,1}:
// sound rejection when cofactor (after 2^a and pass primes) is not a perfect
// square, given D_partial >= 15 (resp. >= 44): D=44 impossible (15∤44; 44 needs
// D_partial=44 exactly and then any odd cofactor prime gives D>=88 or inert-odd
// mult=0), D=45 forces every remaining exponent even => square.
// Returns null (not mult=22, sound) or evaluateFull(s) result (must be 22).
function testD45(s, targetD) {
  const n = BigInt(s) * BigInt(s) + 8n;
  let rest = n, v2 = 0n;
  while (rest % 2n === 0n) { rest /= 2n; v2++; }
  let D_partial = 1;
  for (const p of PASS_PRIMES) {
    const pb = BigInt(p);
    if (rest % pb === 0n) {
      let e = 0n;
      while (rest % pb === 0n) { rest /= pb; e++; }
      if (p % 8 === 1) D_partial *= Number(e) + 1;
      else if (e % 2n === 1n) return null; // inert odd => mult=0
      if (D_partial > targetD) return null; // D only grows
    }
  }
  if (rest > 1n) {
    const r = isqrtBig(rest);
    if (r * r !== rest) return null;       // non-square => mult != 22 (sound)
    if (r > 1n) {
      for (const f of factorWithTrial(r, PASS_PRIMES)) {
        if (f % 8n === 1n) D_partial *= 3;  // even exponent >=2 in n => factor >=3
        if (D_partial > targetD) return null;
      }
    }
  }
  if (D_partial !== targetD) return null;
  return evaluateFull(s); // confirm exactly (mult must be 22)
}

// walk mod p^e * q^f over split primes; members s in [smin, Smax] via CRT
// (walk if M <= Smax, else the two class roots; pair validity uses Nmax,
// the FULL-coverage bound, so s-cells enumerate identical pair sets).
// collect(s, p, q) per member.
function walk2(Smax, Nmax, plist, e, f, qmax, pmin, pmax, collect, smin = 0) {
  let steps = 0, roots = 0;
  const Sb = BigInt(Smax);
  for (const p of plist) {
    if (p < pmin || p >= pmax) continue;
    const pe = BigInt(p) ** BigInt(e);
    if (pe > Nmax) break;
    const rp = henselRoot(p, e);
    for (const q of plist) {
      if (q === p) continue;
      const qf = BigInt(q) ** BigInt(f);
      const M = pe * qf;
      if (M > Nmax) break;
      if (q > qmax) break; // plist sorted ascending
      const rq = henselRoot(q, f);
      for (const sp of [BigInt(rp), pe - BigInt(rp)]) {
        for (const sq of [BigInt(rq), qf - BigInt(rq)]) {
          const c = crt2(sp, pe, sq, qf);
          if (M <= Sb) {
            const step = Number(M);
            let s0 = Number(c);
            if (s0 < smin) s0 += step * Math.ceil((smin - s0) / step);
            for (let s = s0; s <= Smax; s += step) { if (s >= 3) { steps++; collect(s, p, q); } }
          } else {
            roots++;
            for (const cc of [c, M - c]) if (cc >= 3n && cc <= Sb && cc >= BigInt(smin)) { roots++; collect(Number(cc), p, q); }
          }
        }
      }
    }
  }
  return { steps, roots };
}

// Sbound: coverage bound for sieveB/Nmax/p-bounds (defaults to Smax). For
// s-chunked runs pass the FULL Smax as Sbound in every cell so that every
// cell enumerates the identical pair set; only the walked s-range
// ([smin, Smax]) differs between cells.
function scan(Smax, pmin, pmax, smin = 0, Sbound = Smax) {
  const t0 = Date.now();
  const Nmax = BigInt(Sbound) * BigInt(Sbound) + 8n;
  const PB4 = Math.floor(Math.pow(Number(Nmax / (17n ** 2n * 41n ** 2n)), 0.25)) + 1;
  const PB10 = Math.floor(Math.pow(Number(Nmax / (17n ** 3n)), 0.1)) + 1;
  const PB8 = Math.floor(Math.pow(Number(Nmax / (17n ** 4n)), 1 / 8)) + 1;
  const PB14 = Math.floor(Math.pow(Number(Nmax / (17n ** 2n)), 1 / 14)) + 1;
  // qcap17: largest q with q^2 <= isqrt(Nmax/17^4), i.e. the q > 1e5 root-check
  // range for p=17 must be fully sieved (qcap is maximal at p=17)
  const qcap17 = Number(isqrtBig(isqrtBig(Nmax / (17n ** 4n)))) + 1;
  // QB14: {14,2} q bound at p=17, q <= isqrt(Nmax/17^14). Exceeds qcap17 once
  // Smax^2/17^14 > (Smax^2/17^4)^(1/2), i.e. from Smax ~ 1e15 up: must sieve.
  const QB14 = Number(isqrtBig(Nmax / (17n ** 14n))) + 1;
  const sieveB = Math.max(PB4, PB10, PB8, PB14, qcap17, QB14, 100100, 200);
  const ALL = sievePrimes(sieveB);
  const SPLIT = ALL.filter(p => p % 8 === 1);
  const hits = new Map();
  let stats = { steps46: 0, roots46: 0, members: 0 };

  // {4,2,2}: 2-prime walk p^4*q^2, q <= 1e5; r via pass/cofactor
  const r46 = walk2(Smax, Nmax, SPLIT, 4, 2, 100000, pmin, pmax, (s) => {
    stats.members++;

    const res = testD45(s, 45);
    if (res && res.mult === 22) { if (!hits.has(s)) hits.set(s, res); }
  }, smin);
  stats.steps46 = r46.steps; stats.roots46 = r46.roots;
  // {4,2,2} with min(q,r) > 1e5: q in (1e5, (Nmax/p^4)^(1/4)], walk if M <= Smax
  // (M <= Smax first happens at Smax ~ 8.4e14 for p=17, q just above 1e5),
  // else root checks
  for (const p of SPLIT) {
    if (p < pmin || p >= pmax) continue;
    const pe = BigInt(p) ** 4n;
    if (pe > Nmax) break;
    const qcap = isqrtBig(isqrtBig(Nmax / pe));
    if (qcap <= 100000n) break;
    const rp = henselRoot(p, 4);
    for (const q of SPLIT) {
      if (q === p) continue;
      const qb = BigInt(q);
      if (qb <= 100000n) continue;
      if (qb > qcap) break;
      const q2 = qb * qb;
      const M = pe * q2;
      if (M > Nmax) break;
      const rq = henselRoot(q, 2);
      for (const sp of [BigInt(rp), pe - BigInt(rp)]) for (const sq of [BigInt(rq), q2 - BigInt(rq)]) {
        const c = crt2(sp, pe, sq, q2);
        if (M <= BigInt(Smax)) {
          const step = Number(M);
          let s0 = Number(c);
          if (s0 < smin) s0 += step * Math.ceil((smin - s0) / step);
          for (let s = s0; s <= Smax; s += step) {
            if (s < 3) continue;
            stats.roots46++;

            const res = testD45(s, 45);
            if (res && res.mult === 22) { if (!hits.has(s)) hits.set(s, res); }
          }
        } else {
          for (const cc of [c, M - c]) if (cc >= 3n && cc <= BigInt(Smax) && cc >= BigInt(smin)) {
            stats.roots46++;
            const s = Number(cc);

            const res = testD45(s, 45);
            if (res && res.mult === 22) { if (!hits.has(s)) hits.set(s, res); }
          }
        }
      }
    }
  }
  // {8,4}: both role assignments
  walk2(Smax, Nmax, SPLIT, 8, 4, Infinity, pmin, pmax, (s) => {
    const res = testD45(s, 45);
    if (res && res.mult === 22) { if (!hits.has(s)) hits.set(s, res); }
  }, smin);
  // {14,2}
  walk2(Smax, Nmax, SPLIT, 14, 2, Infinity, pmin, pmax, (s) => {
    const res = testD45(s, 45);
    if (res && res.mult === 22) { if (!hits.has(s)) hits.set(s, res); }
  }, smin);
  // {44}: single-prime pattern p^44
  {
    for (const p of SPLIT) {
      if (p < pmin || p >= pmax) continue;
      const p44 = BigInt(p) ** 44n;
      if (p44 > Nmax) break;
      const r = henselRoot(p, 44);
      const M = p44;
      for (const b of [BigInt(r), M - BigInt(r)]) {
        if (M <= BigInt(Smax)) {
          const step = Number(M);
          for (let s = Number(b); s <= Smax; s += step) if (s >= 3) {
            const res = testD45(s, 45);
            if (res && res.mult === 22) { if (!hits.has(s)) hits.set(s, res); }
          }
        } else if (b >= 3n && b <= BigInt(Smax)) {
          const res = testD45(Number(b), 45);
          if (res && res.mult === 22) { if (!hits.has(Number(b))) hits.set(Number(b), res); }
        }
      }
    }
  }
  // {21,1}
  walk2(Smax, Nmax, SPLIT, 21, 1, Infinity, pmin, pmax, (s) => {
    const res = testD45(s, 44);
    if (res && res.mult === 22) { if (!hits.has(s)) hits.set(s, res); }
  }, smin);
  // {10,3} and {10,1,1}: walk mod p^10, full cofactor factorization
  {
    for (const p of SPLIT) {
      if (p < pmin || p >= pmax) continue;
      const p10 = BigInt(p) ** 10n;
      if (p10 > Nmax) break;
      const r = henselRoot(p, 10);
      for (const b of [BigInt(r), p10 - BigInt(r)]) {
        if (p10 <= BigInt(Smax)) {
          const step = Number(p10);
          let s0 = Number(b);
          if (s0 < smin) s0 += step * Math.ceil((smin - s0) / step);
          for (let s = s0; s <= Smax; s += step) {
            if (s < 3) continue;
            const res = evaluateFull(s);
            if (res.mult === 22) { if (!hits.has(s)) hits.set(s, res); }
          }
        } else {
          for (const bb of [b, p10 - b]) if (bb >= 3n && bb <= BigInt(Smax) && bb >= BigInt(smin)) {
            const res = evaluateFull(Number(bb));
            if (res.mult === 22) { if (!hits.has(Number(bb))) hits.set(Number(bb), res); }
          }
        }
      }
    }
  }
  // {43}: p^43 <= Nmax possible?
  {
    for (const p of SPLIT) {
      if (BigInt(p) ** 43n <= Nmax) throw new Error('{43} possible at this Smax — handle before trusting absence');
    }
  }
  const sorted = [...hits.keys()].sort((a, b) => a - b);
  console.log(`scan Smax=${Smax.toExponential(2)} p=[${pmin},${pmax === Infinity ? 'inf' : pmax}) smin=${smin} Sbound=${Sbound.toExponential(2)} sieveB=${sieveB.toExponential(2)} split=${SPLIT.length} members46=${stats.members} steps46=${stats.steps46} roots46=${stats.roots46} hits=${sorted.length} (${((Date.now() - t0) / 1000).toFixed(1)}s)`);
  for (const s of sorted) {
    const h = hits.get(s);
    console.log(`HIT mult=22 s=${s} fac=${h.fac.map(([p, e]) => p.toString() + '^' + e.toString()).join(' * ')} D=${h.D} S=${h.S}`);
  }
  return { sorted, hits, stats };
}

function gates() {
  // G1: evaluateFull vs factorS/multFromFac on known spans + random s
  let g1 = 0;
  const known = [3, 48, 63, 915, 309, 14487, 2248083, 73923069, 63977712, 146335776, 2176072747695];
  for (const s of known) {
    const { fac } = factorS(s);
    const ref = multFromFac(fac);
    const got = evaluateFull(s);
    if (got.mult !== ref.mult || got.D !== ref.D || got.S !== ref.S) { console.log(`G1 FAIL s=${s}: ref mult=${ref.mult} D=${ref.D} S=${ref.S}, got mult=${got.mult} D=${got.D} S=${got.S}`); g1++; }
  }
  let seed = 12345;
  const rnd = () => (seed = (seed * 1103515245 + 12345) % 2147483648) / 2147483648;
  for (let i = 0; i < 2000; i++) {
    const s = 3 + Math.floor(rnd() * 2000000);
    const { fac } = factorS(s);
    const ref = multFromFac(fac);
    const got = evaluateFull(s);
    if (got.mult !== ref.mult) { console.log(`G1 FAIL random s=${s}: ref=${ref.mult} got=${got.mult}`); g1++; }
  }
  // G1b: testD45 never false-positives and agrees with evaluateFull when non-null
  let g1b = 0;
  for (let i = 0; i < 3000; i++) {
    const s = 3 + Math.floor(rnd() * 300000);
    const res = testD45(s, 45);
    if (res !== null && res.mult !== 22) { console.log(`G1b FAIL s=${s}: testD45 returned mult=${res.mult}`); g1b++; }
    if (res !== null && evaluateFull(s).mult !== 22) { console.log(`G1b FAIL s=${s}: full says ${evaluateFull(s).mult}`); g1b++; }
  }
  // G2: 3-prime raw members (p^4*q^2*r^2) must appear in the 2-prime raw set
  const SmaxG2 = 10000000;
  const raw2p = new Set();
  {
    const Nmax = BigInt(SmaxG2) * BigInt(SmaxG2) + 8n;
    const SP = sievePrimes(2000).filter(p => p % 8 === 1);
    for (const p of SP) {
      const pe = BigInt(p) ** 4n; if (pe > Nmax) break;
      const rp = henselRoot(p, 4);
      for (const q of SP) { if (q === p) continue; const q2 = BigInt(q) ** 2n; const M = pe * q2; if (M > Nmax) break;
        const rq = henselRoot(q, 2);
        for (const sp of [BigInt(rp), pe - BigInt(rp)]) for (const sq of [BigInt(rq), q2 - BigInt(rq)]) {
          const c = crt2(sp, pe, sq, q2);
          for (const cc of [c, M - c]) if (cc >= 3n && cc <= BigInt(SmaxG2)) raw2p.add(Number(cc));
        }
      }
    }
  }
  let g2 = 0, g2n = 0;
  {
    const Nmax = BigInt(SmaxG2) * BigInt(SmaxG2) + 8n;
    const SP = sievePrimes(2000).filter(p => p % 8 === 1);
    for (const p of SP) {
      const pe = BigInt(p) ** 4n; if (pe > Nmax) break;
      const rp = henselRoot(p, 4);
      for (const q of SP) { if (q === p) continue; const q2 = BigInt(q) ** 2n; if (pe * q2 > Nmax) break;
        for (const r of SP) { if (r === p || r === q) continue; const r2 = BigInt(r) ** 2n; const M = pe * q2 * r2; if (M > Nmax) break;
          const rq = henselRoot(q, 2), rr = henselRoot(r, 2);
          for (const sp of [BigInt(rp), pe - BigInt(rp)]) for (const sq of [BigInt(rq), q2 - BigInt(rq)]) {
            const c2 = crt2(sp, pe, sq, q2);
            for (const sr of [BigInt(rr), r2 - BigInt(rr)]) {
              const c3 = crt2(c2, pe * q2, sr, r2);
              for (const cc of [c3, M - c3]) if (cc >= 3n && cc <= BigInt(SmaxG2)) {
                g2n++;
                if (!raw2p.has(Number(cc))) { console.log(`G2 FAIL: 3-prime member ${cc} not in 2-prime raw`); g2++; }
              }
            }
          }
        }
      }
    }
  }
  // G3: CRT roundtrip on sample {4,2,2} classes
  let g3 = 0;
  for (const [p, q] of [[17, 41], [41, 17], [73, 89], [17, 97]]) {
    const pe = BigInt(p) ** 4n, q2 = BigInt(q) ** 2n;
    const rp = henselRoot(p, 4), rq = henselRoot(q, 2);
    for (const sp of [BigInt(rp), pe - BigInt(rp)]) for (const sq of [BigInt(rq), q2 - BigInt(rq)]) {
      const c = crt2(sp, pe, sq, q2);
      const n = c * c + 8n;
      if (n % pe !== 0n || n % q2 !== 0n) { console.log(`G3 FAIL p=${p} q=${q}`); g3++; }
    }
  }
  console.log(`gates: G1=${g1 === 0 ? 'PASS' : g1 + ' FAIL'} (11 known + 2000 random), G1b=${g1b === 0 ? 'PASS' : g1b + ' FAIL'} (3000 random, no false pos), G2=${g2 === 0 ? 'PASS' : g2 + ' FAIL'} (${g2n} 3-prime members subset-checked), G3=${g3 === 0 ? 'PASS' : g3 + ' FAIL'}`);
  return g1 + g1b + g2 + g3 === 0;
}

if (require.main === module) {
  const mode = process.argv[2];
  if (mode === 'gates') { const ok = gates(); if (!ok) process.exit(1); }
  else if (mode === 'scan') {
    const Smax = Number(process.argv[3]);
    const pmin = Number(process.argv[4] || 0);
    const pmax = Number(process.argv[5] || Infinity);
    const smin = Number(process.argv[6] || 0);
    const Sbound = Number(process.argv[7] || Smax);
    const { sorted, hits } = scan(Smax, pmin, pmax, smin, Sbound);
    for (const s of sorted) {
      const h = hits.get(s);
      const facN = h.fac.map(([p, e]) => [p, Number(e)]);
      const r = verifySpanBig(BigInt(s), facN, { verbose: false });
      console.log(`constructive s=${s}: combos=${r.combos} hits=${r.hits.length} selfConj=${r.selfConj} -> ${r.combos === h.D && r.hits.length === 22 && r.selfConj === h.S ? 'VERIFIED' : 'FAIL'}`);
    }
    if (sorted.length) {
      console.log('JSON ' + JSON.stringify(sorted.map(s => {
        const h = hits.get(s);
        return { s: String(s), mult: 22, D: h.D, S: h.S, fac: h.fac.map(([p, e]) => [p.toString(), Number(e)]) };
      })));
    }
  }
  else if (mode === 'selftest') scan(10000000, 0, Infinity);
  else console.log('usage: gates | scan <Smax> [pmin] [pmax] | selftest');
}
module.exports = { scan, gates, evaluateFull, testD45, walk2 };
