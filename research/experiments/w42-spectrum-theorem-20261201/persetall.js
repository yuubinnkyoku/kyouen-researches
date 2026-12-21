// w42: per-set line-intersection histogram signatures for 0-containing distinct family sets
// usage: node persetall.js <q> <keys0-unique-file> <board-file>
'use strict';
const fs = require('fs'); const readline = require('readline');
const q = parseInt(process.argv[2]);
const b = fs.readFileSync(process.argv[4], 'utf8').trim().split('\n');
const NP = parseInt(b[0].split(' ')[0]);
const lines = b.slice(1).map(l => l.split(' ').map(Number));
const Wn = Math.ceil(NP / 32);
const lms = lines.map(L => { const m = new Uint32Array(Wn); for (const p of L) m[p >> 5] |= 1 << (p & 31); return m; });
const pop = v => { v = v - ((v >> 1) & 0x55555555); v = (v & 0x33333333) + ((v >> 2) & 0x33333333); return ((v + (v >> 4) & 0x0f0f0f0f) * 0x01010101) >> 24; };
(async () => {
  const rl = readline.createInterface({ input: fs.createReadStream(process.argv[3]), crlfDelay: Infinity });
  const bySize = new Map(); let sets = 0;
  for await (const s of rl) {
    if (!s) continue; sets++;
    const W = new Uint32Array(Wn);
    let size = 0;
    for (let w = 0; w < Wn; w++) { W[w] = parseInt(s.substr(w * 8, 8), 16) >>> 0; size += pop(W[w]); }
    const h = new Array(q + 1).fill(0);
    for (let li = 0; li < lms.length; li++) { let c = 0; for (let w = 0; w < Wn; w++) c += pop(W[w] & lms[li][w]); h[c]++; }
    if (!bySize.has(size)) bySize.set(size, new Map());
    const m = bySize.get(size);
    const sig = h.join(',');
    m.set(sig, (m.get(sig) || 0) + 1);
  }
  for (const [size, m] of [...bySize.entries()].sort((a, c) => a[0] - c[0])) {
    console.log('size=' + size + ' nsets=' + [...m.values()].reduce((a, c) => a + c, 0) + ' distinctHists=' + m.size);
    for (const [sig, cnt] of m) console.log('   ' + sig + ' x' + cnt);
  }
  console.log('total sets=' + sets);
})();
