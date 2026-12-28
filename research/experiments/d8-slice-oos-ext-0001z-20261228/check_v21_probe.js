'use strict';
// v2.1 predictions vs saved engine dev signatures (output/probe-r31b.txt, 215 families, k<=12)
const fs = require('fs');
const { d8claim: v21 } = require('./claims_d8_v21.js');
const lines = fs.readFileSync('output/probe-r31b.txt', 'utf8').split('\n').filter(l => l.startsWith('['));
let n = 0, bad = 0; const fails = [];
for (const l of lines) {
  const m = l.match(/^\[(\d+(?:,\d+)*)\]@(\d+) sig=(\d+) dev\{([^}]*)\}/);
  if (!m) continue;
  const X = m[1].split(',').map(Number), s = +m[2], sig = +m[3];
  const dev = new Map((m[4].trim() ? m[4].trim().split(' ') : []).map(t => { const [k, v] = t.split(':').map(Number); return [k, v]; }));
  for (let k = 1; k <= 12; k++) {
    const e = dev.has(k) ? dev.get(k) : sig;
    const got = v21(s, X, k);
    if (got !== e) { bad++; if (fails.length < 30) fails.push('[' + X.join(',') + ']@' + s + ' k' + k + ' v21=' + got + ' e=' + e); }
  }
  n++;
}
console.log('families=' + n + ' points=' + n * 12 + ' bad=' + bad);
fails.forEach(f => console.log('BAD ' + f));
