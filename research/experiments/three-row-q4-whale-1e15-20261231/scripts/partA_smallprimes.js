// partA_smallprimes.js — direct factoring of the search6 candidate set at Smax
// restricted to split primes p in [41, 1e4] (the 17-progression is handled by
// whale6_patterns.js; gap primes (1e4, pbound] by gap6_check.js).
// Usage: node partA_smallprimes.js <Smax> <outFile>
'use strict';
const { addProgressions, factorS, multFromFac } = require('./first_occurrence.js');
function sieve(B) {
  const s = new Uint8Array(B + 1).fill(1); s[0] = s[1] = 0;
  for (let i = 2; i * i <= B; i++) if (s[i]) for (let j = i * i; j <= B; j += i) s[j] = 0;
  const out = []; for (let i = 0; i <= B; i++) if (s[i]) out.push(i); return out;
}
const Smax = Number(process.argv[2]);
const outFile = process.argv[3];
const pbound = Math.floor(Math.pow(Smax * Smax + 8, 1 / 6));
const plist = sieve(10000).filter(p => p % 8 === 1 && p >= 41 && p <= Math.min(10000, pbound));
console.log(`partA: Smax=${Smax.toExponential(2)} split primes in [41, ${Math.min(10000, pbound)}]: ${plist.length}`);
const set = new Set();
for (const p of plist) addProgressions(set, p, 6, Smax);
const cands = [...set].sort((a, b) => a - b);
console.log(`partA: ${cands.length} candidates`);
const fs = require('fs');
const out = ['s\tmult\tD\tS\tfactorization'];
let survivors = 0;
const hist = new Map();
const t0 = Date.now();
for (const s of cands) {
  try {
    const { fac } = factorS(s);
    const { mult, D, S } = multFromFac(fac);
    survivors++;
    hist.set(mult, (hist.get(mult) || 0) + 1);
    out.push(`${s}\t${mult}\t${D}\t${S}\t${fac.map(([p, e]) => p.toString() + (e > 1 ? '^' + e : '')).join(' * ')}`);
  } catch (err) { console.error(`FACTOR FAIL s=${s}: ${err.message}`); process.exit(1); }
}
console.log(`partA: factored ${survivors} in ${((Date.now() - t0) / 1000).toFixed(1)}s`);
fs.writeFileSync(outFile, out.join('\n') + '\n');
console.log('mult histogram: ' + [...hist.entries()].sort((a, b) => a[0] - b[0]).map(([m, c]) => m + ':' + c).join(' '));
const F6 = [35, 49, 70, 98, 105, 126, 140, 147, 175, 189, 196];
for (const m of F6) if (hist.has(m)) console.log(`F6 HIT mult=${m}: ${hist.get(m)} spans`);
console.log(F6.every(m => !hist.has(m)) ? 'NO F6 mults in partA: PASS' : 'F6 HITS PRESENT (see above)');
