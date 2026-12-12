const { colFull8 } = require('./colfull8_probe.js');
let res;
try { res = colFull8(7, 13, Date.now() + 1, 'sym', 0); } catch (e) { /* pre-timeout irrelevant */ }
const p = globalThis.__c8probe;
const fs = require('fs');
const out = [];
const { P, pairIdx, n, a, b, forbid, slopeN, slopeD } = p;
for (let c1 = 0; c1 < a; c1++) {
  for (let y = 0; y < b; y++) for (let y2 = y+1; y2 < b; y2++) {
    const pid = c1 * P + pairIdx[y*b+y2];
    for (let pt = 0; pt < n; pt++) {
      const c2 = (pt / b) | 0; if (c2 === c1) continue;
      for (let c3 = 0; c3 < a; c3++) {
        if (c3 === c1 || c3 === c2) continue;
        out.push(`${c1},${y},${y2},${c2},${pt % b},${c3}:${forbid[(pid*n+pt)*a+c3]}:${slopeN[pid*n+pt]}/${slopeD[pid*n+pt]}`);
      }
    }
  }
}
fs.writeFileSync('output/engine_mask_7x13.txt', out.join('\n') + '\n');
console.log('engine mask dumped:', out.length, 'entries');
