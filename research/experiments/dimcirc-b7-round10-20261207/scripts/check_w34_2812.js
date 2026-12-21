// check_w34_2812.js — rigorous: does any Sum2-feasible W+2 exist in B(2,8,12)?
// Complete scan over ALL pairs (p,q) not in W with explicit row-cap and joint-Sum2 logic.
'use strict';
const fs = require('fs');
const cat = JSON.parse(fs.readFileSync('cat_2_8_12.json','utf8'));
const [a,b,m] = cat.box; const N = cat.n_points; const U = 2*m-3;
const W = JSON.parse(fs.readFileSync('witness_2_8_12_32_recovered.json','utf8')).witness;
const rowOf=p=>(p%2)*b+((p>>1)%b), zOf=p=>Math.floor(p/(2*b));
const rows = Array.from({length:2*b},()=>[]);
for (const p of W) rows[rowOf(p)].push(zOf(p));
console.error('W row sizes:', rows.map(r=>r.length).join(''));
function pairSums(zs){const o=[];for(let i=0;i<zs.length;i++)for(let j=i+1;j<zs.length;j++)o.push(zs[i]+zs[j]);return o;}
const wSums=new Set();
for (const r of rows) for (const s of pairSums(r)) wSums.add(s);
console.error('W sums used:', wSums.size, '/', U, 'free:', [...Array(U).keys()].map(i=>i+1).filter(s=>!wSums.has(s)));
const quadIdx = Array.from({length:N},()=>[]);
cat.quads.forEach((q,qi)=>q.forEach(p=>quadIdx[p].push(qi)));
const qc = new Int32Array(cat.quads.length);
for (const p of W) for (const qi of quadIdx[p]) qc[qi]++;
let feasible=0, bestViol=1e9, bestPair=null;
const results=[];
for (let p=0;p<N;p++){
  if (W.includes(p)) continue;
  for (let q=p+1;q<N;q++){
    if (W.includes(q)) continue;
    const rp=rowOf(p), rq=rowOf(q);
    // row cap: new size <= 3
    const addP = rows[rp].length + (rp===rq?2:1);
    if (addP>3) continue;
    if (rp!==rq && rows[rq].length+1>3) continue;
    // joint sums: all new pair sums (within-row incl. mutual if same row)
    const newPts=[[p,rp],[q,rq]];
    const sums=[]; let ok=true;
    for (let i=0;i<2;i++){
      const [pp,r]=newPts[i]; const z=zOf(pp);
      for (const zz of rows[r]) { const s=z+zz; if (s>U){ok=false;break;} sums.push(s); }
      if (!ok) break;
      for (let j=0;j<i;j++){
        const [qq,rr]=newPts[j];
        if (r===rr){ const s=z+zOf(qq); if (s>U){ok=false;break;} sums.push(s); }
      }
      if (!ok) break;
    }
    if (!ok) continue;
    const S=new Set(sums);
    if (S.size!==sums.length) continue;
    let clash=false; for (const s of sums) if (wSums.has(s)){clash=true;break;}
    if (clash) continue;
    feasible++;
    let viol=0; const touched=new Map();
    for (const pp of [p,q]) for (const qi of quadIdx[pp]) {
      const c=qc[qi]+(touched.get(qi)||0)+1; touched.set(qi,(touched.get(qi)||0)+1);
      if (c===4) viol++;
    }
    results.push({pair:[p,q],viol});
    if (viol<bestViol){bestViol=viol;bestPair=[p,q];}
  }
}
results.sort((x,y)=>x.viol-y.viol);
console.log(JSON.stringify({box:cat.box, base:'W32(s777) embedded', feasible_pairs:feasible, min_viol:bestViol, best_pair:bestPair, top:results.slice(0,10)},null,1));