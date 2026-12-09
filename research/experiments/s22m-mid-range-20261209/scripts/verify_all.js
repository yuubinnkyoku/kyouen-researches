// verify_all.js — 出版済み s(2,2,m) 証人（m=11..26）の一括独立幾何検証
'use strict';
const sub=(p,q)=>[p[0]-q[0],p[1]-q[1],p[2]-q[2]];
const dot=(u,v)=>u[0]*v[0]+u[1]*v[1]+u[2]*v[2];
const cross3=(u,v)=>[u[1]*v[2]-u[2]*v[1],u[2]*v[0]-u[0]*v[2],u[0]*v[1]-u[1]*v[0]];
const zero3=(u)=>u[0]===0&&u[1]===0&&u[2]===0;
function col4(p1,p2,p3,p4){const u=sub(p2,p1);return zero3(cross3(u,sub(p3,p1)))&&zero3(cross3(u,sub(p4,p1)));}
function cop4(p1,p2,p3,p4){return dot(cross3(sub(p2,p1),sub(p3,p1)),sub(p4,p1))===0;}
function cc4(p1,p2,p3,p4){if(!cop4(p1,p2,p3,p4))return false;const pts=[p1,p2,p3,p4];
for(let i=0;i<4;i++)if(zero3(cross3(sub(pts[(i+1)%4],pts[i]),sub(pts[(i+2)%4],pts[i]))))return false;
const u=sub(p2,p1),v=sub(p3,p1),t=sub(p4,p1);
const uu=BigInt(dot(u,u)),vv=BigInt(dot(v,v)),uv=BigInt(dot(u,v));
const tt=BigInt(dot(t,t)),tu=BigInt(dot(t,u)),tv=BigInt(dot(t,v));
const det=4n*(uu*vv-uv*uv);const aN=2n*vv*(uu-uv),bN=2n*uu*(vv-uv);
return tt*det-2n*(aN*tu+bN*tv)===0n;}
const COLS=['00','01','10','11'];
// K1935 出版証人（scan m=11..17・rwit m=18..25・m26enum m=26）
const WITS=[
[11,[[0],[1,2],[3,4,6],[1,4,7]]],
[12,[[1],[0,3],[2,5,7],[2,3,8]]],
[13,[[0],[0,1,7],[2,3,9],[0,4,6]]],
[14,[[0],[1,2,4],[1,8,11],[2,5,8]]],
[15,[[0],[1,2,6],[4,5,10],[5,6,7]]],
[16,[[0],[1,2,6],[4,5,10],[5,6,7]]],
[17,[[1,10],[2,11],[3,7,11],[7,8,9]]],
[18,[[8,17],[3,14,17],[8,10,13],[4,9,15]]],
[19,[[6,7,8],[4,7,12],[1,11],[2,4,16]]],
[20,[[0,1,13],[1,16,19],[3,5],[2,7,19]]],
[21,[[3,8,12],[1,8,18],[3,13,20],[4,9]]],
[22,[[5,6,14],[3,6,12],[1,5,16],[0,7]]],
[23,[[1,9,18],[1,6,11],[9,13,16],[7,8]]],
[24,[[19,21],[5,16,17],[11,18,23],[8,11,17]]],
[25,[[13,15,20],[5,10,15],[0,13,18],[11,12]]],
[26,[[11,12],[2,10,18],[3,13,23],[8,10,23]]],
];
let allOK=true;
for(const [M,cols] of WITS){
  const pts=[];
  for(let i=0;i<4;i++)for(const t of cols[i])pts.push([+COLS[i][0],+COLS[i][1],t]);
  const n=pts.length;
  let unsafe=0;
  for(let i=0;i<n;i++)for(let j=i+1;j<n;j++)for(let a=j+1;a<n;a++)for(let b=a+1;b<n;b++)
    if(col4(pts[i],pts[j],pts[a],pts[b])||cc4(pts[i],pts[j],pts[a],pts[b]))unsafe++;
  const unblocked=[];
  for(let ci=0;ci<4;ci++){const x=+COLS[ci][0],y=+COLS[ci][1];
    for(let t=0;t<M;t++){if(cols[ci].includes(t))continue;const q=[x,y,t];let bl=false;
      for(let i=0;i<n&&!bl;i++)for(let j=i+1;j<n&&!bl;j++)for(let a=j+1;a<n&&!bl;a++)
        if(col4(q,pts[i],pts[j],pts[a])||cc4(q,pts[i],pts[j],pts[a]))bl=true;
      if(!bl)unblocked.push(COLS[ci]+':'+t);}}
  const ok=unsafe===0&&unblocked.length===0;
  if(!ok)allOK=false;
  console.log('WIT m='+M+' n='+n+' unsafe='+unsafe+' unblocked='+unblocked.length+(ok?' VERIFIED':' FAIL '+JSON.stringify(unblocked.slice(0,3))));
}
console.log(allOK?'ALL_PUBLISHED_WITNESSES_VERIFIED (m=11..26, 16 witnesses)':'VERIFY_FAIL');