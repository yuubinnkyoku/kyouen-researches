// check_base_safe_2813.js — verify base witnesses are safe (viol=0) and Sum2-clean in B(2,8,13)
'use strict';
const fs = require('fs');
const cat = JSON.parse(fs.readFileSync('cat_2_8_13.json','utf8'));
const [a,b,m] = cat.box; const N = cat.n_points; const U = 2*m-3;
const quadIdx = Array.from({length:N},()=>[]);
cat.quads.forEach((q,qi)=>q.forEach(p=>quadIdx[p].push(qi)));
const rowOf=p=>(p%2)*b+((p>>1)%b), zOf=p=>Math.floor(p/(2*b));
function check(name, wit){
  const inS = new Uint8Array(N); for(const p of wit) inS[p]=1;
  let viol=0;
  for(const p of wit) for(const qi of quadIdx[p]){
    const q=cat.quads[qi]; let c=0; for(const x of q) if(inS[x]) c++;
    if(c===4) viol++;
  }
  viol = viol/4|0; // each violated quad counted 4x
  // Sum2 check
  const rows = Array.from({length:2*b},()=>[]);
  for(const p of wit) rows[rowOf(p)].push(zOf(p));
  let maxRow=0, badSum=false; const seen=new Set();
  for(const r of rows){ maxRow=Math.max(maxRow,r.length);
    for(let i=0;i<r.length;i++)for(let j=i+1;j<r.length;j++){const s=r[i]+r[j]; if(s>U||seen.has(s)) badSum=true; seen.add(s);} }
  console.log(JSON.stringify({name, n:wit.length, viol, maxRow, sum2_clean:!badSum, n_sums:seen.size, U}));
}
const W = JSON.parse(fs.readFileSync('witness_2_8_13_32_from_2_8_12.json','utf8')).witness;
const Wb = JSON.parse(fs.readFileSync('witness_2_8_13_32b_from_2_8_12.json','utf8')).witness;
const Wrec = JSON.parse(fs.readFileSync('witness_2_8_12_32_recovered.json','utf8')).witness;
const W33 = JSON.parse(fs.readFileSync('witness_2_8_13_33_from_2812.json','utf8')).witness;
check('W_main', W); check('W_local_recovered', Wrec); check('Wb_main', Wb); check('W33', W33);
console.log('W_main==W_local: ' + JSON.stringify(W.slice().sort((x,y)=>x-y))===JSON.stringify(Wrec.slice().sort((x,y)=>x-y)) ? '' : '');
console.log('W match: ' + (JSON.stringify(W.slice().sort((x,y)=>x-y))===JSON.stringify(Wrec.slice().sort((x,y)=>x-y))));
console.log('W subset W33: ' + W.every(p=>W33.includes(p)));