// dx3kernel.js - K63 kernel (-3,3,0) reduction: Diophantine E1 + Dy=0 case-orientation lemma
//
// Modes:
//   e1 B            search E1: n^2 = 2(t^2+9)(b^2+9) - (t-3)^2(b-3)^2
//                    over even t,b (2<=t<b<=B, 3!|tb), dedup canonical (t=|Im g|<b=|Im alpha|),
//                    with k (class point count), e1/e2 factor form, w3 reconstruction + validity
//   lemma SCANFILE  verify the Dy=0 case-orientation lemma on all Dx=3 hits of a dx3fam scan JSON
//   all4 B          supplementary: the 4 case-condition Diophantines (A/B/C/D) with k and kernel flag
//
// Theory (see kit README):
//   Dx=3 k=3 INERT-FREE class (K3339): close pair w_L,w_S (A-gap 18), canonical u=-1 form:
//     O+ : g=eps(3+ti), alpha=eps(3+bi)  -> w_L=(9-tb,3(b+t)), w_S=(-9-tb,3(b-t))
//     O- : g=eps(3-ti), alpha=eps(3+bi)  -> w_L=(9+tb,3(b-t)), w_S=(tb-9,3(b+t))
//   (b>t>=2 forced by S>0; S_S=3(b-t) is the smaller close-pair S in both)
//   Dy=0 lemma (4-combo): Dy=0 <=> (p,q) hit the two largest S, i.e.
//     [(case(3,2) or (2,3)) & O+ & S3>=S_S]  or  [(case(1,3) or (3,1)) & O- & S3>=S_S]
//   (S_S=3(b-t) is the min close-pair S in BOTH orientations; S_L=3(b+t) the max)
//   kernel z=-3 (with Dy=0) survives only in:
//     (3,2)O+: V3=U_L-18=-(t-3)(b-3)      (1,3)O-: U3=V_S+18=(t-3)(b-3)     -> E1
//     (2,3)O+: U3=V_L+18=36-(t+3)(b+3)   (3,1)O-: V3=U_S-18=(t+3)(b+3)-36   -> E3
//   (1,2)/(2,1) die: z=-3-b resp 3-b (b=0 or 3|b=6); p=q cases die: z=-S/3, S=9 vs 6|S.
//   E1: n^2 = 2M - (t-3)^2(b-3)^2  <=> (X-n)(X+n)=72tb, X=(t+3)(b+3)
//       <=> exists e1,e2>0: e1+e2=(t+3)(b+3), e1*e2=18tb  [(e1-18)(e2-18)=-54(t+b-3)]
//   E3: n^2 = 2M - ((t+3)(b+3)-36)^2 <=> (n-X')(n+X')=216(t+b-3), X'=(t-3)(b-3)
//       <=> exists f1,f2>0: f1+f2=2(t-3)(b-3), f1*f2=216(t+b-3)
//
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

const mode=process.argv[2]||'e1';

if(mode==='e1'){
  const B=Number(process.argv[3]||6000);
  const hits=[];
  for(let t=2;t<B;t+=2){
    if(t%3===0)continue;
    for(let b=t+2;b<=B;b+=2){
      if(b%3===0)continue;
      const M=(t*t+9)*(b*b+9);
      const c=(t-3)*(b-3);
      if(isSq(2*M-c*c)){
        const n=Math.round(Math.sqrt(2*M-c*c));
        const X=(t+3)*(b+3);
        const e1=(X-n)/2,e2=(X+n)/2;
        const fac=factorize(M);
        const factors=fac.map(({p,e})=>({p,e,rep:repOf(p)}));
        const pts=classPointsRaw(allNormM(factors),6,1);
        // w3 reconstruction (both sign roots, both U/V assignments) + class-point validity
        const cands=[];
        for(const s of [n,-n]){
          // O+ (3,2): V3=-c, U3=s -> A3=(s-c)/2, S3=(s+c)/2
          // O- (1,3): U3=c, V3=s -> A3=(c+s)/2, S3=(c-s)/2
          for(const [A3,S3,tag] of [[(s-c)/2,(s+c)/2,'O+'],[(c+s)/2,(c-s)/2,'O-']]){
            if(Number.isInteger(A3)&&Number.isInteger(S3)&&S3>0&&S3%6===0&&((A3%6)+6)%6===5){
              cands.push({tag,A:A3,S:S3});
            }
          }
        }
        const k=pts.length;
        let shape=null;
        if(k===3){const an=analyzeRaw(pts);shape={Dx:an.Dx,Dy:an.Dy,z:an.z};}
        hits.push({t,b,M,fac:fac.map(f=>f.p+'^'+f.e).join('*'),k,n,e1,e2,cands,shape,
          kernel:!!(shape&&shape.Dx===3&&shape.Dy===0&&shape.z===-3)});
      }
    }
  }
  const ks={};for(const h of hits)ks['k'+h.k]=(ks['k'+h.k]||0)+1;
  console.log(JSON.stringify({mode:'e1',bound:B,hits:hits.length,kTally:ks,kernelRealizations:hits.filter(h=>h.kernel).length,
    k3:hits.filter(h=>h.k===3).length,hits},null,1));
}else if(mode==='lemma'){
  const fs=require('fs');
  const d=JSON.parse(fs.readFileSync(process.argv[3],'utf8'));
  let ok=0;const bad=[];
  const rows=[];
  for(const h of d.hits){
    const fac=factorize(h.M);const factors=fac.map(({p,e})=>({p,e,rep:repOf(p)}));
    const pts=classPointsRaw(allNormM(factors),6,1);
    const an=analyzeRaw(pts);
    let pair=null;
    for(let i=0;i<3;i++)for(let j=i+1;j<3;j++)if(Math.abs(pts[i][0]-pts[j][0])===18)pair=[i,j];
    const k3=3-pair[0]-pair[1];
    const nm=(i)=>i===k3?'3':(i===pair[0]?'1':'2');
    const caseName=nm(an.pi)+','+nm(an.qi);
    const SL=pts[pair[1]][1],SS=pts[pair[0]][1];
    const orient=SL>SS?'+':'-';
    const S3=pts[k3][1];
    const lemDy0=((caseName==='3,2'||caseName==='2,3')&&orient==='+'&&S3>=SS)||((caseName==='1,3'||caseName==='3,1')&&orient==='-'&&S3>=SS);
    const match=(an.Dy===0)===lemDy0;
    if(match)ok++;else bad.push({M:h.M,caseName,orient,S3,SL,SS,Dy:an.Dy,lemDy0});
    rows.push({M:h.M,case:caseName,orient,Dy:an.Dy,S3,SL,SS,lemDy0,match});
  }
  console.log(JSON.stringify({mode:'lemma',classes:d.hits.length,match:ok,bad:bad.length,badExamples:bad.slice(0,5),rows},null,1));
}else if(mode==='all4'){
  const B=Number(process.argv[3]||2000);
  const cvals={
    'A_(t-3)(b-3)':(t,b)=>Math.abs((t-3)*(b-3)),
    'B_(t+3)(b-3)':(t,b)=>Math.abs((t+3)*(b-3)),
    'C_(t+3)(b+3)-36':(t,b)=>Math.abs((t+3)*(b+3)-36),
    'D_(t-3)(b+3)+36':(t,b)=>Math.abs((t-3)*(b+3)+36),
  };
  const hits=[];
  for(let t=2;t<=B;t+=2){
    if(t%3===0)continue;
    for(let b=2;b<=B;b+=2){
      if(b%3===0||b===t)continue;
      const M=(t*t+9)*(b*b+9);
      for(const [name,f] of Object.entries(cvals)){
        const c=f(t,b);
        if(isSq(2*M-c*c)){
          const fac=factorize(M);
          const factors=fac.map(({p,e})=>({p,e,rep:repOf(p)}));
          const pts=classPointsRaw(allNormM(factors),6,1);
          let rec={eq:name,t,b,M,k:pts.length};
          if(pts.length===3){const an=analyzeRaw(pts);rec={...rec,Dx:an.Dx,Dy:an.Dy,z:an.z,kernel:an.Dx===3&&an.Dy===0&&an.z===-3};}
          hits.push(rec);
        }
      }
    }
  }
  const byEq={};
  for(const h of hits){(byEq[h.eq]=byEq[h.eq]||[]).push(h);}
  const summary={mode:'all4',bound:B,total:hits.length,k3:hits.filter(h=>h.k===3).length,kernel:hits.filter(h=>h.kernel).length,byEq:{}};
  for(const [name,lst] of Object.entries(byEq)){
    summary.byEq[name]={hits:lst.length,k3:lst.filter(h=>h.k===3).length,kernel:lst.filter(h=>h.kernel).length,
      k3detail:lst.filter(h=>h.k===3)};
  }
  console.log(JSON.stringify(summary,null,1));
}else if(mode==='e3'){
  const B=Number(process.argv[3]||6000);
  const hits=[];
  for(let t=2;t<B;t+=2){
    if(t%3===0)continue;
    for(let b=t+2;b<=B;b+=2){
      if(b%3===0)continue;
      const M=(t*t+9)*(b*b+9);
      const c=(t+3)*(b+3)-36;
      if(isSq(2*M-c*c)){
        const n=Math.round(Math.sqrt(2*M-c*c));
        const Xp=(t-3)*(b-3);
        const f1=Xp-n,f2=Xp+n; // f1+f2=2Xp, f1*f2=216(t+b-3); signs: f1 may be negative
        const fac=factorize(M);
        const factors=fac.map(({p,e})=>({p,e,rep:repOf(p)}));
        const pts=classPointsRaw(allNormM(factors),6,1);
        // w3 reconstruction: (2,3)O+: U3=36-(t+3)(b+3)=-c, V3=+-n -> A3=(V3+U3)/2, S3=(U3-V3)/2
        //                   (3,1)O-: V3=(t+3)(b+3)-36=c,  U3=+-n -> A3=(U3+V3)/2, S3=(U3-V3)/2
        const cands=[];
        for(const s of [n,-n]){
          for(const [U3,V3,tag] of [[-c,s,'(2,3)O+'],[s,c,'(3,1)O-']]){
            const A3=(U3+V3)/2,S3=(U3-V3)/2;
            if(Number.isInteger(A3)&&Number.isInteger(S3)&&S3>0&&S3%6===0&&((A3%6)+6)%6===5){
              cands.push({tag,A:A3,S:S3});
            }
          }
        }
        const k=pts.length;
        let shape=null;
        if(k===3){const an=analyzeRaw(pts);shape={Dx:an.Dx,Dy:an.Dy,z:an.z};}
        hits.push({t,b,M,fac:fac.map(f=>f.p+'^'+f.e).join('*'),k,n,f1,f2,cands,shape,
          kernel:!!(shape&&shape.Dx===3&&shape.Dy===0&&shape.z===-3)});
      }
    }
  }
  const ks={};for(const h of hits)ks['k'+h.k]=(ks['k'+h.k]||0)+1;
  console.log(JSON.stringify({mode:'e3',bound:B,hits:hits.length,kTally:ks,kernelRealizations:hits.filter(h=>h.kernel).length,
    k3:hits.filter(h=>h.k===3).length,hits},null,1));
}else if(mode==='complete'){
  // COMPLETE enumeration of E1 and E3 solution sets (no bound on b; t/m/e bounded analytically).
  // E1: e:=min(e1,e2) in 1..17 (since (e1-18)(e2-18)=-54(t+b-3)<0); per e,
  //     b = e(e-3t-9)/(e(t+3)-18t) and b>=t+2 forces (18-e)t^2+(36-8e)t+(e^2-15e)<=0 => t<=99 (max at e=17).
  // E3: f1=-m<0 (n>(t-3)(b-3) always), m(m+2(t-3)(b-3))=216(t+b-3);
  //     b = [216(t-3)+6m(t-3)-m^2]/[2m(t-3)-216]; branches mu>108 (u=t-3>=5, m<~12u) and
  //     6u<m<108/u (u in {1,3}); b>=t+2 with 2mu^2<=432u+1080 gives u<=218 (m=1) => t<=221, m<=107.
  const res={E1:[],E3:[]};
  for(let e=1;e<=17;e++){
    for(let t=2;t<=100;t+=2){
      if(t%3===0)continue;
      const den=e*(t+3)-18*t, num=e*(e-3*t-9);
      if(den===0)continue;
      if(num%den!==0)continue;
      const b=num/den;
      if(b<t+2||b%2!==0||b%3===0)continue;
      const M=(t*t+9)*(b*b+9), c=(t-3)*(b-3);
      if(!isSq(2*M-c*c))continue; // sanity: must hold
      const n=Math.round(Math.sqrt(2*M-c*c));
      const fac=factorize(M);const factors=fac.map(({p,e})=>({p,e,rep:repOf(p)}));
      const pts=classPointsRaw(allNormM(factors),6,1);
      let shape=null;
      if(pts.length===3){const an=analyzeRaw(pts);shape={Dx:an.Dx,Dy:an.Dy,z:an.z};}
      res.E1.push({e,t,b,M,k:pts.length,n,shape,kernel:!!(shape&&shape.Dx===3&&shape.Dy===0&&shape.z===-3)});
    }
  }
  // m bound: t>=4 branches have m<=107 (den<0: m<108/u; den>0: disc>=0 forces m<=30);
  // t=2 branch (u=-1, den<0 always, b=(m^2+6m+216)/(2m+216)) has 2(m+108)|11232 => m<=5508.
  for(let m=1;m<=5600;m++){
    for(let t=2;t<=222;t+=2){
      if(t%3===0)continue;
      const u=t-3;
      const den=2*m*u-216, num=216*u+6*m*u-m*m;
      if(den===0)continue;
      if(num%den!==0)continue;
      const b=num/den;
      if(b<t+2||b%2!==0||b%3===0)continue;
      const M=(t*t+9)*(b*b+9), c=(t+3)*(b+3)-36;
      if(!isSq(2*M-c*c))continue; // sanity
      const n=Math.round(Math.sqrt(2*M-c*c));
      const fac=factorize(M);const factors=fac.map(({p,e})=>({p,e,rep:repOf(p)}));
      const pts=classPointsRaw(allNormM(factors),6,1);
      let shape=null;
      if(pts.length===3){const an=analyzeRaw(pts);shape={Dx:an.Dx,Dy:an.Dy,z:an.z};}
      res.E3.push({m,t,b,M,k:pts.length,n,shape,kernel:!!(shape&&shape.Dx===3&&shape.Dy===0&&shape.z===-3)});
    }
  }
  const summ={mode:'complete',
    E1:{count:res.E1.length,kTally:{},k3:res.E1.filter(h=>h.k===3).length,kernel:res.E1.filter(h=>h.kernel).length,solutions:res.E1},
    E3:{count:res.E3.length,kTally:{},k3:res.E3.filter(h=>h.k===3).length,kernel:res.E3.filter(h=>h.kernel).length,solutions:res.E3}};
  for(const h of res.E1){const key='k'+h.k;summ.E1.kTally[key]=(summ.E1.kTally[key]||0)+1;}
  for(const h of res.E3){const key='k'+h.k;summ.E3.kTally[key]=(summ.E3.kTally[key]||0)+1;}
  console.log(JSON.stringify(summ,null,1));
}else{
  console.error('unknown mode');
  process.exit(1);
}
