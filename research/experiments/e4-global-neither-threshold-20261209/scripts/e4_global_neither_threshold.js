// E4: global neither-freedom threshold for the 95 candidate branches.
// Stages:
//  S0 input pins (sha256)
//  S1 branch table parse (110) + label-form verification
//  S2 T4' classification re-derivation (units from C factorization) vs analysis.log
//  S3 census verification: 412 points, on-branch, window, class recompute, counts
//  S4 epsilon' (CF of sqrt(Delta')) + threshold classification PASS/OPEN (95 branches)
//  S5 window-representative machine check (orbit walk into the sqrt(eps') window)
//    + T5 spot check (unit action keeps on-branch + class invariant)
//  S6 z-side analysis: (a) S4-lemma machine check on mixed patterns (2 reps each),
//      (b) z-class orbit-count bound vs known census orbits, (c) countPP brute-force cross-check
//  S7 family pairing identities + summary + TOTAL_BAD
// Deterministic: no randomness, no Date, fixed Brent constants. BigInt throughout.
const fs = require('fs');
const crypto = require('crypto');
const path = require('path');
const E3 = path.join(__dirname, '..', '..', 'e3-neither-patterns-20261209');
const W = 330736960n, R = 440000000n;   // 10x census window (K1979)
const W1 = 33073696n, R1 = 44000000n;   // 1x box (E2)
let BAD = 0;
function bad(msg){ BAD++; console.log('BAD: ' + msg); }
function sha256(p){ return crypto.createHash('sha256').update(fs.readFileSync(p)).digest('hex'); }

// ---------- number theory helpers ----------
function gcd(a,b){a=a<0n?-a:a;b=b<0n?-b:b;while(b){const t=a%b;a=b;b=t;}return a;}
function modpow(b,e,m){b%=m;let r=1n;while(e>0n){if(e&1n)r=r*b%m;b=b*b%m;e>>=1n;}return r;}
function jacobi(a,n){a%=n;let r=1n;while(a!==0n){while(a%2n===0n){a/=2n;const n8=n%8n;if(n8===3n||n8===5n)r=-r;}[a,n]=[n,a];if(a%4n===3n&&n%4n===3n)r=-r;a%=n;}return n===1n?r:0n;} // returns BigInt 1n/-1n/0n
function egcd(a,b){if(b===0n)return[a,1n,0n];const r=egcd(b,a%b);return[r[0],r[2],r[1]-(a/b)*r[2]];}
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
function brent(n){ // deterministic Pollard-Brent, fixed constants; batched gcd every 256 steps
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
        if(dxy===0n){g=n;break;} // cycle hit: backtrack
        q=q*dxy%n;
        steps++;
        if((steps&255n)===0n){g=gcd(q,n);if(g>1n)break;}
      }
      r*=2n;
    }
    if(g===1n)continue;         // budget exhausted for this c: try next
    if(g===n||q===0n){          // backtrack from ys with per-step gcd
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
function factor(n){ // Map prime(BigInt) -> exp(Number); null if budget exceeded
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
function factorSmall(n){ // trial division only, for C (small)
  const f=new Map();let m=n;
  for(let p=2n;p*p<=m;p+=1n){while(m%p===0n){f.set(p,(f.get(p)||0)+1);m/=p;}}
  if(m>1n)f.set(m,1);
  return f;
}
// compare A + B*sqrt(D) vs C + E*sqrt(D) (A,B,C,E integers, D positive non-square): -1/0/1
function cmpSurd(A,B,C,E,D){
  const L=A-C, R=E-B; // L <= R*sqrt(D)?
  if(L===0n&&R===0n)return 0;
  if(L<=0n&&R>=0n)return -1;
  if(L>=0n&&R<=0n)return 1;
  // now L,R same sign
  if(L<0n){ // need |L| >= |R|*sqrt(D) to be <=
    return ( (-L)*(-L) >= R*R*D ) ? -1 : 1;
  } else {
    return ( L*L <= R*R*D ) ? -1 : 1;
  }
}
// |alpha|^2 = A + B*sqrt(D) with A=X^2+D*r^2, B=2*X*r ; compare |alpha| vs bound given as bound^2 = C + E*sqrt(D)
function alphaCmp(X,r,D,C,E){ return cmpSurd(X*X+D*r*r, 2n*X*r, C, E, D); }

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
  const p = (f==='branches_110.txt')?`${E3}/scripts/${f}`:`${E3}/output/run1/${f}`;
  const got=sha256(p);
  console.log(`${f} sha256 = ${got} ${got===h?'[PIN OK]':'[PIN MISMATCH]'}`);
  if(got!==h)bad('pin '+f);
}

// ---------- S1: branch table ----------
console.log('=== S1: branch table (110) ===');
const bt = fs.readFileSync(`${E3}/scripts/branches_110.txt`,'utf8');
const branches=[];
for(const line of bt.split('\n')){
  const m=line.match(/^\d+ \| \(-?\d+,-?\d+\) \| \d+:\d+ \| (pos|neg)\((\d+),(\d+)\) \| \d+$/);
  if(m)branches.push({sign:m[1],p:BigInt(m[2]),q:BigInt(m[3])});
}
console.log('branches parsed: '+branches.length);
if(branches.length!==110)bad('branch count != 110');
function branchOf(sign,p,q){
  const C=BigInt(sign==='pos'?p-q:p+q), P=p*q;
  const aL=9n*P+(sign==='pos'?2n:-2n)*C*C;
  const cL=(sign==='pos'?-2n:2n)*C*C;
  const bL=P;
  return {sign,p,q,C,P,aL,bL,cL};
}
// label-form verification: seed point from table satisfies aL w^2 - bL r^2 = cL? (seeds not in table; check gcd(C,pq)=1 and basic invariants instead)
let gcdOK=0, v2max=0n;
for(const b of branches){
  const B=branchOf(b.sign,b.p,b.q);
  if(gcd(B.C,B.P)===1n)gcdOK++;
  const f=factorSmall(B.P);const v2=f.get(2n)||0;
  if(BigInt(v2)>v2max)v2max=BigInt(v2);
  if(B.aL*B.cL<0n!==(B.sign==='pos')){} // cL sign: pos -> -2C^2 (neg), neg -> +2C^2; no-op sanity
  if(B.sign==='pos'&&B.cL>=0n)bad('cL sign pos '+b.p+','+b.q);
  if(B.sign==='neg'&&B.cL<=0n)bad('cL sign neg '+b.p+','+b.q);
}
console.log('gcd(C,pq)=1: '+gcdOK+'/110; max v2(pq)='+v2max);
if(gcdOK!==110)bad('gcd(C,pq)');

// ---------- S2: T4' re-derivation ----------
console.log('=== S2: T4\' effective-unit re-derivation ===');
const an = fs.readFileSync(`${E3}/output/run1/analysis.log`,'utf8');
const impossible=[], cand=[];
for(const line of an.split('\n')){
  let m=line.match(/^  (pos|neg)\((\d+),(\d+)\) C=(\d+)=(\S*) effUnits=(\d+)$/);
  if(m){impossible.push({sign:m[1],p:BigInt(m[2]),q:BigInt(m[3]),C:m[4],eff:+m[6]});continue;}
  m=line.match(/^  (pos|neg)\((\d+),(\d+)\) C=(\d+) units=\[([\d,]*)\] k=(\d+) lifts=(\d+) assigns=(\d+) mixed=(\d+) mixedLifts=(\d+) locallySolvable=(\d+) S3=(\d+) S1=(\d+) S2=(\d+)$/);
  if(m)cand.push({sign:m[1],p:BigInt(m[2]),q:BigInt(m[3]),C:m[4],
    units:m[5].split(',').filter(x=>x).map(BigInt),k:+m[6],lifts:+m[7],assigns:+m[8],mixed:+m[9],mixedLifts:+m[10]});
}
console.log('impossible parsed: '+impossible.length+', candidates parsed: '+cand.length);
if(impossible.length!==15)bad('impossible != 15');
if(cand.length!==95)bad('candidates != 95');
function effUnitsOf(C){
  const f=factorSmall(C);
  const units=[];let prod=1n;
  for(const [l,e] of f){ if(l!==2n){const u=l**BigInt(e);units.push(u);prod*=u;} }
  const t=f.get(2n)||0;
  if(t>=2){const u=2n**BigInt(t);units.push(u);prod*=u;}
  units.sort((a,b)=>a<b?-1:1);
  return {units,prod};
}
let unitsOK=0, effOK=0, liftsOK=0, mixedOK=0;
for(const c of cand){
  const B=branchOf(c.sign,c.p,c.q);
  const {units,prod}=effUnitsOf(B.C);
  const same=units.length===c.units.length&&units.every((u,i)=>u===c.units[i]);
  if(same)unitsOK++;
  else bad('units mismatch '+c.sign+'('+c.p+','+c.q+') derived=['+units+'] log=['+c.units+']');
  if(units.length>=2)effOK++;
  const v2c=factorSmall(B.C).get(2n)||0;
  const lifts=(v2c===1)?2:1;
  if(lifts===c.lifts)liftsOK++;
  else bad('lifts mismatch '+c.sign+'('+c.p+','+c.q+')');
  const mixed=(1<<units.length)-2;
  if(mixed===c.mixed)mixedOK++;
  else bad('mixed mismatch '+c.sign+'('+c.p+','+c.q+')');
}
for(const im of impossible){
  const B=branchOf(im.sign,im.p,im.q);
  const {units}=effUnitsOf(B.C);
  if(units.length!==im.eff)bad('effUnits mismatch '+im.sign+'('+im.p+','+im.q+')');
}
// candidate+impossible = 110 branches
const keyOf=b=>b.sign+'('+b.p+','+b.q+')';
const all110=new Set(branches.map(keyOf));
for(const c of [...cand,...impossible]){ if(!all110.has(keyOf(c)))bad('not in 110: '+keyOf(c)); }
if(cand.length+impossible.length!==110)bad('95+15 != 110');
console.log('units re-derivation: '+unitsOK+'/95; effUnits>=2: '+effOK+'/95; lifts: '+liftsOK+'/95; mixed: '+mixedOK+'/95; 95+15=110 partition OK');

// ---------- S3: census verification ----------
console.log('=== S3: 10x-window census verification (412 points) ===');
const pts=[];const headerCount={};
for(let i=1;i<=5;i++){
  const t=fs.readFileSync(`${E3}/output/run1/search-${i}.log`,'utf8');
  let cur=null;
  for(const line of t.split('\n')){
    let m=line.match(/^  (pos|neg)\((\d+),(\d+)\) C=(\d+) k=(\d+) classes=(\d+) wmax=(\d+) iter=(\d+)\/(\d+) census=(\d+) pts=(\d+) main=(\d+) flip=(\d+) both=(\d+) neither=(\d+) beyond=(\d+) mm=(\d+) rm=(\d+)$/);
    if(m){cur={sign:m[1],p:BigInt(m[2]),q:BigInt(m[3]),pts:+m[11],main:+m[12],flip:+m[13],both:+m[14],neither:+m[15],beyond:+m[16],mm:+m[17],rm:+m[18]};headerCount[cur.sign+'('+cur.p+','+cur.q+')']=cur;continue;}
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
  // on-branch
  if(B.aL*pt.w*pt.w-B.bL*pt.r*pt.r!==B.cL)bad('off-branch '+k+' ('+pt.w+','+pt.r+')');
  // window
  if(pt.w>W||pt.w<-W||pt.r>R||pt.r<-R)bad('outside 10x window '+k+' ('+pt.w+','+pt.r+')');
  // lemma R
  if(((pt.r*pt.r-9n*pt.w*pt.w)%(B.C<0n?-B.C:B.C))!==0n)bad('lemmaR '+k);
  // class recompute
  const sp=pt.r+3n*pt.w, sm=pt.r-3n*pt.w;
  const mv=(sp%(B.C<0n?-B.C:B.C))===0n, fv=(sm%(B.C<0n?-B.C:B.C))===0n;
  const cls=mv&&fv?'both':mv?'main':fv?'flip':'neither';
  if(cls!==pt.cls)bad('class mismatch '+k+' ('+pt.w+','+pt.r+') log='+pt.cls+' recomputed='+cls);
  // beyond flag: outside 1x box
  const beyond=(pt.w>W1||pt.w<-W1||pt.r>R1||pt.r<-R1)?1:0;
  if(beyond!==pt.beyond)bad('beyond mismatch '+k+' ('+pt.w+','+pt.r+')');
  agg[pt.cls]++;if(beyond)agg.beyond++;
  perBranch[k][pt.cls]++;if(beyond)perBranch[k].beyond++;
}
for(const [k,h] of Object.entries(headerCount)){
  const pb=perBranch[k];
  if(!pb){bad('branch with header but no points '+k);continue;}
  if(pb.n!==h.pts||pb.main!==h.main||pb.flip!==h.flip||pb.both!==h.both||pb.neither!==h.neither||pb.beyond!==h.beyond)
    bad('count mismatch '+k+' log(pts='+h.pts+',main='+h.main+',flip='+h.flip+',both='+h.both+',neither='+h.neither+',beyond='+h.beyond+') found(pts='+pb.n+',main='+pb.main+',flip='+pb.flip+',both='+pb.both+',neither='+pb.neither+',beyond='+pb.beyond+')');
}
console.log('totals: main='+agg.main+' flip='+agg.flip+' both='+agg.both+' neither='+agg.neither+' beyond='+agg.beyond);
if(agg.main!==180||agg.flip!==180||agg.both!==48||agg.neither!==4||agg.beyond!==4)bad('aggregate mismatch');
// neither points must be pos(89,17) (±55,±219)
for(const pt of pts){ if(pt.cls==='neither'&&!(pt.sign==='pos'&&pt.p===89n&&pt.q===17n&&(pt.w===55n||pt.w===-55n)&&(pt.r===219n||pt.r===-219n)))bad('unexpected neither point '+keyOf(pt)); }

// ---------- S4: epsilon' and threshold classification ----------
console.log('=== S4: epsilon\' (CF) + threshold classification ===');
function fib(n){let a=0n,b=1n;for(let i=0;i<n;i++){const t=a+b;a=b;b=t;}return a;}
const FIB=fib(2002);
function pellUnit(D,maxSteps){ // fundamental unit of X^2 - D y^2 = 1 via CF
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
const epsInfo={};
const passList=[],openList=[];
for(const c of cand){
  const B=branchOf(c.sign,c.p,c.q);
  const D=B.aL*B.bL, N=B.aL*B.cL, NN=N<0n?-N:N;
  const M1=B.aL*B.aL*W*W, M2=D*R*R, M=M1<M2?M1:M2;
  const u=pellUnit(D,2000);
  let st,info;
  if(u.sq){st='SQ';info='square-delta';}
  else if(!u.period){
    // eps' > FIB*sqrt(D); OPEN if FIB^2*D*NN^2 > M^2
    st=(FIB*FIB*D*NN*NN>M*M)?'OPEN':'UNKNOWN';
    info='period>2000 eps>fib(2002)*sqrtD';
  } else {
    const c1=u.u*NN<=M&&u.v*u.v*NN*NN*D<=(M-u.u*NN)*(M-u.u*NN);
    st=c1?'PASS':'OPEN';
    info='period='+u.period+' epsdigits='+String(u.u).length;
  }
  epsInfo[keyOf(c)]={st,info,u:u.u||null,v:u.v||null,D,NN,M};
  if(st==='PASS')passList.push(keyOf(c));else openList.push(keyOf(c)+' ['+info+']');
}
console.log('PASS='+passList.length+' OPEN='+openList.length);
console.log('PASS list: '+passList.join(' '));
for(const o of openList)console.log('  OPEN '+o);
if(passList.length!==9)bad('PASS != 9');

// ---------- S5: window-representative check + T5 spot check ----------
console.log('=== S5: window-representative + T5 spot checks ===');
// for branches with known eps': walk each census point's orbit into the
// [sqrt(NN)/sqrt(eps'), sqrt(NN)*sqrt(eps')) window and verify max(|alpha|,|alpha_bar|) <= sqrt(NN*eps')
let wrChecked=0, wrSkipped=0, t5Checked=0;
for(const pt of pts){
  const k=keyOf(pt);
  const e=epsInfo[k];
  if(!e||!e.u){wrSkipped++;continue;}
  const B=branchOf(pt.sign,pt.p,pt.q);
  const {u,v,D,NN}=e;
  let X=B.aL*pt.w, r=pt.r;
  // bounds as surds: |alpha|^2 = A + Bc*sqrt(D); window lower^2*eps' = NN i.e. |alpha|^2 < NN/eps' <=> |alpha|^2*eps' < NN
  // |alpha|^2*eps' = (A+Bc*sqrtD)(u+v*sqrtD) = (A*u+Bc*v*D) + (A*v+Bc*u)*sqrtD
  // upper: |alpha|^2 <= NN*eps' = (NN*u) + (NN*v)*sqrtD
  for(let step=0;step<80;step++){
    const A=X*X+D*r*r, Bc=2n*X*r;
    const lo=cmpSurd(A*u+Bc*v*D, A*v+Bc*u, NN, 0n, D);      // |alpha|^2*eps' vs NN: -1 => below window
    const hi=cmpSurd(A, Bc, NN*u, NN*v, D);                  // |alpha|^2 vs NN*eps': 1 => above window
    if(lo>=0&&hi<=0){
      // in window: check max(|alpha|,|alpha_bar|) <= sqrt(NN*eps'):
      // |alpha_bar|^2 = A - Bc*sqrtD <= NN*eps' <=> cmpSurd(A,-Bc,NN*u,NN*v)
      const hibar=cmpSurd(A, -Bc, NN*u, NN*v, D);
      if(hi<=0&&hibar<=0){wrChecked++;}
      else bad('window-rep bound violated '+k+' ('+pt.w+','+pt.r+')');
      break;
    }
    if(hi>0){ // walk down: multiply by eps'^-1 = u - v*sqrtD
      const X2=u*X-v*D*r, r2=-v*X+u*r;
      X=X2;r=r2;
    } else { // walk up
      const X2=u*X+v*D*r, r2=v*X+u*r;
      X=X2;r=r2;
    }
    if(step===79)bad('window walk did not converge '+k);
  }
  // T5 spot check: unit image stays on-branch and class-invariant
  if(e.u){
    const X2=u*X+v*D*r, r2=v*X+u*r; // one more unit step from the ORIGINAL point
    if(X2%(B.aL)!==0n)bad('T5 aL|X violated '+k);
    const w2=X2/B.aL;
    if(B.aL*w2*w2-B.bL*r2*r2!==B.cL)bad('T5 off-branch '+k);
    const sp=r2+3n*w2, sm=r2-3n*w2;
    const mv=(sp%(B.C<0n?-B.C:B.C))===0n, fv=(sm%(B.C<0n?-B.C:B.C))===0n;
    const cls2=mv&&fv?'both':mv?'main':fv?'flip':'neither';
    if(cls2!==pt.cls)bad('T5 class changed '+k+' '+pt.cls+'->'+cls2);
    t5Checked++;
  }
}
console.log('window-rep checked: '+wrChecked+', skipped (no eps\'): '+wrSkipped+', T5 spot checks: '+t5Checked);
if(wrChecked+wrSkipped!==412)bad('window-rep coverage');

// ---------- S6: z-side analysis ----------
console.log('=== S6a: S4-lemma machine check (mixed patterns, 2 reps) ===');
function crtAll(signs,units){
  let M=1n,b=0n;
  for(let i=0;i<units.length;i++){
    const u=units[i],s=((signs[i]%u)+u)%u;
    const g=gcd(M,u),u2=u/g,M2=M/g;
    const inv=(egcd(M2,u2)[1]%u2+u2)%u2;
    const kk=((s-b)/g*inv%u2+u2)%u2;
    b=b+M*kk;M=M/g*u;
  }
  return [((b%M)+M)%M,M];
}
let mixedTotal=0, s4Checked=0, s4Undecided=0, s4Violations=0;
for(const c of cand){
  const B=branchOf(c.sign,c.p,c.q);
  const {units,prod}=effUnitsOf(B.C);
  const Cu=prod;
  const Dpat=4n*B.aL*B.bL*Cu*Cu;
  for(let mask=0;mask<(1<<units.length);mask++){
    const signs=units.map((u,i)=>(mask>>i)&1?3n:-3n);
    const hasP=signs.some(s=>s===3n),hasM=signs.some(s=>s===-3n);
    if(!(hasP&&hasM))continue;
    mixedTotal++;
    const [beta]=crtAll(signs,units);
    for(const rep of [beta,beta+Cu]){
      const A=B.aL-B.bL*rep*rep;
      const f=factor(A);
      if(f===null){s4Undecided++;continue;}
      s4Checked++;
      for(const [l,ex] of f){
        if(l===2n)continue;
        if(ex%2===0)continue;
        // S4 claim: l | Dpat or Jacobi(Dpat|l)=+1
        if(Dpat%l===0n)continue;
        if(jacobi(Dpat%l,l)!==1n){s4Violations++;bad('S4 violation '+keyOf(c)+' rep='+rep+' l='+l);}
      }
    }
  }
}
console.log('mixed patterns: '+mixedTotal+', reps factored: '+s4Checked+', undecided: '+s4Undecided+', S4 violations: '+s4Violations);
if(s4Violations!==0)bad('S4 violations');

console.log('=== S6b: z-class orbit-count bound vs known census orbits ===');
function countPP(D,p,k){ // # z mod p^k with z^2 = D mod p^k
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
let boundOK=0,boundUnfactored=0;
const zTab=[];
for(const c of cand){
  const B=branchOf(c.sign,c.p,c.q);
  const D=B.aL*B.bL, NN=B.aL*B.cL<0n?-(B.aL*B.cL):B.aL*B.cL;
  const facN=factor(NN);
  const mypts=pts.filter(pt=>pt.sign===c.sign&&pt.p===c.p&&pt.q===c.q);
  const classes=new Set();
  for(const pt of mypts){
    const X=B.aL*pt.w,g=gcd(X,pt.r),m=NN/(g*g);
    const Xg=X/g,rg=pt.r/g;
    const inv=(egcd(rg%m,m)[1]%m+m)%m;
    const z=(Xg%m)*inv%m;
    if((z*z-D)%m!==0n)bad('z^2 != D mod m '+keyOf(c));
    classes.add(g.toString()+'|'+z.toString());
  }
  if(facN===null){boundUnfactored++;zTab.push(keyOf(c)+' known='+classes.size+' bound=UNFACTORED');continue;}
  const bound=zBound(D,facN);
  if(BigInt(classes.size)<=bound)boundOK++;
  else bad('known > bound '+keyOf(c));
  zTab.push(keyOf(c)+' pts='+mypts.length+' known='+classes.size+' bound='+bound+' gap='+(bound-BigInt(classes.size)));
}
console.log('bound consistency: '+boundOK+'/95, unfactored: '+boundUnfactored);
for(const t of zTab)console.log('  '+t);

console.log('=== S6c: countPP brute-force cross-check ===');
let bfChecked=0,bfMismatch=0;
for(const c of cand){
  const B=branchOf(c.sign,c.p,c.q);
  const D=B.aL*B.bL, NN=B.aL*B.cL<0n?-(B.aL*B.cL):B.aL*B.cL;
  const facN=factor(NN);
  if(!facN)continue;
  for(const [p,ex] of facN){
    for(let k=1;k<=ex;k++){
      const cnt=countPP(D,p,k);
      const pp=p**BigInt(k);
      if(pp<3000000n){
        let bfc=0n;
        for(let z=0n;z<pp;z++){if((z*z-D)%pp===0n)bfc++;}
        bfChecked++;
        if(bfc!==cnt){bfMismatch++;bad('countPP mismatch '+keyOf(c)+' p='+p+' k='+k+' countPP='+cnt+' bf='+bfc);}
      }
    }
  }
}
console.log('brute-forced prime powers: '+bfChecked+', mismatches: '+bfMismatch);

// ---------- S7: family identities + summary ----------
console.log('=== S7: family pairing identities + summary ===');
function aLOf(k){const m=k.match(/^(pos|neg)\((\d+),(\d+)\)$/);const B=branchOf(m[1],BigInt(m[2]),BigInt(m[3]));return B.aL;}
function pqOf(k){const m=k.match(/^(pos|neg)\((\d+),(\d+)\)$/);const B=branchOf(m[1],BigInt(m[2]),BigInt(m[3]));return B.P;}
const pairs=[
  ['pos(21865,3074)','neg(46804,28013)'],
  ['pos(1018,101)','neg(2137,1220)'],
  ['pos(16690,593)','neg(33973,17876)']
];
for(const [a,b] of pairs){
  const ok=aLOf(a)===pqOf(b);
  console.log('pair '+a+' <-> '+b+': aL('+a+') == pq('+b+') : '+(ok?'OK':'FAIL'));
  if(!ok)bad('pair identity '+a+' '+b);
}
console.log('--- summary ---');
console.log('PASS (global neither-free by threshold): '+passList.join(' '));
console.log('T4\'-inverse counterexamples (effUnits>=2, globally no neither): '+passList.length);
console.log('mixed patterns: '+mixedTotal+'; S4 (z-side) obstruction possible: NO (violations='+s4Violations+', undecided reps='+s4Undecided+')');
console.log('TOTAL_BAD='+BAD);
if(BAD!==0)process.exit(1);