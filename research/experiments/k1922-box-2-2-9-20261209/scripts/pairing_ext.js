// pairing_ext.js — 危険組数の閉形式予想の追加検証（K1925観察の外挿）。
// x-flip/y-flip = m(2m-1)、xy-flip = m² の予想を m=10..14 で検査する。
// 危険組 := 禁止4点組Qで{p,σ(p)}⊆Qとなるもの（pairing.jsと同一定義）。
'use strict';
const { points, forbidden } = require('./boxlib.js');

const SIGMAS = {
  'x-flip': p => [1 - p[0], p[1], p[2]],
  'y-flip': p => [p[0], 1 - p[1], p[2]],
  'xy-flip': p => [1 - p[0], 1 - p[1], p[2]],
};

function dangerousCount(m, sigma) {
  const pts = points(2, 2, m);
  const key = p => p.join(',');
  const img = new Map(pts.map(p => [key(p), key(sigma(p, m))]));
  let cnt = 0;
  const n = pts.length;
  for (let i = 0; i < n; i++) for (let j = i + 1; j < n; j++) for (let k = j + 1; k < n; k++) for (let l = k + 1; l < n; l++) {
    const Q = [pts[i], pts[j], pts[k], pts[l]];
    if (!forbidden(...Q)) continue;
    const Qs = new Set(Q.map(key));
    if (Q.some(p => Qs.has(img.get(key(p))))) cnt++;
  }
  return cnt;
}

const out = {};
for (const m of [10, 11, 12, 13, 14]) {
  out[m] = {};
  for (const [name, sig] of Object.entries(SIGMAS)) {
    const dq = dangerousCount(m, sig);
    const pred = name === 'xy-flip' ? m * m : m * (2 * m - 1);
    out[m][name] = { dangerous_quads: dq, predicted: pred, match: dq === pred };
  }
  console.log(JSON.stringify({ m, ...out[m] }));
}
console.log('ALL_MATCH:', Object.values(out).every(mm => Object.values(mm).every(v => v.match)));
console.log(JSON.stringify(out));
console.log('DONE');
