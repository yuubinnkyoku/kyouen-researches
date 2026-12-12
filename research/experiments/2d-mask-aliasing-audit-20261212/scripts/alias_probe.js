'use strict';
// alias_probe.js — demonstrate word1 wraparound aliasing in the published
// 2-word bitOf for n > 64 boards: point i and i+32 share word1 bit (i-32)%32
// for i >= 64 (JS shift count is mod 32). Exhibits a concrete false fire:
// a trigger requiring point A's bit satisfied by point B's bit (B = A+32).
const { genQuads2d } = require('./twod_capacity3.js');
const bitOf = (i) => i < 32 ? [1 << i, 0] : [0, 1 << (i - 32)];
const a = +process.argv[2], b = +process.argv[3];
const n = a * b;
console.log(`board (${a},${b}) n=${n}; 1<<38 === ${1 << 38} === 1<<6 = ${1 << 6}`);
// build triggers exactly as colfull4 does
const { quads, nCol, nCirc } = genQuads2d(a, b);
const trig = Array.from({ length: n }, () => []);
for (const [i, j, k, l] of quads) {
  const bi = bitOf(i), bj = bitOf(j), bk = bitOf(k), bl = bitOf(l);
  trig[i].push([bj[0]|bk[0]|bl[0], bj[1]|bk[1]|bl[1], [j,k,l]]);
  trig[j].push([bi[0]|bk[0]|bl[0], bi[1]|bk[1]|bl[1], [i,k,l]]);
  trig[k].push([bi[0]|bj[0]|bl[0], bi[1]|bj[1]|bl[1], [i,j,l]]);
  trig[l].push([bi[0]|bj[0]|bk[0], bi[1]|bj[1]|bk[1], [i,j,k]]);
}
// find a false fire: trigger of point p containing point A (32<=A<52) whose
// word1 bit equals the bit of some point B = A+32 (64<=B<n), B chosen, A not.
let shown = 0;
for (let p = 0; p < n && shown < 5; p++) {
  for (const [t0, t1, rest] of trig[p]) {
    for (const A of rest) {
      if (A < 32 || A >= 64) continue;
      const B = A + 32;
      if (B >= n) continue;
      // trigger fires if all other points' bits present; test with B's bit
      // substituted for A's. Build masks with all rest points except A,
      // plus B instead of A.
      let m0 = 0, m1 = 0, ok = true;
      for (const q of rest) {
        if (q === A) { const bb = bitOf(B); m0 |= bb[0]; m1 |= bb[1]; continue; }
        const bq = bitOf(q); m0 |= bq[0]; m1 |= bq[1];
      }
      if ((t0 & m0) === t0 && (t1 & m1) === t1) {
        // fires with B in place of A — but would it fire with A itself and no B? (trivially yes)
        // the FALSE fire: A not chosen, B chosen. Check: without A and without B, no fire.
        let m0b = 0, m1b = 0;
        for (const q of rest) { if (q === A) continue; const bq = bitOf(q); m0b |= bq[0]; m1b |= bq[1]; }
        const firesWithoutA = (t0 & m0b) === t0 && (t1 & m1b) === t1;
        if (!firesWithoutA) {
          const bp = bitOf(p);
          console.log(`FALSE FIRE: point p=${p} trigger requires {${rest}} — with A=${A} replaced by B=${B} (bit alias), trigger fires; without A it does not.`);
          shown++;
          break;
        }
      }
    }
    if (shown >= 5) break;
  }
}
console.log(shown > 0 ? `=> aliasing produces false trigger fires on (${a},${b})` : `no false fire exhibited on (${a},${b}) (may still be unsound in principle)`);
