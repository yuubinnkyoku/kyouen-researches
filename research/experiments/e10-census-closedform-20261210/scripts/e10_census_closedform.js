// E9: Lemma K (2-adic parity lock) + Corollaries L/M/N (soft-2-unit forcing).
//
// Closes the two gaps K2012 left open (its sections 1 and 5(iii)):
//  - Lemma K: in any z-class with j = v2(g) = t-1 (the soft 2-unit case),
//    v2(M) = 3 and z is odd (z^2 = D mod M, D odd), so the class congruence
//    X1 = z*r1 (mod M) gives X1 = r1 (mod 2); with min(v2(X1),v2(r1)) = 0 both
//    are odd, i.e. v2(w) = v2(r) = t-1 EXACTLY at every realization point,
//    hence v2(s+), v2(s-) >= t: the soft 2-unit divides BOTH sides at every
//    realization point and never blocks (K2012 observed blocked = t exactly;
//    Lemma K proves the blocked side always reaches t).
//  - Corollary L: a MIXED class whose soft side (no cap-hard decided unit on
//    that side) is the sigma=+1 side has every realization point EXACTLY main
//    (the 2-unit covers both sides by Lemma K, sigma=-1 units cover s+, and
//    the all-odd sigma=-1 side blocks s-); sigma=-1 soft side => EXACTLY flip.
//  - Corollary M (trichotomy): every MIXED class of a scooped branch is
//    hard-neither (F'') / main-forced / flip-forced, exclusively. Neither
//    points lie only in hard-neither classes: #neither orbits <= #hardF''
//    classes (39,390 globally, sharpened from 44,254 = #MIXED; pos(89,17):
//    36 -> 24). A branch with hardF'' = 0 would be unconditionally globally
//    neither-free (none among the 95 branches).
//  - Corollary N: a cap-open PURE+-1 class (sole decided unit = soft 2-unit)
//    realizes EXACTLY both points (K2012 Cor.I(iii) finite observation
//    promoted to theorem: the soft 2-unit covers both sides by Lemma K,
//    neutral units cover both sides).
// S0-S10 are the e8 pipeline verbatim on the same pinned inputs, with e8.log
// additionally pinned and parsed for cross-checks; S8c/S9b/S9c/S10b are new;
// S11 extended.
//
// Builds on the pinned e7 kit (byte-exact inputs; enumeration / classSigma /
// hardOf / verifyPoint reused verbatim from e7_hardneither_census.js).
//
// NEW in E8 (S8/S9/S10), S0-S7 re-derive the e7 state from the same pinned
// inputs (e5-replication sections dropped; e7.log pinned and cross-checked
// instead):
//  - S8 Corollary F-prime (sharpened hard-neither criterion, K2012):
//    a MIXED class is hard-neither iff there is an unconditionally-hard
//    decided unit with sigma=+1 AND one with sigma=-1 (System F of K1994
//    required ALL decided units hard; blocking main only needs one hard
//    sigma=+1 unit, blocking flip only needs one hard sigma=-1 unit).
//    Recomputed for all 95 branches; delta classes (soft under F, hard under
//    F') listed; refined all-hard branches (full-reduction targets) listed.
//  - S8b Lemma J (blocked-side cap, K2012) + Corollary F-double-prime:
//    combining Lemma A/B covered depth l^(2k-j) with v(s+)+v(s-) via
//    6w = s+ - s-, 2r = s+ + s- shows the blocked side of an ODD decided
//    unit can NEVER reach l^k (it would force l^k | w and l^k | r, hence
//    j >= k): every odd decided unit is unconditionally hard, including
//    l = 1 mod 4 with j = 0 (K1994 Corollary E called this soft - erratum).
//    For the 2-unit the same argument pins softness to j = t-1 exactly
//    (t = 2, j = 0 is hard; K1994 called this point-dependent - erratum).
//    F'' = two-sided criterion with cap-hardness: hard iff each side has a
//    decided unit that is not a 2-unit with j = t-1. Census recomputed;
//    Proposition G'' (C odd => all MIXED classes hard => all-hard, no
//    3-mod-4 condition needed) machine-checked.
//  - S9 Corollary I (PURE-class validity law, K2012), direct check on all
//    census + brute + walked points: PURE+1 => flip|both, PURE-1 => main|both,
//    PURE0 => both. Neither points can only lie in MIXED classes.
//    Also counts PURE classes whose only decided unit is a soft 2-unit
//    (the one case the cap argument leaves open; honest report).
//  - S10 Proposition G under F-prime and F-double-prime: condition branches
//    all refined-all-hard (implication, machine-checked); accidental
//    all-hard branches outside the condition reported.
//  - S6 additionally records, per orbit and per decided unit, the escape flag
//    [v_l(other side) >= k] and v_l(w^2+1), and checks per-orbit constancy
//    (validity is orbit-invariant by K1975 T5; per-unit escape constancy is a
//    finer finite observation, reported honestly either way).
// Deterministic: no randomness, no Date, fixed iteration order. BigInt throughout.
const fs = require('fs');
const crypto = require('crypto');
const path = require('path');
const E3 = path.resolve(__dirname, '..', '..', 'e3-neither-patterns-20261209');
const E4 = path.resolve(__dirname, '..', '..', 'e4-global-neither-threshold-20261209');
const E7 = path.resolve(__dirname, '..', '..', 'e7-hardneither-census-20261209');
const W = 330736960n, R = 440000000n;   // 10x census window (K1979)
const W1 = 33073696n, R1 = 44000000n;   // 1x box (E2)
const BW = 25000n;                       // S7 brute-force |w| bound
let BAD = 0;
function bad(msg){ BAD++; console.log('BAD: ' + msg); }
function sha256(p){ return crypto.createHash('sha256').update(fs.readFileSync(p)).digest('hex'); }

// ---------- number theory helpers (same contracts as e4/e7) ----------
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
function countPP(D,p,k){ // # z mod p^k with z^2 = D mod p^k (same as e4/e7)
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
// ---------- square-root enumeration mod prime powers (same as e4/e7) ----------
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
const E7LOG=path.join(E7,'output','run1','e7.log');
const PIN_E7LOG='d633ef9d15359b43a77e62ae55fd5728266a605c1e5b1d1bca566ead944921d4';
{
  const got=sha256(E7LOG);
  console.log(`e7.log sha256 = ${got} ${got===PIN_E7LOG?'[PIN OK]':'[PIN MISMATCH]'}`);
  if(got!==PIN_E7LOG)bad('pin e7.log');
}
const E8 = path.resolve(__dirname, '..', '..', 'e8-sharpened-hardneither-20261209');
const E8LOG=path.join(E8,'output','run1','e8.log');
const PIN_E8LOG='3b695da53b79183cdb599c854d03cb016c58ec5ad366661eaa6f3398c9850367';
{
  const got=sha256(E8LOG);
  console.log(`e8.log sha256 = ${got} ${got===PIN_E8LOG?'[PIN OK]':'[PIN MISMATCH]'}`);
  if(got!==PIN_E8LOG)bad('pin e8.log');
}
// parse e8.log: S8 rows (hardFpp / realizedHardFpp per branch), totals,
// all-hard F'' count, refined contingency rows, cap-open PURE counts,
// direct-check line. Cross-checked by S8c/S9b/S9c/S10b below.
const e8text=fs.readFileSync(E8LOG,'utf8');
const e8S8={};let e8Tot=null,e8AllHardPP=-1,e8Cont={},e8PureSoft=null,e8Direct=null;
for(const line of e8text.split('\n')){
  let m=line.match(/^  (pos|neg)\((\d+),(\d+)\) gap=(\d+) pass=(\S) bound=(\d+) DEAD=(\d+) MIXED=(\d+) hardF=(\d+) hardFprime=(\d+) hardFpp=(\d+) realizedHardF=(\d+) realizedHardFprime=(\d+) realizedHardFpp=(\d+)/);
  if(m){e8S8[m[1]+'('+m[2]+','+m[3]+')']={mixed:+m[8],hardFpp:+m[11],realHardFpp:+m[14]};continue;}
  m=line.match(/^totals: hardF (\d+) \/ hardFprime (\d+) \/ hardFpp (\d+) \(deltas (\d+) \/ (\d+)\) over MIXED (\d+)$/);
  if(m){e8Tot={hardF:+m[1],hardFprime:+m[2],hardFpp:+m[3],mixed:+m[6]};continue;}
  m=line.match(/^all-hard under F-double-prime \(cap\): (\d+)$/);
  if(m){e8AllHardPP=+m[1];continue;}
  m=line.match(/^  (PURE\+1\/capopen|PURE\+1\/hard|PURE-1\/capopen|PURE-1\/hard|PURE0|MIXED): main=(\d+) flip=(\d+) both=(\d+) neither=(\d+)$/);
  if(m){e8Cont[m[1]]={main:+m[2],flip:+m[3],both:+m[4],neither:+m[5]};continue;}
  m=line.match(/^PURE classes with a lone soft 2-unit as their only decided unit: PURE\+1 (\d+) \(realized (\d+)\) PURE-1 (\d+) \(realized (\d+)\)/);
  if(m){e8PureSoft={p1:+m[1],p1r:+m[2],m1:+m[3],m1r:+m[4]};continue;}
  m=line.match(/^direct check over census\+brute\+walked points: F-classes (\d+) \(violations (\d+)\), F-prime classes (\d+) \(violations (\d+)\), F-double-prime classes (\d+) \(violations (\d+)\)$/);
  if(m){e8Direct={fpp:+m[5],fppV:+m[6]};continue;}
}
if(Object.keys(e8S8).length!==95)bad('e8 S8 rows != 95');
if(!e8Tot||e8Tot.hardFpp!==39390||e8Tot.mixed!==44254)bad('e8 totals parse: '+(e8Tot?JSON.stringify(e8Tot):'null'));
if(e8AllHardPP!==40)bad('e8 all-hard Fpp parse: '+e8AllHardPP);
if(!e8PureSoft||e8PureSoft.p1!==692||e8PureSoft.p1r!==9||e8PureSoft.m1!==692||e8PureSoft.m1r!==9)bad('e8 pureSoft parse');
if(!e8Direct||e8Direct.fpp!==56||e8Direct.fppV!==0)bad('e8 direct-check parse');
if(!e8Cont['MIXED']||e8Cont['MIXED'].main!==164||e8Cont['MIXED'].flip!==164||e8Cont['MIXED'].both!==0||e8Cont['MIXED'].neither!==56)bad('e8 MIXED contingency parse');
if(!e8Cont['PURE+1/capopen']||e8Cont['PURE+1/capopen'].both!==146||!e8Cont['PURE-1/capopen']||e8Cont['PURE-1/capopen'].both!==146)bad('e8 capopen contingency parse');
console.log('e8.log parsed: S8 rows='+Object.keys(e8S8).length+' totals hardFpp='+e8Tot.hardFpp+'/'+e8Tot.mixed+' allHardFpp='+e8AllHardPP+' cont rows='+Object.keys(e8Cont).length);
// parse e7.log: S9 rows (canonicalKnown), S10 rows, all-hard list, Prop G lists
const e7text=fs.readFileSync(E7LOG,'utf8');
const e7S9={},e7S10={};
let e7AllHard=[],e7AllHardN=-1,e7Glist=[],e7Accidental=[],e7AccN=-1;
for(const line of e7text.split('\n')){
  let m=line.match(/^  (pos|neg)\((\d+),(\d+)\) k3=(\d+) bound=(\d+) DEAD=(\d+) boundLive=(\d+) MIXED=(\d+) \(e5MIXED=(\d+) kept=(\d+) lostToDead=(\d+) newFromThree=(\d+)\) PURE=(\d+) neitherOrbitBound=(\d+) canonicalKnown=(\d+) structFree=(\S) passByThreshold=(\S)$/);
  if(m){e7S9[m[1]+'('+m[2]+','+m[3]+')']={bound:+m[5],dead:+m[6],mixed:+m[8],pure:+m[13],known:+m[15]};continue;}
  m=line.match(/^  (pos|neg)\((\d+),(\d+)\) gap=(\d+) pass=(\S) bound=(\d+) DEAD=(\d+) MIXED=(\d+) hard-neither=(\d+) soft=(\d+) realizedMixed=(\d+) realizedHardNeither=(\d+)/);
  if(m){e7S10[m[1]+'('+m[2]+','+m[3]+')']={gap:+m[4],pass:m[5]==='Y',bound:BigInt(m[6]),dead:+m[7],mixed:+m[8],hard:+m[9],soft:+m[10],realMixed:+m[11],realHN:+m[12]};continue;}
  m=line.match(/^all-hard MIXED branches \(full reduction\): (\d+)(?: -> (.*))?$/);
  if(m){e7AllHardN=+m[1];e7AllHard=[...((m[2]||'').matchAll(/(pos|neg)\((\d+),(\d+)\)/g))].map(x=>x[1]+'('+x[2]+','+x[3]+')');continue;}
  m=line.match(/^Proposition G branch list: (.*)$/);
  if(m){e7Glist=[...(m[1].matchAll(/(pos|neg)\((\d+),(\d+)\)/g))].map(x=>x[1]+'('+x[2]+','+x[3]+')');continue;}
  m=line.match(/^accidental all-hard branches outside Proposition G condition: (\d+)(?: -> (.*))?$/);
  if(m){e7AccN=+m[1];e7Accidental=[...((m[2]||'').matchAll(/(pos|neg)\((\d+),(\d+)\)/g))].map(x=>x[1]+'('+x[2]+','+x[3]+')');continue;}
}
if(Object.keys(e7S9).length!==95)bad('e7 S9 rows != 95');
if(Object.keys(e7S10).length!==95)bad('e7 S10 rows != 95');
if(e7AllHardN!==21||e7AllHard.length!==21)bad('e7 all-hard list parse: '+e7AllHardN+'/'+e7AllHard.length);
if(e7Glist.length!==21)bad('e7 Prop G list parse: '+e7Glist.length);
if(e7AccN!==0||e7Accidental.length!==0)bad('e7 accidental parse: '+e7AccN+'/'+e7Accidental.length);
console.log('e7.log parsed: S9 rows='+Object.keys(e7S9).length+' S10 rows='+Object.keys(e7S10).length+' allHard='+e7AllHardN+' gList='+e7Glist.length+' accidental='+e7AccN);
// ---------- S0e (E10): pin + parse e9.log ----------
const E9 = path.resolve(__dirname, '..', '..', 'e9-soft-forcing-20261209');
const E9LOG=path.join(E9,'output','run1','e9.log');
const PIN_E9LOG='4c7c672239549de70f60435b20adf98ea4c9246994e37dc15703582bb21a81b7';
{
  const got=sha256(E9LOG);
  console.log(`e9.log sha256 = ${got} ${got===PIN_E9LOG?'[PIN OK]':'[PIN MISMATCH]'}`);
  if(got!==PIN_E9LOG)bad('pin e9.log');
}
const e9text=fs.readFileSync(E9LOG,'utf8');
let e9LkClasses=-1,e9Soft=-1,e9SoftPts=-1,e9HardPts=-1,e9LjBad=-1;
let e9TriHard=-1,e9TriSoftMain=-1,e9TriSoftFlip=-1,e9TriMixed=-1;
const e9Hist={};
for(const line of e9text.split('\n')){
  let m=line.match(/^class-level: j=t-1 classes (\d+) \(z odd \d+, v2\(M\)=3 \d+, 2-unit decided \d+, soft (\d+)\)$/);
  if(m){e9LkClasses=+m[1];e9Soft=+m[2];continue;}
  m=line.match(/^j2 histogram over classes of 2-unit branches: (.*)$/);
  if(m){for(const tok of m[1].split(' ')){const mm=tok.match(/^(\d+):(\d+)$/);if(!mm){bad('e9 histogram token '+tok);continue;}e9Hist[+mm[1]]=+mm[2];}continue;}
  m=line.match(/^point-level: (\d+) points in j=t-1 classes/);
  if(m){e9SoftPts=+m[1];continue;}
  m=line.match(/^Lemma J 2-unit point check: (\d+) points with hard decided 2-unit, blocked-side v2<t violations (\d+)$/);
  if(m){e9HardPts=+m[1];e9LjBad=+m[2];continue;}
  m=line.match(/^trichotomy: hard-neither (\d+) \/ main-forced (\d+) \/ flip-forced (\d+) of MIXED (\d+);/);
  if(m){e9TriHard=+m[1];e9TriSoftMain=+m[2];e9TriSoftFlip=+m[3];e9TriMixed=+m[4];continue;}
}
if(e9LkClasses!==24216||e9Soft!==24216)bad('e9 Lemma K class line parse: '+e9LkClasses+'/'+e9Soft);
if(e9SoftPts!==704)bad('e9 soft point parse: '+e9SoftPts);
if(e9HardPts!==632||e9LjBad!==0)bad('e9 Lemma J parse: '+e9HardPts+'/'+e9LjBad);
if(e9TriHard!==39390||e9TriSoftMain!==2432||e9TriSoftFlip!==2432||e9TriMixed!==44254)bad('e9 trichotomy parse: '+e9TriHard+'/'+e9TriMixed);
{
  let s=0;for(const k in e9Hist)s+=e9Hist[k];
  if(Object.keys(e9Hist).length!==6||s!==79358)bad('e9 histogram parse: levels='+Object.keys(e9Hist).length+' sum='+s);
}
console.log('e9.log parsed: soft classes '+e9Soft+', j2 histogram sum '+Object.keys(e9Hist).reduce((a,k)=>a+e9Hist[k],0)+', soft pts '+e9SoftPts+', hard pts '+e9HardPts+', tri '+e9TriHard+'/'+e9TriMixed);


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
function unitDefs(B){
  const fC=factorSmall(B.C);
  const defs=[];
  const pqOdd=(B.P%2n===1n);
  for(const [l,e] of fC){
    if(l===2n)continue;
    defs.push({kind:'odd',l,k:e,u:l**BigInt(e),scoped:true});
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
  candInfo.push({key:keyOf(c),B,defs,scooped,k3:vP(B.C,3n,40)});
}
console.log('scooped branches: '+scoopedCount+'/95');
console.log('unscooped ('+unscoopedList.length+'): '+unscoopedList.join(' '));
if(scoopedCount!==95)bad('not all scooped');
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
  if(!d.scoped)return 'U';
  const j=gfac.get(d.l)||0;
  if(j>=d.k)return 'N';
  if(d.l===3n&&j===0)return 'D';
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
// Lemma A' point-level checks (three-unit), independent of the class machinery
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
// unconditional hardness of a decided unit (K1994 system E + K1996 system E')
function hardOf(d,gfac){
  const j=gfac.get(d.l)||0;
  if(d.kind==='odd')return (j>=1)||(mod(d.l,4n)===3n);
  if(d.k>=3)return (j<=d.k-2);
  return false; // t=2: parity-dependent; t=1: never hard
}
// NEW (K2012 Corollary F-prime): hard-neither iff a hard decided unit exists on
// EACH side (sigma=+1 blocks main, sigma=-1 blocks flip; MIXED has both signs).
function refinedHardOf(sigs,defs,gfac){
  let hardP=false,hardM=false;
  for(let i=0;i<sigs.length;i++){
    const s=sigs[i];
    if(s!=='+1'&&s!=='-1')continue;
    if(!hardOf(defs[i],gfac))continue;
    if(s==='+1')hardP=true;else hardM=true;
  }
  return hardP&&hardM;
}
// NEW (K2012 Lemma J, blocked-side cap): true hardness of a decided unit.
// Odd l (incl. 3): the blocked side can never reach l^k (Lemma J), so every
// odd decided unit is unconditionally hard. 2-unit: soft iff j = t-1 exactly,
// i.e. hard iff t >= 2 and j <= t-2 (t=2, j=0 IS hard by Lemma J).
function hardOfCap(d,gfac){
  const j=gfac.get(d.l)||0;
  if(d.kind==='odd')return true;
  return d.k>=2&&(j<=d.k-2);
}
// NEW (K2012 Corollary F-double-prime): two-sided criterion with cap-hardness.
function capHardOf(sigs,defs,gfac){
  let hardP=false,hardM=false;
  for(let i=0;i<sigs.length;i++){
    const s=sigs[i];
    if(s!=='+1'&&s!=='-1')continue;
    if(!hardOfCap(defs[i],gfac))continue;
    if(s==='+1')hardP=true;else hardM=true;
  }
  return hardP&&hardM;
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
  const counts={MIXED:0,'PURE+1':0,'PURE-1':0,PURE0:0,OPEN:0,DEAD:0};
  for(const c of myList)counts[c.type]++;
  // cross-check vs e7.log S10 columns (bound/DEAD/MIXED)
  const e7r=e7S10[key];
  if(e7r){
    if(myBound!==e7r.bound||counts.DEAD!==e7r.dead||counts.MIXED!==e7r.mixed)
      bad('e7 S10 column mismatch '+key+' bound='+myBound+'/'+e7r.bound+' DEAD='+counts.DEAD+'/'+e7r.dead+' MIXED='+counts.MIXED+'/'+e7r.mixed);
  } else bad('e7 S10 row missing '+key);
  classTables[key]={map:new Map(myList.map(c=>[c.g+'|'+c.z,c])),list:myList,bound:myBound,counts,NN,D,scooped,k3:ci.k3,defs,B};
}
console.log('classes enumerated: '+totalClasses+'; bound match vs e4.log: '+boundMatch+'/95; prime-power solution-list checks: '+ppChecks+'; dichotomy failures: '+dichotomyFail);

// ---------- S5: census point classes + Lemma A/B verification ----------
console.log('=== S5: census classes + Lemma A/B verification ===');
let checksTotal=0, softTotal=0, neitherClassOK=0, realMixedMatch=0;
const canonKnown={}, censusClasses={};
for(const ci of candInfo){
  const {key,B,defs}=ci;
  const T=classTables[key];
  const mypts=pts.filter(pt=>pt.sign===B.sign&&pt.p===B.p&&pt.q===B.q);
  const canon=new Set();
  const realMixedSet=new Set();
  for(const pt of mypts){
    const cl=classOfPoint(B,T.NN,T.D,pt.w,pt.r);
    canon.add(cl.g+'|'+cl.z);
    const cls=T.map.get(cl.g+'|'+cl.z);
    if(!cls){bad('census class not in table '+key+' g='+cl.g+' z='+cl.z);continue;}
    if(cls.type==='MIXED')realMixedSet.add(cl.g+'|'+cl.z);
    const v=verifyPoint(B,defs,cls,pt.w,pt.r,'S5 '+key+' ('+pt.w+','+pt.r+')');
    checksTotal+=v.checks;softTotal+=v.soft;
    if(pt.cls==='neither'){
      if(cls.type==='MIXED')neitherClassOK++;
      else bad("neither point in non-MIXED class (all 95 scooped under Lemma A') "+key+' type='+cls.type);
    }
  }
  censusClasses[key]=canon;
  canonKnown[key]=canon.size;
  const e7r=e7S10[key];
  const realMixed=realMixedSet.size;
  if(e7r&&realMixed===e7r.realMixed)realMixedMatch++;
  else bad('realizedMixed mismatch vs e7 '+key+' mine='+realMixed+' e7='+(e7r?e7r.realMixed:'?'));
  const e9=e7S9[key];
  if(e9&&canon.size!==e9.known)bad('canonicalKnown mismatch vs e7 S9 '+key+' mine='+canon.size+' e7='+e9.known);
}
console.log('realizedMixed match vs e7.log S10: '+realMixedMatch+'/95');
console.log('canonical known classes: sum='+Object.values(canonKnown).reduce((a,b)=>a+b,0));
console.log('Lemma A/B unit checks on census points: '+checksTotal+', soft-both instances: '+softTotal);
console.log("neither points with class in MIXED (Corollary D', all scooped): "+neitherClassOK+'/4');

// ---------- S6: orbit walk + escape-flag observation ----------
console.log("=== S6: orbit walk (+-6 steps, known eps') + per-unit escape flags ===");
let walkBranches=0,walkPoints=0,walkChecks=0,walkSoft=0,walkOrbits=0,walkA3=0;
let clsConstOrbits=0,escConstOrbits=0,w2p1ConstOrbits=0;
let escVarOrbitExamples=0,w2p1VarOrbitExamples=0;
const epsCache={};
for(const ci of candInfo){
  const {key,B,defs}=ci;
  const D=B.aL*B.bL;
  if(!epsCache[key])epsCache[key]=pellUnit(D,2000);
  const eps=epsCache[key];
  if(!eps||!eps.u)continue;
  walkBranches++;
  const T=classTables[key];
  const Cabs=B.C<0n?-B.C:B.C;
  const mypts=pts.filter(pt=>pt.sign===B.sign&&pt.p===B.p&&pt.q===B.q);
  for(const pt of mypts){
    walkOrbits++;
    const seq=[];
    let Xc=B.aL*pt.w,rc=pt.r;
    seq.push([Xc,rc]);
    for(let s=0;s<6;s++){const nx=eps.u*Xc+eps.v*D*rc,nr=eps.v*Xc+eps.u*rc;Xc=nx;rc=nr;seq.push([Xc,rc]);}
    Xc=B.aL*pt.w;rc=pt.r;
    for(let s=0;s<6;s++){const nx=eps.u*Xc-eps.v*D*rc,nr=-eps.v*Xc+eps.u*rc;Xc=nx;rc=nr;seq.push([Xc,rc]);}
    const seen=new Set();
    const clsSet=new Set();
    const escSets=defs.map(()=>new Set());
    const w2p1Sets=defs.map(()=>new Set());
    for(const [X2,r2] of seq){
      if(X2===0n||r2===0n)continue;
      if(mod(X2,B.aL)!==0n){bad('walk off-branch aL '+key);continue;}
      const w2=X2/B.aL;
      if(B.aL*w2*w2-B.bL*r2*r2!==B.cL){bad('walk off-branch eq '+key);continue;}
      walkPoints++;
      walkA3+=lemmaA3Checks(B,w2,r2,'S6 '+key);
      const sp=r2+3n*w2,sm=r2-3n*w2;
      const mv=mod(sp,Cabs)===0n,fv=mod(sm,Cabs)===0n;
      clsSet.add(mv&&fv?'both':mv?'main':fv?'flip':'neither');
      const cl=classOfPoint(B,T.NN,T.D,w2,r2);
      seen.add(cl.g+'|'+cl.z);
      const cls=T.map.get(cl.g+'|'+cl.z);
      if(!cls){bad('walk class not in table '+key+' g='+cl.g+' z='+cl.z);continue;}
      for(let i=0;i<defs.length;i++){
        const d=defs[i],sig=cls.sigs[i];
        if(sig!=='+1'&&sig!=='-1')continue;
        const other=(sig==='+1')?sp:sm; // non-covered side
        const esc=vP(other,d.l,d.k+1)>=d.k;
        escSets[i].add(esc?1:0);
        w2p1Sets[i].add(vP(w2*w2+1n,d.l,d.k+3));
      }
      const v=verifyPoint(B,defs,cls,w2,r2,'S6 '+key);
      walkChecks+=v.checks;walkSoft+=v.soft;
    }
    if(seen.size!==1)bad('walk orbit visits multiple classes '+key);
    if(clsSet.size===1)clsConstOrbits++;
    else bad('walk orbit validity not constant (T5) '+key+' seed=('+pt.w+','+pt.r+') cls set size='+clsSet.size);
    let escAll=true,w2p1All=true;
    for(let i=0;i<defs.length;i++){
      if(escSets[i].size>1){escAll=false;if(escVarOrbitExamples<8){escVarOrbitExamples++;console.log('  [obs] esc varies: '+key+' seed=('+pt.w+','+pt.r+') unit='+defs[i].u+' flags='+[...escSets[i]].join('/'));}}
      if(w2p1Sets[i].size>1){w2p1All=false;if(w2p1VarOrbitExamples<8){w2p1VarOrbitExamples++;console.log('  [obs] v(w^2+1) varies: '+key+' seed=('+pt.w+','+pt.r+') unit='+defs[i].u+' vals='+[...w2p1Sets[i]].join('/'));}}
    }
    if(escAll)escConstOrbits++;
    if(w2p1All)w2p1ConstOrbits++;
  }
}
console.log('walk branches: '+walkBranches+', orbits: '+walkOrbits+', points verified: '+walkPoints);
console.log('Lemma A/B unit checks on walked points: '+walkChecks+', soft-both: '+walkSoft);
console.log("Lemma A' point checks (S6 walk): "+walkA3);
console.log('per-orbit constancy: validity '+clsConstOrbits+'/'+walkOrbits+' (T5), per-unit escape flag '+escConstOrbits+'/'+walkOrbits+', per-unit v(w^2+1) '+w2p1ConstOrbits+'/'+walkOrbits+' (finite observation)');

// ---------- S7: brute-force small-window scan ----------
console.log('=== S7: brute-force scan (|w| <= '+BW+') ===');
const censusCanon={};
for(const pt of pts){
  const k=keyOf(pt);
  (censusCanon[k]=censusCanon[k]||new Set()).add((pt.w<0n?-pt.w:pt.w)+'|'+(pt.r<0n?-pt.r:pt.r));
}
let bfPoints=0,bfInCensus=0,bfChecks=0,bfSoft=0,bfBranchesWith=0,bfA3=0;
const brutePts=[];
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
            brutePts.push({sign:B.sign,p:B.p,q:B.q,w,r:rr});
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

// ---------- S8: sharpened hard-neither census (Corollary F-prime) ----------
console.log('=== S8: sharpened hard-neither census (F-prime: hard decided unit on EACH side) ===');
const s8keys=Object.keys(classTables).sort();
let sumF=0,sumR=0,sumPP=0,sumDelta=0,sumRealF=0,sumRealR=0,sumRealPP=0;
const allHardF=[],allHardR=[],allHardPP=[];
const deltaByBranch={};
const deltaExamples=[];
for(const key of s8keys){
  const T=classTables[key];
  const {defs}=T;
  const realized=censusClasses[key]||new Set();
  let fHard=0,rHard=0,ppHard=0,delta=0,realF=0,realR=0,realPP=0;
  const branchDelta=[];
  for(const c of T.list){
    if(c.type!=='MIXED')continue;
    const allHard=c.sigs.every((s,i)=>{
      if(s==='+1'||s==='-1')return hardOf(defs[i],c.gfac);
      return true;
    });
    const ref=refinedHardOf(c.sigs,defs,c.gfac);
    const cap=capHardOf(c.sigs,defs,c.gfac);
    if(allHard)fHard++;
    if(ref)rHard++;
    if(cap)ppHard++;
    if(ref&&!allHard){delta++;branchDelta.push(c);if(deltaExamples.length<40)deltaExamples.push({key,c});}
    if(realized.has(c.g+'|'+c.z)){ if(allHard)realF++; if(ref)realR++; if(cap)realPP++; }
  }
  sumF+=fHard;sumR+=rHard;sumPP+=ppHard;sumDelta+=delta;sumRealF+=realF;sumRealR+=realR;sumRealPP+=realPP;
  if(T.counts.MIXED>0&&fHard===T.counts.MIXED)allHardF.push(key);
  if(T.counts.MIXED>0&&rHard===T.counts.MIXED)allHardR.push(key);
  if(T.counts.MIXED>0&&ppHard===T.counts.MIXED)allHardPP.push(key);
  if(delta>0)deltaByBranch[key]=branchDelta;
  const e7r=e7S10[key];
  if(fHard!==e7r.hard)bad('S8 F-hard count mismatch vs e7 '+key+' '+fHard+'/'+e7r.hard);
  if(T.counts.MIXED-fHard!==e7r.soft)bad('S8 soft count mismatch vs e7 '+key);
  if(realF!==e7r.realHN)bad('S8 realizedF mismatch vs e7 '+key+' '+realF+'/'+e7r.realHN);
  if(ppHard<rHard)bad('S8 cap-hard count below F-prime count '+key+' '+ppHard+'/'+rHard);
  console.log('  '+key+' gap='+e7S10[key].gap+' pass='+(e4PASS.includes(key)?'Y':'-')
    +' bound='+T.bound+' DEAD='+T.counts.DEAD+' MIXED='+T.counts.MIXED
    +' hardF='+fHard+' hardFprime='+rHard+' hardFpp='+ppHard
    +' realizedHardF='+realF+' realizedHardFprime='+realR+' realizedHardFpp='+realPP
    +(T.counts.MIXED>0&&ppHard===T.counts.MIXED?' [CAP ALL-HARD: full reduction <=> '+T.counts.MIXED+' MIXED classes all unrealized]':''));
}
console.log('totals: hardF '+sumF+' / hardFprime '+sumR+' / hardFpp '+sumPP+' (deltas '+sumDelta+' / '+(sumPP-sumR)+') over MIXED '+Object.values(classTables).reduce((a,t)=>a+t.counts.MIXED,0));
console.log('realizedHardF '+sumRealF+' / realizedHardFprime '+sumRealR+' / realizedHardFpp '+sumRealPP+' (window-confirmed neither orbits under each criterion)');
console.log('all-hard under F: '+allHardF.length+' (e7: '+e7AllHardN+'; match: '+(allHardF.length===e7AllHard.length&&allHardF.every((k,i)=>k===e7AllHard[i]))+')');
console.log('all-hard under F-prime: '+allHardR.length+(allHardR.length?' -> '+allHardR.join(', '):''));
const newAllHard=allHardR.filter(k=>!allHardF.includes(k));
console.log('NEW refined all-hard branches beyond F-all-hard: '+newAllHard.length+(newAllHard.length?' -> '+newAllHard.join(', '):''));
console.log('all-hard under F-double-prime (cap): '+allHardPP.length);
const newAllHardPP=allHardPP.filter(k=>!allHardF.includes(k));
console.log('NEW cap all-hard branches beyond F-all-hard: '+newAllHardPP.length+(newAllHardPP.length?' -> '+newAllHardPP.join(', '):''));
// Proposition G-double-prime: C odd => no 2-unit => every decided unit cap-hard
// => every MIXED class Fpp-hard => all-hard. Machine check.
{
  let gppOK=0,gppFail=0;const gppOdd=[];
  for(const key of s8keys){
    const T=classTables[key];
    const fC=factorSmall(T.B.C);
    const oddC=((fC.get(2n)||0)===0);
    if(!oddC)continue;
    gppOdd.push(key);
    const isAllHard=T.counts.MIXED>0&&allHardPP.includes(key);
    if(T.counts.MIXED===0){/* vacuous */}
    else if(isAllHard)gppOK++;
    else {gppFail++;bad('Proposition G-double-prime violation: C odd but not cap-all-hard '+key);}
  }
  console.log('Proposition G-double-prime (C odd => cap-all-hard): odd-C branches '+gppOdd.length+', all-hard '+gppOK+', failures '+gppFail);
  console.log('  odd-C branch list: '+gppOdd.join(', '));
}
// direct check: every census/brute/walked point in an F-prime class must be neither
let hnF=0,hnR=0,hnPP=0,hnRviol=0,hnFviol=0,hnPPviol=0;
const allCheckPts=[];
for(const pt of pts)allCheckPts.push({sign:pt.sign,p:pt.p,q:pt.q,w:pt.w,r:pt.r,cls:pt.cls,src:'census'});
for(const pt of brutePts){
  const B=branchOf(pt.sign,pt.p,pt.q);
  const Cabs=B.C<0n?-B.C:B.C;
  const sp=pt.r+3n*pt.w,sm=pt.r-3n*pt.w;
  const mv=mod(sp,Cabs)===0n,fv=mod(sm,Cabs)===0n;
  allCheckPts.push({sign:pt.sign,p:pt.p,q:pt.q,w:pt.w,r:pt.r,cls:mv&&fv?'both':mv?'main':fv?'flip':'neither',src:'brute'});
}
for(const ci of candInfo){
  const {key,B,defs}=ci;
  if(!epsCache[key]||!epsCache[key].u)continue;
  const T=classTables[key];
  const eps=epsCache[key];
  const D=B.aL*B.bL;
  const Cabs=B.C<0n?-B.C:B.C;
  const mypts=pts.filter(pt=>pt.sign===B.sign&&pt.p===B.p&&pt.q===B.q);
  for(const pt of mypts){
    let Xc=B.aL*pt.w,rc=pt.r;
    for(let s=0;s<6;s++){const nx=eps.u*Xc+eps.v*D*rc,nr=eps.v*Xc+eps.u*rc;Xc=nx;rc=nr;if(Xc===0n||rc===0n)continue;const w2=Xc/B.aL;allCheckPts.push({sign:B.sign,p:B.p,q:B.q,w:w2,r:rc,cls:null,src:'walk'});}
    Xc=B.aL*pt.w;rc=pt.r;
    for(let s=0;s<6;s++){const nx=eps.u*Xc-eps.v*D*rc,nr=-eps.v*Xc+eps.u*rc;Xc=nx;rc=nr;if(Xc===0n||rc===0n)continue;const w2=Xc/B.aL;allCheckPts.push({sign:B.sign,p:B.p,q:B.q,w:w2,r:rc,cls:null,src:'walk'});}
  }
}
for(const cpt of allCheckPts){
  const key=cpt.sign+'('+cpt.p+','+cpt.q+')';
  const T=classTables[key];
  if(!T)continue;
  const B=T.B;
  let cls=cpt.cls;
  if(cls===null){
    const Cabs=B.C<0n?-B.C:B.C;
    const sp=cpt.r+3n*cpt.w,sm=cpt.r-3n*cpt.w;
    const mv=mod(sp,Cabs)===0n,fv=mod(sm,Cabs)===0n;
    cls=mv&&fv?'both':mv?'main':fv?'flip':'neither';
  }
  const cl=classOfPoint(B,T.NN,T.D,cpt.w,cpt.r);
  const c=T.map.get(cl.g+'|'+cl.z);
  if(!c){bad('check point class not in table '+key);continue;}
  if(c.type!=='MIXED')continue;
  const allHard=c.sigs.every((s,i)=>{ if(s==='+1'||s==='-1')return hardOf(T.defs[i],c.gfac); return true; });
  const ref=refinedHardOf(c.sigs,T.defs,c.gfac);
  const cap=capHardOf(c.sigs,T.defs,c.gfac);
  if(allHard){hnF++;if(cls!=='neither'){hnFviol++;bad('System F violation: '+cpt.src+' point ('+cpt.w+','+cpt.r+') cls='+cls+' in hard-neither class '+key);}}
  if(ref){hnR++;if(cls!=='neither'){hnRviol++;bad("System F-prime violation: "+cpt.src+' point ('+cpt.w+','+cpt.r+') cls='+cls+' in refined hard-neither class '+key);}}
  if(cap){hnPP++;if(cls!=='neither'){hnPPviol++;bad("System F-double-prime violation: "+cpt.src+' point ('+cpt.w+','+cpt.r+') cls='+cls+' in cap hard-neither class '+key);}}
}
console.log('direct check over census+brute+walked points: F-classes '+hnF+' (violations '+hnFviol+'), F-prime classes '+hnR+' (violations '+hnRviol+'), F-double-prime classes '+hnPP+' (violations '+hnPPviol+')');
// pos(89,17) two-sided bound under F-prime
{
  const key='pos(89,17)';
  const T=classTables[key];
  const realized=censusClasses[key]||new Set();
  let rHard=0,realR=0;
  for(const c of T.list){
    if(c.type!=='MIXED')continue;
    if(refinedHardOf(c.sigs,T.defs,c.gfac)){rHard++;if(realized.has(c.g+'|'+c.z))realR++;}
  }
  console.log(key+': MIXED='+T.counts.MIXED+' hardFprime='+rHard+' realizedHardFprime='+realR+' => '+realR+' <= #neither orbits <= '+T.counts.MIXED+' (Corollary H, sharpened criterion leaves this branch unchanged)');
}
// delta class details (bounded print)
console.log('--- delta classes (F-soft, F-prime-hard), first '+deltaExamples.length+' in enumeration order ---');
for(const {key,c} of deltaExamples){
  const T=classTables[key];
  const mask=c.sigs.map((s,i)=>{
    const d=T.defs[i];
    if(s!=='+1'&&s!=='-1')return d.l+'^'+d.k+':'+s;
    return d.l+'^'+d.k+':'+s+'(j='+(c.gfac.get(d.l)||0)+','+(hardOf(d,c.gfac)?'H':'s')+')';
  }).join(' ');
  console.log('  '+key+' g='+c.g+' z='+c.z+' ['+mask+']');
}
const deltaBranchList=Object.keys(deltaByBranch).sort();
console.log('branches with delta>0: '+deltaBranchList.length+(deltaBranchList.length?' -> '+deltaBranchList.map(k=>k+'('+deltaByBranch[k].length+')').join(' '):''));

// ---------- S8c: Lemma K (2-adic parity lock) + Lemma J 2-unit point check ----------
console.log('=== S8c: Lemma K (j=v2(g)=t-1 => v2(w)=v2(r)=t-1, v2(s+-)>=t) ===');
let lkClasses=0,lkZodd=0,lkV3=0,lkDecided=0,lkSoft=0;
let ljPts=0,ljBad=0;
const j2hist={};
for(const key of s8keys){
  const T=classTables[key];
  const twoIdx=T.defs.findIndex(d=>d.kind==='two');
  if(twoIdx<0)continue;
  const t=T.defs[twoIdx].k;
  for(const c of T.list){
    const j2=c.gfac.get(2n)||0;
    j2hist[j2]=(j2hist[j2]||0)+1;
    if(j2!==t-1)continue;
    lkClasses++;
    if(mod(c.z,2n)===1n)lkZodd++;
    else bad('Lemma K: z even in j=t-1 class '+key+' g='+c.g+' z='+c.z);
    if(vP(c.m,2n,10)===3)lkV3++;
    else bad('Lemma K: v2(M)!=3 in j=t-1 class '+key+' g='+c.g+' v2(M)='+vP(c.m,2n,10));
    const sig=c.sigs[twoIdx];
    if(sig==='+1'||sig==='-1')lkDecided++;
    else bad('Lemma K: 2-unit sig not decided in j=t-1 class '+key+' sig='+sig);
    if(!hardOfCap(T.defs[twoIdx],c.gfac))lkSoft++;
    else bad('Lemma K: j=t-1 2-unit classified cap-hard '+key);
  }
}
console.log('class-level: j=t-1 classes '+lkClasses+' (z odd '+lkZodd+', v2(M)=3 '+lkV3+', 2-unit decided '+lkDecided+', soft '+lkSoft+')');
console.log('j2 histogram over classes of 2-unit branches: '+Object.keys(j2hist).map(Number).sort((a,b)=>a-b).map(j=>j+':'+j2hist[j]).join(' '));
// point-level over census+brute+walked points
let lkPts=0,lkW=0,lkR=0,lkSp=0,lkSm=0;
for(const cpt of allCheckPts){
  const key=cpt.sign+'('+cpt.p+','+cpt.q+')';
  const T=classTables[key];
  if(!T)continue;
  const twoIdx=T.defs.findIndex(d=>d.kind==='two');
  if(twoIdx<0)continue;
  const t=T.defs[twoIdx].k;
  const B=T.B;
  const cl=classOfPoint(B,T.NN,T.D,cpt.w,cpt.r);
  const j2=vP(cl.g,2n,t+2);
  const sp=cpt.r+3n*cpt.w,sm=cpt.r-3n*cpt.w;
  if(j2===t-1){
    lkPts++;
    if(vP(cpt.w,2n,t+2)===t-1)lkW++;
    else bad('Lemma K: v2(w)!='+(t-1)+' '+key+' ('+cpt.w+','+cpt.r+') src='+cpt.src);
    if(vP(cpt.r,2n,t+2)===t-1)lkR++;
    else bad('Lemma K: v2(r)!='+(t-1)+' '+key+' ('+cpt.w+','+cpt.r+') src='+cpt.src);
    if(vP(sp,2n,t+3)>=t)lkSp++;
    else bad('Lemma K: v2(s+)<t '+key+' ('+cpt.w+','+cpt.r+') src='+cpt.src);
    if(vP(sm,2n,t+3)>=t)lkSm++;
    else bad('Lemma K: v2(s-)<t '+key+' ('+cpt.w+','+cpt.r+') src='+cpt.src);
  } else if(j2<=t-2){
    // Lemma J (2-unit, K2012 section 1): a decided HARD 2-unit (j <= t-2)
    // blocks its non-covered side below t at every realization point.
    const cls=T.map.get(cl.g+'|'+cl.z);
    if(!cls){bad('S8c: class not in table '+key);continue;}
    const sig=cls.sigs[twoIdx];
    if(sig!=='+1'&&sig!=='-1')continue;
    const blocked=(sig==='+1')?sp:sm;
    ljPts++;
    if(vP(blocked,2n,t+2)>=t){ljBad++;bad('Lemma J(2-unit): blocked side v2>=t '+key+' ('+cpt.w+','+cpt.r+') sig='+sig+' src='+cpt.src);}
  }
}
console.log('point-level: '+lkPts+' points in j=t-1 classes (v2(w)=t-1: '+lkW+', v2(r)=t-1: '+lkR+', v2(s+)>=t: '+lkSp+', v2(s-)>=t: '+lkSm+')');
console.log('Lemma J 2-unit point check: '+ljPts+' points with hard decided 2-unit, blocked-side v2<t violations '+ljBad);

// ---------- S9: PURE-class validity law (Corollary I) direct check ----------
console.log('=== S9: PURE-class validity law (Corollary I) direct check ===');
const cont={};
let iViol=0,iChecked=0;
for(const cpt of allCheckPts){
  const key=cpt.sign+'('+cpt.p+','+cpt.q+')';
  const T=classTables[key];
  if(!T)continue;
  const B=T.B;
  let cls=cpt.cls;
  if(cls===null){
    const Cabs=B.C<0n?-B.C:B.C;
    const sp=cpt.r+3n*cpt.w,sm=cpt.r-3n*cpt.w;
    const mv=mod(sp,Cabs)===0n,fv=mod(sm,Cabs)===0n;
    cls=mv&&fv?'both':mv?'main':fv?'flip':'neither';
  }
  const cl=classOfPoint(B,T.NN,T.D,cpt.w,cpt.r);
  const c=T.map.get(cl.g+'|'+cl.z);
  if(!c){bad('I-check point class not in table '+key);continue;}
  const t=c.type;
  cont[t]=cont[t]||{};cont[t][cls]=(cont[t][cls]||0)+1;
  if(t==='PURE+1'||t==='PURE-1'||t==='PURE0')iChecked++;
  let ok=true;
  if(t==='PURE+1')ok=(cls==='flip'||cls==='both');
  else if(t==='PURE-1')ok=(cls==='main'||cls==='both');
  else if(t==='PURE0')ok=(cls==='both');
  if(!ok){iViol++;bad('Corollary I violation: '+cpt.src+' point ('+cpt.w+','+cpt.r+') cls='+cls+' in '+t+' class '+key);}
}
console.log('contingency (class type x point validity) over census+brute+walked points:');
for(const t of ['PURE+1','PURE-1','PURE0','MIXED']){
  const row=cont[t]||{};
  console.log('  '+t+': main='+(row.main||0)+' flip='+(row.flip||0)+' both='+(row.both||0)+' neither='+(row.neither||0));
}
console.log('Corollary I checked PURE-class points: '+iChecked+', violations: '+iViol);
// Refined Corollary I cross-tab (theorem-backed cells are bad-checked):
//  PURE0 => both (neutral units cover both sides);
//  PURE+1 with a hard decided unit => EXACTLY flip (flip side covered by every
//    unit, main side blocked by the hard sigma=+1 unit); PURE-1 => main;
//  PURE+1 cap-open (lone soft 2-unit) => flip|both (main reachable in principle;
//    observed: all both); PURE-1 cap-open => main|both;
//  MIXED => never both (a MIXED class has sigma=+1 and sigma=-1 decided units,
//    two distinct units, so at least one is odd, hence cap-hard, and blocks its
//    side).
{
  const rtab={};let rViol=0;
  for(const cpt of allCheckPts){
    const key=cpt.sign+'('+cpt.p+','+cpt.q+')';
    const T=classTables[key];
    if(!T)continue;
    const B=T.B;
    let cls=cpt.cls;
    if(cls===null){
      const Cabs=B.C<0n?-B.C:B.C;
      const sp=cpt.r+3n*cpt.w,sm=cpt.r-3n*cpt.w;
      const mv=mod(sp,Cabs)===0n,fv=mod(sm,Cabs)===0n;
      cls=mv&&fv?'both':mv?'main':fv?'flip':'neither';
    }
    const cl=classOfPoint(B,T.NN,T.D,cpt.w,cpt.r);
    const c=T.map.get(cl.g+'|'+cl.z);
    if(!c)continue;
    let hasHard=false;
    for(let i=0;i<c.sigs.length;i++){
      if(c.sigs[i]!=='+1'&&c.sigs[i]!=='-1')continue;
      if(hardOfCap(T.defs[i],c.gfac))hasHard=true;
    }
    let cell=c.type;
    if(c.type==='PURE+1'||c.type==='PURE-1')cell+=hasHard?'/hard':'/capopen';
    rtab[cell]=rtab[cell]||{};
    rtab[cell][cls]=(rtab[cell][cls]||0)+1;
    let ok=true;
    if(c.type==='PURE0')ok=(cls==='both');
    else if(c.type==='PURE+1')ok=hasHard?(cls==='flip'):(cls==='flip'||cls==='both');
    else if(c.type==='PURE-1')ok=hasHard?(cls==='main'):(cls==='main'||cls==='both');
    else if(c.type==='MIXED')ok=(cls!=='both');
    if(!ok){rViol++;bad('refined Corollary I violation: '+cpt.src+' point ('+cpt.w+','+cpt.r+') cls='+cls+' in '+cell+' class '+key);}
  }
  console.log('refined contingency (class type x hard/capopen x validity), theorem-backed cells bad-checked:');
  for(const t of Object.keys(rtab).sort()){
    const row=rtab[t];
    console.log('  '+t+': main='+(row.main||0)+' flip='+(row.flip||0)+' both='+(row.both||0)+' neither='+(row.neither||0));
  }
  console.log('refined Corollary I violations: '+rViol);
}
// PURE classes whose decided units are ONLY a soft 2-unit (j = t-1): the one
// case where the cap argument does NOT block the common side (Corollary I
// needs a hard unit on the common sign; a lone soft 2-unit leaves the blocked
// side reachable in principle). Honest count over all 117,170 classes.
{
  let pureSoft2Only={ 'PURE+1':0, 'PURE-1':0 }, pureSoft2OnlyReal={ 'PURE+1':0, 'PURE-1':0 }, pureSoft2OnlyEx=[];
  for(const key of s8keys){
    const T=classTables[key];
    const realized=censusClasses[key]||new Set();
    for(const c of T.list){
      if(c.type!=='PURE+1'&&c.type!=='PURE-1')continue;
      let decided=0, soft2=0;
      for(let i=0;i<c.sigs.length;i++){
        const s=c.sigs[i];
        if(s!=='+1'&&s!=='-1')continue;
        decided++;
        if(!hardOfCap(T.defs[i],c.gfac))soft2++;
      }
      if(decided>=1&&decided===soft2){
        pureSoft2Only[c.type]++;
        if(realized.has(c.g+'|'+c.z))pureSoft2OnlyReal[c.type]++;
        if(pureSoft2OnlyEx.length<10)pureSoft2OnlyEx.push(key+' g='+c.g+' z='+c.z+' '+c.type+(realized.has(c.g+'|'+c.z)?' [REALIZED]':''));
      }
    }
  }
  console.log('PURE classes with a lone soft 2-unit as their only decided unit: PURE+1 '+pureSoft2Only['PURE+1']+' (realized '+pureSoft2OnlyReal['PURE+1']+')'+' PURE-1 '+pureSoft2Only['PURE-1']+' (realized '+pureSoft2OnlyReal['PURE-1']+') - Corollary I cap-open cases; total Corollary I violations on all points: '+iViol);
  if(pureSoft2OnlyEx.length)console.log('  examples: '+pureSoft2OnlyEx.join(' | '));
}

// ---------- S9b: Corollary L/M (soft MIXED forcing) — complete trichotomy ----------
console.log('=== S9b: Corollary L/M — soft MIXED classes force exactly main / exactly flip ===');
let triHard=0,triSoftMain=0,triSoftFlip=0;
const hardByBranch={},softMainByBranch={},softFlipByBranch={},realHardByBranch={};
for(const key of s8keys){
  const T=classTables[key];
  const twoIdx=T.defs.findIndex(d=>d.kind==='two');
  const realized=censusClasses[key]||new Set();
  let hb=0,smb=0,sfb=0,rhb=0;
  for(const c of T.list){
    if(c.type!=='MIXED')continue;
    const cap=capHardOf(c.sigs,T.defs,c.gfac);
    if(cap){hb++;if(realized.has(c.g+'|'+c.z))rhb++;continue;}
    // F''-soft: exactly one side lacks a cap-hard decided unit. Since a branch
    // has at most one 2-unit and every odd decided unit is cap-hard (Lemma J),
    // the soft side's decided units are all soft 2-units, i.e. the sole decided
    // unit of the soft side IS the 2-unit with j = t-1 (V1 structural check).
    let hardP=false,hardM=false,softP=0,softM=0;
    for(let i=0;i<c.sigs.length;i++){
      const s=c.sigs[i];
      if(s!=='+1'&&s!=='-1')continue;
      if(hardOfCap(T.defs[i],c.gfac)){if(s==='+1')hardP=true;else hardM=true;}
      else {if(s==='+1')softP++;else softM++;}
    }
    if(hardP===hardM){bad('S9b: soft MIXED class with hardP==hardM '+key+' g='+c.g+' z='+c.z);continue;}
    if(!hardP){
      if(softP!==1||twoIdx<0||c.sigs[twoIdx]!=='+1')bad('S9b struct: soft sigma=+1 side is not exactly the 2-unit '+key+' g='+c.g+' z='+c.z);
      else if((c.gfac.get(2n)||0)!==T.defs[twoIdx].k-1)bad('S9b struct: soft 2-unit j!=t-1 '+key+' g='+c.g);
      if(!hardM)bad('S9b struct: both sides soft (impossible, one 2-unit) '+key);
      triSoftMain++;smb++;
    } else {
      if(softM!==1||twoIdx<0||c.sigs[twoIdx]!=='-1')bad('S9b struct: soft sigma=-1 side is not exactly the 2-unit '+key+' g='+c.g+' z='+c.z);
      else if((c.gfac.get(2n)||0)!==T.defs[twoIdx].k-1)bad('S9b struct: soft 2-unit j!=t-1 '+key+' g='+c.g);
      triSoftFlip++;sfb++;
    }
  }
  hardByBranch[key]=hb;softMainByBranch[key]=smb;softFlipByBranch[key]=sfb;realHardByBranch[key]=rhb;
  triHard+=hb;
}
console.log('trichotomy class counts: hard-neither '+triHard+' / main-forced '+triSoftMain+' / flip-forced '+triSoftFlip+' (sum '+(triHard+triSoftMain+triSoftFlip)+' of MIXED '+e8Tot.mixed+')');
if(triHard!==e8Tot.hardFpp)bad('S9b: hard count mismatch vs e8.log totals '+triHard+'/'+e8Tot.hardFpp);
if(triSoftMain+triSoftFlip!==e8Tot.mixed-e8Tot.hardFpp)bad('S9b: soft count mismatch vs e8.log totals');
if(triSoftMain!==triSoftFlip)bad('S9b: flavor asymmetry '+triSoftMain+'/'+triSoftFlip+' (z -> -z pairs soft classes with opposite flavors)');
if(triHard!==sumPP)bad('S9b: hard count mismatch vs S8 sumPP '+triHard+'/'+sumPP);
// point-level trichotomy cross-tab (theorem-backed, bad-checked):
//   F''-hard -> neither; soft with 2-unit sigma=+1 -> main; sigma=-1 -> flip.
const triTab={hard:{main:0,flip:0,both:0,neither:0},softMain:{main:0,flip:0,both:0,neither:0},softFlip:{main:0,flip:0,both:0,neither:0}};
let triViol=0;
for(const cpt of allCheckPts){
  const key=cpt.sign+'('+cpt.p+','+cpt.q+')';
  const T=classTables[key];
  if(!T)continue;
  const B=T.B;
  let cls=cpt.cls;
  if(cls===null){
    const Cabs=B.C<0n?-B.C:B.C;
    const sp=cpt.r+3n*cpt.w,sm=cpt.r-3n*cpt.w;
    const mv=mod(sp,Cabs)===0n,fv=mod(sm,Cabs)===0n;
    cls=mv&&fv?'both':mv?'main':fv?'flip':'neither';
  }
  const cl=classOfPoint(B,T.NN,T.D,cpt.w,cpt.r);
  const c=T.map.get(cl.g+'|'+cl.z);
  if(!c){bad('S9b: point class not in table '+key);continue;}
  if(c.type!=='MIXED')continue;
  const cap=capHardOf(c.sigs,T.defs,c.gfac);
  let cell;
  if(cap)cell='hard';
  else {
    const twoIdx=T.defs.findIndex(d=>d.kind==='two');
    if(twoIdx<0){bad('S9b: soft MIXED class in odd-C branch '+key);continue;}
    cell=(c.sigs[twoIdx]==='+1')?'softMain':'softFlip';
  }
  triTab[cell][cls]++;
  let ok=true;
  if(cell==='hard')ok=(cls==='neither');
  else if(cell==='softMain')ok=(cls==='main');
  else ok=(cls==='flip');
  if(!ok){triViol++;bad('S9b Corollary L violation: '+cpt.src+' point ('+cpt.w+','+cpt.r+') cls='+cls+' in '+cell+' class '+key);}
}
console.log('point trichotomy cross-tab (census+brute+walked): hard-> neither='+triTab.hard.neither+' (main='+triTab.hard.main+' flip='+triTab.hard.flip+' both='+triTab.hard.both+')'
  +'; softMain(sigma=+1 side soft)-> main='+triTab.softMain.main+' (flip='+triTab.softMain.flip+' both='+triTab.softMain.both+' neither='+triTab.softMain.neither+')'
  +'; softFlip(sigma=-1 side soft)-> flip='+triTab.softFlip.flip+' (main='+triTab.softFlip.main+' both='+triTab.softFlip.both+' neither='+triTab.softFlip.neither+')'
  +'; violations '+triViol);
{
  const em=e8Cont['MIXED'];
  if(triTab.hard.neither!==em.neither||triTab.softMain.main!==em.main||triTab.softFlip.flip!==em.flip
    ||triTab.hard.main+triTab.hard.flip+triTab.hard.both!==0||triTab.softMain.flip+triTab.softMain.both+triTab.softMain.neither!==0
    ||triTab.softFlip.main+triTab.softFlip.both+triTab.softFlip.neither!==0)
    bad('S9b: cross-tab mismatch vs e8.log MIXED contingency row');
}

// ---------- S9c: Corollary N (cap-open PURE classes force exactly both) ----------
console.log('=== S9c: Corollary N — cap-open PURE+-1 (sole decided unit = soft 2-unit) => exactly both ===');
let coP1=0,coM1=0,coP1r=0,coM1r=0;
for(const key of s8keys){
  const T=classTables[key];
  const twoIdx=T.defs.findIndex(d=>d.kind==='two');
  const realized=censusClasses[key]||new Set();
  for(const c of T.list){
    if(c.type!=='PURE+1'&&c.type!=='PURE-1')continue;
    let decided=0,soft2=0;
    for(let i=0;i<c.sigs.length;i++){
      const s=c.sigs[i];
      if(s!=='+1'&&s!=='-1')continue;
      decided++;
      if(!hardOfCap(T.defs[i],c.gfac))soft2++;
    }
    if(!(decided>=1&&decided===soft2))continue; // not cap-open
    if(twoIdx<0||decided!==1||c.sigs[twoIdx]!==(c.type==='PURE+1'?'+1':'-1'))
      bad('S9c struct: cap-open PURE decided units not exactly the 2-unit '+key+' g='+c.g+' z='+c.z);
    else if((c.gfac.get(2n)||0)!==T.defs[twoIdx].k-1)bad('S9c struct: cap-open PURE 2-unit j!=t-1 '+key+' g='+c.g);
    if(c.type==='PURE+1'){coP1++;if(realized.has(c.g+'|'+c.z))coP1r++;}
    else {coM1++;if(realized.has(c.g+'|'+c.z))coM1r++;}
  }
}
console.log('cap-open PURE classes: PURE+1 '+coP1+' (realized '+coP1r+') PURE-1 '+coM1+' (realized '+coM1r+')');
if(coP1!==e8PureSoft.p1||coM1!==e8PureSoft.m1||coP1r!==e8PureSoft.p1r||coM1r!==e8PureSoft.m1r)bad('S9c: cap-open counts mismatch vs e8.log');
// point-level: exactly both (Corollary N upgrades e8's flip|both / main|both observation)
let cnPts=0,cnViol=0;
for(const cpt of allCheckPts){
  const key=cpt.sign+'('+cpt.p+','+cpt.q+')';
  const T=classTables[key];
  if(!T)continue;
  const B=T.B;
  let cls=cpt.cls;
  if(cls===null){
    const Cabs=B.C<0n?-B.C:B.C;
    const sp=cpt.r+3n*cpt.w,sm=cpt.r-3n*cpt.w;
    const mv=mod(sp,Cabs)===0n,fv=mod(sm,Cabs)===0n;
    cls=mv&&fv?'both':mv?'main':fv?'flip':'neither';
  }
  const cl=classOfPoint(B,T.NN,T.D,cpt.w,cpt.r);
  const c=T.map.get(cl.g+'|'+cl.z);
  if(!c)continue;
  if(c.type!=='PURE+1'&&c.type!=='PURE-1')continue;
  let hasHard=false;
  for(let i=0;i<c.sigs.length;i++){
    if(c.sigs[i]!=='+1'&&c.sigs[i]!=='-1')continue;
    if(hardOfCap(T.defs[i],c.gfac))hasHard=true;
  }
  if(hasHard)continue;
  cnPts++;
  if(cls!=='both'){cnViol++;bad('S9c Corollary N violation: '+cpt.src+' point ('+cpt.w+','+cpt.r+') cls='+cls+' in cap-open '+c.type+' class '+key);}
}
console.log('cap-open PURE points: '+cnPts+' checked exactly-both, violations '+cnViol);
{
  const expectBoth=e8Cont['PURE+1/capopen'].both+e8Cont['PURE-1/capopen'].both;
  if(cnPts!==expectBoth)bad('S9c: point count mismatch vs e8.log capopen rows ('+cnPts+'/'+expectBoth+')');
}

// ---------- S10: Proposition G under F-prime ----------
console.log('=== S10: Proposition G under F-prime (C odd & all prime factors 3 mod 4 => refined all-hard) ===');
let gOK=0,gVacuous=0,gFail=0;
const accidentalR=[];
const gListR=[];
for(const key of s8keys){
  const T=classTables[key];
  const {B}=T;
  const fC=factorSmall(B.C);
  const cond=(fC.get(2n)||0)===0&&[...fC.keys()].every(l=>mod(l,4n)===3n);
  let rHard=0;
  for(const c of T.list){
    if(c.type!=='MIXED')continue;
    if(refinedHardOf(c.sigs,T.defs,c.gfac))rHard++;
  }
  const allHardBranch=T.counts.MIXED>0&&rHard===T.counts.MIXED;
  if(cond){
    if(T.counts.MIXED===0)gVacuous++;
    else if(allHardBranch){gOK++;gListR.push(key);}
    else {gFail++;bad('Proposition G (F-prime) violation: condition holds but not refined-all-hard '+key+' hard='+rHard+'/'+T.counts.MIXED);}
  } else if(allHardBranch){
    accidentalR.push(key);
  }
}
console.log('Proposition G under F-prime: condition branches with MIXED>0 refined-all-hard: '+gOK+'/'+(gOK+gFail)+' (vacuous MIXED=0: '+gVacuous+', failures: '+gFail+')');
console.log('Proposition G branch list (F-prime): '+gListR.join(', '));
console.log('accidental refined-all-hard branches outside Proposition G condition: '+accidentalR.length+(accidentalR.length?' -> '+accidentalR.join(', '):''));
// consistency: F-prime all-hard list must contain the e7 (F) all-hard list
for(const k of e7AllHard){ if(!allHardR.includes(k))bad('F-prime all-hard lost an F all-hard branch '+k); }

// ---------- S10b: Corollary M consequences (trichotomy closure + neither bounds) ----------
console.log('=== S10b: Corollary M — neither-orbit bounds under the complete trichotomy ===');
{
  const mixedTotal=Object.values(classTables).reduce((a,t)=>a+t.counts.MIXED,0);
  if(triHard+triSoftMain+triSoftFlip!==mixedTotal)bad('S10b: trichotomy not complete: '+(triHard+triSoftMain+triSoftFlip)+' vs '+mixedTotal);
  if(allHardPP.length!==e8AllHardPP)bad('S10b: all-hard Fpp branch count mismatch vs e8.log '+allHardPP.length+'/'+e8AllHardPP);
  let sumHB=0,sumRHB=0;
  for(const key of s8keys){sumHB+=hardByBranch[key];sumRHB+=realHardByBranch[key];}
  if(sumHB!==triHard||sumRHB!==sumRealPP)bad('S10b: per-branch hard sums mismatch ('+sumHB+'/'+triHard+', '+sumRHB+'/'+sumRealPP+')');
  // per-branch cross-check vs e8.log S8 rows + tightened neither-orbit bounds
  let tightN=0;const tightList=[];
  for(const key of s8keys){
    const T=classTables[key];
    const e8r=e8S8[key];
    if(!e8r){bad('S10b: e8 S8 row missing '+key);continue;}
    if(hardByBranch[key]!==e8r.hardFpp)bad('S10b: per-branch hardFpp mismatch vs e8.log '+key+' '+hardByBranch[key]+'/'+e8r.hardFpp);
    if(T.counts.MIXED!==e8r.mixed)bad('S10b: per-branch MIXED mismatch vs e8.log '+key);
    if(realHardByBranch[key]!==e8r.realHardFpp)bad('S10b: per-branch realizedHardFpp mismatch vs e8.log '+key);
    if(hardByBranch[key]<T.counts.MIXED){tightN++;tightList.push(key+' '+T.counts.MIXED+'->'+hardByBranch[key]);}
  }
  console.log('per-branch neither-orbit bound #neither <= hardFpp tightens (soft>0) on '+tightN+' of 95 branches:');
  console.log('  '+tightList.join(' '));
  // hardF''=0 branches with MIXED>0 would be unconditionally globally neither-free
  const zeroList=s8keys.filter(k=>hardByBranch[k]===0&&classTables[k].counts.MIXED>0);
  console.log('hardFpp=0 branches with MIXED>0 (would be unconditionally neither-free given scooped): '+zeroList.length+(zeroList.length?' -> '+zeroList.join(', '):''));
  // pos(89,17) sharpened two-sided bound
  const key='pos(89,17)';
  const T=classTables[key];
  console.log(key+': MIXED='+T.counts.MIXED+' hardFpp='+hardByBranch[key]+' (soft '+softMainByBranch[key]+' main-forced + '+softFlipByBranch[key]+' flip-forced) realizedHardFpp='+realHardByBranch[key]
    +' => '+realHardByBranch[key]+' <= #neither orbits <= '+hardByBranch[key]+' (Corollary M: the 12 soft classes are exactly main/flip, never neither; bound 36 -> 24)');
  console.log('global: #neither orbits <= '+triHard+' (sharpened from '+mixedTotal+' = #MIXED by Corollary M); window-confirmed realized hard-neither classes '+sumRHB);
}

// ---------- S11: summary ----------
console.log('=== S11: summary ===');
console.log('inputs: e3 kit (7 files) + e4.log + e7.log + e8.log, all sha256 PIN OK');
console.log('enumeration: '+totalClasses+' classes, bound match 95/95, dichotomy failures '+dichotomyFail);
console.log('census: 412 points verified; brute: '+bfPoints+'; walk: '+walkPoints+' ('+walkOrbits+' orbits, '+walkBranches+' branches)');
console.log('hard-neither: F '+sumF+' / F-prime '+sumR+' / F-double-prime '+sumPP+', MIXED total '+Object.values(classTables).reduce((a,t)=>a+t.counts.MIXED,0));
console.log('all-hard branches: F '+allHardF.length+' / F-prime '+allHardR.length+' / F-double-prime '+allHardPP.length+' (new beyond F: '+newAllHardPP.length+')');
console.log('realized hard-neither: F '+sumRealF+' / F-prime '+sumRealR+' / F-double-prime '+sumRealPP+' (window-confirmed neither orbits)');
console.log('Corollary I violations: '+iViol+'; Proposition G failures (F-prime): '+gFail);
console.log('Lemma K: j=t-1 classes '+lkClasses+' (z odd '+lkZodd+'/v2(M)=3 '+lkV3+'/decided '+lkDecided+'/soft '+lkSoft+'); points in such classes '+lkPts+' (v2(w)=t-1 '+lkW+', v2(r)=t-1 '+lkR+', v2(s+)>=t '+lkSp+', v2(s-)>=t '+lkSm+')');
console.log('Lemma J 2-unit point check: '+ljPts+' hard-2-unit points, blocked-side violations '+ljBad);
console.log('trichotomy: hard-neither '+triHard+' / main-forced '+triSoftMain+' / flip-forced '+triSoftFlip+' of MIXED '+e8Tot.mixed+'; point cross-tab hard->neither '+triTab.hard.neither+', softMain->main '+triTab.softMain.main+', softFlip->flip '+triTab.softFlip.flip+', violations '+triViol);
console.log('cap-open PURE: '+coP1+' PURE+1 / '+coM1+' PURE-1 classes (realized '+coP1r+'+'+coM1r+'), '+cnPts+' points exactly both, violations '+cnViol);
console.log('neither-orbit bound: global <= '+triHard+' (from '+e8Tot.mixed+'); pos(89,17) 2 <= #neither orbits <= '+hardByBranch['pos(89,17)']+' (was 36)');
console.log('TOTAL_BAD='+BAD);
if(BAD!==0)process.exit(1);
// ====================================================================
// E10 additions (K2028/K2029): census closed form (Proposition C),
// point-level valuation profile (Lemma K' all levels / Lemma V / Lemma E,
// Corollaries D2/P2), DEAD2 bound sharpening.
// S0-S11 above are e9 verbatim (plus the e9.log pin/parse in S0e);
// everything below only runs when e9's TOTAL_BAD = 0.
// ====================================================================

// ---------- S12: census closed form (Proposition C) ----------
console.log('=== S12: census closed form (Proposition C: #classes = prod_p S_p; flat unit marginals; sigma balance) ===');
let pcBranchOK=0,levelOK=0,levelTotal=0,structOK=0,structTotal=0;
let margOK=0,sigBalOK=0,typeOK=0;
const histCF={},dead2CF={};
let softCFTotal=0,dead2Grand=0,liveOld=0,liveNew=0;
for(const key of s8keys){
  const T=classTables[key];
  const B=T.B,D=T.D,NN=T.NN,defs=T.defs;
  const facN=factor(NN);
  if(!facN){bad('S12: NN unfactored '+key);continue;}
  const primes=[...facN.keys()].sort((a,b)=>a<b?-1:1);
  const twoDef=defs.find(d=>d.kind==='two')||null;
  const t=twoDef?twoDef.k:0;
  const S={},pred={};
  let structBad=0;
  for(const p of primes){
    const V=facN.get(p);
    const s=vP(D,p,V+2);
    const rs=[];
    const d=defs.find(x=>x.l===p)||null;
    if(d&&d.kind==='two'){
      // Theorem: pq odd, aL odd, D = aL*pq = (pq)^2 = 1 (mod 8); V2 = 1+2t.
      // Level counts: r(j) = 4 for j <= t-1, r(t) = 1; S_2 = 4t+1.
      if(mod(B.P,2n)!==1n){bad('S12: pq even at 2-unit '+key);structBad++;}
      if(vP(B.aL,2n,2)!==0){bad('S12: aL even at 2-unit '+key);structBad++;}
      if(mod(D,8n)!==1n){bad('S12: D != 1 mod 8 at 2-unit '+key);structBad++;}
      if(V!==1+2*t){bad('S12: V2 != 1+2t '+key);structBad++;}
      for(let j=0;2*j<=V;j++)rs.push(j<=t-1?4n:1n);
      structTotal+=t+1;
    } else if(d&&p===3n){
      // Theorem: e3 = v3(aL) = 2 exactly (all 95 branches), 3 !| pq,
      // D = 9P^2 (mod 3^{2k}); V3 = 2k+2; level counts 6 (j <= k-1),
      // 3 (j = k), 1 (j = k+1); S_3 = 6k+4.
      const e3=vP(B.aL,3n,12);
      if(e3!==2){bad('S12: e3 != 2 at 3-unit '+key+' e3='+e3);structBad++;}
      if(mod(B.P,3n)===0n){bad('S12: 3 | pq at 3-unit '+key);structBad++;}
      if(mod(D-9n*B.P*B.P,3n**BigInt(2*d.k))!==0n){bad('S12: D != 9P^2 mod 3^{2k} '+key);structBad++;}
      if(V!==2*d.k+2){bad('S12: V3 != 2k+2 '+key);structBad++;}
      for(let j=0;2*j<=V;j++)rs.push(j<=d.k-1?6n:(j===d.k?3n:1n));
      structTotal+=d.k+2;
    } else if(d){
      // Theorem: l !| pq, D = 9P^2 (mod l^{2k}) (from aL = 9pq +- 2C^2),
      // V = 2k; level counts 2 (j <= k-1), 1 (j = k); S_l = 2k+1.
      const k=d.k;
      if(mod(B.P,p)===0n){bad('S12: l | pq at odd unit '+key+' l='+p);structBad++;}
      if(mod(D-9n*B.P*B.P,p**BigInt(2*k))!==0n){bad('S12: D != 9P^2 mod l^{2k} '+key+' l='+p);structBad++;}
      if(V!==2*k){bad('S12: V != 2k at odd unit '+key+' l='+p);structBad++;}
      for(let j=0;2*j<=V;j++)rs.push(j<=k-1?2n:1n);
      structTotal+=k+1;
    } else if(p===2n){
      // C odd branch: p,q of opposite parity => pq even, so
      // s = v2(D) = v2(aL) + v2(pq) >= 1 + v2(aL) = V: every level has
      // m <= s, so the level counts are geometric 2^{floor(m/2)}.
      if(t!==0){bad('S12: core 2 with t>=1 '+key);structBad++;}
      if(mod(B.P,2n)!==0n){bad('S12: C odd but pq odd '+key);structBad++;}
      if(s<V){bad('S12: v2(D) < V at core 2 '+key+' s='+s+' V='+V);structBad++;}
      for(let j=0;2*j<=V;j++)rs.push(2n**BigInt(Math.floor((V-2*j)/2)));
      structTotal+=Math.floor(V/2)+1;
    } else {
      // Core prime of aL: p !| pq, p^V || aL exactly => v_p(D) = V;
      // level counts p^{floor((V-2j)/2)}; S_p = sum_{i=0}^{floor(V/2)} p^i.
      if(mod(B.P,p)===0n){bad('S12: core p | pq '+key+' p='+p);structBad++;}
      if(s!==V){bad('S12: v_p(D) != V at core '+key+' p='+p+' s='+s+' V='+V);structBad++;}
      if(vP(B.aL,p,V+2)!==V){bad('S12: v_p(aL) != V at core '+key+' p='+p);structBad++;}
      for(let j=0;2*j<=V;j++)rs.push(p**BigInt(Math.floor((V-2*j)/2)));
      structTotal+=Math.floor(V/2)+1;
    }
    for(let j=0;2*j<=V;j++){
      const m=V-2*j;
      const c=m<=0?1n:countPP(D,p,m);
      levelTotal++;
      if(rs[j]===c)levelOK++;
      else bad('S12: closed-form level count mismatch '+key+' p='+p+' j='+j+' pred='+rs[j]+' countPP='+c);
    }
    S[p]=rs.reduce((a,b)=>a+b,0n);
    pred[p]=rs;
  }
  if(structBad===0)structOK++;
  let prod=1n;for(const p of primes)prod*=S[p];
  if(prod===T.bound)pcBranchOK++;else bad('S12: product formula mismatch '+key+' prod='+prod+' bound='+T.bound);
  // per-unit marginals + sigma balance (single pass over classes)
  const margAct={},sigActP={},sigActM={};
  for(const c of T.list){
    for(const [p,a] of c.gfac){const kk=p+'|'+a;margAct[kk]=(margAct[kk]||0)+1;}
    for(let i=0;i<defs.length;i++){
      const sig=c.sigs[i];
      if(sig!=='+1'&&sig!=='-1')continue;
      const p=defs[i].l,j=c.gfac.get(p)||0;
      if(sig==='+1')sigActP[p+'|'+j]=(sigActP[p+'|'+j]||0)+1;
      else sigActM[p+'|'+j]=(sigActM[p+'|'+j]||0)+1;
    }
  }
  for(const p of primes){
    const V=facN.get(p),levels=Math.floor(V/2)+1;
    const others=primes.filter(x=>x!==p).reduce((a,x)=>a*S[x],1n);
    for(let j=0;j<levels;j++){
      const nPred=pred[p][j]*others;
      const act=margAct[p+'|'+j]||0;
      if(BigInt(act)===nPred)margOK++;
      else bad('S12: marginal mismatch '+key+' p='+p+' j='+j+' pred='+nPred+' act='+act);
      const d=defs.find(x=>x.l===p);
      if(!d)continue;
      const isDec=d.kind==='two'?j<=d.k-1:(p===3n?(j>=1&&j<=d.k-1):j<=d.k-1);
      if(!isDec)continue;
      const np=sigActP[p+'|'+j]||0,nm=sigActM[p+'|'+j]||0;
      if(np===nm&&BigInt(np)*2n===pred[p][j]*others)sigBalOK++;
      else bad('S12: sigma balance fail '+key+' p='+p+' j='+j+' +:'+np+' -:'+nm+' want '+(pred[p][j]*others/2n));
    }
  }
  // per-unit decided/neutral/DEAD profile + type closed forms
  const unitProf=defs.map(d=>{
    const V=facN.get(d.l),levels=Math.floor(V/2)+1;
    let decW=0n,neutralM=0n,dead0=0n;
    for(let j=0;j<levels;j++){
      const isDec=d.kind==='two'?j<=d.k-1:(d.l===3n?(j>=1&&j<=d.k-1):j<=d.k-1);
      const isDead=d.l===3n&&j===0;
      if(isDead)dead0=pred[d.l][j];
      else if(isDec)decW+=pred[d.l][j]/2n;
      else neutralM+=pred[d.l][j];
    }
    return {l:d.l,decW,neutralM,dead0,is3:d.l===3n};
  });
  const corePrimes=primes.filter(p=>!defs.some(d=>d.l===p));
  const Kother=corePrimes.reduce((a,p)=>a*S[p],1n);
  const u=unitProf.length;
  const three=unitProf.find(x=>x.is3)||null;
  let deadPred=0n;
  if(three)deadPred=three.dead0*primes.filter(p=>p!==3n).reduce((a,p)=>a*S[p],1n);
  let mixedPred=0n,p1Pred=0n,m1Pred=0n,p0Pred=0n;
  for(let mask=0;mask<(1<<u);mask++){
    let w=Kother,sz=0;
    for(let i=0;i<u;i++){if(mask&(1<<i)){w*=unitProf[i].decW;sz++;}else w*=unitProf[i].neutralM;}
    if(sz===0)p0Pred=w;
    else{p1Pred+=w;m1Pred+=w;mixedPred+=(BigInt(1<<sz)-2n)*w;}
  }
  const c=T.counts;
  if(deadPred===BigInt(c.DEAD))typeOK++;else bad('S12: DEAD closed form mismatch '+key+' pred='+deadPred+' act='+c.DEAD);
  if(mixedPred===BigInt(c.MIXED))typeOK++;else bad('S12: MIXED closed form mismatch '+key+' pred='+mixedPred+' act='+c.MIXED);
  if(p1Pred===BigInt(c['PURE+1']))typeOK++;else bad('S12: PURE+1 closed form mismatch '+key+' pred='+p1Pred+' act='+c['PURE+1']);
  if(m1Pred===BigInt(c['PURE-1']))typeOK++;else bad('S12: PURE-1 closed form mismatch '+key+' pred='+m1Pred+' act='+c['PURE-1']);
  if(p0Pred===BigInt(c.PURE0))typeOK++;else bad('S12: PURE0 closed form mismatch '+key+' pred='+p0Pred+' act='+c.PURE0);
  if(deadPred+mixedPred+p1Pred+m1Pred+p0Pred!==T.bound)bad('S12: type total mismatch '+key);
  if(c.OPEN!==0)bad('S12: OPEN nonzero '+key);
  // 2-unit aggregates: j2 histogram, soft (j2=t-1) total, DEAD2 (j2=t) total
  if(twoDef){
    const others=primes.filter(p=>p!==2n).reduce((a,p)=>a*S[p],1n);
    for(let j=0;j<=t;j++)histCF[j]=(histCF[j]||0)+Number(pred[2n][j]*others);
    softCFTotal+=Number(pred[2n][t-1]*others);
    dead2CF[key]=Number(pred[2n][t]*others);
    dead2Grand+=dead2CF[key];
  }
  liveOld+=Number(T.bound-BigInt(c.DEAD));
  liveNew+=Number(T.bound-BigInt(c.DEAD))-(dead2CF[key]||0);
}
const histKeys=Object.keys(histCF).map(Number).sort((a,b)=>a-b);
console.log('S12: closed-form j2 histogram over 2-unit branches: '+histKeys.map(j=>j+':'+histCF[j]).join(' '));
let histBad=0;
for(const j of histKeys){if(e9Hist[j]!==histCF[j]){histBad++;bad('S12: j2 histogram mismatch level '+j+' closedForm='+histCF[j]+' e9='+e9Hist[j]);}}
for(const k of Object.keys(e9Hist)){if(histCF[+k]===undefined){histBad++;bad('S12: histogram level missing in closed form: '+k);}}
if(softCFTotal!==e9Soft)bad('S12: soft (j2=t-1) closed-form total '+softCFTotal+' != e9 '+e9Soft);
if(histCF[0]!==softCFTotal)bad('S12: flatness identity level0='+histCF[0]+' vs soft total='+softCFTotal);
console.log('S12: product formula '+pcBranchOK+'/95; structure '+structOK+'/95 branches clean ('+structTotal+' checks); per-level predictions '+levelOK+'/'+levelTotal);
console.log('S12: marginal cells '+margOK+', sigma-balance decided cells '+sigBalOK+', type closed forms '+typeOK+'/475');
console.log('S12: j2 histogram reproduced ('+(histBad===0?'OK':'BAD')+'); level-0 total = soft class total = '+softCFTotal+' (flatness identity)');
console.log('S12: DEAD2 (j2=t) classes '+dead2Grand+'; live bound bound-DEAD '+liveOld+' -> '+liveNew);

// ---------- S13: point-level valuation profile ----------
console.log('=== S13: point-level valuation profile (Lemma Kprime / Lemma V / Lemma E / Corollaries D2,P2) ===');
let p2Pts=0,kpLock=0,dead2Pts=0,p2Exact=0,p2J0=0,p2J0Bad=0,hardPts13=0,softPts13=0,lj13=0,lj13Bad=0;
let vLock=0,eBlock=0,eCov=0,a3w=0;
const j0Hist={};
for(const cpt of allCheckPts){
  const key=cpt.sign+'('+cpt.p+','+cpt.q+')';
  const T=classTables[key];
  if(!T)continue;
  const B=T.B;
  const cl=classOfPoint(B,T.NN,T.D,cpt.w,cpt.r);
  const cls=T.map.get(cl.g+'|'+cl.z);
  if(!cls){bad('S13: class not in table '+key);continue;}
  const sp=cpt.r+3n*cpt.w,sm=cpt.r-3n*cpt.w;
  for(let i=0;i<T.defs.length;i++){
    const d=T.defs[i],sig=cls.sigs[i];
    if(d.kind==='two'){
      const t=d.k,j=cls.gfac.get(2n)||0;
      p2Pts++;
      if(j===t){dead2Pts++;bad('S13: Corollary D2 violated: realized point at j2=t '+key+' ('+cpt.w+','+cpt.r+') src='+cpt.src);continue;}
      if(j>t){bad('S13: j2 > t impossible '+key);continue;}
      if(j===t-1)softPts13++;else hardPts13++;
      const vw=vP(cpt.w,2n,t+2),vr=vP(cpt.r,2n,t+2);
      if(vw===j&&vr===j)kpLock++;
      else bad('S13: Lemma Kprime lock fail '+key+' j2='+j+' v2(w)='+vw+' v2(r)='+vr+' src='+cpt.src);
      if(sig!=='+1'&&sig!=='-1'){bad('S13: 2-unit undecided at j2<t '+key);continue;}
      const blocked=sig==='+1'?sp:sm,cov=sig==='+1'?sm:sp;
      if(j>=1){
        // Corollary P2 (j2>=1): w even => v2(w^2+1)=0, T1 total = 1+2t;
        // Lemma B depth cov >= 2t-j2; Kprime parity blocked >= j2+1;
        // the two bounds sum to the total, so both are tight:
        // (cov, blocked) = (2t-j2, j2+1) exactly.
        const vc=vP(cov,2n,2*t+2),vb=vP(blocked,2n,t+2);
        if(vc===2*t-j&&vb===j+1)p2Exact++;
        else bad('S13: Corollary P2 exact profile fail '+key+' j2='+j+' cov='+vc+'/'+(2*t-j)+' blocked='+vb+'/'+(j+1)+' src='+cpt.src);
      }else{
        // Corollary P2 (j2=0), uniform proof via the class contract mod 4:
        // aL*w = z*r (mod 2^{1+2t-j2}) (contract times g), aL = pq (mod 4),
        // z = sigma*3pq (mod 2^{2t-2j2}) with 2t >= 2, so after dividing out
        // 2^{j2}: w1 = sigma*3*r1' (mod 4); blocked side = 2^{j2}(r1' + 3w1)
        // = 2^{j2}*10*r1' (mod 2^{j2+2}) with r1' odd, so
        // v2(blocked) = j2+1 EXACTLY for every j2 in [0, t-1].
        // j2=0: blocked = 1, and w odd => v2(w^2+1)=1 => T1 total = 2t+2,
        // so covered = 2t+1 exactly.
        p2J0++;
        const vb=vP(blocked,2n,4),vc=vP(cov,2n,2*t+3);
        if(vb===1&&vc===2*t+1){
          j0Hist[1]=(j0Hist[1]||0)+1;
          if(j<=t-2){lj13++;if(vb>t-1){lj13Bad++;bad('S13: Lemma J violated at j2=0 '+key+' vb='+vb+' t='+t+' src='+cpt.src);}}
        }else{p2J0Bad++;bad('S13: Corollary P2 j2=0 exact profile fail '+key+' t='+t+' vb='+vb+' vc='+vc+' want 1/'+(2*t+1)+' src='+cpt.src);}
      }
    } else if(sig==='+1'||sig==='-1'){
      const j=cls.gfac.get(d.l)||0;
      const blocked=sig==='+1'?sp:sm,cov=sig==='+1'?sm:sp;
      if(d.l===3n){
        const vw=vP(cpt.w,3n,d.k+2);
        if(vw===j-1)a3w++;
        else bad('S13: v3(w) != j-1 at 3-unit '+key+' j='+j+' v3(w)='+vw+' src='+cpt.src);
      }else{
        const vw=vP(cpt.w,d.l,d.k+2),vr=vP(cpt.r,d.l,d.k+2);
        if(vw===j&&vr===j)vLock++;
        else bad('S13: Lemma V lock fail '+key+' l='+d.l+' j='+j+' v(w)='+vw+' v(r)='+vr+' src='+cpt.src);
        const vb=vP(blocked,d.l,j+1);
        if(vb===j)eBlock++;
        else bad('S13: Lemma E blocked exact fail '+key+' l='+d.l+' j='+j+' vb='+vb+' src='+cpt.src);
        const vp2=vP(cpt.w*cpt.w+1n,d.l,60);
        const vc=vP(cov,d.l,2*d.k-j+vp2+2);
        if(vc===2*d.k-j+vp2)eCov++;
        else bad('S13: Lemma E cov formula fail '+key+' l='+d.l+' j='+j+' vc='+vc+' want '+(2*d.k-j+vp2)+' src='+cpt.src);
      }
    }
  }
}
console.log('S13: 2-unit points '+p2Pts+': Kprime lock '+kpLock+'/'+p2Pts+', P2 exact j2>=1 '+p2Exact+', j2=0 profile ok '+(p2J0-p2J0Bad)+'/'+p2J0+', DEAD2 points '+dead2Pts);
console.log('S13: j2=0 blocked histogram '+Object.keys(j0Hist).sort().map(b=>b+':'+j0Hist[b]).join(' ')+'; Lemma J hard j2=0 instances '+lj13+' violations '+lj13Bad);
console.log('S13: odd units: Lemma V locks '+vLock+', Lemma E blocked exact '+eBlock+', cov formula '+eCov+', 3-unit v3(w)=j-1 '+a3w);
if(softPts13!==e9SoftPts)bad('S13: soft point count '+softPts13+' != e9 '+e9SoftPts);
if(hardPts13!==e9HardPts)bad('S13: hard 2-unit point count '+hardPts13+' != e9 '+e9HardPts);
console.log('S13: point counts vs e9.log: soft '+softPts13+'/'+e9SoftPts+', hard '+hardPts13+'/'+e9HardPts);

// ---------- S14: Corollary D2 bound sharpening ----------
console.log('=== S14: DEAD2 bound sharpening (j2=t classes are unrealizable) ===');
let deltaGrand=0;const deltaList=[],tightenList=[];
for(const key of s8keys){
  const T=classTables[key];
  const twoDef=T.defs.find(d=>d.kind==='two');
  if(!twoDef)continue;
  const t=twoDef.k;
  let del=0;
  for(const c of T.list){
    if(c.type!=='MIXED')continue;
    if((c.gfac.get(2n)||0)!==t)continue;
    if(!capHardOf(c.sigs,T.defs,c.gfac)){bad('S14: MIXED class at j2=t not cap-hard '+key+' g='+c.g);continue;}
    del++;
  }
  if(del>0){
    deltaGrand+=del;
    deltaList.push(key+'('+del+')');
    tightenList.push(key+' '+hardByBranch[key]+'->'+(hardByBranch[key]-del));
  }
}
const newGlobal=triHard-deltaGrand;
console.log('S14: MIXED classes at j2=t inside hardFpp (DEAD2, unrealizable): '+deltaGrand+' on '+deltaList.length+' branches');
if(deltaList.length)console.log('S14: per-branch Delta: '+deltaList.join(' '));
if(tightenList.length)console.log('S14: per-branch neither bounds: '+tightenList.join(' '));
console.log('S14: global neither-orbit bound: #neither <= '+newGlobal+' (sharpened from hardFpp '+triHard+'; window-confirmed realized '+sumRealPP+')');
if(newGlobal<sumRealPP)bad('S14: new bound below realized hard-neither');
if(triHard!==e9TriHard)bad('S14: triHard '+triHard+' != e9 '+e9TriHard);
{
  const key='pos(89,17)';
  const T=classTables[key];
  const t=T.defs.find(d=>d.kind==='two').k;
  let del=0;
  for(const c of T.list){if(c.type==='MIXED'&&(c.gfac.get(2n)||0)===t)del++;}
  if(del!==0)bad('S14: pos(89,17) Delta nonzero: '+del);
  else console.log('S14: pos(89,17) unchanged (sole odd unit 3^2 cannot be sigma-mixed alone): bound stays '+hardByBranch[key]);
}
console.log('S14: live-class bound (bound - DEAD): '+liveOld+' -> '+liveNew+' (subtracting DEAD2 j2=t classes)');

// ---------- S15: E10 summary ----------
console.log('=== S15: E10 summary ===');
console.log('inputs: e3 kit (7 files) + e4.log + e7.log + e8.log + e9.log, all sha256 PIN OK');
console.log('Proposition C (census closed form): #classes = prod_p S_p, S_2 = 4t+1, S_l = 2k+1, S_3 = 6k+4, S_core = geometric; product '+pcBranchOK+'/95, level predictions '+levelOK+'/'+levelTotal+', structure '+structOK+'/95');
console.log('flatness/sigma: unit marginals flat on decided levels, n(j,+1) = n(j,-1) = r/2 ('+sigBalOK+' cells); j2 histogram reproduced; level-0 total = soft total = '+softCFTotal);
console.log('type closed forms DEAD/MIXED/PURE: '+typeOK+'/475 verified');
console.log('valuation profile: Lemma Kprime lock '+kpLock+'/'+p2Pts+'; P2 exact j2>=1 '+p2Exact+'; j2=0 profile '+(p2J0-p2J0Bad)+'/'+p2J0+'; Lemma V '+vLock+'; Lemma E blocked '+eBlock+' cov '+eCov+'; 3-unit v3(w)=j-1 '+a3w);
console.log('Corollary D2 (j2=t unrealizable): '+dead2Grand+' classes, '+dead2Pts+' realized points (expect 0); neither-orbit bound '+triHard+' -> '+newGlobal+' (Delta '+deltaGrand+')');
console.log('E10_TOTAL_BAD='+BAD);
if(BAD!==0)process.exit(1);

