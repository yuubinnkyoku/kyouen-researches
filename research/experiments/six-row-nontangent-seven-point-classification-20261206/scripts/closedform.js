// closedform.js — verify per-family closed form c(m)=2*min(w, m-m0+1)+ against
// brute-force curves; also check all families have exactly 4 occupied rows.
'use strict';
const fs=require('fs');
const fams=JSON.parse(fs.readFileSync(process.argv[2],'utf8'));
let bad=0, occ5=0;
for(const f of fams){
  if(f.occ.length!==4){occ5++;console.log(`R=${f.R} b=${f.b} occ=${f.occ}`);}
  const t=[...f.occ].sort((a,b)=>b-a); // descending
  const t1=t[0],t2=t[1];
  const w=(t1-t2)/2, m0=(t1+t2)/2+1;
  for(const [k,v] of Object.entries(f.curve)){
    const m=+k;
    const pred=2*Math.min(w, m-m0+1);
    if(pred!==v){bad++;console.log(`CF MISMATCH R=${f.R} b=${f.b} m=${m}: pred=${pred} actual=${v}`);}
  }
  // also check firstM == m0
  if(f.firstM!==m0){bad++;console.log(`CF firstM R=${f.R} b=${f.b}: ${f.firstM} vs m0=${m0}`);}
}
console.log(`families=${fams.length} occ!=4: ${occ5} closedform mismatches=${bad}`);
