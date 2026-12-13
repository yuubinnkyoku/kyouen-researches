// micro-profile of the eval loop shape (k=3-like) to find bottleneck
const OFF=260, W=520;
const stamp = new Int32Array(W);
let gEpoch=0;
const K=[-22,-17,-8,-6,-4,0,1];  // kept 7 of s3_39
const Kp=[]; for(let a=0;a<6;a++)for(let b=a+1;b<7;b++)Kp.push(K[a]+K[b]);
const pool=[]; for(let p=-40;p<=40;p++) if(!K.includes(p)) pool.push(p);
const k=3;
const A=new Int32Array(k);
// needA: values not covered by K triples
const Ebase=++gEpoch;
{const L=K.length;for(let a=0;a<L-2;a++){const sa=K[a];for(let b=a+1;b<L-1;b++){const sab=sa+K[b];for(let c=b+1;c<L;c++)stamp[sab+K[c]+OFF]=Ebase;}}}
const needA=[],needK=[];
for(let p=-40;p<=40;p++){if(K.includes(p))continue;const v=-p;if(stamp[v+OFF]===Ebase)needK.push(v);else needA.push(v);}
const nA=needA.length,nK=needK.length;
console.log('needA',nA,'needK',nK);
const c=[0,1,2];
const P=pool.length;
let pass=0;
const t0=Date.now();
const NIT=5_000_000;
for(let it=0;it<NIT;it++){
  c[2]++; if(c[2]>=P){c[1]++;c[2]=c[1]+1;if(c[1]>=P-1){c[0]++;c[1]=c[0]+1;c[2]=c[1]+1;}}
  for(let i=0;i<k;i++)A[i]=pool[c[i]];
  const E=++gEpoch;
  for(let ai=0;ai<k;ai++){const a=A[ai];for(let pi=0;pi<21;pi++)stamp[a+Kp[pi]+OFF]=E;}
  for(let ai=0;ai<k-1;ai++){for(let bi=ai+1;bi<k;bi++){const s2=A[ai]+A[bi];for(let ki=0;ki<7;ki++)stamp[s2+K[ki]+OFF]=E;}}
  for(let ai=0;ai<k-2;ai++){for(let bi=ai+1;bi<k-1;bi++){const s2=A[ai]+A[bi];for(let ci2=bi+1;ci2<k;ci2++)stamp[s2+A[ci2]+OFF]=E;}}
  let ok=true;
  for(let i=0;i<nA;i++){const v=needA[i];const p=-v;
    if(p===A[0]||p===A[1]||p===A[2])continue;
    if(stamp[v+OFF]!==E){ok=false;break;}}
  if(ok)pass++;
}
const el=Date.now()-t0;
console.log(`iters=${NIT} pass=${pass} rate=${(NIT/el*1000/1000).toFixed(0)}K/s`);
