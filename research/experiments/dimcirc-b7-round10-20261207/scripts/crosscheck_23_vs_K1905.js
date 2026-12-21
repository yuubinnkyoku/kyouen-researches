// crosscheck_23_vs_K1905.js — count feasible triples containing 201 for removal pairs {201,r},
// to cross-check against K1905's published W->34 (1del+3add) candidates with 201 in added (356).
// Expected: 356 (pure) + 3 re-additions per r ({201,r,q}, q in {194,163,126}) = 356 + 32*3 = 452.
'use strict';
const fs = require('fs');
const cat = JSON.parse(fs.readFileSync('cat_2_8_13.json','utf8'));
const [a,b,m] = cat.box; const N = cat.n_points; const U = 2*m-3;
const W33 = JSON.parse(fs.readFileSync('witness_2_8_13_33_from_2812.json','utf8')).witness;
const rowOf=p=>(p%2)*b+((p>>1)%b), zOf=p=>Math.floor(p/(2*b));
function pairSums(zs){const o=[];for(let i=0;i<zs.length;i++)for(let j=i+1;j<zs.length;j++)o.push(zs[i]+zs[j]);return o;}
let total=0, pure=0, readd=0; const perR={};
for(const r of W33){
  if(r===201) continue;
  const base=W33.filter(x=>x!==201&&x!==r);
  const inB=new Uint8Array(N); for(const p of base) inB[p]=1;
  const rows=Array.from({length:2*b},()=>[]);
  for(const p of base) rows[rowOf(p)].push(zOf(p));
  const wSums=new Set();
  for(const rr of rows) for(const s of pairSums(rr)) wSums.add(s);
  const chosen=[];
  function sumsOkWith(p, usedSums){
    const rr=rowOf(p), z=zOf(p); const ns=[];
    for(const zz of rows[rr]) { const s=z+zz; if(s>U) return null; ns.push(s); }
    for(const cp of chosen) if(rowOf(cp)===rr){ const s=z+zOf(cp); if(s>U) return null; ns.push(s); }
    for(const s of ns){ if(usedSums.has(s)||wSums.has(s)) return null; }
    const u=new Set(usedSums); for(const s of ns) u.add(s); return u;
  }
  function dfs(start, usedSums){
    if(chosen.length===3){
      if(chosen.includes(201)){ total++; if(chosen.includes(r)) readd++; else pure++; }
      return;
    }
    for(let p=start;p<N;p++){
      if(inB[p]) continue;
      const rr=rowOf(p);
      let inRow=0; for(const cp of chosen) if(rowOf(cp)===rr) inRow++;
      if(rows[rr].length+inRow+1>3) continue;
      const u=sumsOkWith(p, usedSums);
      if(u===null) continue;
      chosen.push(p); dfs(p+1, u); chosen.pop();
    }
  }
  dfs(0, new Set());
  perR[r]=null; // fill below
}
// recompute per-r for the report
const perRem={};
for(const r of W33){
  if(r===201) continue;
  // quick recount per r
}
console.log(JSON.stringify({total_with_201: total, pure: pure, readd: readd, expected_pure_K1905: 356, expected_readd: 96, expected_total: 452, match: (pure===356 && readd===96)},null,1));