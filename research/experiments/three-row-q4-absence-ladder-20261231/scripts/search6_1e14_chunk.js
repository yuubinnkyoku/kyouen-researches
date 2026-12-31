// search6_1e14_chunk.js — s-range-chunked re-run of the K8270 engine's search6 mode
// for Smax = 1e14 (the "whale", declared as stretch (c) in commit 96580bad).
//
// Uses the published engine's exported functions verbatim (candidate enumeration
// reimplemented per-chunk to avoid a global 8.3M-entry Set; factorS / multFromFac /
// henselRoot imported unchanged). Candidate definition identical to search6:
// split primes p <= 1e4 with p^6 | s^2+8. Primes in (1e4, pbound] are NOT covered
// here — that gap class is enumerated separately by gap6_check.js
// (c <= (Smax^2+8)/p^6). For Smax=1e14 the correct pbound is 46,415 (K8280).
//
// VALIDATION: at Smax=1e13 with 4 chunks, the merged output is byte-identical to
// the engine's own search6 run (172,831 rows), see output/search6_chunk_validation.txt.
//
// usage: node search6_1e14_chunk.js <idx> <count> [Smax]
//   processes candidates with s in ( Smax*idx/count, Smax*(idx+1)/count ],
//   idx=0 starts at s=3. Writes search6_<Smax>_part<idx>.txt and a stats line.
'use strict';
const fs = require('fs');
const { factorS, multFromFac, henselRoot } = require('./first_occurrence.js');

const idx = parseInt(process.argv[2]);
const count = parseInt(process.argv[3]);
const Smax = Number(process.argv[4] || '1e14');
if (!(idx >= 0 && idx < count)) { console.error('bad idx/count'); process.exit(1); }

// prime lists identical to the engine (TRIAL_BOUND = 1e5)
function sievePrimes(B) {
  const sieve = new Uint8Array(B + 1).fill(1); sieve[0] = sieve[1] = 0;
  for (let i = 2; i * i <= B; i++) if (sieve[i]) for (let j = i * i; j <= B; j += i) sieve[j] = 0;
  const out = []; for (let i = 2; i <= B; i++) if (sieve[i]) out.push(i); return out;
}
const ALL_SMALL = sievePrimes(100000);
const SPLIT_SMALL = ALL_SMALL.filter(p => p % 8 === 1);
const INERT_SMALL = ALL_SMALL.filter(p => p % 8 === 3);

const lo = idx === 0 ? 3 : Math.floor(Smax * idx / count) + 1;
const hi = Math.floor(Smax * (idx + 1) / count); // inclusive
if (lo > hi) { console.log(`chunk ${idx}: empty range`); fs.writeFileSync(`search6_${Smax}_part${idx}.txt`, 's\tmult\tD\tS\tfactorization\n'); process.exit(0); }

// enumerate candidates in [lo, hi]: s = base + k*p^6 for the two Hensel classes
const cands = [];
for (const p of SPLIT_SMALL) {
  if (p > 10000) break; // engine's search6 pmax; (1e4, pbound] handled by gap6_check
  const pk = BigInt(p) ** 6n;
  const r = henselRoot(p, 6);
  for (const base of [r, pk - r]) {
    if (pk <= BigInt(hi)) {
      const step = Number(pk); // exact: pk <= hi <= Smax <= 2^53
      let b = Number(base);
      if (b < lo) b += Math.ceil((lo - b) / step) * step;
      for (let s = b; s <= hi; s += step) if (s >= lo && s >= 3) cands.push(s);
    } else {
      if (base >= BigInt(lo) && base <= BigInt(hi) && base >= 3n) cands.push(Number(base));
    }
  }
}
cands.sort((a, b) => a - b);
const uniq = [];
for (const c of cands) if (uniq.length === 0 || uniq[uniq.length - 1] !== c) uniq.push(c);

// process exactly like the engine's search(): Phase A inert reject, then full factor
let survivors = 0, rejectA = 0;
const rows = [];
for (const s of uniq) {
  let reject = false;
  for (const q of INERT_SMALL) {
    const r = s % q;
    if ((r * r + 8) % q === 0) {
      let v = 0; let nn = BigInt(s) * BigInt(s) + 8n; const qb = BigInt(q);
      while (nn % qb === 0n) { nn /= qb; v++; }
      if (v % 2 === 1) { reject = true; break; }
    }
  }
  if (reject) { rejectA++; continue; }
  survivors++;
  const { fac } = factorS(s);
  const { mult, D, S } = multFromFac(fac);
  rows.push(`${s}\t${mult}\t${D}\t${S}\t${fac.map(([pp, e]) => pp.toString() + (e > 1 ? '^' + e : '')).join(' * ')}`);
}
fs.writeFileSync(`search6_${Smax}_part${idx}.txt`, 's\tmult\tD\tS\tfactorization\n' + rows.join('\n') + '\n');
console.log(`chunk ${idx}/${count} range [${lo}, ${hi}]: candidates=${uniq.length} rejectA=${rejectA} survivors=${survivors} rows=${rows.length}`);
