// E5: z-class pattern determination (Lemma A/B) + full class enumeration + neither-orbit bounds.
// Stages:
//  S0 input pins (sha256): 7 e3 files + e4.log (S6b bound table, PASS list)
//  S1 branch table parse (110) + invariants (gcd(C,pq)=1, aL>0)
//  S2 T4' candidates (95) parse + unit scope classification
//     (Lemma A scope: odd unit l^k||C with l!=3; Lemma B scope: 2-part 2^t||C, t>=1, pq odd;
//      unscooped: l=3 units, 2-part with pq even)
//  S3 census verification (412 points): on-branch, window, lemma R, class recompute
//  S4 z-class enumeration per branch: g over square divisors of NN, z via CRT of
//     per-prime-power solution lists (Tonelli-Shanks + Hensel + 2-adic lift);
//     per-prime-power count == countPP (e4 S6c brute-force-verified) and
//     per-branch total == e4.log S6b bound (95/95); full-table dichotomy check
//  S5 census point classes: table lookup, per-unit Lemma A/B verification
//     (covered side with exact depth l^(2k-j)), soft-both census,
//     known-class counts (canonical, and e4-style sign-inflated) vs e4.log,
//     neither points -> class in MIXED|OPEN (Corollary D)
//  S6 orbit walk (+-6 steps, branches with known eps'): Lemma A/B verification on
//     fresh (huge-coordinate) points + orbit class-variation record
//  S7 brute-force small-window scan (|w| <= 25000): independent point generation,
//     census cross-check, class-table membership, Lemma A/B verification
//  S8 target tables: gap=23 OPEN branches full class ledger + hard/soft analysis
//     for OPEN gap<=80 branches
//  S9 summary (95 branches) + TOTAL_BAD
// Deterministic: no randomness, no Date, fixed iteration order. BigInt throughout.
const fs = require('fs');
const crypto = require('crypto');
const path = require('path');
const E3 = path.resolve(__dirname, '..', '..', 'e3-neither-patterns-20261209');
const E4 = path.resolve(__dirname, '..', '..', 'e4-global-neither-threshold-20261209');
const W = 330736960n, R = 440000000n;   // 10x census window (K1979)
const W1 = 33073696n, R1 = 44000000n;   // 1x box (E2)
const BW = 25000n;                       // S7 brute-force |w| bound
let BAD = 0;
function bad(msg){ BAD++; console.log('BAD: ' + msg); }
function sha256(p){ return crypto.createHash('sha256').update(fs.readFileSync(p)).digest('hex'); }

// ---------- number theory helpers (same contracts as e4) ----------
function gcd(a,b){a=a<0n?-a:a;b=b<0n?-b:b;while(b){const t=a%b;a=b;b=t;}return a;}
function mod(a,m){return ((a%m)%m+m)%m;}
function modpow(b,e,m){b%=m;let r=1n;while(e>0n){if(e&1n)r=r*b%m;b=b*b%m;e>>=1n;}return r;}
function jacobi(a,n){a%=n;let r=1n;while(a!==0n){while(a%2n===0n){a/=2n;const n8=n%8n;if(n8===3n||n8===5n)r=-r;}[a,n]=[n,a];if(a%4n===3n&&n%4n===3n)r=-r;a%=n;}return n===1n?r:0n;}
function egcd(a,b){if(b===0n)return[a,1n,0n];const r=egcd(b,a%b);return[r[0],r[2],r[1]-(a/b)*r[2]];}
function inv(a,m){return mod(egcd(mod(a,m),m)[1],m);}
function isqrt(n){if(n<0n)throw new Error('neg');let x=n,y=(n+1n)/2n;while(y<x){x=y;y=(n/x+x)/2n;}return x;}
function mr(n){
  if(n<2n)return false;for(const p of[2n,3n,5n,7n,11n,13n,17n,19n,23n,29n,31n,37n]){if(n%p===0n)return n===p;}
  let d=n-1n,s=0n;while(d%2n===0n){d/=2n;s++;}
  for(const a of[2n,3n,5n,7n,11n,13n,17n,19n,23n,29n,31n,37n]){
    let x=modpow(a,d,n);if(x===1n||x===n-1n)continue;let ok=false;
    for(let i=1n;i<s;i++){x=x*x%n;if(x===n-1n){ok=true;break;}}
    if(!ok)return false;
  }
  return true;
}
function brent(n){
  if(n%2n===0n)return 2n;
  for(let c=1n;c<=40n;c++){
    let y=2n,g=1n,r=1n,q=1n,x=2n,ys=2n,steps=0n;
    while(g===1n&&steps<2000000n){
      x=y;
      for(let i=0n;i<r;i++){y=(y*y%n+c)%n;}
      for(let i=0n;i<r;i++){
        ys=y;
        y=(y*y%n+c)%n;
        const dxy=x>y?x-y:y-x;
        if(dxy===0n){g=n;break;}
        q=q*dxy%n;
        steps++;
        if((steps&255n)===0n){g=gcd(q,n);if(g>1n)break;}
      }
      r*=2n;
    }
    if(g===1n)continue;
    if(g===n||q===0n){
      g=1n;let xx=ys;
      for(let i=0n;i<2000000n;i++){
        xx=(xx*xx%n+c)%n;
        const dxy=xx>x?xx-x:x-xx;
        if(dxy===0n)break;
        g=gcd(dxy,n);
        if(g>1n)break;
      }
    }
    if(g>1n&&g<n)return g;
  }
  return null;
}
function factor(n){
  const f=new Map();if(n<0n)n=-n;
  for(let p=2n;p*p<=n&&p<100000n;p+=1n){while(n%p===0n){f.set(p,(f.get(p)||0)+1);n/=p;}}
  if(n===1n)return f;
  const st=[n];
  while(st.length){let v=st.pop();if(v===1n)continue;
    if(mr(v)){f.set(v,(f.get(v)||0)+1);continue;}
    const d=brent(v);if(d===null)return null;
    st.push(d);st.push(v/d);}
  return f;
}
function factorSmall(n){
  const f=new Map();let m=n;
  for(let p=2n;p*p<=m;p+=1n){while(m%p===0n){f.set(p,(f.get(p)||0)+1);m/=p;}}
  if(m>1n)f.set(m,1);
  return f;
}
function vP(n,p,cap){let e=0;n=n<0n?-n:n;while(e<cap&&n%p===0n){n/=p;e++;}return e;}
function fib(n){let a=0n,b=1n;for(let i=0;i<n;i++){const t=a+b;a=b;b=t;}return a;}
const FIB=fib(2002);
function pellUnit(D,maxSteps){
  const a0=isqrt(D);if(a0*a0===D)return {sq:true};
  let m=0n,d=1n,a=a0,h_2=0n,h_1=1n,k_2=1n,k_1=0n;
  for(let i=0;i<=maxSteps;i++){
    const hi=a*h_1+h_2,ki=a*k_1+k_2;
    if(i>0&&a===2n*a0){
      let u=h_1,v=k_1;
      if(u*u-D*v*v===-1n){const u2=u*u+D*v*v,v2=2n*u*v;u=u2;v=v2;}
      return {period:i,u,v};
    }
    h_2=h_1;h_1=hi;k_2=k_1;k_1=ki;
    const m2=d*a-m,d2=(D-m2*m2)/d,a2=(a0+m2)/d2;m=m2;d=d2;a=a2;
  }
  return {period:0};
}
function countPP(D,p,k){ // # z mod p^k with z^2 = D mod p^k (same as e4)
  if(k<=0)return 1n;
  let e=0,tmp=D;while(tmp%p===0n&&tmp!==0n){e++;tmp/=p;}
  if(p===2n){
    if(k<=e)return 1n<<BigInt(Math.floor(k/2));
    if(e%2===1)return 0n;
    const f=e/2,u=D/(2n**BigInt(e)),j=k-e;
    let wcnt;
    if(j===1)wcnt=1n;
    else if(j===2)wcnt=(u%4n===1n)?2n:0n;
    else wcnt=(u%8n===1n)?4n:0n;
    return wcnt*(1n<<BigInt(f));
  }
  if(e>=k)return p**BigInt(Math.floor(k/2));
  if(e%2===1)return 0n;
  const u=D/(p**BigInt(e));
  if(jacobi(u%p,p)!==1n)return 0n;
  return 2n*p**BigInt(e/2);
}
function zBound(D,facN){
  const primes=[...facN.keys()];
  let total=0n;
  const rec=(i,cur)=>{
    if(i===primes.length){total+=cur;return;}
    const p=primes[i],v=facN.get(p);
    for(let a=0;2*a<=v;a++){
      const c=countPP(D,p,v-2*a);
      if(c===0n)continue;
      rec(i+1,cur*c);
    }
  };
  rec(0,1n);
  return total;
}
// ---------- square-root enumeration mod prime powers ----------
function sqrtModP(a,p){ // Tonelli-Shanks; a in [0,p), p odd prime, assumes QR; root in [0,p)
  if(a===0n)return 0n;
  if(p===3n)return a%p;
  if(p%4n===3n)return modpow(a,(p+1n)/4n,p);
  if(p%8n===5n){
    const t=modpow(a,(p+3n)/8n,p);
    if(t*t%p===a)return t;
    return t*modpow(2n,(p-1n)/4n,p)%p;
  }
  let q=p-1n,s=0n;while(q%2n===0n){q/=2n;s++;}
  let z=2n;while(jacobi(z,p)!==-1n)z++;
  let c=modpow(z,q,p),x=modpow(a,(q+1n)/2n,p),t=modpow(a,q,p),m=s;
  while(t!==1n){
    let i=0n,tt=t;
    while(tt!==1n){tt=tt*tt%p;i++;}
    let b=c;
    for(let k2=0n;k2<m-i-1n;k2++)b=b*b%p;
    x=x*b%p;t=t*b*b%p;c=b*b%p;m=i;
  }
  return x;
}
function henselLift(x,a,p,k){ // x^2 = a mod p -> root mod p^k (p odd, p !| a)
  let cur=x;
  for(let i=1n;i<BigInt(k);i++){
    const pi=p**i;
    const t=mod(((a-cur*cur)/pi)*inv(2n*cur,p),p);
    cur=mod(cur+t*pi,p**(i+1n));
  }
  return cur;
}
function sqrt2adic(u,j){ // solutions of x^2 = u mod 2^j, j>=3, u = 1 mod 8; 4 solutions
  const m=2n**BigInt(j);
  let s=1n; // s^2 = u mod 8
  for(let i=3n;i<=BigInt(j);i++){
    // lift solution mod 2^i to mod 2^(i+1): s' = s + k*2^(i-1), k = ((u-s^2)/2^i) mod 2
    const k=mod((u-s*s)/(2n**i),2n);
    s=mod(s+k*(2n**(i-1n)),m);
  }
  if(mod(s*s,m)!==mod(u,m))throw new Error('2adic lift failed');
  const h=2n**BigInt(j-1);
  const sols=[mod(s,m),mod(-s,m),mod(s+h,m),mod(-s-h,m)];
  return [...new Set(sols)];
}
function sqrtSols(D,p,k){ // all z mod p^k with z^2 = D mod p^k (D != 0), sorted ascending
  if(k<=0)return [0n];
  const pk=p**BigInt(k);
  let sols=[];
  if(mod(D,pk)===0n){ // e >= k: z is a multiple of p^ceil(k/2)
    const up=BigInt(Math.ceil(k/2)),cnt=BigInt(Math.floor(k/2));
    const step=p**up;
    for(let t=0n;t<p**cnt;t++)sols.push(t*step%pk);
  } else {
    let e=0,tmp=D;while(mod(tmp,p)===0n){tmp/=p;e++;} // e < k here
    if(e%2===1)return [];
    const f=e/2,u=tmp,j=k-2*f;
    let base;
    if(p===2n){
      if(j===1)base=[1n];
      else if(j===2)base=(mod(u,4n)===1n)?[1n,3n]:[];
      else base=(mod(u,8n)===1n)?sqrt2adic(u,j):[];
    } else {
      if(jacobi(mod(u,p),p)!==1n)return [];
      const r=sqrtModP(mod(u,p),p);
      const r2=mod(p-r,p);
      base=(j===1)?[...new Set([r,r2])]:[...new Set([henselLift(r,u,p,j),henselLift(r2,u,p,j)])];
    }
    const pj=p**BigInt(j),pf=p**BigInt(f);
    for(const z0 of base)for(let t=0n;t<pf;t++)sols.push((z0+t*pj)*pf%pk);
  }
  const out=sols.filter(z=>mod(z*z-D,pk)===0n).sort((a,b)=>a<b?-1:a>b?1:0);
  return out;
}
function crt2(a,m1,b,m2){ // coprime m1,m2
  return mod(a+m1*mod((b-a)*inv(m1,m2),m1*m2),m1*m2);
}

// ---------- S0: input pins ----------
console.log('=== S0: input pins ===');
const PIN = {
  'branches_110.txt':'e9935149076205fe3ac390981f2d36e322cb132bd823133522a23b19808dcbc6',
  'analysis.log':'92a3d66cff630ea29703a6aafc49eb0e95a1eb05fb8000929dcc3937a2a3b430',
  'search-1.log':'f5eaff9fb9457459f659af4f91757c5e499e13010487f503c9d3eed0b9894ddf',
  'search-2.log':'e6f1c4bbc8652f2ab1ce71e20c7fabe4321e847d4c2fb57c74232c94b3682af4',
  'search-3.log':'e92bbba886726a1242a1fa193663844205c2b719ca81e31d623645d24f2362ec',
  'search-4.log':'afe250a64a5e3104bd3862a373daf381b566dd8a2e51948ab9319ffcdf8a04ae',
  'search-5.log':'d10a098ee772c40d60bed7ff2bc485fb2279be0c4d1218b27400721eac68097e'
};
for(const [f,h] of Object.entries(PIN)){
  const p=(f==='branches_110.txt')?path.join(E3,'scripts',f):path.join(E3,'output','run1',f);
  const got=sha256(p);
  console.log(`${f} sha256 = ${got} ${got===h?'[PIN OK]':'[PIN MISMATCH]'}`);
  if(got!==h)bad('pin '+f);
}
const E4LOG=path.join(E4,'output','run1','e4.log');
const PIN_E4LOG='ab8eb2bd46d27c09c4d797c7d12a9ae23a393abcb0cb9db08645d4a8dc2e2039';
{
  const got=sha256(E4LOG);
  console.log(`e4.log sha256 = ${got} ${got===PIN_E4LOG?'[PIN OK]':'[PIN MISMATCH]'}`);
  if(got!==PIN_E4LOG)bad('pin e4.log');
}

// ---------- S1: branch table ----------
console.log('=== S1: branch table (110) ===');
const bt=fs.readFileSync(path.join(E3,'scripts','branches_110.txt'),'utf8');
const branches=[];
for(const line of bt.split('\n')){
  const m=line.match(/^\d+ \| \(-?\d+,-?\d+\) \| \d+:\d+ \| (pos|neg)\((\d+),(\d+)\) \| \d+$/);
  if(m)branches.push({sign:m[1],p:BigInt(m[2]),q:BigInt(m[3])});
}
console.log('branches parsed: '+branches.length);
if(branches.length!==110)bad('branch count != 110');
function branchOf(sign,p,q){
  const C=BigInt(sign==='pos'?p-q:p+q),P=p*q;
  const aL=9n*P+(sign==='pos'?2n:-2n)*C*C;
  const cL=(sign==='pos'?-2n:2n)*C*C;
  return {sign,p,q,C,P,aL,bL:P,cL};
}
let gcdOK=0;
for(const b of branches){
  const B=branchOf(b.sign,b.p,b.q);
  if(gcd(B.C,B.P)===1n)gcdOK++;
  if(B.aL<=0n)bad('aL<=0 '+b.sign+'('+b.p+','+b.q+')');
  if(B.sign==='pos'&&B.cL>=0n)bad('cL sign pos');
  if(B.sign==='neg'&&B.cL<=0n)bad('cL sign neg');
}
console.log('gcd(C,pq)=1: '+gcdOK+'/110');
if(gcdOK!==110)bad('gcd(C,pq)');

// ---------- S2: T4' candidates + unit scope ----------
console.log("=== S2: T4' candidates (95) + unit scope classification ===");
const an=fs.readFileSync(path.join(E3,'output','run1','analysis.log'),'utf8');
const impossible=[],cand=[];
for(const line of an.split('\n')){
  let m=line.match(/^  (pos|neg)\((\d+),(\d+)\) C=(\d+)=(\S*) effUnits=(\d+)$/);
  if(m){impossible.push({sign:m[1],p:BigInt(m[2]),q:BigInt(m[3]),eff:+m[6]});continue;}
  m=line.match(/^  (pos|neg)\((\d+),(\d+)\) C=(\d+) units=\[([\d,]*)\] k=(\d+) lifts=(\d+) assigns=(\d+) mixed=(\d+) mixedLifts=(\d+) locallySolvable=(\d+) S3=(\d+) S1=(\d+) S2=(\d+)$/);
  if(m)cand.push({sign:m[1],p:BigInt(m[2]),q:BigInt(m[3]),units:m[5].split(',').filter(x=>x).map(BigInt)});
}
console.log('impossible parsed: '+impossible.length+', candidates parsed: '+cand.length);
if(impossible.length!==15)bad('impossible != 15');
if(cand.length!==95)bad('candidates != 95');
const keyOf=b=>b.sign+'('+b.p+','+b.q+')';
function effUnitsOf(C){
  const f=factorSmall(C);
  const units=[];let prod=1n;
  for(const [l,e] of f){ if(l!==2n){const u=l**BigInt(e);units.push(u);prod*=u;} }
  const t=f.get(2n)||0;
  if(t>=2){const u=2n**BigInt(t);units.push(u);prod*=u;}
  units.sort((a,b)=>a<b?-1:1);
  return {units,prod};
}
// unitDefs: per-branch list of {kind:'odd'|'two', l, k, u, scoped}
function unitDefs(B){
  const fC=factorSmall(B.C);
  const defs=[];
  const pqOdd=(B.P%2n===1n);
  for(const [l,e] of fC){
    if(l===2n)continue;
    defs.push({kind:'odd',l,k:e,u:l**BigInt(e),scoped:(l!==3n)});
  }
  const t=fC.get(2n)||0;
  if(t>=1)defs.push({kind:'two',l:2n,k:t,u:2n**BigInt(t),scoped:pqOdd});
  defs.sort((a,b)=>a.l<b.l?-1:a.l>b.l?1:0);
  return defs;
}
let scoopedCount=0;
const unscoopedList=[];
const candInfo=[];
for(const c of cand){
  const B=branchOf(c.sign,c.p,c.q);
  const defs=unitDefs(B);
  const scooped=defs.every(d=>d.scoped);
  if(scooped)scoopedCount++;else unscoopedList.push(keyOf(c));
  for(const d of defs){
    if(!d.scoped)continue;
    if(d.kind==='odd'&&vP(B.aL,d.l,1)!==0)bad('scope precondition odd '+keyOf(c)+' l='+d.l);
    if(d.kind==='two'&&vP(B.aL,2n,1)!==0)bad('scope precondition two '+keyOf(c));
  }
  candInfo.push({key:keyOf(c),B,defs,scooped});
}
console.log('scooped branches: '+scoopedCount+'/95');
console.log('unscooped ('+unscoopedList.length+'): '+unscoopedList.join(' '));
let unitsOK=0;
for(const c of cand){
  const B=branchOf(c.sign,c.p,c.q);
  const {units}=effUnitsOf(B.C);
  const same=units.length===c.units.length&&units.every((u,i)=>u===c.units[i]);
  if(same)unitsOK++;else bad('units mismatch '+keyOf(c));
}
console.log('effUnits cross-check vs analysis.log: '+unitsOK+'/95');

// ---------- S3: census verification ----------
console.log('=== S3: census verification (412 points) ===');
const pts=[];const headerCount={};
for(let i=1;i<=5;i++){
  const t=fs.readFileSync(path.join(E3,'output','run1',`search-${i}.log`),'utf8');
  let cur=null;
  for(const line of t.split('\n')){
    let m=line.match(/^  (pos|neg)\((\d+),(\d+)\) C=(\d+) k=(\d+) classes=(\d+) wmax=(\d+) iter=(\d+)\/(\d+) census=(\d+) pts=(\d+) main=(\d+) flip=(\d+) both=(\d+) neither=(\d+) beyond=(\d+) mm=(\d+) rm=(\d+)$/);
    if(m){cur={sign:m[1],p:BigInt(m[2]),q:BigInt(m[3]),pts:+m[11],main:+m[12],flip:+m[13],both:+m[14],neither:+m[15],beyond:+m[16]};headerCount[cur.sign+'('+cur.p+','+cur.q+')']=cur;continue;}
    m=line.match(/^    pt \((-?\d+),(-?\d+)\) cls=(\w+) beyond=(\d) census=(\d)$/);
    if(m&&cur)pts.push({sign:cur.sign,p:cur.p,q:cur.q,w:BigInt(m[1]),r:BigInt(m[2]),cls:m[3],beyond:+m[4]});
  }
}
console.log('points parsed: '+pts.length);
if(pts.length!==412)bad('pts != 412');
const agg={main:0,flip:0,both:0,neither:0,beyond:0};
const perBranch={};
for(const pt of pts){
  const B=branchOf(pt.sign,pt.p,pt.q);
  const k=keyOf(pt);
  perBranch[k]=perBranch[k]||{main:0,flip:0,both:0,neither:0,beyond:0,n:0};
  perBranch[k].n++;
  if(B.aL*pt.w*pt.w-B.bL*pt.r*pt.r!==B.cL)bad('off-branch '+k);
  if(pt.w>W||pt.w<-W||pt.r>R||pt.r<-R)bad('outside 10x window '+k);
  const Cabs=B.C<0n?-B.C:B.C;
  if(mod(pt.r*pt.r-9n*pt.w*pt.w,Cabs)!==0n)bad('lemmaR '+k);
  const sp=pt.r+3n*pt.w,sm=pt.r-3n*pt.w;
  const mv=mod(sp,Cabs)===0n,fv=mod(sm,Cabs)===0n;
  const cls=mv&&fv?'both':mv?'main':fv?'flip':'neither';
  if(cls!==pt.cls)bad('class mismatch '+k+' log='+pt.cls+' recomputed='+cls);
  const beyond=(pt.w>W1||pt.w<-W1||pt.r>R1||pt.r<-R1)?1:0;
  if(beyond!==pt.beyond)bad('beyond mismatch '+k);
  agg[pt.cls]++;if(beyond)agg.beyond++;
  perBranch[k][pt.cls]++;if(beyond)perBranch[k].beyond++;
}
for(const [k,h] of Object.entries(headerCount)){
  const pb=perBranch[k];
  if(!pb){bad('branch with header but no points '+k);continue;}
  if(pb.n!==h.pts||pb.main!==h.main||pb.flip!==h.flip||pb.both!==h.both||pb.neither!==h.neither||pb.beyond!==h.beyond)
    bad('count mismatch '+k);
}
console.log('totals: main='+agg.main+' flip='+agg.flip+' both='+agg.both+' neither='+agg.neither+' beyond='+agg.beyond);
if(agg.main!==180||agg.flip!==180||agg.both!==48||agg.neither!==4||agg.beyond!==4)bad('aggregate mismatch');
for(const pt of pts){ if(pt.cls==='neither'&&!(pt.sign==='pos'&&pt.p===89n&&pt.q===17n&&(pt.w===55n||pt.w===-55n)&&(pt.r===219n||pt.r===-219n)))bad('unexpected neither point '+keyOf(pt)); }

// parse e4.log S6b + PASS list
const e4text=fs.readFileSync(E4LOG,'utf8');
const e4S6b={};
for(const line of e4text.split('\n')){
  const m=line.match(/^  (pos|neg)\((\d+),(\d+)\) pts=(\d+) known=(\d+) bound=(\d+) gap=(\d+)$/);
  if(m)e4S6b[m[1]+'('+m[2]+','+m[3]+')']={pts:+m[4],known:+m[5],bound:BigInt(m[6]),gap:BigInt(m[7])};
}
const e4PASSline=e4text.split('\n').find(l=>l.startsWith('PASS (global'));
const e4PASS=e4PASSline?e4PASSline.replace('PASS (global neither-free by threshold):','').trim().split(/\s+/):[];
if(Object.keys(e4S6b).length!==95)bad('e4 S6b rows != 95');
console.log('e4.log parsed: S6b rows='+Object.keys(e4S6b).length+' PASS='+e4PASS.length);

// ---------- class model ----------
function classOfPoint(B,NN,D,w,r){
  const X=B.aL*w;
  const g=gcd(X,r);
  if(NN%(g*g)!==0n)throw new Error('g^2 !| NN');
  const m=NN/(g*g);
  if(m===0n)throw new Error('m=0');
  const z=mod((X/g)*inv(r/g,m),m);
  if(mod(z*z-D,m)!==0n)throw new Error('z^2!=D');
  return {g,z,m};
}
function classSigma(d,gfac,z,B){
  // Lemma A (odd l!=3) / Lemma B (2-part, pq odd): '+1' covers sm (flip side),
  // '-1' covers sp (main side), 'N' neutral (j>=k), 'U' unscooped
  if(!d.scoped)return 'U';
  const j=gfac.get(d.l)||0;
  if(j>=d.k)return 'N';
  if(d.l===2n){
    const m2=1+2*d.k-2*j;
    const M2=2n**BigInt(m2);
    const mu=mod(z*inv(3n*B.P,M2),M2);
    const half=2n**BigInt(2*d.k-2*j);
    if(mod(mu,half)===1n)return '+1';
    if(mod(-mu,half)===1n)return '-1';
    return 'X';
  } else {
    const L=d.l**BigInt(2*d.k-2*j);
    if(mod(z-3n*B.P,L)===0n)return '+1';
    if(mod(z+3n*B.P,L)===0n)return '-1';
    return 'X';
  }
}
function classType(sigs,scooped){
  const hasP=sigs.some(s=>s==='+1'),hasM=sigs.some(s=>s==='-1');
  if(hasP&&hasM)return 'MIXED';
  if(!scooped)return 'OPEN';
  if(hasP)return 'PURE+1';
  if(hasM)return 'PURE-1';
  return 'PURE0';
}
// verify Lemma A/B on a concrete point (w,r) realizing table class cls
function verifyPoint(B,defs,cls,w,r,tag){
  const sp=r+3n*w,sm=r-3n*w;
  let checks=0,soft=0;
  for(let i=0;i<defs.length;i++){
    const d=defs[i];
    const sig=cls.sigs[i];
    if(sig==='U')continue;
    if(sig==='X'){bad(tag+': dichotomy failure unit '+d.u);continue;}
    const j=vP(cls.g,d.l,d.k+1);
    if(sig==='N'){
      if(mod(sp,d.u)!==0n||mod(sm,d.u)!==0n)bad(tag+': neutral unit '+d.u+' not both-covering');
      checks++;
      continue;
    }
    const target=(sig==='+1')?sm:sp;
    const other=(sig==='+1')?sp:sm;
    const div=d.l**BigInt(2*d.k-j); // exact lemma depth: l^(2k-j) | covered side
    if(mod(target,div)!==0n){bad(tag+': unit '+d.u+' sig='+sig+' depth divisibility fail (need '+div+')');continue;}
    checks++;
    if(mod(other,d.u)===0n)soft++;
  }
  return {checks,soft};
}

// ---------- S4: class enumeration ----------
console.log('=== S4: z-class enumeration (95 branches) ===');
const classTables={};
let boundMatch=0, totalClasses=0n, ppChecks=0, dichotomyFail=0;
for(const ci of candInfo){
  const {key,B,defs,scooped}=ci;
  const D=B.aL*B.bL, NN=B.aL*B.cL<0n?-(B.aL*B.cL):B.aL*B.cL;
  const facN=factor(NN);
  if(facN===null){bad('NN unfactored '+key);continue;}
  const primes=[...facN.keys()].sort((a,b)=>a<b?-1:1);
  const myList=[];
  const rec=(i,g,gfac)=>{
    if(i===primes.length){
      const M=NN/(g*g);
      let acc=[0n],Mm=1n,ok=true;
      for(const p of primes){
        const vpM=facN.get(p)-2*(gfac.get(p)||0);
        if(vpM<=0)continue;
        const sols=sqrtSols(D,p,vpM);
        ppChecks++;
        if(BigInt(sols.length)!==countPP(D,p,vpM)){bad('sqrtSols count mismatch '+key+' p='+p+' k='+vpM+' got='+sols.length+' want='+countPP(D,p,vpM));ok=false;break;}
        const pp=p**BigInt(vpM);
        const nxt=[];
        for(const a of acc)for(const s of sols)nxt.push(crt2(a,Mm,s,pp));
        acc=nxt;Mm*=pp;
      }
      if(!ok)return;
      if(Mm!==M){bad('CRT modulus mismatch '+key+' g='+g);return;}
      for(const z of acc){
        if(mod(z*z-D,M)!==0n){bad('CRT solution invalid '+key+' g='+g);continue;}
        const sigs=defs.map(d=>classSigma(d,gfac,z,B));
        if(sigs.includes('X')){dichotomyFail++;bad('dichotomy failure '+key+' g='+g+' z='+z);continue;}
        const type=classType(sigs,scooped);
        myList.push({g,z,m:M,sigs,type,gfac:new Map(gfac)});
      }
      return;
    }
    const p=primes[i],v=facN.get(p);
    for(let a=0;2*a<=v;a++){
      const nf=new Map(gfac);nf.set(p,a);
      rec(i+1,g*p**BigInt(a),nf);
    }
  };
  rec(0,1n,new Map());
  const myBound=BigInt(myList.length);
  totalClasses+=myBound;
  const e4b=e4S6b[key];
  if(e4b&&myBound===e4b.bound)boundMatch++;
  else bad('bound mismatch '+key+' mine='+myBound+' e4='+(e4b?e4b.bound:'?'));
  const counts={MIXED:0,'PURE+1':0,'PURE-1':0,PURE0:0,OPEN:0};
  for(const c of myList)counts[c.type]++;
  classTables[key]={map:new Map(myList.map(c=>[c.g+'|'+c.z,c])),list:myList,bound:myBound,counts,NN,D,scooped,defs,B};
}
console.log('classes enumerated: '+totalClasses+'; bound match vs e4.log: '+boundMatch+'/95; prime-power solution-list checks: '+ppChecks+'; dichotomy failures: '+dichotomyFail);

// ---------- S5: census point classes + Lemma A/B verification ----------
console.log('=== S5: census classes + Lemma A/B verification ===');
let knownMatchE4=0, checksTotal=0, softTotal=0, neitherClassOK=0;
const canonKnown={}, censusClasses={};
for(const ci of candInfo){
  const {key,B,defs}=ci;
  const T=classTables[key];
  const mypts=pts.filter(pt=>pt.sign===B.sign&&pt.p===B.p&&pt.q===B.q);
  const canon=new Set(), e4style=new Set();
  for(const pt of mypts){
    const cl=classOfPoint(B,T.NN,T.D,pt.w,pt.r);
    canon.add(cl.g+'|'+cl.z);
    // e4-style (unreduced-z) key, replicating e4 S6b exactly
    const X=B.aL*pt.w, g2=cl.g, m2=cl.m;
    const Xg=X/g2, rg=pt.r/g2;
    const invE=(egcd(rg%m2,m2)[1]%m2+m2)%m2;
    const zE=(Xg%m2)*invE%m2;
    e4style.add(g2+'|'+String(zE));
    const cls=T.map.get(cl.g+'|'+cl.z);
    if(!cls){bad('census class not in table '+key+' g='+cl.g+' z='+cl.z);continue;}
    const v=verifyPoint(B,defs,cls,pt.w,pt.r,'S5 '+key+' ('+pt.w+','+pt.r+')');
    checksTotal+=v.checks;softTotal+=v.soft;
    if(pt.cls==='neither'){
      if(cls.type==='MIXED'||cls.type==='OPEN')neitherClassOK++;
      else bad('neither point in non-MIXED non-OPEN class '+key+' type='+cls.type);
    }
  }
  censusClasses[key]=canon;
  canonKnown[key]=canon.size;
  const e4k=e4S6b[key];
  if(e4k&&e4style.size===e4k.known)knownMatchE4++;
  else bad('e4-style known mismatch '+key+' mine='+e4style.size+' e4='+(e4k?e4k.known:'?'));
}
console.log('e4-style (sign-inflated) known match: '+knownMatchE4+'/95');
console.log('canonical known classes: sum='+Object.values(canonKnown).reduce((a,b)=>a+b,0));
console.log('Lemma A/B unit checks on census points: '+checksTotal+', soft-both instances: '+softTotal);
console.log('neither points with class in MIXED|OPEN: '+neitherClassOK+'/4');

// ---------- S6: orbit walk ----------
console.log("=== S6: orbit walk (+-6 steps, known eps') ===");
let walkBranches=0,walkPoints=0,walkChecks=0,walkSoft=0,walkOrbits=0;
let classVarMin=Infinity,classVarMax=0,classVarSame=0;
const epsCache={};
for(const ci of candInfo){
  const {key,B,defs}=ci;
  const D=B.aL*B.bL;
  if(!epsCache[key])epsCache[key]=pellUnit(D,2000);
  const eps=epsCache[key];
  if(!eps||!eps.u)continue;
  walkBranches++;
  const T=classTables[key];
  const mypts=pts.filter(pt=>pt.sign===B.sign&&pt.p===B.p&&pt.q===B.q);
  for(const pt of mypts){
    walkOrbits++;
    const seen=new Set();
    const seq=[];
    let Xc=B.aL*pt.w,rc=pt.r;
    seq.push([Xc,rc]);
    for(let s=0;s<6;s++){const nx=eps.u*Xc+eps.v*D*rc,nr=eps.v*Xc+eps.u*rc;Xc=nx;rc=nr;seq.push([Xc,rc]);}
    Xc=B.aL*pt.w;rc=pt.r;
    for(let s=0;s<6;s++){const nx=eps.u*Xc-eps.v*D*rc,nr=-eps.v*Xc+eps.u*rc;Xc=nx;rc=nr;seq.push([Xc,rc]);}
    for(const [X2,r2] of seq){
      if(X2===0n||r2===0n)continue;
      if(mod(X2,B.aL)!==0n){bad('walk off-branch aL '+key);continue;}
      const w2=X2/B.aL;
      if(B.aL*w2*w2-B.bL*r2*r2!==B.cL){bad('walk off-branch eq '+key);continue;}
      walkPoints++;
      const cl=classOfPoint(B,T.NN,T.D,w2,r2);
      seen.add(cl.g+'|'+cl.z);
      const cls=T.map.get(cl.g+'|'+cl.z);
      if(!cls){bad('walk class not in table '+key+' g='+cl.g+' z='+cl.z);continue;}
      const v=verifyPoint(B,defs,cls,w2,r2,'S6 '+key);
      walkChecks+=v.checks;walkSoft+=v.soft;
    }
    if(seen.size<classVarMin)classVarMin=seen.size;
    if(seen.size>classVarMax)classVarMax=seen.size;
    if(seen.size===1)classVarSame++;
  }
}
console.log('walk branches: '+walkBranches+', orbits: '+walkOrbits+', points verified: '+walkPoints);
console.log('Lemma A/B unit checks on walked points: '+walkChecks+', soft-both: '+walkSoft);
console.log('distinct classes per orbit (+-6 window): min='+classVarMin+' max='+classVarMax+', single-class orbits: '+classVarSame+'/'+walkOrbits);

// ---------- S7: brute-force small-window scan ----------
console.log('=== S7: brute-force scan (|w| <= '+BW+') ===');
const censusCanon={};
for(const pt of pts){
  const k=keyOf(pt);
  (censusCanon[k]=censusCanon[k]||new Set()).add((pt.w<0n?-pt.w:pt.w)+'|'+(pt.r<0n?-pt.r:pt.r));
}
let bfPoints=0,bfInCensus=0,bfChecks=0,bfSoft=0,bfBranchesWith=0;
for(const ci of candInfo){
  const {key,B,defs}=ci;
  const T=classTables[key];
  const pq=B.P;
  let found=0;
  let w=-BW, w2=(-BW)*(-BW);
  while(w<=BW){
    const t=B.aL*w2-B.cL;
    if(mod(t,pq)===0n){
      const s=t/pq;
      if(s>0n){
        const r=isqrt(s);
        if(r*r===s){
          for(const rr of [r,-r]){
            bfPoints++;found++;
            const canon=(w<0n?-w:w)+'|'+(rr<0n?-rr:rr);
            if(censusCanon[key]&&censusCanon[key].has(canon))bfInCensus++;
            else bad('brute point not in census '+key+' ('+w+','+rr+')');
            const cl=classOfPoint(B,T.NN,T.D,w,rr);
            const cls=T.map.get(cl.g+'|'+cl.z);
            if(!cls){bad('brute class not in table '+key);continue;}
            const v=verifyPoint(B,defs,cls,w,rr,'S7 '+key+' ('+w+','+rr+')');
            bfChecks+=v.checks;bfSoft+=v.soft;
          }
        }
      }
    }
    w2+=2n*w+1n;w+=1n;
  }
  if(found>0)bfBranchesWith++;
}
console.log('brute points: '+bfPoints+' (branches with points: '+bfBranchesWith+'/95), in-census: '+bfInCensus);
console.log('Lemma A/B unit checks on brute points: '+bfChecks+', soft-both: '+bfSoft);

// ---------- S8: target tables ----------
console.log('=== S8: target tables (gap=23 OPEN) + hard/soft (OPEN gap<=80) ===');
function hardOf(d,gfac){
  // unconditional hardness of a determined unit (guaranteed NOT to cover the other side)
  const j=gfac.get(d.l)||0;
  if(d.kind==='odd')return (j>=1)||(mod(d.l,4n)===3n);
  if(d.k>=3)return (j<=d.k-2);
  return false; // t=2: parity-dependent; t=1: never hard
}
const gap23=['pos(554,109)','pos(2957,10)','pos(9962,6997)','pos(121138,35369)'];
for(const key of gap23){
  const T=classTables[key];
  const {B,defs}=T;
  console.log('--- '+key+' C='+B.C+' bound='+T.bound+' counts=MIXED:'+T.counts.MIXED+'/PURE:'+((T.counts['PURE+1']||0)+(T.counts['PURE-1']||0)+(T.counts.PURE0||0))+'/OPEN:'+T.counts.OPEN+' scooped='+T.scooped);
  const realized=censusClasses[key]||new Set();
  for(const c of T.list){
    const us=defs.map((d,i)=>d.u+'^'+d.k+':'+(c.sigs[i]==='N'?'n':c.sigs[i])).join(' ');
    const hard=c.sigs.map((s,i)=>{
      if(s==='+1'||s==='-1')return hardOf(defs[i],c.gfac)?'H':'s';
      return '.';
    }).join('');
    console.log('  g='+c.g+' z='+c.z+' ['+us+'] type='+c.type+' hardmask='+hard+' census='+(realized.has(c.g+'|'+c.z)?'Y':'-'));
  }
}
const openGap80=[];
for(const key of Object.keys(classTables)){
  const e4=e4S6b[key];
  if(!e4)continue;
  if(e4PASS.includes(key))continue;
  if(e4.gap<=80n)openGap80.push(key);
}
openGap80.sort();
for(const key of openGap80){
  const T=classTables[key];
  const {defs}=T;
  const mixed=T.list.filter(c=>c.type==='MIXED');
  let hardN=0,softN=0;
  for(const c of mixed){
    const allHard=c.sigs.every((s,i)=>{
      if(s==='+1'||s==='-1')return hardOf(defs[i],c.gfac);
      return true;
    });
    if(allHard)hardN++;else softN++;
  }
  const nb=T.scooped?T.counts.MIXED:(T.counts.MIXED+T.counts.OPEN);
  console.log('  '+key+' bound='+T.bound+' MIXED='+T.counts.MIXED+' neitherOrbitBound='+nb+' (e4 gap='+e4S6b[key].gap+', canonicalKnown='+(canonKnown[key]||0)+', canonicalGap='+(T.bound-BigInt(canonKnown[key]||0))+') hard-neither-classes='+hardN+' soft='+softN+' scooped='+T.scooped);
}

// ---------- S9: summary ----------
console.log('=== S9: summary (95 branches) ===');
let scoopedImproved=0, scoopedClosed=0, sumBound=0n, sumMixed=0;
for(const key of Object.keys(classTables)){
  const T=classTables[key];
  const nb=T.scooped?T.counts.MIXED:(T.counts.MIXED+T.counts.OPEN);
  sumBound+=T.bound;sumMixed+=T.counts.MIXED;
  if(T.scooped&&nb<T.bound)scoopedImproved++;
  if(T.scooped&&T.counts.MIXED===0)scoopedClosed++;
  console.log('  '+key+' bound='+T.bound+' MIXED='+T.counts.MIXED+' PURE='+((T.counts['PURE+1']||0)+(T.counts['PURE-1']||0)+(T.counts.PURE0||0))+' OPEN='+T.counts.OPEN+' scooped='+T.scooped+' neitherOrbitBound='+nb+' canonicalKnown='+(canonKnown[key]||0));
}
console.log('total classes: '+sumBound+'; total MIXED: '+sumMixed);
console.log('scooped branches with improved bound: '+scoopedImproved+'; scooped with MIXED=0 (globally neither-free): '+scoopedClosed);
console.log('TOTAL_BAD='+BAD);
if(BAD!==0)process.exit(1);
