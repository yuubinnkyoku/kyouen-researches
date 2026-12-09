// pairing_struct.js — 危険組の構造抽出（探索用・閉形式発見の道具）。
// 定数sigmaを書き換えて使用: xy-flip（初期版）→ x-flip で
// 「x辺和集合」構造を発見し、定理4・5（pairing_closed_form.js）へ。
// m=4（xy-flip）: 16組=2C(4,2)対角対和集合+4スライス正方形。
// m=3（x-flip）: 15組=C(6,2) x辺対の和集合。
'use strict';
const { points, forbidden } = require('./boxlib.js');

const m = parseInt(process.argv[2] || '4');
const pts = points(2, 2, m);
const key = p => p.join(',');
const sigma = p => [1 - p[0], p[1], p[2]];
const img = new Map(pts.map(p => [key(p), key(sigma(p))]));
const idx = new Map(pts.map((p, i) => [key(p), i]));

function pairLabel(Q) {
  // Qに含まれるσ対を列挙
  const labels = [];
  const Qs = new Set(Q.map(key));
  for (const p of Q) {
    const q = img.get(key(p));
    if (Qs.has(q)) {
      const z = p[2];
      const isA = (p[0] === 0 && p[1] === 0) || (p[0] === 1 && p[1] === 1);
      labels.push((isA ? 'A' : 'B') + '_' + z);
    }
  }
  return [...new Set(labels)].sort();
}

const n = pts.length;
const quads = [];
for (let i = 0; i < n; i++) for (let j = i + 1; j < n; j++) for (let k = j + 1; k < n; k++) for (let l = k + 1; l < n; l++) {
  const Q = [pts[i], pts[j], pts[k], pts[l]];
  if (!forbidden(...Q)) continue;
  const Qs = new Set(Q.map(key));
  if (!Q.some(p => Qs.has(img.get(key(p))))) continue;
  quads.push({ Q, labels: pairLabel(Q) });
}
console.log('m=' + m + ' dangerous total=' + quads.length + ' (m^2=' + m * m + ')');
const byLabel = {};
for (const q of quads) {
  const lab = q.labels.join('+');
  (byLabel[lab] = byLabel[lab] || []).push(q.Q.map(p => p.join('')).join(' '));
}
for (const lab of Object.keys(byLabel).sort()) {
  console.log('--- ' + lab + ' (' + byLabel[lab].length + ')');
  for (const s of byLabel[lab].sort()) console.log('  ' + s);
}
console.log('DONE');
