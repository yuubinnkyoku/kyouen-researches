#!/usr/bin/env node
// k3q3_verify.js — verification of the Q3-C / AO / FACT theorem chain
// (2026-12-26 0045z session, K3-RED bad-config reduction).
//
// THEOREM AO (class size = rep-pair count):
//   For M odd, 3∤M, M≡1 (mod 3), M a sum of two squares, EVERY rep-pair
//   {A,B} (A>B>0, A²+B²=M) has exactly one component ≡0 (mod 3) and
//   contributes EXACTLY ONE point to each of the two q0=3 classes
//   (w0x=1,2). Hence |class(w0x=A0)| == P(M) := #rep-pairs for BOTH A0.
//   In particular k=3 ⟺ P(M)=3 ⟺ M = p²q or p^5 type.
// THEOREM FACT (factored gap equations):
//   For M = p²q (πp = α+βi, πq = a+bi the Gaussian factors), an R-gap of 9
//   (x-gap 3) between two class points forces |α+β| ∈ {1,3,9} or
//   |α−β| ∈ {1,3,9} (the gap equations factor as
//   (α±β)·|a(α±β) ± b(α∓β)| = ±9). Unmixed mod-3 type cases give only
//   even R-gaps, so odd gap 9 is impossible there.
// Checks: E-AO (class size == P(M), residues correct, x,y integral),
// E-FACT (|α±β| ∈ {1,3,9} for every gap-9 P(M)=3 class),
// E-KER (no gap-9 P(M)=3 class realizes a bad config D<6; escape stats).
// Deterministic. Usage: node k3q3_verify.js [MMAX=2000000]
'use strict';
const MMAX = parseInt(process.argv[2] || '2000000', 10);
function reps(M){const out=[];for(let S=1;S*S<M;S++){const rem=M-S*S;const R=Math.round(Math.sqrt(rem));if(R*R===rem&&R>S){out.push([R,S]);}}return out;}
const spf=new Int32Array(MMAX+1);
for(let i=2;i<=MMAX;i++) if(!spf[i]) for(let j=i;j<=MMAX;j+=i) if(!spf[j]) spf[j]=i;
function factor(n){const f={};while(n>1){const p=spf[n];let e=0;while(n%p===0){n/=p;e++;}f[p]=e;}return f;}
function classPts(pairs,A0){
  const pts=[]; const target=(3-A0)%3;
  for(const[A,B]of pairs){
    let R0,S0;
    if(B%3===0){R0=A;S0=B;}else{R0=B;S0=A;}
    let R=((R0%3)+3)%3===target? R0 : -R0;
    pts.push([R,S0]);
  }
  return pts;
}
let aoChecked=0, aoFail=0, k3n=0;
for(let M=5;M<=MMAX;M+=2){
  if(M%3!==1) continue;
  const f=factor(M); let ok=true;
  for(const[p,e]of Object.entries(f)) if(p%4===3 && e%2===1){ok=false;break;}
  if(!ok) continue;
  const pairs=reps(M);
  if(pairs.length===0) continue;
  const c1=classPts(pairs,1), c2=classPts(pairs,2);
  const bad = c1.length!==pairs.length||c2.length!==pairs.length||
    c1.some(([R,S])=>((R+1)%3+3)%3!==0||S%3!==0||S<=0)||
    c2.some(([R,S])=>((R+2)%3+3)%3!==0||S%3!==0||S<=0);
  if(bad){aoFail++;if(aoFail<6)console.error('AO FAIL',M,pairs.length);}
  aoChecked++; if(pairs.length===3)k3n++;
}
console.log(JSON.stringify({check:'E-AO', MMAX, Mcount:aoChecked, fails:aoFail, P3count:k3n}));
let factN=0, factFail=0, badCfg=0; const escapes={}; const samples=[];
for(let M=5;M<=MMAX;M+=2){
  if(M%3!==1) continue;
  const f=factor(M); let ok=true; const p1=[];
  for(const[p,e]of Object.entries(f)){ if(p%2===0||p%4===3){ if(p%4===3&&e%2===1)ok=false; continue;} p1.push([+p,e]); }
  if(!ok) continue;
  const pairs=reps(M);
  if(pairs.length!==3) continue;
  if(p1.map(x=>x[1]).sort().join()!=='1,2') continue;
  const P=p1.find(x=>x[1]===2)[0];
  for(const A0 of [1,2]){
    const cls=classPts(pairs,A0);
    const pts=cls.map(([R,S])=>[(R+A0)/3,S/3]);
    if(pts.some(p=>!Number.isInteger(p[0])||!Number.isInteger(p[1]))){console.error('NONINT',M,A0);process.exit(1);}
    const Rs=cls.map(c=>c[0]).sort((a,b)=>a-b);
    if(![Rs[1]-Rs[0],Rs[2]-Rs[1]].includes(9)) continue;
    factN++;
    const pr=reps(P); const [al,be]=pr[0];
    if(![1,3,9].includes(Math.abs(al-be))&&![1,3,9].includes(al+be)){factFail++;console.error('FACT FAIL',M,P,al,be);}
    const xs=pts.map(p=>p[0]),ys=pts.map(p=>p[1]);
    const X=Math.max(...xs)-Math.min(...xs);
    const bb=xs.map((x,i)=>x+ys[i]),aa=xs.map((x,i)=>x-ys[i]);
    let pi=0;for(let i=1;i<3;i++)if(bb[i]>bb[pi])pi=i;
    let qi=0;for(let i=1;i<3;i++)if(aa[i]<aa[qi])qi=i;
    const Dx=X-(xs[pi]-xs[qi]);
    const yss=[...ys].sort((a,b)=>b-a);
    const Dy=(yss[0]+yss[1])-(ys[pi]+ys[qi]);
    const z=aa[pi]-bb[qi];
    const D=2*Math.max(X,yss[0]+yss[1])-(Math.max(...bb)-Math.min(...aa));
    if(z%2!==0||D%2!==0){console.error('PARITY FAIL',M,A0);process.exit(1);}
    if(D<6){badCfg++;console.error('BAD CONFIG',M,A0,pts,z,Dx,Dy,D);}
    const key='z='+z+',Dx='+Dx+',Dy='+Dy;
    escapes[key]=(escapes[key]||0)+1;
    if(samples.length<12)samples.push({M,P,Q:p1.find(x=>x[1]===1)[0],A0,pts,z,Dx,Dy,D});
  }
}
console.log(JSON.stringify({check:'E-FACT/E-KER', MMAX, gap9classes:factN, factFails:factFail, badConfigs:badCfg, escapes, samples}));
