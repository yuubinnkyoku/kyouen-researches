// verify_m26.js — m=26 証人の独立幾何検証（s22m_mid.js と同一の整数厳密述語・スタンドアロン）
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

const WITS=[
  [[11,12],[2,10,18],[3,13,23],[8,10,23]],
  [[11,12],[3,13,23],[2,10,18],[8,10,23]],
  [[13,14],[2,12,22],[7,15,23],[2,15,17]],
  [[13,14],[7,15,23],[2,12,22],[2,15,17]],
];
const COLS=['00','01','10','11'];
const M=26;
let allOK=true;
for(const cols of WITS){
  const pts=[];
  for(let i=0;i<4;i++)for(const t of cols[i])pts.push([+COLS[i][0],+COLS[i][1],t]);
  let unsafe=0;
  for(let i=0;i<11;i++)for(let j=i+1;j<11;j++)for(let a=j+1;a<11;a++)for(let b=a+1;b<11;b++)
    if(col4(pts[i],pts[j],pts[a],pts[b])||cc4(pts[i],pts[j],pts[a],pts[b]))unsafe++;
  const unblocked=[];
  for(let ci=0;ci<4;ci++){const x=+COLS[ci][0],y=+COLS[ci][1];
    for(let t=0;t<M;t++){if(cols[ci].includes(t))continue;const q=[x,y,t];let bl=false;
      for(let i=0;i<11&&!bl;i++)for(let j=i+1;j<11&&!bl;j++)for(let a=j+1;a<11&&!bl;a++)
        if(col4(q,pts[i],pts[j],pts[a])||cc4(q,pts[i],pts[j],pts[a]))bl=true;
      if(!bl)unblocked.push(COLS[ci]+':'+t);}}
  const ok=unsafe===0&&unblocked.length===0;
  if(!ok)allOK=false;
  console.log('WIT26 '+JSON.stringify(cols)+' unsafe='+unsafe+' unblocked='+unblocked.length+(ok?' VERIFIED':' FAIL'));
}
console.log(allOK?'M26_ALL_WITNESSES_VERIFIED':'M26_VERIFY_FAIL');