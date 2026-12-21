'use strict';
// dumpsafe.js — dimbox.js と同じ pass1（unsafe[]昇順パス）で安全マスク全列挙を
// バイナリ(Uint32)でダンプし、さらに全1点局面 {p} の Grundy 値を計算する。
// 用法: node dumpsafe.js <quads.json> <out.bin> [g1.json]
const fs = require('fs');
const q = JSON.parse(fs.readFileSync(process.argv[2], 'utf8'));
const n = q.points;
if (n > 28) throw new Error('n too large');
const quads = q.quad_masks;
const N = 1 << n;
const byHigh = Array.from({ length: n }, () => []);
for (const m of quads) byHigh[31 - Math.clz32(m)].push(m);
const unsafe = new Uint8Array(N);
for (let m = 1; m < N; m++) {
  const h = 31 - Math.clz32(m);
  if (unsafe[m ^ (1 << h)]) { unsafe[m] = 1; continue; }
  const bh = byHigh[h];
  for (let i = 0; i < bh.length; i++) if ((bh[i] & m) === bh[i]) { unsafe[m] = 1; break; }
}
// dump safe masks ascending as Uint32
const safeList = [];
for (let m = 0; m < N; m++) if (!unsafe[m]) safeList.push(m);
const buf = Buffer.allocUnsafe(safeList.length * 4);
safeList.forEach((m, i) => buf.writeUInt32LE(m, i * 4));
fs.writeFileSync(process.argv[3], buf);
console.error('safe count', safeList.length, 'dumped to', process.argv[3]);
if (process.argv[4]) {
  // full mex DP descending (same as dimbox.js pass2)
  const g = new Uint8Array(N);
  for (let m = N - 1; m >= 0; m--) {
    if (unsafe[m]) continue;
    let seen = 0;
    for (let p = 0; p < n; p++) {
      if ((m >>> p) & 1) continue;
      const cm = m | (1 << p);
      if (unsafe[cm]) continue;
      seen |= 1 << g[cm];
    }
    let v = 0; while ((seen >>> v) & 1) v++;
    g[m] = v;
  }
  const [A, B, C] = q.box;
  const pt = (i) => [Math.floor(i / (B * C)), Math.floor((i % (B * C)) / C), (i % (B * C)) % C];
  const g1 = {};
  for (let p = 0; p < n; p++) g1[JSON.stringify(pt(p))] = g[1 << p];
  fs.writeFileSync(process.argv[4], JSON.stringify({ g_empty: g[0], g_single: g1 }, null, 1));
  console.error('g_empty', g[0], 'g1 written to', process.argv[4]);
}
