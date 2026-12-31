// window_scan.js — naive-engine scan of an explicit s-window [lo, hi].
// Identical candidate logic to the published search6_1e14_chunk.js
// (validated byte-identical vs the K8270 engine at 1e13, 172,831 rows):
// candidates = s in [lo, hi] with some split prime p <= 1e4, p^6 | s^2+8;
// Phase A inert reject; survivors fully factored (engine factorS verbatim).
// usage: node window_scan.js <lo> <hi> <outFile>
'use strict';
const fs = require('fs');
const { factorS, multFromFac, henselRoot } = require('./first_occurrence.js');
const lo = Number(process.argv[2]), hi = Number(process.argv[3]), outFile = process.argv[4];
if (!(lo >= 3 && hi >= lo)) { console.error('bad lo/hi'); process.exit(1); }
function sievePrimes(B) {
  const sieve = new Uint8Array(B + 1).fill(1); sieve[0] = sieve[1] = 0;
  for (let i = 2; i * i <= B; i++) if (sieve[i]) for (let j = i * i; j <= B; j += i) sieve[j] = 0;
  const out = []; for (let i = 2; i <= B; i++) if (sieve[i]) out.push(i); return out;
}
const ALL_SMALL = sievePrimes(100000);
const SPLIT_SMALL = ALL_SMALL.filter(p => p % 8 === 1);
const INERT_SMALL = ALL_SMALL.filter(p => p % 8 === 3);
const cands = [];
for (const p of SPLIT_SMALL) {
  if (p > 10000) break;
  const pk = BigInt(p) ** 6n;
  const r = henselRoot(p, 6);
  for (const base of [r, pk - r]) {
    if (pk <= BigInt(hi)) {
      const step = Number(pk);
      let b = Number(base);
      if (b < lo) b += Math.ceil((lo - b) / step) * step;
      for (let s = b; s <= hi; s += step) if (s >= lo && s >= 3) cands.push(s);
    } else {
      if (base >= BigInt(lo) && base <= BigInt(hi) && base >= 3n) cands.push(Number(base));
    }
  }
}
cands.sort((a, b) => a - b);
const uniq = []; for (const c of cands) if (uniq.length === 0 || uniq[uniq.length - 1] !== c) uniq.push(c);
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
fs.writeFileSync(outFile, rows.join('\n') + '\n');
console.log(`window [${lo}, ${hi}]: candidates=${uniq.length} rejectA=${rejectA} survivors=${survivors} rows=${rows.length}`);
