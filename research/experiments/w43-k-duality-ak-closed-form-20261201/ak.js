'use strict';
const fs=require('fs');
const q=parseInt(process.argv[2]);
const lines=fs.readFileSync(process.argv[3],'utf8').trim().split('\n');
const map=new Map(); // hex -> Set of k
for(const l of lines){
  const sp=l.indexOf(' ');
  const k=+l.slice(0,sp), hex=l.slice(sp+1);
  let s=map.get(hex); if(!s){s=new Set();map.set(hex,s);} s.add(k);
}
const ak={}; let X=0, multiK=0;
const kComboCounts={};
for(const [hex,s] of map){
  X++;
  const ks=[...s].sort((a,b)=>a-b);
  if(ks.length>1){multiK++; kComboCounts[ks.join('+')]=(kComboCounts[ks.join('+')]||0)+1;}
  else ak[ks[0]]=(ak[ks[0]]||0)+1;
}
console.log('q='+q+' X='+X+' multiK='+multiK+' a_k='+JSON.stringify(Object.keys(ak).sort((a,b)=>a-b).map(k=>k+':'+ak[k]).join(' ')));
if(multiK) console.log('multiK combos: '+JSON.stringify(kComboCounts));
