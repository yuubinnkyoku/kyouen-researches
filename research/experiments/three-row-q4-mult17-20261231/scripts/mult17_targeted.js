// mult17_targeted.js — exhaustive mult=17 first-occurrence search via pattern analysis.
//
// mult(s) = (D - S)/2 with D = prod_{p=1(8), p^f || s^2+8} (f+1), S = 1 iff all split
// exponents even (K8269). mult(s) = 17  ⟺  D = 34 (S=0) or D = 35 (S=1).
//   D = 34 = 2·17 → patterns {33} (f+1=34), {1,16} (f+1=2,17)
//   D = 35 = 5·7 → patterns {34} (f+1=35), {4,6} (f+1=5,7)
// Superset enumeration (exact mult filter afterwards):
//   {4,6}:  ∃ distinct split p,q: p^6 | s^2+8 and q^4 | s^2+8
//   {1,16}: ∃ split p: p^16 | s^2+8
//   {33}/{34}: flagged if p^33/p^34 <= Smax^2+8 is possible (p >= 17)
//
// Modes:
//   run <Smax>              — enumeration; mult=17 hits + stats
//   verify46 <Smax> [pmin]  — INDEPENDENT verification of the {4,6} enumeration:
//                             derives the pair list its own way, walks the larger of
//                             the two moduli per pair, tests the other by divisibility;
//                             reports every s found; compare with run's raw list.
//   verify116 <Smax>        — independent {1,16} check (direct p^16 divisibility scan
//                             over the p^16 progressions, derived independently)
//   compare <Smax>          — brute-force superset scan vs enumeration (small Smax only)
//   roundtrip               — CRT class identity checks

'use strict';
const { factorS, multFromFac, henselRoot } = require('./first_occurrence.js');

function sievePrimes(B) {
  const comp = new Uint8Array(B + 1);
  const primes = [];
  for (let i = 2; i <= B; i++) {
    if (!comp[i]) { primes.push(i); for (let j = i * i; j <= B && j >= 0; j += i) comp[j] = 1; }
  }
  return primes;
}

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

// dynamic sieve bound: q^4 role needs q <= (Nmax/17^6)^(1/4); p^6 role p <= (Nmax/17^4)^(1/6);
// {1,16} p <= Nmax^(1/16); {33} p <= Nmax^(1/33). The q^4 role dominates.
function makeTables(Smax) {
  const Nmax = BigInt(Smax) * BigInt(Smax) + 8n;
  const qbound = Math.ceil(Math.pow(Number(Nmax / (17n ** 6n)), 0.25)) + 20;
  const sieveB = Math.max(1000000, qbound);
  const ALL = sievePrimes(sieveB);
  const SPLIT = ALL.filter(p => p % 8 === 1);
  const INERT = ALL.filter(p => p % 8 === 3 && p <= 100000);
  return { Nmax, SPLIT, INERT, sieveB, qbound };
}

function inertReject(s, INERT) {
  for (const q of INERT) {
    const r = s % q;
    if ((r * r + 8) % q === 0) {
      let v = 0; let nn = BigInt(s) * BigInt(s) + 8n; const qb = BigInt(q);
      while (nn % qb === 0n) { nn /= qb; v++; }
      if (v % 2 === 1) return true;
    }
  }
  return false;
}
function fmtFac(fac) { return fac.map(([p, e]) => p.toString() + (e > 1 ? '^' + e : '')).join(' * '); }

// ---------------- enumeration (CRT path) ----------------
function enumerate(Smax) {
  const t0 = Date.now();
  const { Nmax, SPLIT, INERT, sieveB } = makeTables(Smax);
  const cands = [];
  let raw46 = 0, raw116 = 0, pairs = 0, rawList46 = [];
  const Sb = BigInt(Smax);

  function checkS(s, why) {
    if (inertReject(s, INERT)) return;
    const { fac } = factorS(s);
    const { mult, D, S } = multFromFac(fac);
    cands.push({ s, mult, D, S, fac: fmtFac(fac), why });
  }

  for (const p of SPLIT) {
    const p6 = BigInt(p) ** 6n;
    if (p6 * 17n ** 4n > Nmax) break;
    const rp = henselRoot(p, 6);
    for (const q of SPLIT) {
      if (q === p) continue;
      const q4 = BigInt(q) ** 4n;
      const M = p6 * q4;
      if (M > Nmax) break;
      pairs++;
      const rq = henselRoot(q, 4);
      for (const sp of [rp, p6 - rp]) for (const sq of [rq, q4 - rq]) {
        const c = crt2(sp, p6, sq, q4);
        if (c >= 3n && c <= Sb) { raw46++; rawList46.push(Number(c)); checkS(Number(c), `${p}^6*${q}^4`); }
        if (M <= Sb) {
          const step = Number(M);
          for (let s = Number(c) + step; s <= Smax; s += step) { raw46++; rawList46.push(s); checkS(s, `${p}^6*${q}^4`); }
        }
      }
    }
  }
  for (const p of SPLIT) {
    const p16 = BigInt(p) ** 16n;
    if (p16 > Nmax) break;
    const r = henselRoot(p, 16);
    for (const b of [r, p16 - r]) {
      if (b >= 3n && b <= Sb) { raw116++; checkS(Number(b), `${p}^16`); }
      if (p16 <= Sb) {
        const step = Number(p16);
        for (let s = Number(b) + step; s <= Smax; s += step) { raw116++; checkS(s, `${p}^16`); }
      }
    }
  }
  let bigPossible = false;
  for (const p of SPLIT) { if (BigInt(p) ** 33n <= Nmax) { bigPossible = true; break; } }
  return { cands, raw46, raw116, pairs, bigPossible, sieveB, elapsed: ((Date.now() - t0) / 1000).toFixed(1), rawList46 };
}

function run(Smax) {
  const { cands, raw46, raw116, pairs, bigPossible, sieveB, elapsed, rawList46 } = enumerate(Smax);
  const hits = cands.filter(c => c.mult === 17);
  console.log(`Smax=${Smax.toExponential(2)} sieveB=${sieveB.toExponential(2)} pairs46=${pairs} raw46=${raw46} raw116=${raw116} inertPass=${cands.length} mult17=${hits.length} bigPossible=${bigPossible} (${elapsed}s)`);
  if (bigPossible) console.log('WARNING: {33}/{34} possible at this Smax — enumeration incomplete!');
  for (const h of hits) console.log(`MULT17 s=${h.s} s^2+8=${h.fac} D=${h.D} S=${h.S} via ${h.why}`);
  for (const c of cands) console.log(`  cand s=${c.s} mult=${c.mult} D=${c.D} S=${c.S} via ${c.why} fac=${c.fac}`);
  return hits;
}

// ---------------- independent {4,6} verification (walk path) ----------------
function verify46(Smax, pmin) {
  const t0 = Date.now();
  const { Nmax, SPLIT } = makeTables(Smax);
  const Sb = BigInt(Smax);
  const found = [];
  let steps = 0, pairsChecked = 0;
  // independent pair derivation: p over ALL split primes with p^6 <= Nmax (no 17^4 pre-filter),
  // q over ALL split primes with q^4 <= Nmax/p^6 (recomputed bound)
  for (const p of SPLIT) {
    if (p < (pmin || 0)) continue;
    const p6 = BigInt(p) ** 6n;
    if (p6 > Nmax) break;
    const rp = henselRoot(p, 6);
    for (const q of SPLIT) {
      if (q === p) continue;
      const q4 = BigInt(q) ** 4n;
      if (p6 * q4 > Nmax) break;
      pairsChecked++;
      const rq = henselRoot(q, 4);
      // walk the larger modulus, test the smaller
      let walkMod, walkRoots, testMod;
      if (p6 >= q4) { walkMod = p6; walkRoots = [rp, p6 - rp]; testMod = q4; }
      else { walkMod = q4; walkRoots = [rq, q4 - rq]; testMod = p6; }
      if (walkMod > Sb) {
        // at most the roots themselves
        for (const b of walkRoots) {
          if (b >= 3n && b <= Sb) {
            const nn = b * b + 8n;
            if (nn % testMod === 0n) { found.push(Number(b)); console.log(`  verify46 HIT s=${Number(b)} (p=${p},q=${q})`); }
            steps++;
          }
        }
      } else {
        const step = Number(walkMod);
        // Number fast path: testMod <= 9.4e7 -> r < testMod, r^2+8 < 9.007e15 = 2^53 (exact)
        const useNum = testMod <= 94000000n;
        const tmN = useNum ? Number(testMod) : 0;
        for (const b of walkRoots) {
          if (useNum) {
            for (let s = Number(b); s <= Smax; s += step) {
              steps++;
              const r = s % tmN;
              if ((r * r + 8) % tmN === 0) { found.push(s); console.log(`  verify46 HIT s=${s} (p=${p},q=${q})`); }
            }
          } else {
            const tmB = testMod;
            for (let s = Number(b); s <= Smax; s += step) {
              steps++;
              const nn = BigInt(s) * BigInt(s) + 8n;
              if (nn % tmB === 0n) { found.push(s); console.log(`  verify46 HIT s=${s} (p=${p},q=${q})`); }
            }
          }
        }
      }
    }
  }
  console.log(`verify46 Smax=${Smax.toExponential(2)} pmin=${pmin || 0}: pairs=${pairsChecked} steps=${steps} hits=${found.length} (${((Date.now() - t0) / 1000).toFixed(1)}s)`);
  return found;
}

// ---------------- independent {1,16} verification ----------------
function verify116(Smax) {
  const { Nmax, SPLIT } = makeTables(Smax);
  const Sb = BigInt(Smax);
  const found = [];
  for (const p of SPLIT) {
    const p16 = BigInt(p) ** 16n;
    if (p16 > Nmax) break;
    const r = henselRoot(p, 16);
    for (const b of [r, p16 - r]) {
      if (b >= 3n && b <= Sb) {
        const nn = b * b + 8n;
        if (nn % p16 === 0n) { found.push(Number(b)); console.log(`  verify116 HIT s=${Number(b)} (p=${p}^16)`); }
      }
      if (p16 <= Sb) {
        const step = Number(p16);
        for (let s = Number(b); s <= Smax; s += step) {
          const nn = BigInt(s) * BigInt(s) + 8n;
          if (nn % p16 === 0n) { found.push(s); console.log(`  verify116 HIT s=${s} (p=${p}^16)`); }
        }
      }
    }
  }
  console.log(`verify116 Smax=${Smax.toExponential(2)}: hits=${found.length}`);
  return found;
}

// ---------------- brute force (small Smax) ----------------
function bruteSuperset(Smax) {
  const { SPLIT } = makeTables(Smax);
  const out = [];
  for (let s = 3; s <= Smax; s++) {
    const n = BigInt(s) * BigInt(s) + 8n;
    let sixP = null, fourQ = false, sixteen = false;
    for (const p of SPLIT) {
      const p6 = BigInt(p) ** 6n;
      if (p6 > n) break;
      if (n % p6 === 0n) {
        sixP = p;
        for (const q of SPLIT) {
          if (q === p) continue;
          const q4 = BigInt(q) ** 4n;
          if (q4 > n) break;
          if (n % q4 === 0n) { fourQ = true; break; }
        }
        const p16 = p6 * p6;
        if (p16 <= n && n % p16 === 0n) sixteen = true;
        if (fourQ || sixteen) break;
      }
    }
    if ((sixP !== null && fourQ) || sixteen) out.push(s);
  }
  return out;
}
function compare(Smax) {
  const { cands, rawList46 } = enumerate(Smax);
  const enumRaw = new Set(rawList46);
  const bf = bruteSuperset(Smax);
  const bSet = new Set(bf);
  let miss = 0;
  for (const s of bSet) if (!enumRaw.has(s)) { miss++; console.log(`  IN BRUTE NOT ENUM46: s=${s}`); }
  // brute superset includes {1,16} members too; enum raw46 list is only {4,6}.
  // for a clean compare, restrict brute to the {4,6} condition:
  const bf46 = [];
  for (const s of bf) {
    const n = BigInt(s) * BigInt(s) + 8n;
    const { SPLIT } = makeTables(Smax);
    let ok = false;
    for (const p of SPLIT) {
      const p6 = BigInt(p) ** 6n; if (p6 > n) break;
      if (n % p6 !== 0n) continue;
      for (const q of SPLIT) { if (q === p) continue; const q4 = BigInt(q) ** 4n; if (q4 > n) break; if (n % q4 === 0n) { ok = true; break; } }
      if (ok) break;
    }
    if (ok) bf46.push(s);
  }
  const b46 = new Set(bf46);
  let missE = 0, missB = 0;
  for (const s of b46) if (!enumRaw.has(s)) { missE++; console.log(`  MISS in enum: s=${s}`); }
  for (const s of enumRaw) if (!b46.has(s)) { missB++; console.log(`  EXTRA in enum: s=${s}`); }
  console.log(`compare@${Smax.toExponential(2)}: enum46=${enumRaw.size} brute46=${b46.size} missE=${missE} missB=${missB} ${missE + missB === 0 ? 'PASS' : 'FAIL'}`);
  return missE + missB === 0;
}

function roundtrip() {
  let ok = 0, bad = 0;
  const testPairs = [[17, 41], [41, 17], [17, 73], [73, 89], [89, 17], [41, 97], [113, 17]];
  for (const [p, q] of testPairs) {
    const rp = henselRoot(p, 6), rq = henselRoot(q, 4);
    const p6 = BigInt(p) ** 6n, q4 = BigInt(q) ** 4n;
    for (const sp of [rp, p6 - rp]) for (const sq of [rq, q4 - rq]) {
      const c = crt2(sp, p6, sq, q4);
      const nn = c * c + 8n;
      if (nn % p6 === 0n && nn % q4 === 0n) ok++; else { bad++; console.log(`ROUNDTRIP FAIL p=${p} q=${q}`); }
    }
  }
  const p = 17, q = 41;
  const rp = henselRoot(p, 6), rq = henselRoot(q, 4);
  const p6 = BigInt(p) ** 6n, q4 = BigInt(q) ** 4n;
  const M = Number(p6 * q4);
  const Smax = 1e12;
  let enumCount = 0;
  for (const sp of [rp, p6 - rp]) for (const sq of [rq, q4 - rq]) {
    const c = Number(crt2(sp, p6, sq, q4));
    for (let s = c; s <= Smax; s += M) if (s >= 3) enumCount++;
  }
  let directCount = 0;
  for (const b of [rp, p6 - rp]) {
    for (let s = Number(b); s <= Smax; s += Number(p6)) {
      const nn = BigInt(s) * BigInt(s) + 8n;
      if (nn % q4 === 0n) directCount++;
    }
  }
  console.log(`roundtrip: ${ok} CRT classes OK, ${bad} fails; containment (17^6,41^4)@1e12: enum=${enumCount} direct=${directCount} ${enumCount === directCount ? 'MATCH' : 'MISMATCH'}`);
  return bad === 0 && enumCount === directCount;
}

if (require.main === module) {
const mode = process.argv[2];
if (mode === 'run') run(Number(process.argv[3]));
else if (mode === 'verify46') verify46(Number(process.argv[3]), Number(process.argv[4] || 0));
else if (mode === 'verify116') verify116(Number(process.argv[3]));
else if (mode === 'compare') compare(Number(process.argv[3]));
else if (mode === 'roundtrip') roundtrip();
else console.log('usage: run <Smax> | verify46 <Smax> [pmin] | verify116 <Smax> | compare <Smax> | roundtrip');

}
module.exports = { enumerate, verify46, verify116, bruteSuperset, compare, roundtrip, makeTables, inertReject, crt2, henselRoot };
