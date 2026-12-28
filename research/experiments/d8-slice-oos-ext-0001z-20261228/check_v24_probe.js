'use strict';
// v2.4 predictions vs saved engine dev signatures across all probe outputs.
// dev value 'f' denotes flip = (sigma+1)%2. Per-file KMAX (probe scan depth).
const fs = require('fs');
const { d8claim: v24 } = require('./claims_d8_v24.js');
const files = {
  'output/probe-p4.txt': 12, 'output/probe-p4d.txt': 12, 'output/probe-p4e.txt': 12,
  'output/probe-r31b.txt': 12, 'output/probe-r31c.txt': 12,
  'output/probe-r41.txt': 12, 'output/probe-r42.txt': 10,
  'output/probe-wlaw2.txt': 12, 'output/probe-j21.txt': 12
};
let n = 0, bad = 0; const fails = [];
for (const [f, KMAX] of Object.entries(files)) {
  const lines = fs.readFileSync(f, 'utf8').split('\n').filter(l => l.includes(']@') && l.includes('dev{'));
  for (const l of lines) {
    const m = l.match(/(\d+(?:,\d+)*)\]@(\d+) sig=(\d+) dev\{([^}]*)\}/);
    if (!m) continue;
    const X = m[1].split(',').map(Number), s = +m[2], sig = +m[3];
    const flip = (sig + 1) % 2;
    const dev = new Map((m[4].trim() ? m[4].trim().split(' ') : []).map(t => { const [k, v] = t.split(':'); return [+k, v === 'f' ? flip : +v]; }));
    for (let k = 1; k <= KMAX; k++) {
      const e = dev.has(k) ? dev.get(k) : sig;
      const got = v24(s, X, k);
      if (got !== e) { bad++; if (fails.length < 30) fails.push(f + ' [' + X.join(',') + ']@' + s + ' k' + k + ' v24=' + got + ' e=' + e); }
    }
    n++;
  }
}
console.log('families=' + n + ' bad=' + bad);
fails.forEach(f => console.log('BAD ' + f));
