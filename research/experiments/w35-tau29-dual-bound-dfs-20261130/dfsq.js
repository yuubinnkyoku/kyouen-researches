// Exhaustive DFS for a blocking set of a GQ board with forced points, exact waste accounting.
// usage: node dfsq.js <board file> <forced,points> <seconds> [K]
// Board file: "NP NL" then NL lines each with SPL point indices.
// BUDGET = SPL*K - NP  (waste identity for a blocking set).
// exit 0 FOUND, 1 EXHAUSTED (UNSAT), 3 TIMEOUT.
const fs = require('fs');
const toks = fs.readFileSync(process.argv[2],'utf8').trim().split(/\s+/).map(Number);
const NP=toks[0], NL=toks[1];
const SPL=(toks.length-2)/NL;
if(!Number.isInteger(SPL)){ throw new Error('bad board'); }
const K=parseInt(process.argv[5]||'0');
const BUDGET=SPL*K-NP;
if(BUDGET<0) throw new Error('K too small: '+BUDGET);
const linePt = new Int32Array(NL*SPL);
for(let i=0;i<NL*SPL;i++) linePt[i]=toks[2+i];
const ptLine = new Int32Array(NP*SPL).fill(-1);
for(let i=0;i<NL;i++) for(let j=0;j<SPL;j++){
  const p=linePt[i*SPL+j];
  for(let t=0;t<SPL;t++) if(ptLine[p*SPL+t]<0){ptLine[p*SPL+t]=i;break;}
}
const cnt=new Int32Array(NL), inC=new Uint8Array(NP), wDelta=new Int32Array(NP);
const uncList=new Int32Array(NL), uncPos=new Int32Array(NL);
let nUnc=0, m=0, waste=0, nodes=0;
let timeoutHit=false;
const limitMs = parseFloat(process.argv[4])*1000;
const t0=Date.now();
function uncRemove(li){const i=uncPos[li];const last=uncList[--nUnc];uncList[i]=last;uncPos[last]=i;uncPos[li]=-1;}
function uncAdd(li){uncList[nUnc]=li;uncPos[li]=nUnc;nUnc++;}
const used=new Uint8Array(NP);
const solPts=[]; let haveSol=false;
function packingLowerBound(){
  used.fill(0);
  let p=0;
  for(let i=0;i<nUnc;i++){
    const li=uncList[i]; let ok=1;
    const b=li*SPL;
    for(let j=0;j<SPL;j++) if(used[linePt[b+j]]){ok=0;break;}
    if(!ok) continue;
    for(let j=0;j<SPL;j++) used[linePt[b+j]]=1;
    p++;
  }
  return p;
}
const cand=new Int32Array(SPL);
// Lagrangian dual bound: weights w_L on uncovered lines, capacities cap_p = 1 + lam*wDelta[p]
// for available p; valid bound = sum(w_L) - lam*BW <= |S'| (see PROOF).
const LAM=[0,0.05,0.1,0.2,0.4,0.8,1.6,3.2,6.4];
const capF=new Float64Array(NP), availB=new Uint8Array(NP);
const keyA=new Int32Array(NL), keyB=new Float64Array(NL), keyC=new Int32Array(NL);
function dualBound(){
  const BW=BUDGET-waste;
  if(BW<0) return true;
  let nkey=0;
  for(let i=0;i<nUnc;i++) keyC[nkey++]=uncList[i];
  for(let p=0;p<NP;p++){ availB[p]=0; if(!inC[p] && wDelta[p]<=BW) availB[p]=1; }
  // precompute #available per uncovered line
  for(let i=0;i<nkey;i++){ const b=keyC[i]*SPL; let na=0; for(let j=0;j<SPL;j++) if(availB[linePt[b+j]]) na++; keyA[i]=na; }
  // order uncovered lines by #available points ascending (lambda-independent)
  const ord=[]; for(let i=0;i<nkey;i++) if(keyA[i]===0) return true; else ord.push(i);
  ord.sort((a,b)=>keyA[a]-keyA[b]);
  const ordL=new Int32Array(nkey); for(let i=0;i<nkey;i++) ordL[i]=keyC[ord[i]];
  let best=-1e9;
  for(let li=0; li<LAM.length; li++){
    const lam=LAM[li];
    for(let p=0;p<NP;p++) if(availB[p]) capF[p]=1+lam*wDelta[p];
    let sum=0;
    for(let i=0;i<nkey;i++){
      const li=ordL[i], b=li*SPL; let w=1e18;
      for(let j=0;j<SPL;j++){const p=linePt[b+j]; if(availB[p]&&capF[p]<w) w=capF[p];}
      if(w<0) w=0;
      sum+=w;
      for(let j=0;j<SPL;j++){const p=linePt[b+j]; if(availB[p]) capF[p]-=w;}
    }
    const bound=sum-lam*BW;
    if(bound>best) best=bound;
  }
  return best > (K-m);
}
function dfs(){
  nodes++;
  if((nodes & 0x3FFFF)===0){ if(Date.now()-t0>limitMs){timeoutHit=true;return false;} }
  if(nUnc===0){ if(m===K){ haveSol=true; solPts.length=0; for(let p=0;p<NP;p++) if(inC[p]) solPts.push(p); return true;} return false; }
  const remaining=K-m;
  if(remaining<=0) return false;
  if(nUnc>SPL*remaining) return false;
  if(waste + SPL*remaining - nUnc > BUDGET) return false;
  if(packingLowerBound()>remaining) return false;
  if(remaining<=20 && dualBound()) return false;
  const BW=BUDGET-waste;
  let bestLine=-1, bestCount=99;
  for(let i=0;i<nUnc;i++){
    const li=uncList[i], b=li*SPL; let c=0;
    for(let j=0;j<SPL;j++){
      const p=linePt[b+j];
      if(!inC[p] && wDelta[p]<=BW) c++;
    }
    if(c<bestCount){bestCount=c;bestLine=li; if(c===0)break;}
  }
  if(bestLine<0||bestCount===0) return false;
  const bb=bestLine*SPL; let nc=0;
  for(let j=0;j<SPL;j++){
    const p=linePt[bb+j];
    if(!inC[p] && wDelta[p]<=BW) cand[nc++]=p;
  }
  for(let i=0;i<nc;i++) for(let j=i+1;j<nc;j++)
    if(wDelta[cand[j]]<wDelta[cand[i]]){const t=cand[i];cand[i]=cand[j];cand[j]=t;}
  for(let i=0;i<nc;i++){
    const p=cand[i];
    const w=wDelta[p];
    inC[p]=1; m++;
    for(let t=0;t<SPL;t++){
      const li=ptLine[p*SPL+t];
      if(cnt[li]===0){uncRemove(li);}
      cnt[li]++;
      const b2=li*SPL; for(let j=0;j<SPL;j++)wDelta[linePt[b2+j]]++;
    }
    waste+=w;
    const r=dfs();
    m--; inC[p]=0; waste-=w;
    for(let t=0;t<SPL;t++){
      const li=ptLine[p*SPL+t];
      cnt[li]--;
      const b2=li*SPL; for(let j=0;j<SPL;j++)wDelta[linePt[b2+j]]--;
      if(cnt[li]===0){uncAdd(li);}
    }
    if(r) return true;
    if(timeoutHit) return false;
  }
  return false;
}
for(let i=0;i<NL;i++){uncList[i]=i;uncPos[i]=i;} nUnc=NL;
const forced=process.argv[3].split(',').map(Number);
for(const p of forced){
  let w=0;
  for(let t=0;t<SPL;t++){ const li=ptLine[p*SPL+t]; w+=cnt[li]; }
  inC[p]=1; m++;
  for(let t=0;t<SPL;t++){
    const li=ptLine[p*SPL+t];
    if(cnt[li]===0){uncRemove(li);}
    cnt[li]++;
    const b2=li*SPL; for(let j=0;j<SPL;j++)wDelta[linePt[b2+j]]++;
  }
  waste+=w;
}
const found=dfs();
const el=(Date.now()-t0)/1000;
if(found){
  const pts=solPts;
  console.log('FOUND nodes='+nodes+' time='+el.toFixed(2));
  console.log(pts.join(' '));
  process.exit(0);
}
if(timeoutHit){console.log('TIMEOUT nodes='+nodes+' time='+el.toFixed(2)+' forced='+process.argv[3]+' K='+K); process.exit(3);}
console.log('EXHAUSTED nodes='+nodes+' time='+el.toFixed(2)+' forced='+process.argv[3]+' K='+K);
process.exit(1);
