// census.js — complete enumeration of exactly-7-point circles on 6×m boards.
// Completeness (P1-P4, proved in README): any >=7-point circle on 6 rows has
// center (s/2,b/2), r^2=R/4 integers; occupied rows have integer chords
// t_y<=2(m-1) with t_y^2=R-(2y-b)^2; >=4 occupied rows; any two occupied rows
// (y1<y2, chords t1,t2) determine d1=2y1-b=(t1^2-t2^2-4D^2)/(4D), R=t1^2+d1^2.
'use strict';
function isqrt(n){if(n<0)return -1;let r=Math.floor(Math.sqrt(n));while(r*r>n)r--;while((r+1)*(r+1)<=n)r++;return r;}
function evalCircle(R,b,m,minN){
  const t=new Array(6).fill(null);
  for(let y=0;y<6;y++){const d=2*y-b,q=R-d*d;if(q>=0){const r=isqrt(q);if(r*r===q)t[y]=r;}}
  const occ=[];for(let y=0;y<6;y++)if(t[y]!==null)occ.push(y);
  if(occ.length<4)return[];
  if(2*occ.length<minN)return[];
  const par=((R-b)%2+2)%2,S=2*(m-1),out=[];
  for(let s=par;s<=S;s+=2){
    let N=0;const rows=[];
    for(let y=0;y<6;y++){
      let pts=0,kind='empty';
      if(t[y]!==null){
        if(t[y]===0){pts=1;kind='tangent';}
        else{const xa=(s-t[y])/2,xb=(s+t[y])/2;
          pts=(xa>=0&&xa<=m-1?1:0)+(xb>=0&&xb<=m-1?1:0);
          kind=pts===2?'full':pts===1?'clip':'off';}
      }
      rows.push({t:t[y],pts,kind});N+=pts;
    }
    if(N>=minN)out.push({s,N,rows});
  }
  return out;
}
function census(m,opts={}){const minN=opts.minN||7,T=2*(m-1),seen=new Set(),found=[];
  for(let y1=0;y1<6;y1++)for(let y2=y1+1;y2<6;y2++){const D=y2-y1,DD=4*D*D;
    for(let t1=0;t1<=T;t1++){const t1sq=t1*t1;
      for(let t2=0;t2<=T;t2++){const num=t1sq-t2*t2-DD;
        if(num%(4*D)!==0)continue;
        const d1=num/(4*D),b=2*y1-d1,R=t1sq+d1*d1,key=R+':'+b;
        if(seen.has(key))continue;seen.add(key);
        for(const ev of evalCircle(R,b,m,minN))found.push({m,R,b,s:ev.s,N:ev.N,rows:ev.rows});
      }}}
  return found;}
const mode=process.argv[2]||'census';
if(mode==='census'){const a=parseInt(process.argv[3],10),z=parseInt(process.argv[4],10),results=[];
  for(let m=a;m<=z;m++){const circles=census(m).filter(c=>c.N===7);
    const tangent=circles.filter(c=>c.rows.some(r=>r.kind==='tangent')).length;
    results.push({m,total:circles.length,tangent,nontangent:circles.length-tangent});}
  console.log(JSON.stringify(results));}
else if(mode==='detail'){const m=parseInt(process.argv[3],10);
  const circles=census(m).filter(c=>c.N===7&&!c.rows.some(r=>r.kind==='tangent'));
  console.log(JSON.stringify(circles.map(c=>({m:c.m,R:c.R,b:c.b,s:c.s,
    pattern:c.rows.map(r=>r.kind==='empty'||r.kind==='off'?'.':String(r.pts)).join(''),
    rows:c.rows.map((r,y)=>r.kind==='empty'||r.kind==='off'?null:{y,t:r.t,pts:r.pts,kind:r.kind}).filter(Boolean)}))));}
