#!/usr/bin/env node
/* capdich.js - size-q cap direction dichotomy study in AG(2,2^e)
 * Conventions identical to published K1418 dircover.cc (required for calibration):
 *   point id = y*q + x; direction 0 = vertical (dx==0), 1+slope = 1 + dy/dx; q+1 classes.
 *   field moduli: e=2:0x7, 3:0xB, 4:0x13, 5:0x25, 6:0x43, 7:0x89.
 * Modes: enum e | sample e R seed | sa e iters seed (minimize u) | samax e iters seed (maximize u)
 */
'use strict';
const POLYS = {2:0x7, 3:0xB, 4:0x13, 5:0x25, 6:0x43, 7:0x89};
function buildField(e){
  const q=1<<e, N=q*q, poly=POLYS[e];
  const mul=new Uint8Array(q*q), inv=new Uint8Array(q);
  for(let a=0;a<q;a++)for(let b=0;b<q;b++){
    let r=0,aa=a,bb=b;
    while(bb){ if(bb&1) r^=aa; bb>>=1; aa<<=1; if((aa>>e)&1) aa^=poly; }
    mul[a*q+b]=r;
  }
  for(let a=1;a<q;a++){ for(let b=1;b<q;b++) if(mul[a*q+b]===1){ inv[a]=b; break; } if(!inv[a]) throw 'field fail'; }
  return {q,e,N,poly,mul,inv};
}
function mkEngine(e){
  const F=buildField(e);
  const {q,N,mul,inv}=F;
  const dirOf=(p,s)=>{
    const dx=(p%q)^(s%q), dy=((p/q)|0)^((s/q)|0);
    if(dx===0) return 0;
    return 1+mul[dy*q+inv[dx]];
  };
  const hit=(p,s,t)=>{
    const px=p%q, py=(p/q)|0, sx=s%q, sy=(s/q)|0;
    const dx=px^sx, dy=py^sy;
    return (py^mul[t*q+dy])*q + (px^mul[t*q+dx]);
  };
  return {F,dirOf,hit};
}
function capScratch(F,dirOf,pts){
  const n=pts.length;
  for(let i=0;i<n;i++)for(let j=i+1;j<n;j++)for(let l=j+1;l<n;l++)
    if(dirOf(pts[i],pts[j])===dirOf(pts[i],pts[l])) return false;
  return true;
}
function completeScratch(F,hit,pts){
  const {q,N}=F; const att=new Uint8Array(N);
  for(let i=0;i<pts.length;i++)for(let j=i+1;j<pts.length;j++)
    for(let t=0;t<q;t++) att[hit(pts[i],pts[j],t)]=1;
  const inS=new Uint8Array(N); for(const p of pts) inS[p]=1;
  for(let x=0;x<N;x++) if(!inS[x] && !att[x]) return false;
  return true;
}
function uScratch(F,dirOf,pts){
  const {q}=F; const dc=new Uint8Array(q+2);
  for(let i=0;i<pts.length;i++)for(let j=i+1;j<pts.length;j++) dc[dirOf(pts[i],pts[j])]=1;
  let u=0; for(let d=0;d<=q;d++) if(!dc[d]) u++; return u;
}
function undDirs(F,dirOf,pts){
  const {q}=F; const dc=new Uint8Array(q+2);
  for(let i=0;i<pts.length;i++)for(let j=i+1;j<pts.length;j++) dc[dirOf(pts[i],pts[j])]=1;
  const und=[]; for(let d=0;d<=q;d++) if(!dc[d]) und.push(d); return und;
}
function mulberry32(a){ return function(){ a|=0; a=a+0x6D2B79F5|0; let t=Math.imul(a^a>>>15,1|a); t=t+Math.imul(t^t>>>7,61|t)^t; return ((t^t>>>14)>>>0); }; }

function modeEnum(e){
  const {F,dirOf,hit}=mkEngine(e);
  const {q,N,poly}=F;
  const atk=new Uint16Array(N), inS=new Uint8Array(N), dirCnt=new Int32Array(q+2);
  const S=new Int32Array(q+4); let k=0, zeroOutside=N;
  const capsK=new Float64Array(N+1), compK=new Float64Array(N+1);
  const uHist=new Float64Array(q+3), joint=new Float64Array((q+3)*2);
  let nodes=0, nwits=0, nwits2=0; const wits=[], wits2=[], und2=[];
  let violation=null, violCap=null;
  function addPoint(p){
    inS[p]=1; S[k]=p; k++;
    if(atk[p]===0) zeroOutside--;
    for(let i=0;i<k-1;i++){
      const s=S[i];
      dirCnt[dirOf(p,s)]++;
      for(let t=0;t<q;t++){
        const x=hit(p,s,t);
        if(atk[x]===0 && !inS[x]) zeroOutside--;
        atk[x]++;
      }
    }
  }
  function removePoint(){
    const p=S[k-1]; k--;
    inS[p]=0;
    if(atk[p]===0) zeroOutside++;
    for(let i=0;i<k;i++){
      const s=S[i];
      dirCnt[dirOf(p,s)]--;
      for(let t=0;t<q;t++){
        const x=hit(p,s,t);
        atk[x]--;
        if(atk[x]===0 && !inS[x]) zeroOutside++;
      }
    }
  }
  function countU(){ let u=0; for(let d=0;d<=q;d++) if(dirCnt[d]===0) u++; return u; }
  function visit(last){
    nodes++;
    capsK[k]++; const comp = zeroOutside===0?1:0; compK[k]+=comp;
    if(k===q){
      const u=countU();
      uHist[u]++; joint[u*2+comp]++;
      if(u>2 && !violation){ violation='THM-A VIOLATION (u>2 at k=q)'; violCap=Array.from(S.slice(0,k)); }
      if(u===1 && !violation){ violation='THM-C VIOLATION (u==1 at k=q)'; violCap=Array.from(S.slice(0,k)); }
      if(u===2 && !comp && !violation){ violation='THM-B VIOLATION (u==2 incomplete at k=q)'; violCap=Array.from(S.slice(0,k)); }
      if(u===0 && nwits===0){ wits.push(Array.from(S.slice(0,k))); nwits++; }
      if(u===2 && nwits2===0){ wits2.push(Array.from(S.slice(0,k))); nwits2++;
        for(let d=0;d<=q;d++) if(dirCnt[d]===0) und2.push(d); }
    }
    for(let p=last+1;p<N;p++){
      if(inS[p]||atk[p]) continue;
      addPoint(p); visit(p); removePoint();
    }
  }
  visit(-1);
  const wv = wits.map(w=>({pts:w, cap:capScratch(F,dirOf,w), complete:completeScratch(F,hit,w), u:uScratch(F,dirOf,w)}));
  const wv2 = wits2.map(w=>({pts:w, cap:capScratch(F,dirOf,w), complete:completeScratch(F,hit,w), u:uScratch(F,dirOf,w)}));
  const perK=[]; let tc=0,cc=0;
  for(let kk=1;kk<=N;kk++) if(capsK[kk]||compK[kk]){ perK.push({k:kk,caps:capsK[kk],complete:compK[kk]}); tc+=capsK[kk]; cc+=compK[kk]; }
  const out={mode:'enum',q,e,field_poly:'0x'+poly.toString(16),nodes_incl_empty:nodes,total_caps:nodes-1,
    check_sum_per_k:tc,complete_caps:cc,per_k:perK,
    kq_u_hist:Array.from(uHist.slice(0,q+2)),
    kq_joint:Array.from({length:q+2},(_,u)=>[joint[u*2],joint[u*2+1]]),
    u0_witnesses:wv, u2_witnesses:wv2, u2_witness_undetermined_dirs:und2,
    violation:violation||'none', violation_witness:violCap};
  process.stdout.write(JSON.stringify(out,null,1)+'\n');
}

function modeSample(e,R,seed){
  const {F,dirOf,hit}=mkEngine(e);
  const {q,N,poly}=F;
  const atk=new Uint16Array(N), inS=new Uint8Array(N), dirCnt=new Int32Array(q+2);
  const S=new Int32Array(q+4); let k=0, zeroOutside=N;
  function addPoint(p){
    inS[p]=1; S[k]=p; k++;
    if(atk[p]===0) zeroOutside--;
    for(let i=0;i<k-1;i++){
      const s=S[i];
      dirCnt[dirOf(p,s)]++;
      for(let t=0;t<q;t++){ const x=hit(p,s,t); if(atk[x]===0 && !inS[x]) zeroOutside--; atk[x]++; }
    }
  }
  const rnd=mulberry32(seed>>>0);
  const perm=new Int32Array(N);
  const nu=new Float64Array(8);
  let nComp=0,nU2Inc=0,nU1=0,nUgt2=0,nU2Comp=0;
  let wit0=null, wit2=null, wit2dirs=null;
  let retries=0;
  for(let r=0;r<R;r++){
    for(let i=0;i<N;i++) perm[i]=i;
    for(let i=N-1;i>0;i--){ const j=rnd()%(i+1); const t=perm[i];perm[i]=perm[j];perm[j]=t; }
    k=0; zeroOutside=N; atk.fill(0); inS.fill(0); dirCnt.fill(0);
    for(let i=0;i<N&&k<q;i++){ const p=perm[i]; if(!atk[p]) addPoint(p); }
    if(k<q){ r--; retries++; if(retries>100000*R) throw "too many retries"; continue; }
    let u=0; for(let d=0;d<=q;d++) if(dirCnt[d]===0) u++;
    const comp=zeroOutside===0?1:0;
    nu[u<7?u:7]++;
    if(u>2) nUgt2++;
    if(u===1) nU1++;
    if(u===2&&!comp) nU2Inc++;
    if(u===2&&comp) nU2Comp++;
    if(comp) nComp++;
    const snap=Array.from(S.slice(0,q));
    if(u===0&&!wit0) wit0=snap;
    if(u===2&&!wit2){ wit2=snap; wit2dirs=undDirs(F,dirOf,snap); }
  }
  const out={mode:'sample',q,e,field_poly:'0x'+poly.toString(16),runs:R,seed,retries,
    u_hist:Array.from(nu),complete:nComp,u2_incomplete:nU2Inc,u1:nU1,u_gt2:nUgt2,u2_complete:nU2Comp,
    witness_u0:wit0, witness_u0_scratch: wit0?{cap:capScratch(F,dirOf,wit0),complete:completeScratch(F,hit,wit0),u:uScratch(F,dirOf,wit0)}:null,
    witness_u2:wit2, witness_u2_dirs:wit2dirs,
    witness_u2_scratch: wit2?{cap:capScratch(F,dirOf,wit2),complete:completeScratch(F,hit,wit2),u:uScratch(F,dirOf,wit2)}:null};
  process.stdout.write(JSON.stringify(out,null,1)+'\n');
}

function modeSa(e,iters,seed,maximize,initList){
  const {F,dirOf,hit}=mkEngine(e);
  const {q,N,poly}=F;
  const rnd=mulberry32(seed>>>0);
  const S=new Int32Array(q);
  { let ok=false;
    if(initList && initList.length===q){ for(let i=0;i<q;i++) S[i]=initList[i];
      if(!capScratch(F,dirOf,Array.from(S))) throw 'init witness is not a cap';
      ok=true; }
    for(let attempt=0; attempt<100000 && !ok; attempt++){
      const att=new Uint8Array(N); const perm=new Int32Array(N);
      for(let i=0;i<N;i++) perm[i]=i;
      for(let i=N-1;i>0;i--){ const j=rnd()%(i+1); const t=perm[i];perm[i]=perm[j];perm[j]=t; }
      let kk=0;
      for(let i=0;i<N&&kk<q;i++){ const p=perm[i]; if(att[p]) continue;
        for(let j=0;j<kk;j++){ const s=S[j]; for(let t=0;t<q;t++) att[hit(p,s,t)]=1; }
        S[kk++]=p; }
      if(kk===q) ok=true;
    }
    if(!ok) throw 'init failed';
  }
  const inS=new Uint8Array(N); for(let i=0;i<q;i++) inS[S[i]]=1;
  function capAfterSwap(out,inn){
    for(let i=0;i<q;i++){ if(S[i]===out) continue;
      for(let j=i+1;j<q;j++){ if(S[j]===out) continue;
        if(dirOf(S[i],S[j])===dirOf(S[i],inn)) return false; } }
    return true;
  }
  function uOf(){
    const dc=new Uint8Array(q+2);
    for(let i=0;i<q;i++)for(let j=i+1;j<q;j++) dc[dirOf(S[i],S[j])]=1;
    let u=0; for(let d=0;d<=q;d++) if(!dc[d]) u++; return u;
  }
  let u=uOf();
  let bestU=u; const bestS=Array.from(S);
  let accepted=0, T=maximize?0.8:2.0; const alpha=0.9999995;
  for(let it=0; it<iters; it++, T*=alpha){
    if(!maximize && u===0) break;
    if(maximize && u===q+1) break;
    const out=S[rnd()%q], inn=rnd()%N;
    if(inS[inn]) continue;
    if(!capAfterSwap(out,inn)) continue;
    let oi=-1; for(let i=0;i<q;i++) if(S[i]===out){oi=i;break;}
    S[oi]=inn;
    const un=uOf(); const d=un-u;
    let take=false;
    if(maximize){ if(d>=0) take=true; else { const r=(rnd()&0xffff)/65536; if(r<Math.exp(d/T)) take=true; } }
    else { if(d<=0) take=true; else { const r=(rnd()&0xffff)/65536; if(r<Math.exp(-d/T)) take=true; } }
    if(take){ inS[out]=0; inS[inn]=1; u=un; accepted++;
      if((maximize&&u>bestU)||(!maximize&&u<bestU)){ bestU=u; for(let i=0;i<q;i++) bestS[i]=S[i]; } }
    else S[oi]=out;
  }
  const vcap=capScratch(F,dirOf,bestS), vcomp=completeScratch(F,hit,bestS), vu=uScratch(F,dirOf,bestS);
  const und=undDirs(F,dirOf,bestS);
  const out={mode:maximize?(initList?'samaxw':'samax'):(initList?'saw':'sa'),q,e,field_poly:'0x'+poly.toString(16),iters,seed,accepted,extreme_u:bestU,
    best_scratch:{cap:vcap,complete:vcomp,u:vu}, best:Array.from(bestS), best_undetermined_dirs:und};
  process.stdout.write(JSON.stringify(out,null,1)+'\n');
}

const [,,mode,a1,a2,a3,a4]=process.argv;
if(mode==='enum') modeEnum(parseInt(a1));
else if(mode==='sample') modeSample(parseInt(a1),parseInt(a2),parseInt(a3));
else if(mode==='sa') modeSa(parseInt(a1),parseInt(a2),parseInt(a3),false);
else if(mode==='samax') modeSa(parseInt(a1),parseInt(a2),parseInt(a3),true,undefined);
else if(mode==='samaxw') modeSa(parseInt(a1),parseInt(a2),parseInt(a3),true,a4.split(',').map(Number));
else if(mode==='saw') modeSa(parseInt(a1),parseInt(a2),parseInt(a3),false,a4.split(',').map(Number));
else { console.error('usage: enum e | sample e R seed | sa e iters seed | samax e iters seed'); process.exit(1); }
