// K1429 kit: [HEURISTIC] sampler. Random non-conic 6-caps of AG(2,8), seed 42, n=10000.
// For each, the maximum PG-arc size reachable as a superset is computed (10 -> hyperoval,
// 6 -> complete PG 6-arc; tested descending 10,9,8,7). Expected: binary {6,10} only.
'use strict';
const { pgSetup } = require('./classify6.js');
const { pairLines } = require('./census.js');
const { conics } = require('./conic_enum.js');

function run(n) {
  const pg = pgSetup(3);
  const {lineThrough, N} = pairLines(3);
  const c = conics(3);
  const inConic = new Set();
  for (const con of c.list) {
    const A = con.aff, m = A.length;
    for (let i=0;i<m;i++) for (let j=i+1;j<m;j++) for (let k=j+1;k<m;k++)
      for (let l=k+1;l<m;l++) for (let x=l+1;x<m;x++) for (let y=x+1;y<m;y++) {
        const s=[A[i],A[j],A[k],A[l],A[x],A[y]].sort((p,r)=>p-r);
        inConic.add(s.join(','));
      }
  }
  const {npts, lineMask} = pg;
  function extendsTo(arr, target) {
    const S = arr.slice();
    let forbidden = 0n;
    for (let i=0;i<S.length;i++) for (let j=i+1;j<S.length;j++)
      forbidden |= lineMask.get(Math.min(S[i],S[j])*npts+Math.max(S[i],S[j]));
    function dfs(size, fmask, last){
      if (size===target) return true;
      for (let p=last+1;p<npts;p++){
        if ((fmask>>BigInt(p))&1n) continue;
        let nf=fmask;
        for (const a of S) nf |= lineMask.get((a<p?a*npts+p:p*npts+a));
        S.push(p);
        const r=dfs(size+1,nf,p);
        S.pop();
        if (r) return true;
      }
      return false;
    }
    return dfs(S.length, forbidden, -1);
  }
  let seed = 42 >>> 0;
  function rnd() { seed |= 0; seed = seed + 0x6D2B79F5 | 0; let t = Math.imul(seed ^ seed>>>15, 1|seed); t = t + Math.imul(t ^ t>>>7, 61|t) ^ t; return ((t ^ t>>>14) >>> 0) / 4294967296; }
  function isCap(s) {
    const sorted = s.slice().sort((p,r)=>p-r);
    for (let i=0;i<sorted.length;i++) for (let j=i+1;j<sorted.length;j++) {
      const m = lineThrough.get(sorted[i]*N+sorted[j]);
      for (let k=0;k<sorted.length;k++){
        if(k===i||k===j) continue;
        if ((m>>BigInt(sorted[k]))&1n) return false;
      }
    }
    return true;
  }
  let tested = 0, tried = 0;
  const maxArcHist = {};
  while (tested < n && tried < n*4000) {
    tried++;
    const s = new Set();
    while (s.size < 6) s.add(Math.floor(rnd()*64));
    const arr = [...s].sort((p,r)=>p-r);
    if (!isCap(arr)) continue;
    if (inConic.has(arr.join(','))) continue;
    tested++;
    let maxArc = 6;
    for (const t of [10,9,8,7]) if (extendsTo(arr, t)) { maxArc = t; break; }
    maxArcHist[maxArc] = (maxArcHist[maxArc]||0)+1;
  }
  return {q: 8, n: tested, tried, seed: 42, maxArcHist,
    binaryOnly: Object.keys(maxArcHist).every(k => k==='6'||k==='10')};
}
module.exports = { run };
if (require.main === module) {
  process.stdout.write(JSON.stringify({sample_q8: run(Number(process.argv[2]||10000))}) + '\n');
}
