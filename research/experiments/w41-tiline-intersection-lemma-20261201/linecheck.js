// w41 lemma check: for every 0-containing family set B and every t.i. line l, |B∩l| <= q-1.
// usage: node linecheck.js <q> <keys0-unique-file> <board-file>
'use strict';
const fs = require('fs');
const readline = require('readline');
const q = parseInt(process.argv[2]);
const b = fs.readFileSync(process.argv[4], 'utf8').trim().split('\n');
const NP = parseInt(b[0].split(' ')[0]);
const lines = b.slice(1).map(l => l.split(' ').map(Number));
const Wn = Math.ceil(NP / 32);
const lms = lines.map(L => { const m = new Uint32Array(Wn); for (const p of L) m[p >> 5] |= 1 << (p & 31); return m; });
const pop = v => { v = v - ((v >> 1) & 0x55555555); v = (v & 0x33333333) + ((v >> 2) & 0x33333333); return ((v + (v >> 4) & 0x0f0f0f0f) * 0x01010101) >> 24; };
(async () => {
  const rl = readline.createInterface({ input: fs.createReadStream(process.argv[3]), crlfDelay: Infinity });
  let maxv = 0, viol = 0, sets = 0; const hist = {};
  for await (const s of rl) {
    if (!s) continue;
    sets++;
    const W = new Uint32Array(Wn);
    for (let w = 0; w < Wn; w++) W[w] = parseInt(s.substr(w * 8, 8), 16) >>> 0;
    for (let li = 0; li < lms.length; li++) {
      const M = lms[li];
      let c = 0;
      for (let w = 0; w < Wn; w++) c += pop(W[w] & M[w]);
      hist[c] = (hist[c] || 0) + 1;
      if (c > maxv) maxv = c;
      if (c > q - 1) viol++;
    }
  }
  console.log('q=' + q + ' sets=' + sets + ' lines=' + lms.length + ' max|B^l|=' + maxv + ' (q-1=' + (q - 1) + ') violations=' + viol + ' hist=' + JSON.stringify(hist));
})();
