// enum_23nb_2813_34.js — COMPLETE (2 del + 3 add) neighborhood enumeration of W33 for T=34 in B(2,8,13).
// For each removed pair {r1,r2} subset W33: DFS over all Sum2-feasible triples {p,q,s} added to
// W33\{r1,r2} (34 points), counting catalog violations. Safe => Sum2-clean (K1755), so this
// enumeration is complete for the neighborhood |W33\S|=2, |S\W33|=3.
'use strict';
const fs = require('fs');
const cat = JSON.parse(fs.readFileSync('cat_2_8_13.json','utf8'));
const [a,b,m] = cat.box; const N = cat.n_points; const U = 2*m-3;
const W33 = JSON.parse(fs.readFileSync('witness_2_8_13_33_from_2812.json','utf8')).witness;
const rowOf=p=>(p%2)*b+((p>>1)%b), zOf=p=>Math.floor(p/(2*b));
const quadIdx = Array.from({length:N},()=>[]);
cat.quads.forEach((q,qi)=>q.forEach(p=>quadIdx[p].push(qi)));
function pairSums(zs){const o=[];for(let i=0;i<zs.length;i++)for(let j=i+1;j<zs.length;j++)o.push(zs[i]+zs[j]);return o;}
let gMin=1e9, gFeas=0, allWit=[], perRemoval=[];
const t0=Date.now();
for(let i1=0;i1<W33.length;i1++){
  for(let i2=i1+1;i2<W33.length;i2++){
    const rm=[W33[i1],W33[i2]];
    const base=W33.filter(x=>x!==rm[0]&&x!==rm[1]);
    const inB=new Uint8Array(N); for(const p of base) inB[p]=1;
    const rows=Array.from({length:2*b},()=>[]);
    for(const p of base) rows[rowOf(p)].push(zOf(p));
    const wSums=new Set();
    for(const r of rows) for(const s of pairSums(r)) wSums.add(s);
    const qc=new Int32Array(cat.quads.length);
    for(const p of base) for(const qi of quadIdx[p]) qc[qi]++;
    let feasible=0, minViol=1e9; const wits=[];
    // DFS state: chosen added points (with rows), usedNewSums set
    const chosen=[];
    function sumsOkWith(p, usedSums){
      const r=rowOf(p), z=zOf(p);
      const ns=[];
      for(const zz of rows[r]) { const s=z+zz; if(s>U) return null; ns.push(s); }
      for(const [cp] of chosen) if(rowOf(cp)===r){ const s=z+zOf(cp); if(s>U) return null; ns.push(s); }
      for(const s of ns){ if(usedSums.has(s)||wSums.has(s)) return null; }
      const u=new Set(usedSums); for(const s of ns) u.add(s);
      return u;
    }
    function violOf(pts){
      // quads with baseCount + |quad∩pts| == 4
      let viol=0; const seen=new Set();
      for(const p of pts) for(const qi of quadIdx[p]){
        if(seen.has(qi)) continue; seen.add(qi);
        const q=cat.quads[qi]; let ac=0;
        for(const x of q) if(pts.includes(x)) ac++;
        if(qc[qi]+ac===4) viol++;
      }
      return viol;
    }
    function dfs(start, usedSums){
      if(chosen.length===3){
        feasible++;
        const pts=chosen.map(c=>c[0]);
        const v=violOf(pts);
        if(v<minViol) minViol=v;
        if(v===0) wits.push([...base,...pts].sort((x,y)=>x-y));
        return;
      }
      for(let p=start;p<N;p++){
        if(inB[p]) continue;
        const r=rowOf(p);
        // row capacity: base size + chosen-in-row + 1 <= 3
        let inRow=0; for(const [cp] of chosen) if(rowOf(cp)===r) inRow++;
        if(rows[r].length+inRow+1>3) continue;
        const u=sumsOkWith(p, usedSums);
        if(u===null) continue;
        chosen.push([p]);
        dfs(p+1, u);
        chosen.pop();
      }
    }
    dfs(0, new Set());
    perRemoval.push({removed:rm, feasible, minViol, n_wit:wits.length});
    gFeas+=feasible; if(minViol<gMin) gMin=minViol;
    for(const w of wits) allWit.push({removed:rm, witness:w});
  }
  if(Date.now()-t0 > 240000){ console.error('TIME BUDGET hit at removal index '+i1); break; }
}
console.log(JSON.stringify({box:cat.box, base:'W33 (K1901)', neighborhood:'2del+3add', target:34,
  removals_done:perRemoval.length, total_feasible_triples:gFeas, global_min_viol:gMin,
  witnesses_found:allWit.length, witnesses:allWit.slice(0,5),
  per_removal:perRemoval},null,1));