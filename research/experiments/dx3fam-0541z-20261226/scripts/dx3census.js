// dx3census.js - INDEPENDENT direct census of Dx=3 k=3 classes at q0=6.
// Enumerates ALL INERT-FREE M <= BOUND (odd, 3 !| M, every prime factor 1 mod 4),
// computes the ground-truth class (direct norm-M element enumeration, no family
// assumption, no count formula), and records every k=3 class with Dx=3.
// Purpose: non-circular verification of K63-DX3-FAMILY - the family scan only
// enumerated family members, this census covers everything.
// Output: JSON {bound, scanned, k3, dx3List, dx3Count}
// Node stdlib only. Deterministic.
const fs = require('fs');

const BOUND = parseInt(process.argv[2] || '100000000', 10);

// sieve: inertFree[i] = 1 iff i is INERT-FREE (odd, 3!|i, all prime factors 1 mod 4)
// full Eratosthenes to BOUND, then mark all multiples of every 3 mod 4 prime
// (including the prime itself), all evens, all multiples of 3.
const isComposite = new Uint8Array(BOUND+1);
for(let i=2;i*i<=BOUND;i++){if(!isComposite[i]){for(let j=i*i;j<=BOUND;j+=i)isComposite[j]=1;}}
const inertFree = new Uint8Array(BOUND+1);inertFree.fill(1);
inertFree[0]=0;inertFree[1]=0;
for(let j=2;j<=BOUND;j+=2)inertFree[j]=0;
for(let j=3;j<=BOUND;j+=3)inertFree[j]=0;
for(let p=5;p<=BOUND;p++){if(!isComposite[p]&&p%4===3){for(let j=p;j<=BOUND;j+=p)inertFree[j]=0;}}

const SQ=Math.floor(Math.sqrt(BOUND));
const p14=[];for(let i=5;i<=SQ;i++)if(!isComposite[i]&&i%4===1)p14.push(i);


function factorize(M){const out=[];let m=M;for(const p of p14){if(p*p>m)break;if(m%p===0){let e=0;while(m%p===0){m/=p;e++;}out.push({p,e});}}if(m>1)out.push({p:m,e:1});return out;}
function repOf(p){for(let a=1;a*a<p;a++){const b2=p-a*a,b=Math.sqrt(b2);if(Number.isInteger(b)&&b>0)return [a,b];}throw new Error('no rep '+p);}
const gmul=(a,b)=>[a[0]*b[0]-a[1]*b[1],a[0]*b[1]+a[1]*b[0]];
const gconj=a=>[a[0],-a[1]];
function allNormM(factors){let ws=[[1,0]];for(const {e,rep} of factors){const next=[];let pow=[[1,0]],powc=[[1,0]];
  for(let i=1;i<=e;i++){pow[i]=gmul(pow[i-1],rep);powc[i]=gmul(powc[i-1],gconj(rep));}
  for(const w of ws)for(let a=0;a<=e;a++)next.push(gmul(w,gmul(pow[a],powc[e-a])));ws=next;}return ws;}
function classPoints(ws,q0,w0x){const kx=((q0-w0x)%q0+q0)%q0;const seen=new Set(),pts=[];
  for(const w of ws)for(const base of [w,gconj(w)]){let z=base;
    for(let u=0;u<4;u++){const A=z[0],S=z[1];
      if(S>0&&S%q0===0&&((A%q0)+q0)%q0===kx){const key=A+','+S;if(!seen.has(key)){seen.add(key);pts.push([(A+w0x)/q0,S/q0,A,S]);}}
      z=[-z[1],z[0]];}}
  pts.sort((a,b)=>a[0]-b[0]);return pts;}
function analyze(pts){const xs=pts.map(p=>p[0]),ys=pts.map(p=>p[1]);
  const X=Math.max(...xs)-Math.min(...xs);const ysort=ys.slice().sort((a,b)=>b-a);const T=ysort[0]+ysort[1];
  const bb=xs.map((x,i)=>x+ys[i]);const aa=xs.map((x,i)=>x-ys[i]);
  let pi=0;for(let i=1;i<3;i++)if(bb[i]>bb[pi])pi=i;
  let qi=0;for(let i=1;i<3;i++)if(aa[i]<aa[qi])qi=i;
  return {X,T,Dx:X-(xs[pi]-xs[qi]),Dy:T-(ys[pi]+ys[qi]),z:aa[pi]-bb[qi]};}

let scanned=0,k3=0;const dx3List=[];
const t0=Date.now();
for(let M=5;M<=BOUND;M+=2){
  if(!inertFree[M])continue;
  scanned++;
  const fac=factorize(M);
  const factors=fac.map(({p,e})=>({p,e,rep:repOf(p)}));
  const ws=allNormM(factors);
  const pts=classPoints(ws,6,1);
  if(pts.length!==3)continue;
  k3++;
  const an=analyze(pts);
  if(an.Dx===3)dx3List.push({M,fac:fac.map(f=>f.p+'^'+f.e).join('*'),Dx:an.Dx,Dy:an.Dy,z:an.z});
  if(scanned%1000000===0)console.error('scanned',scanned,'k3',k3,'dx3',dx3List.length,((Date.now()-t0)/1000)+'s');
}
console.log(JSON.stringify({bound:BOUND,scanned,k3,dx3Count:dx3List.length,dx3List},null,1));
