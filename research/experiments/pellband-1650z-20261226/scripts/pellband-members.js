// pellband-members.js — enumerate Q=p^2 band members (Family A, j=1, h≡3 mod 4)
// via the negative Pell recurrence (x,y) -> (17x+24y, 12x+17y) from (7,5),
// and record p primality (12-base MR: deterministic < 3.3e24, PRP beyond).
// 1820Z addendum: extends the p-primality scan beyond the 1740Z Pell tail
// (HMAX=1e45, 30 members) to 46 members, locating the 4th p-prime member
// (j=42, h ≈ 2.1e63) — the only one beyond 1e45.
// Usage: node pellband-members.js N OUT.json
'use strict';
const { millerRabin } = require('./lib-extra.js');
const fs = require('fs');
const N = parseInt(process.argv[2] || '46');
const OUT = process.argv[3];
if (!OUT) { console.error('usage: node pellband-members.js N OUT.json'); process.exit(1); }
let x = 7n, y = 5n;
const members = [];
for (let j = 1; j <= N; j++) {
  const h = (x - 1n) / 2n, p = y;
  const det = p < 3300000000000000000000000n; // deterministic MR bound 3.3e24
  const prime = millerRabin(p);
  members.push({ j, h: h.toString(), p: p.toString(), pDigits: p.toString().length, pPrime: prime, pVerdict: det ? 'deterministic-MR12' : 'PRP-MR12' });
  if (prime) console.log('member', j, 'p PRIME/PRP', p.toString().length, 'digits, h', h.toString().length, 'digits');
  const nx = 17n * x + 24n * y, ny = 12n * x + 17n * y;
  x = nx; y = ny;
}
const out = { n: N, pPrimeCount: members.filter(m => m.pPrime).length, pPrimeMembers: members.filter(m => m.pPrime).map(m => m.j), members };
fs.writeFileSync(OUT, JSON.stringify(out, null, 1));
console.log('members:', N, 'p-prime:', out.pPrimeMembers.join(','));
