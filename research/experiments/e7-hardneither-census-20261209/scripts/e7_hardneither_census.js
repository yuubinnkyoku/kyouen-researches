// E7: hard-neither census over ALL 95 scooped branches + window-confirmed
// neither-orbit lower bounds. Builds on the pinned e6 script (byte-exact base;
// S0 pins e3 x7 + e4.log + e5.log; all 95 branches scooped under Lemma A').
// NEW in E7 (S10), everything in S0-S9 unchanged:
//  - per-branch hard-neither class census (K1994 system F + Lemma A' system E'):
//    a MIXED class is hard-neither iff every decided unit is unconditionally hard
//    (odd l: j>=1 or l=3 mod 4; l=3 decided units always have j>=1 -> always hard;
//    2-part t>=3: j<=t-2; t<=2 never unconditionally hard).
//  - realizedMixed / realizedHardNeither: census-realized (10x window) MIXED and
//    hard-neither classes. Realized hard-neither classes are window-confirmed
//    NEITHER ORBITS (system F: realized => neither; class<->orbit bijection),
//    giving the two-sided bound  #realized-HN <= #neither orbits <= #MIXED.
//  - all-hard branches: MIXED>0 and hard-neither == MIXED  ==>
//    global neither-freedom <=> all MIXED classes unrealized (full reduction).
//  - system F direct check: every census point whose class is hard-neither must
//    be classified neither (C !| s+ and C !| s-). 0 failures expected (proved).
//  - cross-check vs the S8 gap<=80 table (13 branches, hard-neither counts).
//  - S10b: Proposition G machine check: if C is odd and every prime factor of C
//    is 3 mod 4 (including 3 itself), then every decided unit is unconditionally
//    hard (l=3: decided => j in [1,k-1] => hard by Lemma A' E';
//    l=7,11,19,... 3 mod 4: hard for every j by K1994 system E), so every MIXED
//    class is hard-neither. Verified as an implication on all 95 branches;
//    accidental all-hard branches outside the condition are reported separately.
// Deterministic: no randomness, no Date, fixed iteration order. BigInt throughout.
const fs = require('fs');
const crypto = require('crypto');
const path = require('path');
const E3 = path.resolve(__dirname, '..', '..', 'e3-neither-patterns-20261209');
const E4 = path.resolve(__dirname, '..', '..', 'e4-global-neither-threshold-20261209');
const E5 = path.resolve(__dirname, '..', '..', 'e5-zclass-pattern-20261209');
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
const E5LOG=path.join(E5,'output','run1','e5.log');
const PIN_E5LOG='50462d03ba5de849a4f1a22577d7683715d2361bdaf132e80332f7aaaf74f02c';
{
  const got=sha256(E5LOG);
  console.log(`e5.log sha256 = ${got} ${got===PIN_E5LOG?'[PIN OK]':'[PIN MISMATCH]'}`);
  if(got!==PIN_E5LOG)bad('pin e5.log');
}
const e5text=fs.readFileSync(E5LOG,'utf8');
const e5S9={};
for(const line of e5text.split('\n')){
  const m=line.match(/^  (pos|neg)\((\d+),(\d+)\) bound=(\d+) MIXED=(\d+) PURE=(\d+) OPEN=(\d+) scooped=(\w+) neitherOrbitBound=(\d+) canonicalKnown=(\d+)$/);
  if(m)e5S9[m[1]+'('+m[2]+','+m[3]+')']={bound:+m[4],mixed:+m[5],pure:+m[6],open:+m[7],scooped:m[8]==='true',nob:+m[9],known:+m[10]};
}
if(Object.keys(e5S9).length!==95)bad('e5 S9 rows != 95');
console.log('e5.log S9 rows parsed: '+Object.keys(e5S9).length);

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
    defs.push({kind:'odd',l,k:e,u:l**BigInt(e),scoped:true}); // Lemma A (l!=3) + Lemma A' (l=3)
  }
  const t=fC.get(2n)||0;
  if(t>=1){ if(!pqOdd)bad('vacuous pq-even 2-unit: gcd(C,pq)=1 excludes 2|C when 2|pq'); defs.push({kind:'two',l:2n,k:t,u:2n**BigInt(t),scoped:pqOdd}); }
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
    if(d.kind==='odd'&&d.l!==3n&&vP(B.aL,d.l,1)!==0)bad('scope precondition odd '+keyOf(c)+' l='+d.l);
    if(d.kind==='odd'&&d.l===3n){
      const e3=vP(B.aL,3n,12);
      if(e3<2)bad('Lemma A3 precondition v3(aL)>=2 failed '+keyOf(c));
      if(d.k>=2&&e3!==2)bad('Lemma A3 precondition v3(aL)==2 (k>=2) failed '+keyOf(c)+' got '+e3);
    }
    if(d.kind==='two'&&vP(B.aL,2n,1)!==0)bad('scope precondition two '+keyOf(c));
  }
  const has3=defs.some(d=>d.l===3n);
  candInfo.push({key:keyOf(c),B,defs,scooped,scoopedE5:!has3,k3:vP(B.C,3n,40)});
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
const pts=[];const headerCount={};let a3Total=0;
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
  a3Total+=lemmaA3Checks(B,pt.w,pt.r,'S3 '+k);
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
console.log("Lemma A' point checks (S3 census): "+a3Total);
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
  // Lemma A (odd l!=3) / Lemma B (2-part, pq odd) / Lemma A' (l=3, NEW):
  // '+1' covers sm (flip side), '-1' covers sp (main side), 'N' neutral,
  // 'D' DEAD (l=3, j=0: 3 !| g, unrealizable by Lemma A'(ii)), 'U' unscooped
  if(!d.scoped)return 'U';
  const j=gfac.get(d.l)||0;
  if(j>=d.k)return 'N';
  if(d.l===3n&&j===0)return 'D'; // Lemma A'(ii): every on-branch point has 3|g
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
  if(sigs.includes('D'))return 'DEAD';
  const hasP=sigs.some(s=>s==='+1'),hasM=sigs.some(s=>s==='-1');
  if(hasP&&hasM)return 'MIXED';
  if(!scooped)return 'OPEN';
  if(hasP)return 'PURE+1';
  if(hasM)return 'PURE-1';
  return 'PURE0';
}
// e5's original type function (l=3 sigs treated as 'U'), for exact e5 replication
function classTypeE5(sigs,scooped){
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
    if(sig==='D'){bad(tag+': real point in DEAD (3 !| g) class, unit '+d.u);continue;}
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
    if(d.l===3n){
      const vc=vP(target,3n,2*d.k-j+1),vb=vP(other,3n,j+1);
      if(vc!==2*d.k-j)bad(tag+': three-unit covered-side v3 not exact, unit '+d.u+' got '+vc+' want '+(2*d.k-j));
      if(vb!==j)bad(tag+': three-unit blocked-side v3 not exact, unit '+d.u+' got '+vb+' want '+j);
      checks+=2;
    }
    if(mod(other,d.u)===0n)soft++;
  }
  return {checks,soft};
}
// Lemma A' point-level checks (three-unit), independent of the class machinery:
// (i) v3(s+)+v3(s-)=2k exact, (ii) 3|r (hence 3|g), (iii) k=1 => (1,1) neutral
function lemmaA3Checks(B,w,r,tag){
  const Cabs=B.C<0n?-B.C:B.C;
  const k3=vP(Cabs,3n,40);
  if(k3<1)return 0;
  let n=0;
  if(mod(r,3n)!==0n){bad(tag+': A3 3 does not divide r');n++;}
  const sp=r+3n*w,sm=r-3n*w;
  const va=vP(sp,3n,80),vb=vP(sm,3n,80);
  if(va+vb!==2*k3){bad(tag+': A3 v3(s+)+v3(s-)='+(va+vb)+' != 2k='+(2*k3));n++;}
  if(k3===1&&(va!==1||vb!==1)){bad(tag+': A3 k=1 not neutral (1,1), got ('+va+','+vb+')');n++;}
  return 1+n;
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
        const sigsE5=defs.map((d,i)=>d.l===3n?'U':sigs[i]);
        const typeE5=classTypeE5(sigsE5,ci.scoopedE5);
        myList.push({g,z,m:M,sigs,type,typeE5,gfac:new Map(gfac)});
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
  const counts={MIXED:0,'PURE+1':0,'PURE-1':0,PURE0:0,OPEN:0,DEAD:0};
  const countsE5={MIXED:0,'PURE+1':0,'PURE-1':0,PURE0:0,OPEN:0};
  for(const c of myList){counts[c.type]++;countsE5[c.typeE5]++;}
  classTables[key]={map:new Map(myList.map(c=>[c.g+'|'+c.z,c])),list:myList,bound:myBound,counts,countsE5,NN,D,scooped,scoopedE5:ci.scoopedE5,k3:ci.k3,defs,B};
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
      if(cls.type==='MIXED')neitherClassOK++;
      else bad("neither point in non-MIXED class (all 95 scooped under Lemma A') "+key+' type='+cls.type);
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
console.log("neither points with class in MIXED (Corollary D', all scooped): "+neitherClassOK+'/4');

// ---------- S6: orbit walk ----------
console.log("=== S6: orbit walk (+-6 steps, known eps') ===");
let walkBranches=0,walkPoints=0,walkChecks=0,walkSoft=0,walkOrbits=0,walkA3=0;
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
      walkA3+=lemmaA3Checks(B,w2,r2,'S6 '+key);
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
console.log("Lemma A' point checks (S6 walk): "+walkA3);
console.log('distinct classes per orbit (+-6 window): min='+classVarMin+' max='+classVarMax+', single-class orbits: '+classVarSame+'/'+walkOrbits);

// ---------- S7: brute-force small-window scan ----------
console.log('=== S7: brute-force scan (|w| <= '+BW+') ===');
const censusCanon={};
for(const pt of pts){
  const k=keyOf(pt);
  (censusCanon[k]=censusCanon[k]||new Set()).add((pt.w<0n?-pt.w:pt.w)+'|'+(pt.r<0n?-pt.r:pt.r));
}
let bfPoints=0,bfInCensus=0,bfChecks=0,bfSoft=0,bfBranchesWith=0,bfA3=0;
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
            bfA3+=lemmaA3Checks(B,w,rr,'S7 '+key);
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
console.log("Lemma A' point checks (S7 brute): "+bfA3);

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
const s8hard={};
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
  s8hard[key]=hardN;
  const nb=T.counts.MIXED; // all scooped under Lemma A'
  console.log('  '+key+' bound='+T.bound+' DEAD='+T.counts.DEAD+' boundLive='+(T.bound-BigInt(T.counts.DEAD))+' MIXED='+T.counts.MIXED+' neitherOrbitBound='+nb+' (e4 gap='+e4S6b[key].gap+', canonicalKnown='+(canonKnown[key]||0)+', canonicalGapLive='+((T.bound-BigInt(T.counts.DEAD))-BigInt(canonKnown[key]||0))+') hard-neither-classes='+hardN+' soft='+softN);
}
console.log("--- structural global neither-freedom (MIXED=0, Corollary D' on all 95) ---");
let structFree=0,structNew=0;
for(const key of Object.keys(classTables)){
  const T=classTables[key];
  if(T.counts.MIXED!==0)continue;
  structFree++;
  const pass=e4PASS.includes(key);
  if(!pass)structNew++;
  console.log('  '+key+' bound='+T.bound+' DEAD='+T.counts.DEAD+' boundLive='+(T.bound-BigInt(T.counts.DEAD))+' MIXED=0 '+(pass?'[confirms e4 threshold PASS by an independent structural route]':'[NEW: globally neither-free by structure]'));
}
console.log('structurally neither-free branches: '+structFree+' (new beyond e4 threshold PASS: '+structNew+')');

// ---------- S9: summary ----------
console.log("=== S9: summary (95 branches, all scooped under Lemma A') ===");
let sumBound=0n, sumMixed=0, sumDead=0;
let e5RepOK=0, mixedKeepOK=0, e5ScoopedTypeEq=0, e5ScoopedN=0;
let sumKept=0, sumLost=0, sumNewM=0;
for(const key of Object.keys(classTables)){
  const T=classTables[key];
  const pure=(T.counts['PURE+1']||0)+(T.counts['PURE-1']||0)+(T.counts.PURE0||0);
  sumBound+=T.bound;sumMixed+=T.counts.MIXED;sumDead+=T.counts.DEAD;
  const e5=e5S9[key];
  let kept=0,lost=0,newM=0;
  if(e5){
    // (a) exact e5 replication via typeE5
    const pureE5=(T.countsE5['PURE+1']||0)+(T.countsE5['PURE-1']||0)+(T.countsE5.PURE0||0);
    if(T.countsE5.MIXED===e5.mixed&&pureE5===e5.pure&&T.countsE5.OPEN===e5.open
       &&T.bound===BigInt(e5.bound)&&(canonKnown[key]||0)===e5.known)e5RepOK++;
    else bad('e5 replication mismatch '+key+' mixed='+T.countsE5.MIXED+'/'+e5.mixed+' pure='+pureE5+'/'+e5.pure+' open='+T.countsE5.OPEN+'/'+e5.open+' bound='+T.bound+'/'+e5.bound+' known='+(canonKnown[key]||0)+'/'+e5.known);
    // (b) sharpening decomposition: e5-MIXED classes are MIXED or DEAD in e6
    for(const c of T.list){
      if(c.typeE5==='MIXED'){
        if(c.type==='DEAD')lost++;
        else if(c.type==='MIXED')kept++;
        else bad('e5-MIXED class not MIXED/DEAD in e6 '+key+' g='+c.g+' z='+c.z+' type='+c.type);
      } else if(c.type==='MIXED')newM++;
    }
    if(kept+lost===T.countsE5.MIXED)mixedKeepOK++;
    // (c) e5-scooped branches: types identical (no 3-units, no DEAD)
    if(e5.scooped){
      e5ScoopedN++;
      const allEq=T.list.every(c=>c.type===c.typeE5)&&T.counts.DEAD===0;
      if(allEq)e5ScoopedTypeEq++;
      else bad('e6 type != e5 type on e5-scooped branch '+key);
    }
  }
  sumKept+=kept;sumLost+=lost;sumNewM+=newM;
  console.log('  '+key+' k3='+T.k3+' bound='+T.bound+' DEAD='+T.counts.DEAD+' boundLive='+(T.bound-BigInt(T.counts.DEAD))+' MIXED='+T.counts.MIXED+' (e5MIXED='+T.countsE5.MIXED+' kept='+kept+' lostToDead='+lost+' newFromThree='+newM+') PURE='+pure+' neitherOrbitBound='+T.counts.MIXED+' canonicalKnown='+(canonKnown[key]||0)+' structFree='+(T.counts.MIXED===0?'Y':'-')+' passByThreshold='+(e4PASS.includes(key)?'Y':'-'));
}
console.log('total classes: '+sumBound+'; total MIXED: '+sumMixed+'; total DEAD: '+sumDead+' (boundLive total: '+(sumBound-BigInt(sumDead))+')');
console.log('e5 exact replication (typeE5 counts + bound + known): '+e5RepOK+'/95; e5-MIXED kept-or-DEAD: '+mixedKeepOK+'/95 (kept '+sumKept+', lostToDead '+sumLost+', newFromThree '+sumNewM+')');
console.log('e5-scooped 20: type-identical and DEAD-free: '+e5ScoopedTypeEq+'/'+e5ScoopedN);

// ---------- S10: hard-neither census (all 95) + window-confirmed neither orbits ----------
console.log('=== S10: hard-neither census (all 95) + window-confirmed neither-orbit lower bounds ===');
let sumHN=0, sumSN=0, sumRealHN=0, sumRealMixed=0;
const fullRed=[];
const s10keys=Object.keys(classTables).sort();
for(const key of s10keys){
  const T=classTables[key];
  const {defs}=T;
  const realized=censusClasses[key]||new Set();
  let hardN=0,softN=0,realHN=0,realMixed=0;
  for(const c of T.list){
    if(c.type!=='MIXED')continue;
    const allHard=c.sigs.every((s,i)=>{
      if(s==='+1'||s==='-1')return hardOf(defs[i],c.gfac);
      return true;
    });
    if(allHard)hardN++;else softN++;
    if(realized.has(c.g+'|'+c.z)){
      realMixed++;
      if(allHard)realHN++;
    }
  }
  sumHN+=hardN;sumSN+=softN;sumRealHN+=realHN;sumRealMixed+=realMixed;
  if(T.counts.MIXED>0&&hardN===T.counts.MIXED)fullRed.push(key);
  if(s8hard[key]!==undefined&&s8hard[key]!==hardN)
    bad('S10 hard-neither count != S8 table '+key+' '+hardN+' vs '+s8hard[key]);
  console.log('  '+key+' gap='+e4S6b[key].gap+' pass='+(e4PASS.includes(key)?'Y':'-')
    +' bound='+T.bound+' DEAD='+T.counts.DEAD+' MIXED='+T.counts.MIXED
    +' hard-neither='+hardN+' soft='+softN
    +' realizedMixed='+realMixed+' realizedHardNeither='+realHN
    +(T.counts.MIXED>0&&hardN===T.counts.MIXED?' [ALL-HARD: global neither-free <=> '+T.counts.MIXED+' MIXED classes all unrealized]':'')
    +(realHN>0?' [window-confirmed neither orbits >= '+realHN+']':''));
}
// system F direct verification on census points (hard-neither class => neither)
let hnChecked=0;
for(const ci of candInfo){
  const {key,B,defs}=ci;
  const T=classTables[key];
  const mypts=pts.filter(pt=>pt.sign===B.sign&&pt.p===B.p&&pt.q===B.q);
  for(const pt of mypts){
    const cl=classOfPoint(B,T.NN,T.D,pt.w,pt.r);
    const cls=T.map.get(cl.g+'|'+cl.z);
    if(!cls||cls.type!=='MIXED')continue;
    const allHard=cls.sigs.every((s,i)=>{
      if(s==='+1'||s==='-1')return hardOf(defs[i],cls.gfac);
      return true;
    });
    if(!allHard)continue;
    hnChecked++;
    if(pt.cls!=='neither')
      bad('System F violation: census point ('+pt.w+','+pt.r+') cls='+pt.cls+' in hard-neither class '+key);
  }
}
console.log('System F direct check (census points in hard-neither classes, all must be neither): '+hnChecked+' checked, 0 failures expected');
console.log('totals: hard-neither '+sumHN+' / MIXED '+sumMixed+' (soft '+sumSN+'); realizedMixed '+sumRealMixed+', realizedHardNeither (window-confirmed neither orbits) '+sumRealHN);
console.log('all-hard MIXED branches (full reduction): '+fullRed.length+(fullRed.length?' -> '+fullRed.join(', '):''));
// ---------- S10b: Proposition G (C odd, all prime factors 3 mod 4 => all-hard) ----------
console.log('=== S10b: Proposition G check (C odd & all prime factors 3 mod 4 => all MIXED hard-neither) ===');
let gOK=0, gVacuous=0, gFail=0, accidental=[];
const gList=[];
for(const key of s10keys){
  const T=classTables[key];
  const {B,defs}=T;
  const fC=factorSmall(B.C);
  const cond=(fC.get(2n)||0)===0&&[...fC.keys()].every(l=>mod(l,4n)===3n);
  let hardN=0;
  for(const c of T.list){
    if(c.type!=='MIXED')continue;
    const allHard=c.sigs.every((s,i)=>{
      if(s==='+1'||s==='-1')return hardOf(defs[i],c.gfac);
      return true;
    });
    if(allHard)hardN++;
  }
  const allHardBranch=T.counts.MIXED>0&&hardN===T.counts.MIXED;
  if(cond){
    if(T.counts.MIXED===0){gVacuous++;}
    else if(allHardBranch){gOK++;gList.push(key);}
    else {gFail++;bad('Proposition G violation: condition holds but not all-hard '+key+' hard='+hardN+'/'+T.counts.MIXED);}
  } else if(allHardBranch){
    accidental.push(key);
  }
}
console.log('Proposition G: condition branches with MIXED>0 all-hard: '+gOK+'/'+(gOK+gFail)+' (vacuous MIXED=0: '+gVacuous+', failures: '+gFail+')');
console.log('Proposition G branch list: '+gList.join(', '));
console.log('accidental all-hard branches outside Proposition G condition: '+accidental.length+(accidental.length?' -> '+accidental.join(', '):''));
console.log('TOTAL_BAD='+BAD);
if(BAD!==0)process.exit(1);
