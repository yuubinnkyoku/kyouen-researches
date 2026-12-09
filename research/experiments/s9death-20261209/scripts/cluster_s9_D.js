// cluster_s9_D.js — D類[1,3,3,2]証人の平行移動正規化クラスタリング。
// 高さ全体を min だけシフトして正規化（安全・極大は平行移動で不変）し、
// 基底パターン数と各パターンの詳細を表示。
'use strict';
const fs = require('fs');
function maskHeights(H) {
  const hs = []; let h = H;
  while (h) { hs.push(31 - Math.clz32(h & -h)); h &= h - 1; }
  return hs;
}
const data = JSON.parse(fs.readFileSync(process.argv[2], 'utf8'));
const target = process.argv[3] ? process.argv[3].split(',').map(Number) : [1,3,3,2];
const prof = data.profiles.find(p => p.profile.join(',') === target.join(','));
if (!prof) { console.log('profile not found'); process.exit(1); }
const bases = new Map();
for (const W of prof.dump) {
  const cols = W.map(maskHeights);
  const all = [].concat(...cols);
  const mn = Math.min(...all);
  const norm = cols.map(c => c.map(h => h - mn).join(',')).join(';');
  if (!bases.has(norm)) bases.set(norm, { count: 0, examples: [], spans: [] });
  const b = bases.get(norm);
  b.count++;
  b.spans.push(mn);
  if (b.examples.length < 2) b.examples.push(W);
}
console.log(JSON.stringify({
  profile: target, total: prof.dump.length, basePatterns: bases.size,
  bases: [...bases.entries()].map(([norm, b]) => ({
    norm, count: b.count, shifts: [...new Set(b.spans)].sort((a, b2) => a - b2),
  })),
}, null, 1));
