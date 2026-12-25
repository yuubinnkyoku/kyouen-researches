'use strict';
// k3slack.js — k=3 c/d classes: slack = 2n-4-nd distribution and H2-k3 (U_full <= 2n-8) tightness.
// Reuses the census functions verbatim from analyze_k3.js. Usage: node k3slack.js odd|even
const fs = require('fs');
const MMAX = 4000000, Q0MAX = 49;
function gcd3(a,b,c){function g(a,b){a=Math.abs(a);b=Math.abs(b);while(b){[a,b]=[b,a%b];}return a;}return g(g(a,b),c);}
function buildBuckets(mmax){const xs=[],ys=[],ss=[];const ymax=Math.floor(Math.sqrt(mmax));
for(let x=0;x<=ymax;x++){const x2=x*x;for(let y=x;y<=ymax;y++){const s=x2+y*y;if(s>mmax)break;xs.push(x);ys.push(y);ss.push(s);}}
const N=ss.length;const cnt=new Int32Array(mmax+1);for(let i=0;i<N;i++)cnt[ss[i]]++;
const start=new Int32Array(mmax+2);for(let s=0;s<=mmax;s++)start[s+1]=start[s]+cnt[s];
const pos=start.slice(0,mmax+1);const bx=new Int32Array(N),by=new Int32Array(N);
for(let i=0;i<N;i++){const s=ss[i];const p=pos[s]++;bx[p]=xs[i];by[p]=ys[i];}return{start,bx,by,mmax};}
function repsOf(B,M){const out=[];for(let i=B.start[M];i<B.start[M+1];i++){const x=B.bx[i],y=B.by[i];
if(x===0){out.push([0,y],[0,-y],[y,0],[-y,0]);}else if(y===0){out.push([x,0],[-x,0],[0,x],[0,-x]);}
else if(x===y){out.push([x,x],[x,-x],[-x,x],[-x,-x]);}else{out.push([x,y],[x,-y],[-x,y],[-x,-y],[y,x],[y,-x],[-y,x],[-y,-x]);}}return out;}
function classesOf(reps,q0){const map=new Map();for(const[x,y]of reps){const kx=((x%q0)+q0)%q0,ky=((y%q0)+q0)%q0;const key=kx+','+ky;
if(!map.has(key))map.set(key,{rho:[kx,ky],reps:[]});map.get(key).reps.push([x,y]);}
const res=[];for(const{rho,reps:rs}of map.values()){if(gcd3(rho[0],rho[1],q0)!==1)continue;
const wx=(q0-rho[0])%q0,wy=(q0-rho[1])%q0;const pts=rs.map(([x,y])=>[(x+wx)/q0,(y+wy)/q0]);res.push({rho,w0:[wx,wy],pts});}return res;}
function symTypes(w0,q0){const t=[];if(((w0[0]+w0[1])%q0+q0)%q0===0)t.push('a');if(((w0[0]-w0[1])%q0+q0)%q0===0)t.push('b');
if(w0[0]%q0===0)t.push('c');if(w0[1]%q0===0)t.push('d');return t;}
function spanOf(ch){let a=Infinity,b=-Infinity,c=Infinity,d=-Infinity;for(const p of ch){if(p[0]<a)a=p[0];if(p[0]>b)b=p[0];if(p[1]<c)c=p[1];if(p[1]>d)d=p[1];}return Math.max(b-a,d-c);}
function warmSpan(pts){let best=Infinity;const n=pts.length;for(const key of[0,1]){const s=pts.slice().sort((a,b)=>a[key]-b[key]);
for(let lo=0;lo+4<n;lo++){const w=spanOf(s.slice(lo,lo+5));if(w<best)best=w;}}return best;}
function ncut5(pts){if(pts.length<5)return Infinity;const n=pts.length;let best=warmSpan(pts)+1;
const byX=pts.slice().sort((a,b)=>a[0]-b[0]);for(let lo=0;lo<n;lo++){if(n-lo<5)break;let hi=lo;
while(hi<n&&byX[hi][0]-byX[lo][0]<=best-1)hi++;const win=byX.slice(lo,hi);const m=win.length;if(m<5)continue;
const chosen=[];(function rec(st){if(chosen.length===5){const s=spanOf(chosen)+1;if(s<best)best=s;return;}
if(m-st<5-chosen.length)return;for(let i=st;i<m;i++){const p=win[i];if(chosen.length>0){if(spanOf(chosen.concat([p]))+1>=best)continue;}
chosen.push(p);rec(i+1);chosen.pop();}})(0);}return best;}
function uvSpan(ch){let a=Infinity,b=-Infinity,c=Infinity,d=-Infinity;for(const p of ch){if(p[0]<a)a=p[0];if(p[0]>b)b=p[0];if(p[1]<c)c=p[1];if(p[1]>d)d=p[1];}return Math.max(b-a,d-c);}
function warmNdiag(pts){let best=Infinity;const uv=pts.map(p=>[p[0]-p[1],p[0]+p[1]]);const n=uv.length;
for(const key of[0,1]){const s=uv.slice().sort((a,b)=>a[key]-b[key]);for(let lo=0;lo+4<n;lo++){const w=uvSpan(s.slice(lo,lo+5));if(w<best)best=w;}}return best;}
function ndiagMin(pts){if(pts.length<5)return Infinity;const n=pts.length;let best=warmNdiag(pts);
const uv=pts.map(p=>[p[0]-p[1],p[0]+p[1]]);const byU=uv.slice().sort((a,b)=>a[0]-b[0]);
for(let lo=0;lo<n;lo++){if(n-lo<5)break;let hi=lo;while(hi<n&&byU[hi][0]-byU[lo][0]<=best)hi++;
const win=byU.slice(lo,hi);const m=win.length;if(m<5)continue;const chosen=[];
(function rec(st){if(chosen.length===5){const s=uvSpan(chosen);if(s<best)best=s;return;}
if(m-st<5-chosen.length)return;for(let i=st;i<m;i++){const p=win[i];if(chosen.length>0){if(uvSpan(chosen.concat([p]))>=best)continue;}
chosen.push(p);rec(i+1);chosen.pop();}})(0);}return best;}
const MODE=process.argv[2];
const B=buildBuckets(MMAX);
const slackHist=new Map();let minSlack=Infinity;const tight=[];let h2min=Infinity;
for(let q0=3;q0<=Q0MAX;q0+=2){for(let M=MODE==='odd'?5:2;M<=MMAX;M+=(MODE==='odd'?4:2)){
const reps=repsOf(B,M);if(reps.length<5)continue;
for(const cl of classesOf(reps,q0)){const types=symTypes(cl.w0,q0);const cd=types.filter(t=>t==='c'||t==='d');
if(!cd.length)continue;if(cl.pts.length!==6)continue;
for(const type of cd){const prs=[];let bad=false;
for(const[x,y]of cl.pts){if(type==='c'){if(x===0){bad=true;break;}if(x>0)prs.push([x,y]);}else{if(y===0){bad=true;break;}if(y>0)prs.push([x,y]);}}
if(bad||prs.length!==3)continue;
const n=ncut5(cl.pts);const nd=ndiagMin(cl.pts);
const uv=cl.pts.map(p=>[p[0]-p[1],p[0]+p[1]]);
const us=uv.map(e=>e[0]);const vs=uv.map(e=>e[1]);
const Ufull=Math.max(...us)-Math.min(...us);const Vfull=Math.max(...vs)-Math.min(...vs);
const slack=2*n-4-nd;const h2slack=2*n-8-Ufull;
const key=slack<=20?String(slack):'>20';
slackHist.set(key,(slackHist.get(key)||0)+1);
if(slack<minSlack)minSlack=slack;
if(h2slack<h2min)h2min=h2slack;
if(slack<=10&&tight.length<30){tight.push({M,q0,w0:cl.w0,type,prs,n,nd,slack,Ufull,Vfull,h2slack});}
break;}
}}}
const hist={};const keys=[...slackHist.keys()].sort((a,b)=>a==='>20'?1:(b==='>20'?-1:(+a)-(+b)));
for(const k of keys)hist[k]=slackHist.get(k);
fs.writeFileSync('/home/user/work/kyouen-cd/outputs/k3slack-'+MODE+'.json',JSON.stringify({mode:MODE,minSlack,h2min,hist,tight},null,1));
console.log(JSON.stringify({mode:MODE,minSlack,h2min,hist,tightCount:tight.length}));