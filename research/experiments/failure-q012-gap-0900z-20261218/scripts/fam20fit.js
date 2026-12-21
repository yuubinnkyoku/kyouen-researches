'use strict'; // fit W and D as min over candidate formulas for m = p^2 family
function isqrt(n){ let r=Math.floor(Math.sqrt(n)); while(r*r>n)r--; while((r+1)*(r+1)<=n)r++; return r; }
function isPrime(n){ for(let d=2;d*d<=n;d++) if(n%d===0) return false; return n>1; }
function gauss(p){ for(let v=1;v*v<p;v++){ const u=isqrt(p-v*v); if(u>v&&u*u+v*v===p) return [u,v]; } return null; }
function reps(M){ const out=[]; for(let x=0;x*x<=M;x++){ const s=M-x*x,y=isqrt(s); if(y*y!==s) continue;
  if(x===0){ if(y===0) out.push([0,0]); else out.push([0,y],[0,-y]); }
  else if(y===0) out.push([x,0],[-x,0]);
  else if(x===y) out.push([x,x],[x,-x],[-x,x],[-x,-x]);
  else out.push([x,y],[x,-y],[-x,y],[-x,-y]); } return out; }
function bruteWD(pts){
  const n=pts.length; let W=Infinity,D=Infinity;
  const tp=pts.map(p=>[p[0]-p[1],p[0]+p[1]]);
  const idx=[...Array(n).keys()];
  const rec=(start,cur)=>{ if(cur.length===5){
    let x0=Infinity,x1=-Infinity,y0=Infinity,y1=-Infinity;
    for(const i of cur){const p=pts[i]; if(p[0]<x0)x0=p[0]; if(p[0]>x1)x1=p[0]; if(p[1]<y0)y0=p[1]; if(p[1]>y1)y1=p[1];}
    const w=Math.max(x1-x0,y1-y0); if(w<W)W=w;
    let u0=Infinity,u1=-Infinity,v0=Infinity,v1=-Infinity;
    for(const i of cur){const p=tp[i]; if(p[0]<u0)u0=p[0]; if(p[0]>u1)u1=p[0]; if(p[1]<v0)v0=p[1]; if(p[1]>v1)v1=p[1];}
    const d=Math.max(u1-u0,v1-v0); if(d<D)D=d; return; }
    for(let i=start;i<n;i++){cur.push(i);rec(i+1,cur);cur.pop();} };
  rec(0,[]); return {W,D};
}
// candidate measures (axis) for 5-subsets built from pairs/axis, in terms of (m,A,T,B,S):
// pair coords: P1: (±A,±T),(±T,±A); P2: (±B,±S),(±S,±B); axis: (0,±m),(±m,0)
// candidate windows (top-axis + 2 mirror pairs):
//  X1: {(0,m),(±A,T),(±B,S)}: max(2B, m-S)   [x-range 2B since B... careful: x-range = 2*max(A,B)]
//  X2: {(0,m),(±A,T),(±S,B)}: max(2S, m-B)
//  X3: {(0,m),(±T,A),(±B,S)}: max(2B, m-S)  same x... x-range 2max(T,B)
//  X4: {(0,m),(±T,A),(±S,B)}: max(2S, m-B)
// staircases: {(−A,T),(0,m),(A,T),(B,S),(m,0)}: max(m+A, m) = m+A ... etc.
function cands(m,A,T,B,S){
  const o = {};
  o['X1'] = Math.max(2*Math.max(A,B), m-S);       // (±A,T),(±B,S) + top
  o['X2'] = Math.max(2*Math.max(A,S), m-B);       // (±A,T),(±S,B) + top
  o['X3'] = Math.max(2*Math.max(T,B), m-S);       // (±T,A),(±B,S) + top
  o['X4'] = Math.max(2*Math.max(T,S), m-B);       // (±T,A),(±S,B) + top
  o['stA'] = m+A;   // staircase via P1 pair + (m,0)
  o['stT'] = m+T;
  o['stB'] = m+B;
  o['stS'] = m+S;
  // pure pair windows:
  o['P11'] = Math.max(2*Math.max(A,T), T-A);      // {(±A,T),(±T,A)}
  o['P22'] = Math.max(2*Math.max(B,S), S-B);      // {(±B,S),(±S,B)}
  o['P12a'] = Math.max(2*Math.max(A,S), Math.abs(T-B)); // {(±A,T),(±S,B)}
  o['P12b'] = Math.max(2*Math.max(A,B), Math.abs(T-S)); // {(±A,T),(±B,S)}
  o['P12c'] = Math.max(2*Math.max(T,S), Math.abs(A-B)); // {(±T,A),(±S,B)}
  o['P12d'] = Math.max(2*Math.max(T,B), Math.abs(A-S)); // {(±T,A),(±B,S)}
  return o;
}
// D-candidates: same windows transformed. Compute D-measure of each window directly:
function dmeas(win){ const tp=win.map(p=>[p[0]-p[1],p[0]+p[1]]);
  let u0=Infinity,u1=-Infinity,v0=Infinity,v1=-Infinity;
  for(const p of tp){ if(p[0]<u0)u0=p[0]; if(p[0]>u1)u1=p[0]; if(p[1]<v0)v0=p[1]; if(p[1]>v1)v1=p[1]; }
  return Math.max(u1-u0,v1-v0); }
function wmeas(win){ let x0=Infinity,x1=-Infinity,y0=Infinity,y1=-Infinity;
  for(const p of win){ if(p[0]<x0)x0=p[0]; if(p[0]>x1)x1=p[0]; if(p[1]<y0)y0=p[1]; if(p[1]>y1)y1=p[1]; }
  return Math.max(x1-x0,y1-y0); }
function allwins(m,A,T,B,S){
  const P1=[[A,T],[-A,T],[T,A],[-T,A]], P2=[[B,S],[-B,S],[S,B],[-S,B]];
  const wins=[];
  const mk=(p1,p2)=>{ wins.push([[0,m],...p1,...p2]); };
  mk([P1[0],P1[1]],[P2[0],P2[1]]); mk([P1[0],P1[1]],[P2[2],P2[3]]);
  mk([P1[2],P1[3]],[P2[0],P2[1]]); mk([P1[2],P1[3]],[P2[2],P2[3]]);
  // staircases: top + one pair + (m,0) + one single
  wins.push([[-A,T],[0,m],[A,T],[B,S],[m,0]]);
  wins.push([[-A,T],[0,m],[A,T],[S,B],[m,0]]);
  wins.push([[-T,A],[0,m],[T,A],[B,S],[m,0]]);
  wins.push([[-T,A],[0,m],[T,A],[S,B],[m,0]]);
  wins.push([[-B,S],[0,m],[B,S],[A,T],[m,0]]);
  wins.push([[-B,S],[0,m],[B,S],[T,A],[m,0]]);
  wins.push([[-S,B],[0,m],[S,B],[A,T],[m,0]]);
  wins.push([[-S,B],[0,m],[S,B],[T,A],[m,0]]);
  // pure pairs
  wins.push([[A,T],[-A,T],[T,A],[-T,A]]);
  wins.push([[B,S],[-B,S],[S,B],[-S,B]]);
  wins.push([[A,T],[-A,T],[S,B],[-S,B]]);
  wins.push([[A,T],[-A,T],[B,S],[-B,S]]);
  wins.push([[T,A],[-T,A],[S,B],[-S,B]]);
  wins.push([[T,A],[-T,A],[B,S],[-B,S]]);
  return wins;
}
let bad=0, badD=0, n=0;
const PMAX=parseInt(process.env.PMAX||'1000',10);
for(let p=5;p<=PMAX;p+=4){ if(!isPrime(p))continue; const [u,v]=gauss(p); const m=p*p;
  const q=Math.abs(u*u-v*v), r=2*u*v;
  const A=p*Math.min(q,r), T=p*Math.max(q,r);
  const B=4*u*v*q, S=Math.abs(u*u*u*u-6*u*u*v*v+v*v*v*v);
  const R=reps(m*m); const {W,D}=bruteWD(R);
  const wins=allwins(m,A,T,B,S);
  const Wf=Math.min(...wins.map(wmeas)), Df=Math.min(...wins.map(dmeas));
  n++;
  if(Wf!==W){ bad++; console.log(`W-MISMATCH p=${p} (u,v)=(${u},${v}) brute=${W} formula=${Wf}`); }
  if(Df!==D){ badD++; console.log(`D-MISMATCH p=${p} (u,v)=(${u},${v}) brute=${D} formula=${Df}`); }
}
console.log(`checked=${n} W-formula mismatches=${bad} D-formula mismatches=${badD}`);
