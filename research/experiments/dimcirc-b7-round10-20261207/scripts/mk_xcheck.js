// mk_xcheck.js — rebuild catalog-free cross-check candidates from enum dumps (+ rederive min-viol where dump threshold missed them)
'use strict';
const fs=require('fs');
function loadCat(f){return JSON.parse(fs.readFileSync(f,'utf8'));}
function minViolCandidate(cat, baseW, rm, K){
  const [a,b,m]=cat.box; const N=cat.n_points; const U=2*m-3;
  const inW=new Uint8Array(N); for(const q of baseW) inW[q]=1;
  const rowOf=q=>(q%2)*b+((q>>1)%b), zOf=q=>Math.floor(q/(2*b));
  const quadIdx=Array.from({length:N},()=>[]); cat.quads.forEach((q,qi)=>q.forEach(x=>quadIdx[x].push(qi)));
  const base=baseW.filter(x=>!rm.includes(x));
  const rows=Array.from({length:2*b},()=>[]); for(const x of base) rows[rowOf(x)].push(zOf(x));
  const wS=new Set(); for(const r of rows) for(let i=0;i<r.length;i++) for(let j=i+1;j<r.length;j++) wS.add(r[i]+r[j]);
  const qc=new Int32Array(cat.quads.length); for(const x of base) for(const qi of quadIdx[x]) qc[qi]++;
  const chosen=[]; let best=null;
  function violOf(pts){let v=0; const seen=new Set(); for(const x of pts) for(const qi of quadIdx[x]){ if(seen.has(qi))continue; seen.add(qi); const q=cat.quads[qi]; let ac=0; for(const y of q) if(pts.includes(y)) ac++; if(qc[qi]+ac===4) v++;} return v;}
  function dfs(start,used){ if(chosen.length===K){ const v=violOf(chosen); if(!best||v<best.viol) best={viol:v,add:[...chosen]}; return;} for(let q=start;q<N;q++){ if(inW[q])continue; const r=rowOf(q); let ir=0; for(const c of chosen) if(rowOf(c)===r) ir++; if(rows[r].length+ir+1>3)continue; const z=zOf(q); const ns=[]; let ok=true; for(const zz of rows[r]){const s=z+zz; if(s>U){ok=false;break;} ns.push(s);} if(!ok)continue; for(const c of chosen) if(rowOf(c)===r){const s=z+zOf(c); if(s>U){ok=false;break;} ns.push(s);} if(!ok)continue; for(const s of ns) if(used.has(s)||wS.has(s)){ok=false;break;} if(!ok)continue; const u=new Set(used); for(const s of ns)u.add(s); chosen.push(q); dfs(q+1,u); chosen.pop(); } }
  dfs(0,new Set());
  return best;
}
function emit(tag, box, baseW, c){
  const s=[...baseW.filter(p=>!c.rm.includes(p)), ...c.add].sort((x,y)=>x-y);
  fs.writeFileSync('xcheck_'+tag+'.json', JSON.stringify({box, witness:s, expect_viol:c.viol, rm:c.rm, add:c.add},null,1));
  console.log(tag, 'size='+s.length, 'expect_viol='+c.viol);
}
const cat13=loadCat('cat_2_8_13.json'), cat12=loadCat('cat_2_8_12.json');
const W=loadCat('witness_2_8_13_32_from_2_8_12.json').witness;
const Wb=loadCat('witness_2_8_13_32b_from_2_8_12.json').witness;
const W33=loadCat('witness_2_8_13_33_from_2812.json').witness;
const dW=loadCat('enum_2d4a_W_34.dump.json');
emit('W34_v1',[2,8,13],W,dW.find(x=>x.viol===1));
emit('W34_v2',[2,8,13],W,dW.find(x=>x.viol===2));
const dV=loadCat('enum_2d4a_w33_34_val.dump.json');
emit('V334_v1',[2,8,13],W33,dV.find(x=>x.viol===1));
// W33_35: rederive from first minViol=5 pair
const l35=fs.readFileSync('enum_2d4a_W33_35.pairs.jsonl','utf8').trim().split('\n').map(JSON.parse).find(l=>l.minViol===5);
emit('W335_v5',[2,8,13],W33,{rm:l35.rm,...minViolCandidate(cat13,W33,l35.rm,4)});
// Wb_34 viol=2 from dump
const dWb=loadCat('enum_2d4a_Wb_34.dump.json');
emit('Wb34_v2',[2,8,13],Wb,dWb[0]);
// W_35: rederive from first minViol=5 pair
const l5=fs.readFileSync('enum_2d4a_W_35.pairs.jsonl','utf8').trim().split('\n').map(JSON.parse).find(l=>l.minViol===5);
emit('W35_v5',[2,8,13],W,{rm:l5.rm,...minViolCandidate(cat13,W,l5.rm,5)});
// (2,8,12) W12_33 viol=1, Wb12_33 viol=2
const d12=loadCat('enum_2d4a_W12_33.dump.json');
emit('W1233_v1',[2,8,12],W,d12.find(x=>x.viol===1));
const d12b=loadCat('enum_2d4a_Wb12_33.dump.json');
emit('Wb1233_v2',[2,8,12],Wb,d12b[0]);
// W12_34: rederive from first minViol=3 pair
const l34=fs.readFileSync('enum_2d4a_W12_34.pairs.jsonl','utf8').trim().split('\n').map(JSON.parse).find(l=>l.minViol===3);
emit('W1234_v3',[2,8,12],W,{rm:l34.rm,...minViolCandidate(cat12,W,l34.rm,4)});