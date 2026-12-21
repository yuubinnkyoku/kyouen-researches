// INDEPENDENT verifier for the blocking-set DFS: deliberately different design.
// - state = inC only; cnt / wDelta / waste / uncovered recomputed from scratch at every node
// - branch line: min available candidates, ties broken by largest index; candidates in DESCENDING wDelta
// - Lagrangian dual bound with a different lambda grid and a different processing order
// - bound triggered at remaining <= 22
// usage: node dfsq_ind.js <board> <forced,points> <seconds> [K]
const fs=require('fs');
const toks=fs.readFileSync(process.argv[2],'utf8').trim().split(/\s+/).map(Number);
const NP=toks[0],NL=toks[1],SPL=(toks.length-2)/NL;
const K=parseInt(process.argv[5]||'0');
const BUDGET=SPL*K-NP;
if(BUDGET<0) throw new Error('bad K');
const lineOf=[]; for(let i=0;i<NL;i++){lineOf.push(toks.slice(2+i*SPL,2+(i+1)*SPL));}
const inC=new Uint8Array(NP);
const forced=process.argv[3].split(',').map(Number);
for(const p of forced) inC[p]=1;
const t0=Date.now(); const limitMs=parseFloat(process.argv[4])*1000;
let nodes=0, timeoutHit=false;
const LAM2=[0,1/32,1/16,1/8,1/4,1/2,1,2,4,8];

function compute(){
  const cnt=new Int32Array(NL);
  const chosen=[];
  for(let p=0;p<NP;p++) if(inC[p]) chosen.push(p);
  for(const p of chosen) for(const L of lineOf) if(L.includes(p)) cnt[lineOf.indexOf(L)]++;
  // NOTE: indexOf is O(NL) -> replace with direct pass:
  const cnt2=new Int32Array(NL);
  for(let li=0;li<NL;li++){ const L=lineOf[li]; for(const p of L) if(inC[p]) cnt2[li]++; }
  let waste=0; const unc=[];
  for(let li=0;li<NL;li++){ if(cnt2[li]===0) unc.push(li); else waste+=cnt2[li]-1; }
  const wd=new Int32Array(NP);
  for(let li=0;li<NL;li++){ const L=lineOf[li]; for(const p of L) wd[p]+=cnt2[li]; }
  return {cnt:cnt2, unc, waste, wd, m:chosen.length};
}
function bound(st){
  const BW=BUDGET-st.waste;
  if(BW<0) return true;
  const rem=K-st.m;
  const avail=new Uint8Array(NP);
  for(let p=0;p<NP;p++) if(!inC[p]&&st.wd[p]<=BW) avail[p]=1;
  const na=[], mn=[];
  for(const li of st.unc){
    let a=0; for(const p of lineOf[li]) if(avail[p]) a++;
    na.push(a); mn.push(a);
    if(a===0) return true;
  }
  let best=-1e9;
  for(const lam of LAM2){
    const cap=new Float64Array(NP);
    for(let p=0;p<NP;p++) if(avail[p]) cap[p]=1+lam*st.wd[p];
    // order: MOST available candidates first (opposite of main implementation)
    const order=st.unc.map((li,i)=>[na[i],li]);
    order.sort((a,b)=>b[0]-a[0]);
    let sum=0;
    for(const [,li] of order){
      let w=1e18;
      for(const p of lineOf[li]) if(avail[p]&&cap[p]<w) w=cap[p];
      if(w<0) w=0;
      sum+=w;
      for(const p of lineOf[li]) if(avail[p]) cap[p]-=w;
    }
    const b=sum-lam*BW;
    if(b>best) best=b;
  }
  return best>rem;
}
function packing(st){
  const used=new Uint8Array(NP); let c=0;
  for(const li of st.unc){
    let ok=true;
    for(const p of lineOf[li]) if(used[p]){ok=false;break;}
    if(!ok) continue;
    for(const p of lineOf[li]) used[p]=1;
    c++;
  }
  return c;
}
function dfs(){
  nodes++;
  if((nodes&0xFFFF)===0 && Date.now()-t0>limitMs){timeoutHit=true;return false;}
  const st=compute();
  if(st.unc.length===0){ if(st.m===K){ const out=[]; for(let p=0;p<NP;p++) if(inC[p]) out.push(p); console.log(out.join(' ')); return true;} return false; }
  const rem=K-st.m;
  if(rem<=0) return false;
  if(st.unc.length>SPL*rem) return false;
  if(st.waste+SPL*rem-st.unc.length>BUDGET) return false;
  if(packing(st)>rem) return false;
  if(rem<=22 && bound(st)) return false;
  const BW=BUDGET-st.waste;
  let bl=-1,bc=99;
  for(let i=0;i<st.unc.length;i++){
    const li=st.unc[i]; let c=0;
    for(const p of lineOf[li]) if(!inC[p]&&st.wd[p]<=BW) c++;
    if(c<bc||(c===bc&&li>bl)){bc=c;bl=li;if(c===0)break;}
  }
  if(bl<0||bc===0) return false;
  const cands=lineOf[bl].filter(p=>!inC[p]&&st.wd[p]<=BW);
  cands.sort((a,b)=>st.wd[b]-st.wd[a]); // DESCENDING wDelta
  for(const p of cands){
    inC[p]=1;
    const r=dfs();
    inC[p]=0;
    if(r) return true;
    if(timeoutHit) return false;
  }
  return false;
}
const found=dfs();
const el=(Date.now()-t0)/1000;
if(found){console.log('FOUND nodes='+nodes+' time='+el.toFixed(2));process.exit(0);}
if(timeoutHit){console.log('TIMEOUT nodes='+nodes+' time='+el.toFixed(2));process.exit(3);}
console.log('EXHAUSTED nodes='+nodes+' time='+el.toFixed(2)+' forced='+process.argv[3]+' K='+K);
process.exit(1);
