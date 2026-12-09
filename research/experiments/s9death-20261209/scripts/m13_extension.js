// m13_extension.js — m=12の224証人をm=13盤(高さ0..12)にそのまま置いた場合、
// 新しく空く高さ12の点が各非満杯列でブロックされるかを判定し、死滅機構を集計。
// ブロック機構も分類: (b) pair-sum並行移動 / (c1) / (c2) / 不可能(延伸不能)
'use strict';
const fs = require('fs');
function mh(H) { const hs = []; let h = H; while (h) { hs.push(31 - Math.clz32(h & -h)); h &= h - 1; } return hs; }
function ps(H) { const hs = mh(H); const o = []; for (let i = 0; i < hs.length; i++) for (let j = i + 1; j < hs.length; j++) o.push(hs[i] + hs[j]); return o; }
function classOf(p) {
  const s = [...p].sort((a, b) => a - b).join(',');
  if (s === '2,2,2,3') return 'C';
  if (s === '1,2,3,3') { const i1 = p.indexOf(1), i2 = p.indexOf(2); return (i1 ^ i2) === 3 ? 'D' : 'B'; }
  return s;
}
const data = JSON.parse(fs.readFileSync(process.argv[2], 'utf8'));
const res = {};
let tot = 0, ext = 0;
for (const prof of data.profiles) {
  if (!prof.dump) continue;
  const cls = classOf(prof.profile);
  for (const W of prof.dump) {
    tot++;
    const H = W.map(mh), PS = W.map(ps);
    const Ey0 = W[0] & W[1], Ey1 = W[2] & W[3], Ex0 = W[0] & W[2], Ex1 = W[1] & W[3];
    let ok = true; const mechs = [];
    for (let i = 0; i < 4; i++) {
      const k = H[i].length;
      if (k === 3) continue; // 自己ブロック
      const mset = [];
      // (b): s - a = 12, s ∈ PS(j), a ∈ H(i)
      for (let j = 0; j < 4; j++) {
        if (j === i) continue;
        for (const s of PS[j]) for (const a of H[i]) if (s - a === 12) mset.push(`b${j}`);
      }
      const c1act = (i >> 1 === 0 ? Ey1 !== 0 : Ey0 !== 0);
      const c2act = ((i & 1) === 0 ? Ex1 !== 0 : Ex0 !== 0);
      if (c1act && ((W[i ^ 1] >> 12) & 1)) mset.push('c1');
      if (c2act && ((W[i ^ 2] >> 12) & 1)) mset.push('c2');
      if (mset.length === 0) { ok = false; }
      mechs.push({ i, k, m: [...new Set(mset)] });
    }
    if (ok) ext++;
    const r = res[cls] = res[cls] || { n: 0, ext: 0, failCols: {} };
    r.n++;
    if (ok) r.ext++;
    for (const mm of mechs) if (mm.m.length === 0) {
      const key = `k${mm.k}`;
      r.failCols[key] = (r.failCols[key] || 0) + 1;
    }
  }
}
console.log(JSON.stringify({ tot, ext, res }, null, 1));
