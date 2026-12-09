'use strict';
// dumpsafe_big.js — 大きい箱（n≤32）の安全マスク族をdimgrundy_big.jsと同じ
// canonical DFSで列挙し、Uint32昇順バイナリでダンプする（dumpsafe.jsは
// 2^n配列のためn≤28制限がある）。verify_grundy.py V1-V6の入力用。
// 用法: node dumpsafe_big.js <quads.json> <out.bin>
const fs = require('fs');
const q = JSON.parse(fs.readFileSync(process.argv[2], 'utf8'));
const n = q.points;
if (n > 32) throw new Error('n too large');
const quads = q.quad_masks.map((m) => m | 0);
const at = Array.from({ length: n }, () => []);
for (const m of quads) for (let p = 0; p < n; p++) if ((m >>> p) & 1) at[p].push(m);
function safeAdd(Sm, i) {
  const ai = at[i];
  const Si = Sm | (1 << i);
  for (let k = 0; k < ai.length; k++) if ((ai[k] & Si) === ai[k]) return false;
  return true;
}
let masksF = new Uint32Array(1 << 24);
let maskCount = 0;
function dfs(Sm, last) {
  if (maskCount >= masksF.length) {
    const grown = new Uint32Array(masksF.length * 2);
    grown.set(masksF);
    masksF = grown;
  }
  masksF[maskCount++] = Sm >>> 0;
  for (let i = last + 1; i < n; i++) if (safeAdd(Sm, i)) dfs(Sm | (1 << i), i);
}
dfs(0, -1);
masksF.subarray(0, maskCount).sort();
const fd = fs.openSync(process.argv[3], 'w');
const buf = Buffer.from(masksF.buffer, 0, maskCount * 4);
fs.writeSync(fd, buf);
fs.closeSync(fd);
console.log(`safe=${maskCount} -> ${process.argv[3]}`);
