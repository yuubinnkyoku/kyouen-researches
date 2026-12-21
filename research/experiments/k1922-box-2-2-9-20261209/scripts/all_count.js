// all_count.js — 全10不動点なし等長対合の危険組数 m=2..MMAX（z-halfturn/z-flip/transpose/anti-transposeは偶数mのみ）
'use strict';
const { points, forbidden } = require('./boxlib.js');
const SIGMAS = {
  'x-flip': (p, m) => [1 - p[0], p[1], p[2]],
  'y-flip': (p, m) => [p[0], 1 - p[1], p[2]],
  'xy-flip': (p, m) => [1 - p[0], 1 - p[1], p[2]],
  'xz-flip': (p, m) => [1 - p[0], p[1], m - 1 - p[2]],
  'yz-flip': (p, m) => [p[0], 1 - p[1], m - 1 - p[2]],
  'antipodal': (p, m) => [1 - p[0], 1 - p[1], m - 1 - p[2]],
  'z-halfturn': (p, m) => [p[0], p[1], (p[2] + (m >> 1)) % m],
  'z-flip': (p, m) => [p[0], p[1], m - 1 - p[2]],
  'transpose-z-flip': (p, m) => [p[1], p[0], m - 1 - p[2]],
  'anti-transpose-z-flip': (p, m) => [1 - p[1], 1 - p[0], m - 1 - p[2]],
};
const EVEN_ONLY = new Set(['z-halfturn', 'z-flip', 'transpose-z-flip', 'anti-transpose-z-flip']);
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
const MMAX = parseInt(process.argv[2] || '16');
const res = {};
for (let m = 2; m <= MMAX; m++) {
  res[m] = {};
  for (const [name, sig] of Object.entries(SIGMAS)) {
    if (EVEN_ONLY.has(name) && m % 2) continue;
    res[m][name] = dangerousCount(m, sig);
  }
  console.log('m=' + m + ': ' + Object.entries(res[m]).map(([k,v])=>k+'='+v).join(' '));
}
for (const name of Object.keys(SIGMAS)) {
  const seq = [];
  for (let m = 2; m <= MMAX; m++) { if (res[m][name] !== undefined) seq.push('m'+m+':'+res[m][name]); }
  console.log(name + ': ' + seq.join(' '));
}
console.log('DONE');
