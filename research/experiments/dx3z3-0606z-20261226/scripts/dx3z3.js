// dx3z3.js - K63-Z3-DEAD: complete enumeration of all four z=-3 Diophantines at Dx=3
//
// Theorem (K3342, universal): INERT-FREE M, q0=6, k=3 class with D_x=3  =>  z != -3
// (strictly stronger than K3341 which needed Dy=0).
//
// Proof chain (see kit README): K3339 canonical form (u=-1, orientation O+/-, b>t>=2),
// z=-3 <=> V(w_p)-U(w_q) = -18. Case deaths: p=q (S=9 vs 6|S), (1,2) z=-3-b (b=0),
// (2,1) z=3-b (b=6, 3|b). Remaining 8 combos map to 4 equations (c-values):
//   A: (3,2)O+ V3=-(t-3)(b-3), (1,3)O- U3=(t-3)(b-3)      c_A = (t-3)(b-3)
//   B: (3,2)O- V3=(t+3)(b-3),  (1,3)O+ U3=-(t+3)(b-3)     c_B = (t+3)(b-3)
//   C: (2,3)O+ U3=36-(t+3)(b+3), (3,1)O- V3=(t+3)(b+3)-36 c_C = (t+3)(b+3)-36
//   D: (2,3)O- U3=(t-3)(b+3)+36, (3,1)O+ V3=-((t-3)(b+3)+36) c_D = (t-3)(b+3)+36
// each requiring n^2 = 2M - c^2 for the third class point (U3^2+V3^2 = 2M).
//
// Complete enumeration bounds (hand-proved, see README):
//   A: X=(t+3)(b+3), (X-n)(X+n)=72tb, e1e2=18tb, (e1-18)(e2-18)=-54(t+b-3)<0
//      => e=min(e1,e2) in 1..17; b=e(e-3t-9)/(e(t+3)-18t); b>=t+2 => t<=99. Loop e 1..17, t 2..100.
//   C: X'=(t-3)(b-3), n^2-X'^2=216(t+b-3)>0, m=n-X'>0, m(m+2X')=216(t+b-3),
//      b=[216(t-3)+6m(t-3)-m^2]/[2m(t-3)-216].
//      t=2 (u=-1, den<0 always): b=(m-102)/2+5616/(m+108), integrality => (m+108)|5616 => m<=5508.
//      t>=4: den<0 branch => u=1 only, m in [19,107]; den>0 branch => disc>=0 => m<=36, t<=218.
//      Loop m 1..5600, t 2..222.
//   B: X_B=(t-3)(b+3), n^2-X_B^2=72tb>0, m=n-X_B>0, m(2X_B+m)=72tb,
//      b=(m^2+6m(t-3))/(2(36t-m(t-3))), den>0 forced (num>0).
//      t=2: b=(m-78)/2+2808/(m+72), integrality => (m+72)|2808 => m<=2736.
//      t>=4 (u=t-3>=1): m<36+108/u<=144; j=36-m: j>=1 => b<105 => u<=99; j=0 => b=u+6 odd dead;
//      j<=-1 => den>0 => u<108 => u<=107 => t<=110. Loop m 1..2800, t 2..112.
//   D: X_D=(t+3)(b-3)+36, (X_D-n)(X_D+n)=72(tb+18), e1=(X_D-n)/2, e2=(X_D+n)/2,
//      e1+e2=X_D, e1e2=18tb+324, (e1-18)(e2-18)=-54(b-t-3).
//      b=t+2 branch: n^2=(t^2+2t-3)^2-216 => (t^2+2t-3-n)(t^2+2t-3+n)=216 => only (t,b)=(4,6), 3|b dead.
//      b>=t+4: e in 1..17, b=(e^2+3et-27e+324)/(e(t+3)-18t), den>0 => t<3e/(18-e)<=51.
//      Loop e 1..17 and explicit b=t+2 check, t 2..112.
//
// Every candidate (t,b) passes: b>=t+2, t,b even, 3!|tb, isSq(2M-c^2) direct re-check,
// then k (full Gaussian enumeration of norm-M points) and shape (Dx,Dy,z) for k=3.
// Node stdlib only. Deterministic.
function sieve(n){const bs=new Uint8Array(n+1);const ps=[];for(let i=2;i<=n;i++){if(!bs[i]){ps.push(i);for(let j=i*i;j<=n;j+=i)bs[j]=1;}}return ps;}
const PRIMES=sieve(100000);
function factorize(M){const out=[];let m=M;for(const p of PRIMES){if(p*p>m)break;if(m%p===0){let e=0;while(m%p===0){m/=p;e++;}out.push({p,e});}}if(m>1)out.push({p:m,e:1});return out;}
function repOf(p){for(let a=1;a*a<p;a++){const b2=p-a*a,b=Math.sqrt(b2);if(Number.isInteger(b)&&b>0)return [a,b];}throw new Error('no rep '+p);}
const gmul=(a,b)=>[a[0]*b[0]-a[1]*b[1],a[0]*b[1]+a[1]*b[0]];
const gconj=a=>[a[0],-a[1]];
function allNormM(factors){let ws=[[1,0]];for(const {e,rep} of factors){const next=[];let pow=[[1,0]],powc=[[1,0]];
  for(let i=1;i<=e;i++){pow[i]=gmul(pow[i-1],rep);powc[i]=gmul(powc[i-1],gconj(rep));}
  for(const w of ws)for(let a=0;a<=e;a++)next.push(gmul(w,gmul(pow[a],powc[e-a])));ws=next;}return ws;}
function classPointsRaw(ws,q0,w0x){const kx=((q0-w0x)%q0+q0)%q0;const seen=new Set(),pts=[];
  for(const w of ws)for(const base of [w,gconj(w)]){let z=base;
    for(let u=0;u<4;u++){const A=z[0],S=z[1];
      if(S>0&&S%q0===0&&((A%q0)+q0)%q0===kx){const key=A+','+S;if(!seen.has(key)){seen.add(key);pts.push([A,S]);}}
      z=[-z[1],z[0]];}}
  pts.sort((a,b)=>a[0]-b[0]);return pts;}
function analyzeRaw(pts){const xs=pts.map(p=>(p[0]+1)/6),ys=pts.map(p=>p[1]/6);
  const X=Math.max(...xs)-Math.min(...xs);const ysort=ys.slice().sort((a,b)=>b-a);const T=ysort[0]+ysort[1];
  const bb=xs.map((x,i)=>x+ys[i]),aa=xs.map((x,i)=>x-ys[i]);
  let pi=0;for(let i=1;i<3;i++)if(bb[i]>bb[pi])pi=i;
  let qi=0;for(let i=1;i<3;i++)if(aa[i]<aa[qi])qi=i;
  return {X,T,pi,qi,Dx:X-(xs[pi]-xs[qi]),Dy:T-(ys[pi]+ys[qi]),z:aa[pi]-bb[qi]};}
const isSq=(x)=>{if(x<0)return false;const r=Math.round(Math.sqrt(x));return r*r===x;};
function classShape(M){
  const fac=factorize(M);const factors=fac.map(({p,e})=>({p,e,rep:repOf(p)}));
  const pts=classPointsRaw(allNormM(factors),6,1);
  const k=pts.length;
  if(k!==3)return {k,shape:null,zm3:false,kernel:false};
  const an=analyzeRaw(pts);
  return {k,shape:{Dx:an.Dx,Dy:an.Dy,z:an.z},zm3:an.Dx===3&&an.z===-3,
    kernel:an.Dx===3&&an.Dy===0&&an.z===-3};
}
function trySol(eq,tag,t,b,c){
  if(b<t+2||b%2!==0||b%3!==0?false:true){} // placeholder
  if(b<t+2||b%2!==0||b%3===0)return null;
  const M=(t*t+9)*(b*b+9);
  if(!isSq(2*M-c*c))return null;
  const n=Math.round(Math.sqrt(2*M-c*c));
  const cs=classShape(M);
  return {eq,tag,t,b,M,n,k:cs.k,shape:cs.shape,zm3:cs.zm3,kernel:cs.kernel};
}
const res={A:[],B:[],C:[],D:[]};
// A complete
for(let e=1;e<=17;e++)for(let t=2;t<=100;t+=2){
  if(t%3===0)continue;
  const den=e*(t+3)-18*t, num=e*(e-3*t-9);
  if(den===0||num%den!==0)continue;
  const r=trySol('A','e'+e,t,num/den,(t-3)*(num/den-3));
  if(r)res.A.push(r);
}
// B complete
for(let t=2;t<=112;t+=2){
  if(t%3===0)continue;
  for(let m=1;m<=2800;m++){
    const u=t-3;
    const den=2*(36*t-m*u), num=m*m+6*m*u;
    if(den<=0||num%den!==0)continue; // num>0 always so b>0 needs den>0
    const r=trySol('B','m'+m,t,num/den,(t+3)*(num/den-3));
    if(r)res.B.push(r);
  }
}
// C complete
for(let m=1;m<=5600;m++)for(let t=2;t<=222;t+=2){
  if(t%3===0)continue;
  const u=t-3;
  const den=2*m*u-216, num=216*u+6*m*u-m*m;
  if(den===0||num%den!==0)continue;
  const r=trySol('C','m'+m,t,num/den,(t+3)*(num/den+3)-36);
  if(r)res.C.push(r);
}
// D complete: e-loop (b>=t+4) + explicit b=t+2 branch
const dT2=[];
for(let t=2;t<=112;t+=2){
  if(t%3===0)continue;
  const b0=t+2;
  if(b0%2===0&&b0%3!==0){
    const r=trySol('D','t2branch',t,b0,(t-3)*(b0+3)+36);
    if(r){res.D.push(r);dT2.push({t,b:b0});}
  }
  for(let e=1;e<=17;e++){
    const den=e*(t+3)-18*t, num=e*e+3*e*t-27*e+324;
    if(den<=0||num%den!==0)continue; // num>0 always, den<0 => b<0
    const r=trySol('D','e'+e,t,num/den,(t-3)*(num/den+3)+36);
    if(r&&num/den>=t+4)res.D.push(r);
  }
}
const summ={mode:'z3kill'};
let total=0,k3=0,zm3=0,kernel=0;const k3list=[];
for(const eq of ['A','B','C','D']){
  const lst=res[eq];
  total+=lst.length;
  k3+=lst.filter(h=>h.k===3).length;
  zm3+=lst.filter(h=>h.zm3).length;
  kernel+=lst.filter(h=>h.kernel).length;
  for(const h of lst)if(h.k===3)k3list.push({eq,t:h.t,b:h.b,M:h.M,shape:h.shape});
  summ[eq]={count:lst.length,kTally:{},k3:lst.filter(h=>h.k===3).length,
    zm3:lst.filter(h=>h.zm3).length,kernel:lst.filter(h=>h.kernel).length,solutions:lst};
  for(const h of lst){const key='k'+h.k;summ[eq].kTally[key]=(summ[eq].kTally[key]||0)+1;}
}
summ.summary={total,k3,zm3,kernel,k3list,D_t2branch:dT2};
console.log(JSON.stringify(summ,null,1));
