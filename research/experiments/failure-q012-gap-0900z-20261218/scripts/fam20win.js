'use strict'; // print actual W- and D-minimizing 5-subsets for size-20 family members
const fs = require('fs');
function isqrt(n){ let r = Math.floor(Math.sqrt(n)); while (r*r>n) r--; while ((r+1)*(r+1)<=n) r++; return r; }
function isPrime(n){ for (let d=2;d*d<=n;d++) if (n%d===0) return false; return n>1; }
function gauss(p){ for (let v=1;v*v<p;v++){ const u=isqrt(p-v*v); if (u>v&&u*u+v*v===p) return [u,v]; } return null; }
function reps(M){ const out=[]; for(let x=0;x*x<=M;x++){ const s=M-x*x,y=isqrt(s); if(y*y!==s) continue;
  if(x===0){ if(y===0) out.push([0,0]); else out.push([0,y],[0,-y]); }
  else if(y===0) out.push([x,0],[-x,0]);
  else if(x===y) out.push([x,x],[x,-x],[-x,x],[-x,-x]);
  else out.push([x,y],[x,-y],[-x,y],[-x,-y]); } return out; }
function bruteWD(pts){
  const n=pts.length; let W=Infinity,D=Infinity; const wwin=[],dwin=[];
  const tp=pts.map(p=>[p[0]-p[1],p[0]+p[1]]);
  const idx=[...Array(n).keys()];
  const rec=(start,cur)=>{ if(cur.length===5){ 
      let x0=Infinity,x1=-Infinity,y0=Infinity,y1=-Infinity;
      for(const i of cur){const p=pts[i]; if(p[0]<x0)x0=p[0]; if(p[0]>x1)x1=p[0]; if(p[1]<y0)y0=p[1]; if(p[1]>y1)y1=p[1];}
      const w=Math.max(x1-x0,y1-y0);
      if(w<W){W=w;wwin.length=0;wwin.push(cur.slice());} else if(w===W&&wwin.length<4)wwin.push(cur.slice());
      let u0=Infinity,u1=-Infinity,v0=Infinity,v1=-Infinity;
      for(const i of cur){const p=tp[i]; if(p[0]<u0)u0=p[0]; if(p[0]>u1)u1=p[0]; if(p[1]<v0)v0=p[1]; if(p[1]>v1)v1=p[1];}
      const d=Math.max(u1-u0,v1-v0);
      if(d<D){D=d;dwin.length=0;dwin.push(cur.slice());} else if(d===D&&dwin.length<4)dwin.push(cur.slice());
      return; }
    for(let i=start;i<n;i++){cur.push(i);rec(i+1,cur);cur.pop();} };
  rec(0,[]); return {W,D,wwin,dwin};
}
for (const p of [41,61,101,113,181,197,293,313,317,421]) {
  const [u,v]=gauss(p), m=p*p;
  const R=reps(m*m);
  const {W,D,wwin,dwin}=bruteWD(R);
  const show=c=>c.map(i=>`(${R[i][0]},${R[i][1]})`).join(' ');
  console.log(`p=${p} (u,v)=(${u},${v}) m=${m} W=${W} D=${D} fail=${W===D}`);
  console.log(`  Wwin: ${show(wwin[0])}`);
  console.log(`  Dwin: ${show(dwin[0])}`);
}
