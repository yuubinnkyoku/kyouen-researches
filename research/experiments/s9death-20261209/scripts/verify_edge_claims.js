// verify_edge_claims.js — 224証人における構造クレームの精密検証。
// クレーム:
//  D類: エッジは(j,q)と(j,p)の両方（k=2列が両k=3列と高さ共有）・k=1列は誰とも共有しない
//  B類: エッジは(p,q)と(j,q)（col構造に対応）・k=1列は誰とも共有しない
//  C類: k=3列と2つのk=2列が共有（エッジ2本ともk=3列経由）
//  さらに: 全224で「y辺1本+x辺1本」恰好、過剰共有の禁止など
'use strict';
const fs = require('fs');
function maskHeights(H) {
  const hs = []; let h = H;
  while (h) { hs.push(31 - Math.clz32(h & -h)); h &= h - 1; }
  return hs;
}
function classOf(p) {
  const s = [...p].sort((a, b) => a - b).join(',');
  if (s === '0,3,3,3') return 'A';
  if (s === '2,2,2,3') return 'C';
  if (s === '1,2,3,3') {
    const i1 = p.indexOf(1), i2 = p.indexOf(2);
    return (i1 ^ i2) === 3 ? 'D' : 'B';
  }
  return '?';
}
const data = JSON.parse(fs.readFileSync(process.argv[2], 'utf8'));
const stats = { D: { n: 0, edgePairs: {}, iShares: 0 }, B: { n: 0, edgePairs: {}, iShares: 0 }, C: { n: 0, edgePairs: {}, shares: {} } };
let yx = { '11': 0 };
for (const prof of data.profiles) {
  if (!prof.dump) continue;
  const cls = classOf(prof.profile);
  for (const W of prof.dump) {
    const H = W.map(x => new Set(maskHeights(x)));
    const inter = (a, b) => [...H[a]].filter(h => H[b].has(h)).length;
    // 6列対の共有数
    const pairs = {};
    for (let a = 0; a < 4; a++) for (let b = a + 1; b < 4; b++) pairs[`${a}${b}`] = inter(a, b);
    // y辺: (0,1)&(2,3) / x辺: (0,2)&(1,3) — 安全上両立禁止
    const Ey0 = pairs['01'] > 0, Ey1 = pairs['23'] > 0;
    const Ex0 = pairs['02'] > 0, Ex1 = pairs['13'] > 0;
    const nY = (Ey0 ? 1 : 0) + (Ey1 ? 1 : 0), nX = (Ex0 ? 1 : 0) + (Ex1 ? 1 : 0);
    yx[`${nY}${nX}`] = (yx[`${nY}${nX}`] || 0) + 1;
    const key = Object.entries(pairs).filter(([, v]) => v > 0).map(([k, v]) => `${k}:${v}`).sort().join('|');
    const st = stats[cls];
    if (!st) continue;
    st.n++;
    st.edgePairs[key] = (st.edgePairs[key] || 0) + 1;
    if (cls === 'D' || cls === 'B') {
      const i1 = prof.profile.indexOf(1);
      const shares = ['0123'.split('').map(Number).filter(c => c !== i1 && inter(Math.min(i1, c), Math.max(i1, c)) > 0).length];
      if (shares[0] > 0) st.iShares++;
    }
    if (cls === 'C') {
      const i3 = prof.profile.indexOf(3);
      const n3shares = [0, 1, 2, 3].filter(c => c !== i3 && inter(Math.min(i3, c), Math.max(i3, c)) > 0).length;
      st.shares[n3shares] = (st.shares[n3shares] || 0) + 1;
    }
  }
}
console.log(JSON.stringify({ yxPattern: yx, stats }, null, 1));
