// trace_one.js -- dump exact-replay DFS trace for ONE root to a file (sync chunked writes).
// Each visited node: stones,legalCount,canonicalKey(4 lanes)
// Usage: node trace_one.js <lo> <hi> <outFile>
'use strict';
const path = require('path');
const fs = require('fs');
const { Solver, buildCompletionTable } = require(path.join(__dirname, 'jsreplay.js'));
const { wob } = buildCompletionTable();
const orig = Solver.prototype.exactProp;
let buf = [];
let fd = -1;
Solver.prototype.exactProp = function (state, stones, legal, b) {
  const kb = [0, 0, 0, 0];
  this.canonicalRow(state, kb);
  let lc = 0;
  for (let i = 0; i < 4; i++) {
    let x = legal[i] >>> 0;
    x = x - ((x >>> 1) & 0x55555555);
    x = (x & 0x33333333) + ((x >>> 2) & 0x33333333);
    x = (x + (x >>> 4)) & 0x0f0f0f0f;
    lc += (x * 0x01010101) >>> 24;
  }
  buf.push(stones + ',' + lc + ',' + (kb[0] >>> 0) + ',' + (kb[1] >>> 0) + ',' + (kb[2] >>> 0) + ',' + (kb[3] >>> 0));
  if (buf.length >= 8192) { fs.writeSync(fd, buf.join('\n') + '\n'); buf = []; }
  return orig.call(this, state, stones, legal, b);
};
const [, , loS, hiS, outFile] = process.argv;
const loB = BigInt(loS), hiB = BigInt(hiS);
const lo0 = Number(loB & 0xffffffffn), lo1 = Number((loB >> 32n) & 0xffffffffn);
const hi0 = Number(hiB & 0xffffffffn), hi1 = Number((hiB >> 32n) & 0xffffffffn);
const solver = new Solver(22, wob);
fd = fs.openSync(outFile, 'w');
const r = solver.exactReplay(lo0, lo1, hi0, hi1, 5, 15000000);
if (buf.length) fs.writeSync(fd, buf.join('\n') + '\n');
fs.closeSync(fd);
console.log('res=' + r.res + ' nodes=' + r.nodes + ' legal=' + r.legalCount);
