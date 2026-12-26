// dx3thm.js - verifier for K63-DX3-FAMILY (proved, universal):
//   INERT-FREE M (odd, 3 !| M, all prime factors 1 mod 4), q0=6, w0x in {1,5},
//   k=3 class with Dx=3  =>  M = (t^2+9)(b^2+9) with t,b even >= 2 and 3 !| tb.
// Proof chain verified numerically for every Dx=3 class found by the family scan:
//   (V1) close pair exists: two class points with raw A-gap exactly 18
//   (V2) g = gauss gcd(w1,w2), alpha = w1/g, beta = w2/g, gcd(alpha,beta)=1,
//        |alpha|^2 = |beta|^2 = m = M/G
//   (V3) beta = unit * conj(alpha) with unit in {1,-1} (unit +-i would die 2-adically)
//   (V4) Family I (unit -1): Re(alpha)*Re(g) = +-9; Family R (unit 1): Im(alpha)*Im(g) = +-9
//   (V5) s=1: |Re(alpha)| = |Re(g)| = 3 (I) resp |Im(alpha)| = |Im(g)| = 3 (R),
//        the complementary coordinates of g and alpha are even
//   (V6) M = G*m with G = t^2+9, m = b^2+9 (t,b the even coordinates)
//   (V7) 3 !| tb  (from class-point congruence Re(w1) = +-1 mod 3)
//   (V8) both class points of the pair satisfy the point congruences
//        (S = 0 mod 6, S > 0, A = kx mod 6) and w = +-1 mod 3
//   (V9) s=3 death cross-check: for every fam3-form candidate M = (t'^2+1)(b^2+81)
//        with t',b even, 3 !| b, M <= BOUND that reaches k=3, Dx != 3 OR the close
//        pair is s=1 (the s=3 structure never realizes).
// Modes:
//   verify-hits HITSFILE   verify all hits of a family-scan output JSON
//   fam3 BOUND              enumerate fam3 candidates, k=3 census + s-check
//   check M...              single-M detail
// Node stdlib only. Deterministic.
const fs = require('fs');

function sieve(n){const bs=new Uint8Array(n+1);const ps=[];for(let i=2;i<=n;i++){if(!bs[i]){ps.push(i);for(let j=i*i;j<=n;j+=i)bs[j]=1;}}return ps;}
const PRIMES = sieve(31650); // sqrt(1e9)
function factorize(M){const out=[];let m=M;for(const p of PRIMES){if(p*p>m)break;if(m%p===0){let e=0;while(m%p===0){m/=p;e++;}out.push({p,e});}}if(m>1)out.push({p:m,e:1});return out;}
function repOf(p){for(let a=1;a*a<p;a++){const b2=p-a*a,b=Math.sqrt(b2);if(Number.isInteger(b)&&b>0)return [a,b];}throw new Error('no rep '+p);}
const gmul=(a,b)=>[a[0]*b[0]-a[1]*b[1],a[0]*b[1]+a[1]*b[0]];
const gconj=a=>[a[0],-a[1]];
const gnorm=a=>a[0]*a[0]+a[1]*a[1];
const gdiv=(a,b)=>{const n=gmul(a,gconj(b)),d=gnorm(b);if(n[0]%d!==0||n[1]%d!==0)return null;return [n[0]/d,n[1]/d];};
function ggcd(a,b){a=a.slice();b=b.slice();while(b[0]!==0||b[1]!==0){const n=gmul(a,gconj(b)),dn=gnorm(b);const q=[Math.round(n[0]/dn),Math.round(n[1]/dn)];const r=[a[0]-gmul(q,b)[0],a[1]-gmul(q,b)[1]];a=b;b=r;}return a;}
function allNormM(factors){let ws=[[1,0]];for(const {e,rep} of factors){const next=[];let pow=[[1,0]],powc=[[1,0]];
  for(let i=1;i<=e;i++){pow[i]=gmul(pow[i-1],rep);powc[i]=gmul(powc[i-1],gconj(rep));}
  for(const w of ws)for(let a=0;a<=e;a++)next.push(gmul(w,gmul(pow[a],powc[e-a])));ws=next;}return ws;}
function classPoints(ws,q0,w0x){const kx=((q0-w0x)%q0+q0)%q0;const seen=new Set(),pts=[];
  for(const w of ws)for(const base of [w,gconj(w)]){let z=base;
    for(let u=0;u<4;u++){const A=z[0],S=z[1];
      if(S>0&&S%q0===0&&((A%q0)+q0)%q0===kx){const key=A+','+S;if(!seen.has(key)){seen.add(key);pts.push([(A+w0x)/q0,S/q0,A,S]);}}
      z=[-z[1],z[0]];}}
  pts.sort((a,b)=>a[0]-b[0]);return pts;}
function analyze(pts){const xs=pts.map(p=>p[0]),ys=pts.map(p=>p[1]);
  const X=Math.max(...xs)-Math.min(...xs);const ysort=ys.slice().sort((a,b)=>b-a);const T=ysort[0]+ysort[1];
  const bb=xs.map((x,i)=>x+ys[i]);const aa=xs.map((x,i)=>x-ys[i]);
  let pi=0;for(let i=1;i<3;i++)if(bb[i]>bb[pi])pi=i;
  let qi=0;for(let i=1;i<3;i++)if(aa[i]<aa[qi])qi=i;
  return {X,T,Dx:X-(xs[pi]-xs[qi]),Dy:T-(ys[pi]+ys[qi]),z:aa[pi]-bb[qi]};}

// full structural verification of one Dx=3 class; returns {pass, checks, detail}
function verifyClass(M,w0x){
  const checks={};
  const fac=factorize(M);const factors=fac.map(({p,e})=>({p,e,rep:repOf(p)}));
  // INERT-FREE
  checks.inertFree = fac.every(({p})=>p%4===1) && M%3!==0 && M%2===1;
  const ws=allNormM(factors);
  const pts=classPoints(ws,6,w0x);
  checks.k3 = pts.length===3;
  if(!checks.k3) return {pass:false,checks};
  const an=analyze(pts);
  checks.dx3 = an.Dx===3;
  if(!checks.dx3) return {pass:false,checks};
  // close pair
  let pair=null;
  for(let i=0;i<3;i++)for(let j=i+1;j<3;j++)if(Math.abs(pts[i][2]-pts[j][2])===18)pair=[i,j];
  checks.closePair = pair!==null;
  if(!pair) return {pass:false,checks};
  const [i,j]=pair;
  const w1=[pts[i][2],pts[i][3]],w2=[pts[j][2],pts[j][3]];
  // V8 point congruences
  checks.pointCong = [w1,w2].every(([A,S])=>S>0&&S%6===0&&((A%6)+6)%6===((6-w0x)%6));
  checks.wMod3 = [w1,w2].every(([A,S])=>S%3===0&&A%3!==0); // w = +-1 mod 3
  const d=[w1[0]-w2[0],w1[1]-w2[1]];
  checks.reD18 = Math.abs(d[0])===18;
  checks.imD6 = d[1]%6===0;
  const g=ggcd(w1,w2);const G=gnorm(g);
  checks.GdivM = M%G===0;
  const alpha=gdiv(w1,g),beta=gdiv(w2,g);
  checks.alphaBeta=gdiv(w1,g)&&gdiv(w2,g)?true:false;
  const m=gnorm(alpha);
  checks.GmM = G*m===M;
  checks.normEq = gnorm(beta)===m;
  // coprime: no gaussian prime divides both -> gcd(alpha,beta) unit
  const gab=ggcd(alpha,beta);
  checks.coprime = gnorm(gab)===1;
  // V3: beta = unit*conj(alpha)
  let unit=null;
  for(const [u,name] of [[[1,0],'1'],[[-1,0],'-1'],[[0,1],'i'],[[0,-1],'-i']]){
    if(beta[0]===gmul(u,gconj(alpha))[0]&&beta[1]===gmul(u,gconj(alpha))[1]){unit=name;break;}
  }
  checks.unit = unit;
  checks.unitReal = unit==='1'||unit==='-1'; // +-i dies 2-adically
  if(!checks.unitReal) return {pass:false,checks};
  // V4/V5: s-structure
  let fam=null,s=null;
  if(unit==='-1'){ // Family I: delta = 2*Re(alpha) real, Re(alpha)*Re(g) = +-9
    fam='I';
    checks.ax9 = alpha[0]*g[0]===9||alpha[0]*g[0]===-9;
    s = Math.abs(alpha[0])/3;
  } else { // Family R: delta = 2i*Im(alpha), Im(alpha)*Im(g) = +-9
    fam='R';
    checks.by9 = alpha[1]*g[1]===9||alpha[1]*g[1]===-9;
    s = Math.abs(alpha[1])/3;
  }
  checks.s1 = s===1;
  if(s!==1) return {pass:false,checks,fam,s};
  // V5 parity + V6 form
  if(fam==='I'){
    checks.coordOdd = alpha[0]%2!==0&&g[0]%2!==0;
    checks.coordEven = alpha[1]%2===0&&g[1]%2===0;
    const t=Math.abs(g[1]),b=Math.abs(alpha[1]);
    checks.Gform = G===t*t+9;
    checks.mform = m===b*b+9;
    checks.tbEven = t%2===0&&b%2===0&&t>0&&b>0;
    checks.tbNot3 = t%3!==0&&b%3!==0;
    checks.detail={fam,t,b};
  } else {
    checks.coordOdd = alpha[1]%2!==0&&g[1]%2!==0;
    checks.coordEven = alpha[0]%2===0&&g[0]%2===0;
    const t=Math.abs(g[0]),b=Math.abs(alpha[0]);
    checks.Gform = G===t*t+9;
    checks.mform = m===b*b+9;
    checks.tbEven = t%2===0&&b%2===0&&t>0&&b>0;
    checks.tbNot3 = t%3!==0&&b%3!==0;
    checks.detail={fam,t,b};
  }
  const allOk = Object.entries(checks).every(([k,v])=>k==='detail'||k==='unit'||v===true);
  return {pass:allOk,checks};
}

function main(){
  const mode=process.argv[2]||'verify-hits';
  if(mode==='check'){
    for(const arg of process.argv.slice(3)){
      const [M,w0x]=arg.split(':').map(Number);
      console.log(JSON.stringify(verifyClass(M,w0x||1)));
    }
    return;
  }
  if(mode==='verify-hits'){
    const d=JSON.parse(fs.readFileSync(process.argv[3],'utf8'));
    let pass=0,fail=0;const failures=[];const details=[];
    const famTally={};const closePairTB={};
    for(const h of d.hits){
      for(const w0x of [1,5]){
        const r=verifyClass(h.M,w0x);
        if(r.pass){
          pass++;
          const det=r.checks.detail;
          details.push({M:h.M,w0x,fam:det.fam,t:det.t,b:det.b,unit:r.checks.unit});
          const key=det.fam+' t='+det.t;
          famTally[key]=(famTally[key]||0)+1;
          closePairTB[h.M]=closePairTB[h.M]||[];closePairTB[h.M].push(det);
        }else{fail++;if(failures.length<10)failures.push({M:h.M,w0x,checks:r.checks});}
      }
    }
    // G-value distribution over unique M (first w0x instance)
    const gDist={};
    for(const h of d.hits){
      const det=(closePairTB[h.M]||[])[0];
      if(det){const G=det.t*det.t+9;gDist[G]=(gDist[G]||0)+1;}
    }
    console.log(JSON.stringify({hits:d.hits.length,verified:pass,failed:fail,famTally,gDist,failures,details},null,1));
    return;
  }
  if(mode==='fam3'){
    const BOUND=parseInt(process.argv[3]||'100000000',10);
    let cand=0,k3=0,dx3=0,s1=0,other=0;
    const dx3hits=[];
    const tMax=Math.floor(Math.sqrt(BOUND-1));
    for(let t=2;t<=tMax;t+=2){
      const G=t*t+1;
      if(G>BOUND)break;
      const mMax=Math.floor(BOUND/G);
      const bMax=Math.floor(Math.sqrt(mMax));
      for(let b=2;b<=bMax;b+=2){
        if(b%3===0)continue;
        const m=b*b+81;
        if(m>mMax)break;
        const M=G*m;
        cand++;
        const fac=factorize(M);const factors=fac.map(({p,e})=>({p,e,rep:repOf(p)}));
        const ws=allNormM(factors);
        const pts=classPoints(ws,6,1);
        if(pts.length!==3)continue;
        k3++;
        const an=analyze(pts);
        if(an.Dx===3){
          dx3++;
          // s-check on close pair
          let pair=null;
          for(let i2=0;i2<3;i2++)for(let j2=i2+1;j2<3;j2++)if(Math.abs(pts[i2][2]-pts[j2][2])===18)pair=[i2,j2];
          const w1=[pts[pair[0]][2],pts[pair[0]][3]],w2=[pts[pair[1]][2],pts[pair[1]][3]];
          const g=ggcd(w1,w2);
          const ar=Math.abs(g[0]),ai=Math.abs(g[1]);
          const sv=(ar===3||ai===3)?'s1':((ar===1||ai===1)?'s3':'other');
          if(sv==='s1')s1++;else other++;
          dx3hits.push({M,t,b,s:sv});
        }
      }
    }
    console.log(JSON.stringify({bound:BOUND,candidates:cand,k3,dx3,dx3ClosePairS1:s1,dx3ClosePairOther:other,dx3hits}));
    return;
  }
}
main();
