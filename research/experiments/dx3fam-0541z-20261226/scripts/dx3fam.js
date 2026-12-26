// dx3fam.js - structured family search for Dx=3 k=3 classes at q0=6
// Theory (derived this session): a Dx=3 class needs a close pair of class points with
// raw A-gap 18. Writing w1 = g*alpha, w2 = g*beta (g = gaussian gcd), coprimality forces
// beta = unit * conj(alpha), and |alpha-beta| = 6s with s in {1,3} (s | 3), giving:
//   s=1: M = (t^2+9)(b^2+9), g = 3+ti (Family I) or t+3i (Family R), alpha = 3+bi / b+3i
//   s=3: M = (t'^2+1)(b^2+81), g = 1+t'i / t'+i, alpha = 9+bi / b+9i
// This script enumerates candidate M from these families (all prime factors ~1 mod 4,
// 3∤M, I-type present), computes the q0=6 class ground-truth (k, Dx, Dy, z), and
// records every Dx=3 hit with its 5-adic structure, to test the conjecture
// "Dx=3 => 25|M" beyond the 2e6 census.
// Modes:
//   scan BOUND [MAXT]   structured search, report Dx=3 hits + stats
//   check M...           ground-truth class for specific M (like k63itype censusOne)
// Node stdlib only. Deterministic.
const fs = require('fs');

function sieve(n){const bs=new Uint8Array(n+1);const ps=[];for(let i=2;i<=n;i++){if(!bs[i]){ps.push(i);for(let j=i*i;j<=n;j+=i)bs[j]=1;}}return ps;}
const PRIMES = sieve(31650); // sqrt(1e9) ~ 31623
function factorize(M){const out=[];let m=M;for(const p of PRIMES){if(p*p>m)break;if(m%p===0){let e=0;while(m%p===0){m/=p;e++;}out.push({p,e});}}if(m>1)out.push({p:m,e:1});return out;}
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
function classOf(M){const fac=factorize(M);const factors=fac.map(({p,e})=>({p,e,rep:repOf(p)}));
  const ws=allNormM(factors);const out={M,fac};
  for(const w0x of [1,5]){const pts=classPoints(ws,6,w0x);out['k'+w0x]=pts.length;
    if(pts.length===3){const an=analyze(pts);out['sh'+w0x]={Dx:an.Dx,Dy:an.Dy,z:an.z,gaps:[pts[1][0]-pts[0][0],pts[2][0]-pts[1][0]]};}}
  return out;}

// valid G: all prime factors ~1 mod 4, 3∤G
function validSplit(n){ // returns {ok, itype} itype= has prime ~5 mod 12
  let m=n;if(m%3===0)return null;let itype=false;
  for(const p of PRIMES){if(p*p>m)break;if(m%p===0){if(p%4!==1)return null;if(p%12===5)itype=true;let e=0;while(m%p===0){m/=p;e++;}}}
  if(m>1){if(m%4!==1)return null;if(m%12===5)itype=true;}
  return {ok:true,itype};
}

function main(){
  const mode=process.argv[2]||'scan';
  if(mode==='check'){
    for(const M of process.argv.slice(3).map(Number)){
      console.log(JSON.stringify(classOf(M)));
    }
    return;
  }
  const BOUND=parseInt(process.argv[3]||'100000000',10);
  const MAXT=parseInt(process.argv[4]||'2000',10);
  // collect valid G and m lists
  const Gs=[]; // {t, G, fam}
  for(let t=0;t<=MAXT;t+=2){
    const G1=t*t+9; // s=1
    const v1=validSplit(G1);if(v1)Gs.push({t,G:G1,fam:1});
    const G3=t*t+1; // s=3
    const v3=validSplit(G3);if(v3)Gs.push({t,G:G3,fam:3});
  }
  // for each G, b range: m <= BOUND/G
  const seen=new Map(); // M -> {fams:[{t,b,fam}], ...}
  let pairs=0;
  for(const {t,G,fam} of Gs){
    if(G>BOUND)continue;
    const mMax=Math.floor(BOUND/G);
    const bMax=Math.floor(Math.sqrt(mMax));
    const bStart=(fam===1)?2:2; // b even >= 2 (b=0: m=9 or 81 -> 3|m or 81=3^4 -> 3|m, dead anyway)
    for(let b=bStart;b<=bMax;b+=2){
      const m=(fam===1)?b*b+9:b*b+81;
      if(m>mMax)break;
      const v=validSplit(m);if(!v)continue;
      const M=G*m;
      pairs++;
      const key=M+'';
      if(!seen.has(key))seen.set(key,[]);
      seen.get(key).push({t,b,fam});
    }
  }
  const Ms=[...seen.keys()].map(Number).sort((a,b)=>a-b);
  console.log('valid G count:',Gs.length,'candidate pairs:',pairs,'unique M:',Ms.length);
  // compute classes
  const hits=[];let k3=0;let kOther=0;let itypeCount=0;let rtype=0;
  const dxTally={};const tOfDx3={};
  for(const M of Ms){
    const fac=factorize(M);
    let itype=false,rtonly=true;
    for(const {p} of fac){if(p%12===5)itype=true;if(p%12!==1)rtonly=false;}
    if(rtype!==undefined){}
    const c=classOf(M);
    if(c.k1===3&&c.k5===3){
      k3++;
      const Dx=c.sh1.Dx;
      dxTally[Dx]=(dxTally[Dx]||0)+1;
      if(Dx===3){
        const structures=seen.get(M+'');
        // 5-adic valuation of M
        let m=M,v5=0;while(m%5===0){m/=5;v5++;}
        hits.push({M,fac:fac.map(f=>f.p+'^'+f.e).join('*'),sh:c.sh1,sh5:c.sh5,v5,structs:structures});
        for(const s of structures){const k='fam'+s.fam+' t='+s.t+' b='+s.b;tOfDx3[k]=(tOfDx3[k]||0)+1;}
      }
    } else kOther++;
    if(itype)itypeCount++;
  }
  console.log('I-type M:',itypeCount,'k=3:',k3,'k other:',kOther);
  console.log('Dx tally (k=3):',JSON.stringify(dxTally));
  console.log('Dx=3 hits:',hits.length);
  const bad=hits.filter(h=>h.v5<2);
  console.log('Dx=3 with v5<2 (CONJECTURE VIOLATIONS):',bad.length);
  for(const h of hits.slice(0,60)){
    console.log(' M='+h.M+' = '+h.fac+' v5='+h.v5+' z='+h.sh.z+' Dy='+h.sh.Dy+' gaps='+JSON.stringify(h.sh.gaps)+' structs='+JSON.stringify(h.structs));
  }
  if(bad.length)for(const h of bad)console.log(' VIOLATION M='+h.M+' = '+h.fac+' v5='+h.v5,JSON.stringify(h));
  console.log('t-values of Dx=3 hits:',JSON.stringify(tOfDx3));
  const OUTFILE=process.argv[5]||'/tmp/dx3fam.json';
  fs.writeFileSync(OUTFILE,JSON.stringify({BOUND,MAXT,hits,dxTally,tOfDx3},null,1));
  console.log('wrote',OUTFILE);
}
main();
