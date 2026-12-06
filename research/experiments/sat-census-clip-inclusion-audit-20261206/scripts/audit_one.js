// one width per process: m from argv
'use strict';
function circleABC(p1,p2,p3){
  const [x1,y1]=p1,[x2,y2]=p2,[x3,y3]=p3;
  const s1=x1*x1+y1*y1,s2=x2*x2+y2*y2,s3=x3*x3+y3*y3;
  const det=x1*(y2-y3)-y1*(x2-x3)+(x2*y3-x3*y2);
  if(det===0)return null;
  const B=s1*(y2-y3)-y1*(s2-s3)+(s2*y3-s3*y2);
  const C=x1*(s2-s3)-s1*(x2-x3)+(x2*s3-x3*s2);
  const D=x1*(y2*s3-y3*s2)-y1*(x2*s3-x3*s2)+s1*(x2*y3-x3*y2);
  let a=det,b=-B,c=-C,d=-D;
  const g0=Math.abs(a),g1=Math.abs(b),g2=Math.abs(c),g3=Math.abs(d);
  const gcd=(a,b)=>{a=Math.abs(a);b=Math.abs(b);while(b){const t=a%b;a=b;b=t;}return a;};
  const g=gcd(gcd(gcd(a,b),c),d); if(g>1){a/=g;b/=g;c/=g;d/=g;}
  if(a<0||(a===0&&(b<0||(b===0&&(c<0||(c===0&&d<0)))))){a=-a;b=-b;c=-c;d=-d;}
  return [a,b,c,d];
}
const m=Number(process.argv[2]);
const P=[];for(let y=0;y<4;y++)for(let x=0;x<m;x++)P.push([x,y]);
const n=P.length;
const circMap=new Map();
for(let i=0;i<n;i++)for(let j=i+1;j<n;j++){
  const pi=P[i],pj=P[j];
  for(let k=j+1;k<n;k++){
    const co=circleABC(pi,pj,P[k]); if(co===null)continue;
    const key=co[0]+','+co[1]+','+co[2]+','+co[3]; if(!circMap.has(key))circMap.set(key,co);
  }
}
let cnt=0,seven=0;
for(const co of circMap.values()){
  let c=0; for(let idx=0;idx<n;idx++){const x=P[idx][0],y=P[idx][1]; if(co[0]*(x*x+y*y)+co[1]*x+co[2]*y+co[3]===0)c++;}
  if(c>=7){cnt++; if(c===7)seven++;}
}
console.log(JSON.stringify({m,circles_ge7:cnt,sevenPt:seven}));