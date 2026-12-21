// compare2.js — memory-lean census: cheap row-structure precheck before dedupe.
'use strict';
const fs=require('fs');
const fams=JSON.parse(fs.readFileSync(process.argv[2],'utf8'));
const a=parseInt(process.argv[3],10),z=parseInt(process.argv[4],10);
function isqrt(n){if(n<0)return -1;let r=Math.floor(Math.sqrt(n));while(r*r>n)r--;while((r+1)*(r+1)<=n)r++;return r;}
function rowStruct(R,b){const t=new Array(6).fill(null);let tang=false,occ=0;
  for(let y=0;y<6;y++){const d=2*y-b,q=R-d*d;
    if(q>=0){const r=isqrt(q);if(r*r===q){t[y]=r;occ++;if(r===0)tang=true;}}}
  return {t,occ,tang};}
function census7(m){const T=2*(m-1),seen=new Set();let total=0,tangent=0,evals=0;
  for(let y1=0;y1<6;y1++)for(let y2=y1+1;y2<6;y2++){const D=y2-y1,DD=4*D*D;
    for(let t1=0;t1<=T;t1++){const t1sq=t1*t1;
      for(let t2=0;t2<=T;t2++){const num=t1sq-t2*t2-DD;
        if(num%(4*D)!==0)continue;
        const d1=num/(4*D),b=2*y1-d1,R=t1sq+d1*d1;
        const rs=rowStruct(R,b);
        if(rs.occ<4)continue;
        const key=R+':'+b;
        if(seen.has(key))continue;seen.add(key);
        evals++;
        // full s-scan
        const par=((R-b)%2+2)%2,S=2*(m-1);
        for(let s=par;s<=S;s+=2){let N=0;
          for(let y=0;y<6;y++){const tt=rs.t[y];if(tt===null)continue;
            if(tt===0){N++;continue;} // tangent point (s/2,y) always on board
            // left point: (s-tt)/2 in [0,m-1] <=> tt<=s and s-tt<=2(m-1)
            if(tt<=s&&s-tt<=S)N++;
            if(tt<=S-s)N++;}
          if(N===7){total++;if(rs.tang)tangent++;}}}}}
  return {total,tangent,nontangent:total-tangent,evals};}
const curve={};
for(let m=a;m<=z;m++)curve[m]=(m>=11?2*(m-10):0);
for(const f of fams){for(const [k,v] of Object.entries(f.curve)){const m=+k;
  if(m>=a&&m<=z)curve[m]+=v;}}
let bad=0;
for(let m=a;m<=z;m++){const c=census7(m);
  if(c.total!==curve[m]||c.tangent!==(m>=11?2*(m-10):0)){
    bad++;console.log(`MISMATCH m=${m}: census total=${c.total} tangent=${c.tangent} | formula=${curve[m]}`);}}
console.log(`range [${a},${z}] mismatches=${bad}`);
