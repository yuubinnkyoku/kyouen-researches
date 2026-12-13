// run all 120 combos with per-combo evalCand creation (sweep structure)
import { safe } from './core.mjs';
import { readFileSync } from 'fs';
const OFF=260, W=520;
const stamp = new Int32Array(W);
let gEpoch = 0;
const n=40,k=3;
const seedsAll = JSON.parse(readFileSync('./seeds.json','utf8'));
const seeds = seedsAll.published_witnesses.map(w=>({tag:w.tag,t:w.t}));
const board=[]; for(let p=-n;p<=n;p++)board.push(p);
const B=2*n+1;
function combos(m,kk){const out=[];const c=Array.from({length:kk},(_,i)=>i);while(true){out.push([...c]);let i=kk-1;while(i>=0&&c[i]===m-kk+i)i--;if(i<0)break;c[i]++;for(let j=i+1;j<kk;j++)c[j]=c[j-1]+1;}return out;}
const seedCombos=combos(10,k);
let scanned=0;
const t0=Date.now();
const T=seeds[14].t; // s3_39
for(let ci=0;ci<seedCombos.length;ci++){
  const R=seedCombos[ci];
  const Karr=T.filter((_,i)=>!R.includes(i));
  if(!safe(Karr))continue;
  const Ebase=++gEpoch;
  {const L=Karr.length;for(let a=0;a<L-2;a++){const sa=Karr[a];for(let b=a+1;b<L-1;b++){const sab=sa+Karr[b];for(let c=b+1;c<L;c++)stamp[sab+Karr[c]+OFF]=Ebase;}}}
  const kHas=new Set(Karr);
  const needA=[],needK=[];
  for(let i=0;i<B;i++){const p=board[i];if(kHas.has(p))continue;const v=-p;if(stamp[v+OFF]===Ebase)needK.push(v);else needA.push(v);}
  const pool=board.filter(p=>!kHas.has(p));
  const P=pool.length;
  const Kp=[];for(let a=0;a<Karr.length-1;a++)for(let b=a+1;b<Karr.length;b++)Kp.push(Karr[a]+Karr[b]);
  const KL=Karr.length;
  const A=new Int32Array(k);
  const nA=needA.length,nK=needK.length;
  const evalCand=()=>{
    const E=++gEpoch;
    for(let ai=0;ai<k;ai++){const a=A[ai];for(let pi=0;pi<Kp.length;pi++)stamp[a+Kp[pi]+OFF]=E;}
    for(let ai=0;ai<k-1;ai++){for(let bi=ai+1;bi<k;bi++){const s2=A[ai]+A[bi];for(let ki=0;ki<KL;ki++)stamp[s2+Karr[ki]+OFF]=E;}}
    for(let ai=0;ai<k-2;ai++){for(let bi=ai+1;bi<k-1;bi++){const s2=A[ai]+A[bi];for(let ci2=bi+1;ci2<k;ci2++)stamp[s2+A[ci2]+OFF]=E;}}
    for(let i=0;i<nA;i++){const v=needA[i];const p=-v;if(p===A[0]||p===A[1]||p===A[2]||(k===4&&p===A[3]))continue;if(stamp[v+OFF]!==E)return false;}
    for(let i=0;i<nK;i++){const v=needK[i];const p=-v;if(p===A[0]||p===A[1]||p===A[2]||(k===4&&p===A[3]))continue;if(stamp[v+OFF]<Ebase)return false;}
    return true;
  };
  const c=Array.from({length:k},(_,i)=>i);
  while(true){
    for(let i=0;i<k;i++)A[i]=pool[c[i]];
    scanned++;
    if(evalCand()){const cand=[...Karr,...A].sort((a,b)=>a-b);if(safe(cand))console.log('WITNESS',JSON.stringify(cand));}
    let i=k-1;while(i>=0&&c[i]===P-k+i)i--;if(i<0)break;c[i]++;for(let j=i+1;j<k;j++)c[j]=c[j-1]+1;
  }
}
console.log(`scanned=${scanned} rate=${(scanned/((Date.now()-t0)/1000)/1000).toFixed(0)}K/s`);
