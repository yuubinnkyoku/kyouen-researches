// xcheck_js.js — cross-check headline theorems with the PINNED engine (git-blob 563e361f).
// Uses raw Hraw (no empty-fiber shortcut) exactly as pinned.
const { Hraw } = require('./engine.js');
function partitions(s) {
  const out = [];
  function rec(rem, mx, cur) {
    if (rem === 0) { out.push(cur.slice()); return; }
    for (let x = Math.min(mx, rem); x >= 1; x--) { cur.push(x); rec(rem - x, x, cur); cur.pop(); }
  }
  rec(s, s, []);
  return out.map(p => p.sort((a, b) => b - a));
}
const smax = parseInt(process.argv[2] || '14');
let nTsi = 0, nCpar = 0, nJd = 0, nE0 = 0, nE1 = 0, bad = 0;
let chk = 0;
function mix(v) { chk = (chk * 1000003 + v + 1) | 0; }
for (let s = 1; s <= smax; s++) {
  for (const X of partitions(s)) {
    for (let R = 0; R <= s; R++) {
      for (let z = 0; z <= Math.min(R + 2, 20); z++) {
        const v = Hraw(R, X, z); mix(v); mix(R); mix(z);
        if (v > 2) bad++;
        if (R >= 2 && z >= 2) { nTsi++; if (Hraw(R, X, z) !== Hraw(R - 2, X, z - 2)) bad++; }
        if (R >= 1 && z >= 1) { nCpar++; if ((Hraw(R, X, z) & 1) !== (Hraw(R - 1, X, z - 1) & 1)) bad++; }
      }
    }
    for (let t = 0; t < s; t++) {
      const h1 = Hraw(t + 1, X, 1), g = Hraw(t, X, 0);
      nJd++; if (![[0,0],[1,1],[2,0],[0,2]].some(p => p[0]===h1 && p[1]===g)) bad++;
      nE0++; if (g === 2 && t % 2 === 0) bad++;
      nE1++; if (h1 === 2 && t % 2 === 1) bad++;
      mix(h1 * 4 + g);
    }
  }
}
console.log('JS pinned-engine cross-check smax=' + smax);
console.log('TSI=' + nTsi + ' Cpar=' + nCpar + ' JD=' + nJd + ' E0=' + nE0 + ' E1=' + nE1 + ' BAD=' + bad);
console.log('CHECKSUM=' + chk);
