#!/usr/bin/env node
// excess-beyond.js — EXCESS-BEYOND check: for every FAILURE with g=1 (no shared
// split prime between t^2+h^2 and b^2+h^2), classify each excess class point:
// is its A-part among the 4 structural A-reps {t+hi, t-hi, X, X-conj} (X = the
// A-part of Z3) and its B-part among the 4 structural B-reps? Records counts.
// Structural = the reps forced by Z1, Z2, Z3. Law (observed): never both.
// Usage: node excess-beyond.js HMIN HMAX OUT.json
'use strict';
const { famBand, classPointsConic } = require('./conic-class.js');
const { factorBig, gcdBig } = require('./lib-extra.js');
const fs = require('fs');
function gmul(a,b){return [a[0]*b[0]-a[1]*b[1], a[0]*b[1]+a[1]*b[0]];}
function gdiv(a,b){const n=b[0]*b[0]+b[1]*b[1];const num=gmul(a,[b[0],-b[1]]);if(num[0]%n!==0n||num[1]%n!==0n)return null;return [num[0]/n,num[1]/n];}
function sqrtMinus1(p){for(let g=2n;g<p;g++){let x=1n,e=(p-1n)/4n,base=g%p;while(e>0n){if(e&1n)x=x*base%p;base=base*base%p;e>>=1n;}if((x*x)%p===p-1n)return x;}throw new Error('no sqrt-1 '+p);}
function gp(p){const x=sqrtMinus1(p);let r0=[p,0n],r1=[x%p,1n];let g=0;while(g++<200){const n1=r1[0]*r1[0]+r1[1]*r1[1];if(n1===p)return r1;const num0=r0[0]*r1[0]+r0[1]*r1[1],num1=-r0[0]*r1[1]+r0[1]*r1[0];const q0=num0/n1,q1=num1/n1;const qq0=num0-q0*n1>n1/2n?q0+1n:q0,qq1=num1-q1*n1>n1/2n?q1+1n:q1;const r2=[r0[0]-qq0*r1[0]+qq1*r1[1],r0[1]-qq0*r1[1]-qq1*r1[0]];r0=r1;r1=r2[0]<0n?[-r2[0],-r2[1]]:r2;}throw new Error('gp fail '+p);}
function piExp(g,pi){let a=0,cur=[g[0],g[1]];while(true){const q=gdiv(cur,pi);if(!q)break;cur=q;a++;}return a;}
const HMIN=Number(process.argv[2]||3), HMAX=Number(process.argv[3]||9999), OUT=process.argv[4];
const stats={HMIN,HMAX,failG1:0,excessPts:0,inA:0,inB:0,both:0,neither:0,records:[]};
for(let h=HMIN;h<=HMAX;h+=4) for(const c of famBand(h)){
  const {t,b}=c; const k=h+1;
  const {pts}=classPointsConic(h,t,b);
  if(pts.length===3) continue;
  const th2=BigInt(t)*BigInt(t)+BigInt(h*h), bh2=BigInt(b)*BigInt(b)+BigInt(h*h);
  if(gcdBig(th2,bh2)!==1n) continue;
  stats.failG1++;
  const fa=factorBig(th2), fb=factorBig(bh2);
  const A=[],B=[];
  for(const [p,e] of fa) A.push({p,e,pi:gp(p)});
  for(const [p,e] of fb) B.push({p,e,pi:gp(p)});
  const prof=g=>{const pr={};let cur=[g[0],g[1]];for(const s of A.concat(B)){const a=piExp(cur,s.pi);pr[s.p.toString()]=a;for(let i=0;i<a;i++)cur=gdiv(cur,s.pi);}return pr;};
  const A1=BigInt(t)*BigInt(b)+BigInt(h*h);
  const Z1=prof([A1,BigInt(h*(b-t))]);
  const gam=pt=>[BigInt(pt.o),BigInt(2*h*pt.y)];
  const Z3p=prof(gam(pts.find(p=>p.c===k)));
  const keyOf=(pr,side)=>side.map(s=>pr[s.p.toString()]+"/"+s.e).join(",");
  const flip=(pr,side)=>side.map(s=>(s.e-pr[s.p.toString()])+"/"+s.e).join(",");
  const setA=new Set([keyOf(Z1,A),flip(Z1,A),keyOf(Z3p,A),flip(Z3p,A)]);
  const setB=new Set([keyOf(Z1,B),flip(Z1,B),keyOf(Z3p,B),flip(Z3p,B)]);
  for(const pt of pts){
    if(pt.c===0||pt.c===1||pt.c===k) continue;
    stats.excessPts++;
    const pr=prof(gam(pt));
    const inA=setA.has(keyOf(pr,A)), inB=setB.has(keyOf(pr,B));
    if(inA)stats.inA++; if(inB)stats.inB++;
    if(inA&&inB){stats.both++;stats.records.push({h,F:c.F,t,b,ic:pts.length,c:pt.c,ray:pt.ray});}
    if(!inA&&!inB)stats.neither++;
  }
}
fs.writeFileSync(OUT,JSON.stringify(stats,null,1)+"\n");
console.error(JSON.stringify({failG1:stats.failG1,excessPts:stats.excessPts,inA:stats.inA,inB:stats.inB,both:stats.both,neither:stats.neither}));
