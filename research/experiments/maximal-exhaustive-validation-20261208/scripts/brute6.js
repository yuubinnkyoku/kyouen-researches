'use strict';
// Brute-force enumeration of K-stone maximal safe sets on small N x N, no pruning.
const fs = require('fs');
const N = parseInt(process.argv[2]);
const K = parseInt(process.argv[3]);
const CATALOG = process.argv[4];
const NP = N * N;
const cat = JSON.parse(fs.readFileSync(CATALOG, 'utf8'));
const rich = cat.rich;
const NC = rich.length;
const cpts = rich.map(r => r.pts);
const curvesOf = Array.from({ length: NP }, () => []);
for (let i = 0; i < NC; i++) for (const p of cpts[i]) curvesOf[p].push(i);
let found = 0;
const witnesses = [];
const S = [];
function rec(start) {
  if (S.length === K) {
    // check maximality: every non-stone on some cnt=3 curve
    const inS = new Uint8Array(NP);
    for (const s of S) inS[s] = 1;
    const cnt = new Int32Array(NC);
    for (let i = 0; i < NC; i++) { let c = 0; for (const p of cpts[i]) if (inS[p]) c++; cnt[i] = c; }
    for (let p = 0; p < NP; p++) {
      if (inS[p]) continue;
      let ok = false;
      for (const c of curvesOf[p]) if (cnt[c] === 3) { ok = true; break; }
      if (!ok) return;
    }
    found++;
    witnesses.push(S.slice());
    return;
  }
  for (let s = start; s < NP; s++) {
    // safety: adding s must not create 4 on a rich curve
    let safe = true;
    for (const c of curvesOf[s]) {
      let c0 = 0;
      for (const q of cpts[c]) { if (q === s) continue; if (S.includes(q)) c0++; }
      if (c0 >= 3) { safe = false; break; }
    }
    if (!safe) continue;
    S.push(s);
    rec(s + 1);
    S.pop();
  }
}
rec(0);
console.log(`N=${N} K=${K} brute-force witnesses: ${found}`);
for (const w of witnesses.slice(0, 12)) console.log(' ', w.join(','));
