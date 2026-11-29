// K1429 kit: multiplicity uniformity check (exhaustive at q=4 and q=8).
// Builds incidence maps k -> count of nonsingular conics containing the k-subset,
// then DFS over all caps of size 3,4,5 and verifies m_3=(q-1)^2, m_4=q-2, m_5=1.
'use strict';
const { GF } = require('./gf.js');
const { conics } = require('./conic_enum.js');
const { pairLines } = require('./census.js');
function check(h) {
  const c = conics(h);
  const q = c.q;
  const maps = {3:new Map(), 4:new Map(), 5:new Map()};
  for (const con of c.list) {
    const A = con.aff, n = A.length;
    for (let i=0;i<n;i++) for (let j=i+1;j<n;j++) {
      const k2 = A[i] + A[j]*64;
      for (let k=j+1;k<n;k++) {
        const k3 = k2 + A[k]*4096;
        maps[3].set(k3, (maps[3].get(k3)||0)+1);
        for (let l=k+1;l<n;l++) {
          const k4 = k3 + A[l]*262144;
          maps[4].set(k4, (maps[4].get(k4)||0)+1);
          for (let m5=l+1;m5<n;m5++) {
            const k5 = k4 + A[m5]*16777216;
            maps[5].set(k5, (maps[5].get(k5)||0)+1);
          }
        }
      }
    }
  }
  const {lineThrough, N} = pairLines(h);
  const expected = {3:(q-1)*(q-1), 4:q-2, 5:1};
  const res = {q, sizes:{}};
  for (const s of [3,4,5]) res.sizes[s] = {caps:0, badMult:0, notInMap:0, multHist:{}};
  const S = [];
  function dfs(last, size, forbidden) {
    if (size >= 3 && size <= 5) {
      const r = res.sizes[size];
      r.caps++;
      const sorted = S.slice().sort((a,b)=>a-b);
      let key = 0; for (let i=0;i<sorted.length;i++) key += sorted[i]*Math.pow(64,i);
      const m = maps[size].get(key);
      if (m === undefined) r.notInMap++;
      else {
        r.multHist[m] = (r.multHist[m]||0)+1;
        if (m !== expected[size]) r.badMult++;
      }
    }
    if (size === 5) return;
    for (let p = last+1; p < N; p++) {
      if ((forbidden >> BigInt(p)) & 1n) continue;
      let nf = forbidden;
      for (const a of S) nf |= lineThrough.get((a<p?a*N+p:p*N+a));
      S.push(p); dfs(p, size+1, nf); S.pop();
    }
  }
  dfs(-1, 0, 0n);
  res.expected = expected;
  res.ok = [3,4,5].every(s => {
    const r = res.sizes[s];
    const keys = Object.keys(r.multHist);
    return r.badMult===0 && r.notInMap===0 && r.caps>0 && keys.length===1 && Number(keys[0])===expected[s];
  });
  return res;
}
module.exports = { check };
if (require.main === module) {
  const out = [];
  for (const h of process.argv.slice(2).map(Number)) out.push(check(h));
  process.stdout.write(JSON.stringify({mult_check: out}) + '\n');
}
