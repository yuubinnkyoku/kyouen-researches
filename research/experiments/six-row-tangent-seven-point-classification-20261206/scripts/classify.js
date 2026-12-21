// classify.js — verification stack for the six-row tangent 7-point classification.
// V1: setting {1,2,5} — complete search over the Pell sequence u1^2-2v^2=1 (all
//     solutions are (3+2*sqrt2)^n), testing u5^2 = 5(u1^2-4), u1 <= 10^40 (BigInt).
// V3: setting {1,4,5} — machine check of the factorization proof (u1-v)(u1+v)=3.
// V4: modulus obstruction certificates for the 18 dead settings + negative controls.
// V5: geometric direct control on 6 x m (all 7-point circles via exact triples;
//     tangent = a board row where the x-quadratic has zero discriminant and the
//     sole lattice point sits at the double root). Expect tangent count = 2(m-10).
'use strict';
const bigSq = (n)=>{ if(n<0n) return false; let lo=0n, hi=n; while(lo<=hi){ const mid=(lo+hi)/2n; const s=mid*mid; if(s===n) return true; if(s<n) lo=mid+1n; else hi=mid-1n; } return false; };
const isqrt = (n)=>{ if(n<0n) return -1n; let lo=0n, hi=n+1n; while(hi-lo>1n){ const mid=(lo+hi)/2n; if(mid*mid<=n) lo=mid; else hi=mid; } return lo; };

function v1(limitU1){
  let u1=3n, v=2n; const sols=[]; let n=1; let tested=0;
  while(u1 <= limitU1){
    tested++;
    const t = 5n*(u1*u1-4n);
    if(bigSq(t)) sols.push({n, u1:u1.toString(), H:(u1*u1+1n).toString(), u5:isqrt(t).toString()});
    const nu = 3n*u1 + 4n*v, nv = 2n*u1 + 3n*v; u1=nu; v=nv; n++;
  }
  return {tested, sols};
}
function v3(limitU1){
  const sols=[];
  for(let u1=2; u1<=limitU1; u1++){
    const t = u1*u1-3; const r = Math.floor(Math.sqrt(t));
    if(r*r===t){ const t5 = 5*(u1*u1-4); const r5 = Math.floor(Math.sqrt(t5));
      sols.push({u1, v:r, H:u1*u1+1, u5sq:t5, u5:(r5*r5===t5)?r5:null}); }
  }
  return sols;
}
function sqrSet(M){ const s=new Set(); for(let x=0;x<M;x++) s.add((x*x)%M); return s; }
function hasSurvivor(j, M){
  const sq=sqrSet(M);
  for(let h=0;h<M;h++){
    let ok=true;
    for(const jj of j){ let v=((jj%M)*((h-jj)%M))%M; if(v<0)v+=M; if(!sq.has(v)){ok=false;break;} }
    if(ok) return h;
  }
  return null;
}
const CERTS = [
  {s:'-1,1,2',M:8},{s:'-1,1,3',M:8},{s:'-1,1,4',M:8},{s:'-1,2,3',M:9},{s:'-1,2,4',M:16},
  {s:'-1,3,4',M:9},{s:'-2,-1,2',M:16},{s:'-2,-1,3',M:7},{s:'-2,1,3',M:8},{s:'-2,2,3',M:9},
  {s:'-3,-2,-1',M:8},{s:'-4,-2,-1',M:7},{s:'-4,-3,-1',M:8},{s:'-4,-3,-2',M:9},{s:'-5,-3,-1',M:8},
  {s:'-5,-3,-2',M:8},{s:'-5,-4,-2',M:16},{s:'-5,-4,-3',M:8},
];
function v4(){
  const out=[];
  for(const c of CERTS){ const j=c.s.split(',').map(Number); out.push({setting:c.s, M:c.M, obstructed: hasSurvivor(j,c.M)===null}); }
  for(const s of ['-5,-2,-1','-5,-4,-1']){
    const j=s.split(',').map(Number); let cert=null;
    const MODS=[7,8,9,11,13,16,19,23,25,27,29,31,32,37,41,43,47,49,64,81,121];
    for(const M of MODS){ if(hasSurvivor(j,M)===null){ cert=M; break; } }
    out.push({setting:s, M:cert, obstructed:cert!==null, note:'special (handled by V3/V1, expected unobstructed: H=10 resp. factorization)'});
  }
  return out;
}
function gcd(a,b){a=Math.abs(a);b=Math.abs(b);while(b){const t=a%b;a=b;b=t;}return a;}
function circleABC(p1,p2,p3){
  const [x1,y1]=p1,[x2,y2]=p2,[x3,y3]=p3;
  const s1=x1*x1+y1*y1,s2=x2*x2+y2*y2,s3=x3*x3+y3*y3;
  const det=x1*(y2-y3)-y1*(x2-x3)+(x2*y3-x3*y2);
  if(det===0) return null;
  const B=s1*(y2-y3)-y1*(s2-s3)+(s2*y3-s3*y2);
  const C=x1*(s2-s3)-s1*(x2-x3)+(x2*s3-x3*s2);
  const D=x1*(y2*s3-y3*s2)-y1*(x2*s3-x3*s2)+s1*(x2*y3-x3*y2);
  let a=det,b=-B,c=-C,d=-D;
  const g=gcd(gcd(gcd(a,b),c),d); if(g>1){a/=g;b/=g;c/=g;d/=g;}
  if(a<0||(a===0&&(b<0||(b===0&&(c<0||(c===0&&d<0)))))){a=-a;b=-b;c=-c;d=-d;}
  return [a,b,c,d];
}
function v5(w,m){
  const P=[]; for(let y=0;y<w;y++)for(let x=0;x<m;x++)P.push([x,y]);
  const n=P.length, cmap=new Map();
  for(let i=0;i<n;i++)for(let j=i+1;j<n;j++)for(let k=j+1;k<n;k++){
    const co=circleABC(P[i],P[j],P[k]); if(!co)continue;
    const key=co.join(','); if(!cmap.has(key))cmap.set(key,co);
  }
  const res=[];
  for(const co of cmap.values()){
    const [a,b,c,d]=co;
    const rows={}; for(const [x,y] of P) if(a*(x*x+y*y)+b*x+c*y+d===0){(rows[y]=rows[y]||[]).push(x);}
    const np=Object.values(rows).reduce((s,r)=>s+r.length,0);
    if(np!==7) continue;
    let tangent=false;
    for(let y=0;y<w;y++){
      const disc = b*b - 4*a*(a*y*y+c*y+d);
      if(disc===0){ const rx = -b/(2*a); if(rows[y] && rows[y].length===1 && rows[y][0]===rx) tangent=true; }
    }
    const pat=Object.keys(rows).map(Number).sort((p,q)=>p-q).map(r=>rows[r].length).join('');
    res.push({co:co.join(','), pat, tangent});
  }
  return {m, n7:res.length, tangentCount:res.filter(r=>r.tangent).length,
    tangentCircles:res.filter(r=>r.tangent).map(r=>r.co),
    nonTangentPatterns:res.filter(r=>!r.tangent).map(r=>r.pat).sort()};
}
const out = {};
out.v1_pell_search_u1_le_1e40 = v1(10n**40n);
out.v3_145_factorization_check = v3(2000000);
out.v4_certificates = v4();
out.v5_geometric = {};
for(const m of [11,12,13,14,15,16,18,20,24]) out.v5_geometric[m]=v5(6,m);
console.log(JSON.stringify(out,null,1));