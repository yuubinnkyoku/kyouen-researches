'use strict'; 
// dumpsafe_dfs.js — canonical DFS（dimgrundy_big.jsと同一探索）で全安全
// マスクを列挙し、昇順ソート済みUint32バイナリとしてダンプする。
// 2^n配列が作れない大きい箱（n>24）向けのdumpsafe.js代替。
// 出力マスク列はverify_grundy(.py|_exact.py)の入力と同一形式。
//
// 用法: node dumpsafe_dfs.js <quads.json> <out.bin>
const fs = require('fs');
const q = JSON.parse(fs.readFileSync(process.argv[2], 'utf8'));
const outPath = process.argv[3];
const n = q.points;
if (n > 32) throw new Error('n too large');
const quads = q.quad_masks.map((m) => m | 0);
const at = Array.from({ length: n }, () => []);
for (const m of quads) for (let p = 0; p < n; p++) if ((m >>> p) & 1) at[p].push(m);
function safeAdd(Sm, i) {
  const ai = at[i];
  const Si = (Sm | (1 << i)) >>> 0;
  for (let k = 0; k < ai.length; k++) if ((ai[k] & Si) === ai[k]) return false;
  return true;
}
let buf = Buffer.allocUnsafe(1 << 24); // grows below
let count = 0;
function ensure(extra) {
  if ((count + extra) * 4 <= buf.length) return;
  let cap = buf.length;
  while ((count + extra) * 4 > cap) cap *= 2;
  const grown = Buffer.allocUnsafe(cap);
  buf.copy(grown, 0, 0, count * 4);
  buf = grown;
}
function dfs(Sm, last) {
  ensure(1);
  buf.writeUInt32LE(Sm >>> 0, count * 4);
  count++;
  for (let i = last + 1; i < n; i++) {
    if (safeAdd(Sm, i)) dfs((Sm | (1 << i)) >>> 0, i);
  }
}
dfs(0, -1);
// sort ascending (uint32) then write
const arr = new Uint32Array(count);
for (let i = 0; i < count; i++) arr[i] = buf.readUInt32LE(i * 4);
arr.sort();
const out = Buffer.from(arr.buffer, arr.byteOffset, count * 4);
fs.writeFileSync(outPath, out);
console.error('safe count', count, 'dumped to', outPath);
