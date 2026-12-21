// w40 stream variant of targets.js for q=9 (GF(9)): memory-lean per-orbit counter.
// Reads the sorted-unique 0-containing key file line by line and counts, for each
// G0 pair-orbit rep (a,b), the number of sets containing both points.
// usage: node --max-old-space-size=512 targets_stream.js <q> <keys0-unique-file> <orbits-file>
'use strict';
const fs = require('fs');
const readline = require('readline');
const q = parseInt(process.argv[2]);
const file = process.argv[3];
const NP = q * q * q + q * q + q + 1;
const Wn = Math.ceil(NP / 32);
const reps = [], sizes = [];
for (const line of fs.readFileSync(process.argv[4], 'utf8').trim().split('\n')) {
  const m = line.match(/^REP (\d+),(\d+) SIZE (\d+)$/);
  if (m) { reps.push([+m[1], +m[2]]); sizes.push(+m[3]); }
}
const K = q * q + q - 1;
const popcnt32 = (v) => { v = v - ((v >> 1) & 0x55555555); v = (v & 0x33333333) + ((v >> 2) & 0x33333333); return (((v + (v >> 4)) & 0x0f0f0f0f) * 0x01010101) >> 24; };
const counts = new Array(reps.length).fill(0);
(async () => {
  const rl = readline.createInterface({ input: fs.createReadStream(file), crlfDelay: Infinity });
  let X = 0, badSize = 0, bad0 = 0, badLen = 0;
  for await (const line of rl) {
    if (!line) continue;
    X++;
    if (line.length !== Wn * 8) { badLen++; continue; }
    let sz = 0, has0 = false;
    const w0 = parseInt(line.substr(0, 8), 16) >>> 0;
    if (w0 & 1) has0 = true; else bad0++;
    for (let w = 0; w < Wn; w++) sz += popcnt32(parseInt(line.substr(w * 8, 8), 16) >>> 0);
    if (sz !== K) badSize++;
    for (let i = 0; i < reps.length; i++) {
      const [a, b] = reps[i];
      const wa = a >> 5, wb = b >> 5, ba = 1 << (a & 31), bb = 1 << (b & 31);
      if ((parseInt(line.substr(wa * 8, 8), 16) & ba) && (parseInt(line.substr(wb * 8, 8), 16) & bb)) counts[i]++;
    }
  }
  const C2 = (K - 1) * (K - 2) / 2;
  let sum = 0;
  const out = [];
  out.push('q=' + q + ' X=' + X + ' orbits=' + reps.length + ' K=' + K + ' checks: badLen=' + badLen + ' badSize=' + badSize + ' bad0=' + bad0);
  for (let i = 0; i < reps.length; i++) {
    out.push('REP ' + reps[i][0] + ',' + reps[i][1] + ' SIZE ' + sizes[i] + ' n=' + counts[i]);
    sum += sizes[i] * counts[i];
  }
  const rhs = X * C2;
  out.push('sum(|O_i|*n_i)=' + sum + ' X*C(K-1,2)=' + rhs + ' ' + (sum === rhs ? 'EXACT' : 'MISMATCH'));
  const empty = reps.filter((r, i) => counts[i] === 0);
  out.push('empty_orbits=' + empty.map(r => '(' + r[0] + ',' + r[1] + ')').join(' '));
  console.log(out.join('\n'));
})();
