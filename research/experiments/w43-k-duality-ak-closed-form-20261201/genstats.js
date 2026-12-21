'use strict';
const fs=require('fs');
const q=parseInt(process.argv[2]);
const lines=fs.readFileSync(process.argv[3],'utf8').trim().split('\n');
const map=new Map();
for(const l of lines){
  const sp=l.indexOf(' ');
  const k=+l.slice(0,sp), hex=l.slice(sp+1);
  if(!map.has(hex)) map.set(hex,new Map());
  const m=map.get(hex); m.set(k,(m.get(k)||0)+1);
}
// per pair class {k,q-k}: distribution of gen counts
const dist={};
for(const [hex,m] of map){
  for(const [k,c] of m){
    const cls=Math.min(k,q-k)+'-'+Math.max(k,q-k);
    if(!dist[cls]) dist[cls]=new Map();
    dist[cls].set(c,(dist[cls].get(c)||0)+1);
  }
}
console.log('q='+q+' X='+map.size);
for(const cls of Object.keys(dist).sort((a,b)=>+a.split('-')[0]-+b.split('-')[0])){
  console.log('  class '+cls+': gen-count distribution '+JSON.stringify([...dist[cls].entries()].sort((a,b)=>a[0]-b[0])));
}
