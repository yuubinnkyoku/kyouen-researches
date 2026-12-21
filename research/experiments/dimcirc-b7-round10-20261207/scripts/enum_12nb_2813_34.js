// enum_12nb_2813_34.js — COMPLETE (1 del + 2 add) neighborhood enumeration of W33 for T=34 in B(2,8,13).
// For each removed point r in W33: enumerate ALL Sum2-feasible (K1755 necessary-condition) pairs
// {p,q} added to W33\{r} (34 points total), count catalog violations.
// Any SAFE 34-set within edit distance (1del,2add) of W33 must appear here (safe => Sum2-clean).
// Output: per-removal min violation, global min, and any viol=0 witnesses.
'use strict';
const fs = require('fs');
const cat = JSON.parse(fs.readFileSync('cat_2_8_13.json','utf8'));
const [a,b,m] = cat.box; const N = cat.n_points; const U = 2*m-3;
const W33 = JSON.parse(fs.readFileSync('witness_2_8_13_33_from_2812.json','utf8')).witness;
const rowOf=p=>(p%2)*b+((p>>1)%b), zOf=p=>Math.floor(p/(2*b));
const quadIdx = Array.from({length:N},()=>[]);
cat.quads.forEach((q,qi)=>q.forEach(p=>quadIdx[p].push(qi)));
function pairSums(zs){const o=[];for(let i=0;i<zs.length;i++)for(let j=i+1;j<zs.length;j++)o.push(zs[i]+zs[j]);return o;}
function scanBase(base){
  const inB=new Uint8Array(N); for(const p of base) inB[p]=1;
  const rows=Array.from({length:2*b},()=>[]);
  for(const p of base) rows[rowOf(p)].push(zOf(p));
  const wSums=new Set();
  for(const r of rows) for(const s of pairSums(r)) wSums.add(s);
  const qc=new Int32Array(cat.quads.length);
  for(const p of base) for(const qi of quadIdx[p]) qc[qi]++;
  let feasible=0, minViol=1e9, best=null, witnesses=[];
  for(let p=0;p<N;p++){
    if(inB[p]) continue;
    for(let q=p+1;q<N;q++){
      if(inB[q]) continue;
      const rp=rowOf(p), rq=rowOf(q);
      if(rows[rp].length + (rp===rq?2:1) > 3) continue;
      if(rp!==rq && rows[rq].length+1>3) continue;
      const sums=[]; let ok=true;
      const items=[[p,rp],[q,rq]];
      for(let i=0;i<2 && ok;i++){
        const [pp,r]=items[i]; const z=zOf(pp);
        for(const zz of rows[r]){const s=z+zz; if(s>U){ok=false;break;} sums.push(s);}
        if(!ok) break;
        for(let j=0;j<i;j++){ const [qq,rr]=items[j]; if(r===rr){const s=z+zOf(qq); if(s>U){ok=false;break;} sums.push(s);} }
      }
      if(!ok) continue;
      const S=new Set(sums);
      if(S.size!==sums.length) continue;
      let clash=false; for(const s of sums) if(wSums.has(s)){clash=true;break;}
      if(clash) continue;
      feasible++;
      let viol=0; const t=new Map();
      for(const pp of [p,q]) for(const qi of quadIdx[pp]){
        const c=qc[qi]+(t.get(qi)||0)+1; t.set(qi,(t.get(qi)||0)+1);
        if(c===4) viol++;
      }
      if(viol<minViol){minViol=viol; best={removed:base===W33?null:undefined, pair:[p,q]};}
      if(viol===0) witnesses.push({add:[p,q], set:[...base,p,q].sort((x,y)=>x-y)});
    }
  }
  return {feasible, minViol, witnesses};
}
const perRemoval=[];
let gMin=1e9, gFeas=0, allWit=[];
for(const r of W33){
  const base=W33.filter(x=>x!==r);
  const res=scanBase(base);
  perRemoval.push({removed:r, feasible:res.feasible, minViol:res.minViol, n_wit:res.witnesses.length});
  gFeas+=res.feasible; if(res.minViol<gMin) gMin=res.minViol;
  allWit.push(...res.witnesses.map(w=>({removed:r, ...w})));
}
console.log(JSON.stringify({box:cat.box, base:'W33 (K1901)', neighborhood:'1del+2add', target:34,
  total_feasible_pairs:gFeas, global_min_viol:gMin, witnesses_found:allWit.length,
  witnesses:allWit.slice(0,5), per_removal:perRemoval},null,1));