// w71.js — per-orbit PSL split determination for k-subsets of P^1(F_q).
// Fast lane w71 (2026-12-02). Core (GF(q), PGL enumeration, K1541/K1542 closed forms)
// is taken verbatim from w70.js (K1542); w71 additions start at the marked section.
// Usage: node w71.js <q> <k1,k2,...> [pslWalkQ]
'use strict';
// w70.js — N_k^PSL(2,q) universal Burnside closed form + G_split universal closed form.
// Fast lane w70, follows w68 (AGL) / w69 (PGL). All checks here are finite machine verifications;
// the universal statements are proved in proof.md.
//  (V1) PGL element census: canonical scaling is unique; |PGL| = q(q^2-1); |PSL| = half (odd q).
//  (V2) element-wise Burnside over PSL == closed form (BigInt), all q in QS, k = 2..8.
//  (V3) element-wise Burnside over PGL == K1541 closed form (independent re-derivation, incl. even q).
//  (V4) independent orbit census (full-element orbit walking, PSL and PGL) for small q.
//  (V5) G_split closed form == N^PSL - N^PGL == censusPSL - censusPGL.
//  (V6) published w69 PSL census values cross-check (parsed from w69 outputs, see w70_w69_cross.txt).

const fs = require('fs');
const OUT = [];
function emit(line){ OUT.push(line); fs.appendFileSync('w71_scratch.txt', line+'\n'); }

// ---------- GF(q) arithmetic ----------
function makeGF(q){
  let p = 2; { let x=q, f=2; while(f*f<=x){ if(x%f===0){ p=f; break; } f++; } if(f*f>x) p=(x===1?2:x); }
  let e=0, s=q; while(s%p===0){s/=p;e++;} if(s!==1) throw new Error('not a prime power: '+q);
  return buildGF(p, e);
}
function buildGF(p, e){
  const P = (a)=>{ const r=a.map(x=>((x%p)+p)%p); while(r.length && r[r.length-1]===0) r.pop(); return r; };
  const pmod=(a,m)=>{ a=P(a.slice()); while(a.length >= m.length){ const dd=a.length-m.length; const c=a[a.length-1]%p; if(!c){a.pop();continue;}
    for(let i=0;i<m.length;i++) a[dd+i]=(a[dd+i]-c*m[i]%p+p)%p; a.pop(); } return P(a); };
  const padd=(a,b)=>{ const r=[]; const n=Math.max(a.length,b.length);
    for(let i=0;i<n;i++) r.push((((a[i]||0)+(b[i]||0))%p)); return r; };
  const psub=(a,b)=>{ const r=[]; const n=Math.max(a.length,b.length);
    for(let i=0;i<n;i++) r.push((((a[i]||0)-(b[i]||0))%p+p)%p); return r; };
  const pmul=(a,b)=>{ if(!a.length||!b.length) return []; const r=new Array(a.length+b.length-1).fill(0);
    for(let i=0;i<a.length;i++)for(let j=0;j<b.length;j++) r[i+j]=(r[i+j]+a[i]*b[j])%p; return r; };
  function invMod(a,m){ a=((a%m)+m)%m; if(a===0) throw new Error('inv0');
    let G0=m, G1=a, X0=0, X1=1;
    while(G1){ const Q=Math.floor(G0/G1); const T=G0-Q*G1; G0=G1; G1=T; const TX=X0-Q*X1; X0=X1; X1=TX; }
    if(G0!==1) throw new Error('not invertible mod '+m);
    return ((X0%m)+m)%m; }
  const pdivmod=(a,b)=>{ a=P(a.slice()); b=P(b.slice()); if(!b.length) throw new Error('div0');
    let q=[], r=a.slice();
    while(r.length>=b.length){ r=P(r); if(r.length<b.length) break; const lead=r[r.length-1]; const inv=invMod(lead,p);
      const dd=r.length-b.length; const c=(lead*inv)%p; const qq=new Array(dd+1).fill(0); qq[dd]=c; q=padd(q,qq);
      r=psub(r, pmul(qq,b)); }
    return [P(q), P(r)]; };
  if(e===1){
    const qq=Math.pow(p,e);
    return { p, e, q: qq, zero:0, one:1,
      add:(a,b)=>(a+b)%p, sub:(a,b)=>((a-b)%p+p)%p, mul:(a,b)=>(a*b)%p,
      inv:(a)=>invMod(a,p), str:(a)=>String(a) };
  }
  let irr=null;
  const totalPolys = Math.pow(p, e);
  for(let mask=0; mask<totalPolys && !irr; mask++){
    const co=[]; let m=mask;
    for(let i=0;i<e;i++){ co.push(m%p); m=Math.floor(m/p); }
    if(co[0]===0) continue;
    const poly=co.slice(); poly.push(1);
    let ok=true;
    const maxd=Math.floor(e/2);
    for(let d=1; d<=maxd && ok; d++){
      const nd=Math.pow(p,d+1);
      for(let mm=0; mm<nd; mm++){
        let mm2=mm; const dv=[]; for(let i=0;i<=d;i++){ dv.push(mm2%p); mm2=Math.floor(mm2/p); }
        if(dv[d]===0) continue;
        const [,r]=pdivmod(poly,dv);
        if(r.length===0){ ok=false; break; }
      }
    }
    if(ok) irr=poly;
  }
  if(!irr) throw new Error('no irreducible found p='+p+' e='+e);
  const toInt=(a)=>{ let v=0,m=1; for(let i=0;i<e;i++){ v += (a[i]||0)*m; m*=p; } return v; };
  const toArr=(x)=>{ const a=[]; for(let i=0;i<e;i++){ a.push(x%p); x=Math.floor(x/p); } return a; };
  return { p, e, q: Math.pow(p,e), zero:0, one:1,
    add:(a,b)=>toInt(padd(toArr(a),toArr(b))),
    sub:(a,b)=>toInt(psub(toArr(a),toArr(b))),
    mul:(a,b)=>toInt(pmod(pmul(toArr(a),toArr(b)), irr)),
    inv:(a)=>{ // poly extended Euclid; inverse = s0 * r0[0]^{-1}
      let [s0,s1]=[[0],[1]],[r0,r1]=[P(irr.slice()),P(toArr(a))];
      while(r1.length){ const [qq,rr]=pdivmod(r0,r1); [r0,r1]=[r1,rr]; [s0,s1]=[s1, psub(s0, pmul(qq,s1))]; }
      const c=r0[0]; const ic=invMod(c,p);
      return toInt(P(s0.map(x=>x*ic%p)));
    },
    str:(a)=>toArr(a).slice().reverse().join(''),
  };
}

// ---------- square test ----------
function makeSquareTest(F){
  if(F.p===2) return (a)=>true;
  const half=(F.q-1)/2;
  return (a)=>{ if(a===0) return true; let r=1,b=a,exp=half;
    while(exp){ if(exp&1) r=F.mul(r,b); b=F.mul(b,b); exp>>=1; }
    return r===1; };
}

// ---------- PGL(2,q) enumeration ----------
function enumeratePGL(F){
  const q=F.q, N=q+1;
  const els=[]; const sq = makeSquareTest(F);
  const seen=new Set(); const reps=[];
  for(let a=0;a<q;a++)for(let b=0;b<q;b++)for(let c=0;c<q;c++)for(let d=0;d<q;d++){
    const det=F.sub(F.mul(a,d),F.mul(b,c)); if(det===0) continue;
    const arr=[a,b,c,d];
    let k=0; while(arr[k]===0) k++;
    const inv=F.inv(arr[k]);
    const v0=F.mul(a,inv),v1=F.mul(b,inv),v2=F.mul(c,inv),v3=F.mul(d,inv);
    const key=v0+','+v1+','+v2+','+v3;
    if(!seen.has(key)){ seen.add(key); reps.push({v:[v0,v1,v2,v3], det:F.mul(det, F.mul(inv,inv))}); }
  }
  if(reps.length !== q*(q*q-1)) throw new Error('PGL size mismatch q='+q+' got '+reps.length);
  for(const {v,det} of reps){
    const [a,b,c,d]=v;
    const perm=new Int32Array(N);
    for(let x=0;x<q;x++){
      const den=F.add(F.mul(c,x),d);
      const num=F.add(F.mul(a,x),b);
      if(den===0) perm[x]=q; else perm[x]=F.mul(num,F.inv(den));
    }
    perm[q] = (c===0) ? q : F.mul(a,F.inv(c));
    // sanity: permutation
    const chk=new Uint8Array(N); let bad=false;
    for(let i=0;i<N;i++){ if(chk[perm[i]]) bad=true; chk[perm[i]]=1; }
    if(bad) throw new Error('not a permutation q='+q);
    els.push({perm, inPSL: F.p===2 ? true : sq(det)});
  }
  const nPSL = els.filter(e=>e.inPSL).length;
  const expectPSL = (F.p===2)? q*(q*q-1) : q*(q*q-1)/2;
  if(nPSL!==expectPSL) throw new Error('PSL size mismatch q='+q+' got '+nPSL+' expect '+expectPSL);
  return {els, q, N};
}

// ---------- cycle structure ----------
function cycleType(perm){
  const N=perm.length, done=new Uint8Array(N), counts={};
  for(let i=0;i<N;i++){
    if(done[i]) continue; let len=0,j=i;
    while(!done[j]){done[j]=1; j=perm[j]; len++;}
    counts[len]=(counts[len]||0)+1;
  }
  return counts;
}
function fixedSubsetCounts(ct, kmax){
  let dp = new Array(kmax+1).fill(0n); dp[0]=1n;
  for(const lenS in ct){ const len=+lenS, cnt=ct[lenS];
    const ndp = dp.slice();
    for(let k=0;k<=kmax;k++){
      if(dp[k]===0n) continue;
      let binom=1n;
      for(let m=1;m<=cnt && k+m*len<=kmax;m++){
        binom = binom * BigInt(cnt-m+1) / BigInt(m);
        ndp[k+m*len] += dp[k]*binom;
      }
    }
    dp=ndp;
  }
  return dp;
}

function binomBig(n,k){ if(k<0||k>n) return 0n; k=Math.min(k,n-k); let r=1n;
  for(let i=0;i<k;i++) r = r*BigInt(n-i)/BigInt(i+1); return r; }
function totient(n){ let r=n; for(let d=2; d*d<=n; d++){ if(n%d===0){ while(n%d===0)n/=d; r-=r/d; } } if(n>1) r-=r/n; return r; }

// ---------- closed forms ----------
// K1541 PGL closed form (universal, all q, all k)
function NkPGL(q, p, k){
  const B=binomBig;
  const odd = p!==2;
  let num = B(q+1,k);
  let f_unip=0n; for(let i=0;i<=1;i++){ if((k-i)%p===0 && k-i>=0) f_unip+=B(1,i)*B(Math.floor(q/p), Math.floor((k-i)/p)); }
  num += BigInt(q*q-1)*f_unip;
  for(let d=3; d<=q-1; d++){ if((q-1)%d!==0) continue;
    const phi=totient(d);
    let f=0n; for(let i=0;i<=2;i++){ if((k-i)%d===0 && k-i>=0) f+=B(2,i)*B((q-1)/d,Math.floor((k-i)/d)); }
    num += BigInt(q)*BigInt(q+1)*BigInt(phi)/2n * f;
  }
  if(odd){ let f=0n; for(let i=0;i<=2;i++){ if((k-i)%2===0 && k-i>=0) f+=B(2,i)*B((q-1)/2,Math.floor((k-i)/2)); }
    num += BigInt(q)*BigInt(q+1)/2n * f; }
  for(let d=3; d<=q+1; d++){ if((q+1)%d!==0) continue;
    const phi=totient(d);
    const f = (k%d===0 && k<=q+1)? B((q+1)/d, k/d) : 0n;
    num += BigInt(q)*BigInt(q-1)*BigInt(phi)/2n * f;
  }
  if(odd){ const f = (k%2===0 && k<=q+1)? B((q+1)/2, k/2):0n;
    num += BigInt(q)*BigInt(q-1)/2n * f; }
  return num / BigInt(q*(q*q-1));
}
// NEW (w70): PSL closed form, odd q. Even q: PSL = PGL.
function NkPSL(q, p, k){
  const B=binomBig;
  if(p===2) return NkPGL(q,p,k);
  const qm1h=(q-1)/2, qp1h=(q+1)/2;
  let num = B(q+1,k);
  let f_unip=0n; for(let i=0;i<=1;i++){ if((k-i)%p===0 && k-i>=0) f_unip+=B(1,i)*B(Math.floor(q/p), Math.floor((k-i)/p)); }
  num += BigInt(q*q-1)*f_unip;
  for(let d=3; d<=qm1h; d++){ if(qm1h%d!==0) continue;
    const phi=totient(d);
    let f=0n; for(let i=0;i<=2;i++){ if((k-i)%d===0 && k-i>=0) f+=B(2,i)*B((q-1)/d,Math.floor((k-i)/d)); }
    num += BigInt(q)*BigInt(q+1)*BigInt(phi)/2n * f;
  }
  if(q%4===1){ let f=0n; for(let i=0;i<=2;i++){ if((k-i)%2===0 && k-i>=0) f+=B(2,i)*B((q-1)/2,Math.floor((k-i)/2)); }
    num += BigInt(q)*BigInt(q+1)/2n * f; }
  for(let d=3; d<=qp1h; d++){ if(qp1h%d!==0) continue;
    const phi=totient(d);
    const f = (k%d===0 && k<=q+1)? B((q+1)/d, k/d) : 0n;
    num += BigInt(q)*BigInt(q-1)*BigInt(phi)/2n * f;
  }
  if(q%4===3){ const f = (k%2===0 && k<=q+1)? B((q+1)/2, k/2):0n;
    num += BigInt(q)*BigInt(q-1)/2n * f; }
  return num / BigInt(q*(q*q-1)/2);
}
// NEW (w70): G_split universal closed form (number of PGL k-subset orbits splitting in PSL).
function GsplitCF(q,p,k){
  if(p===2) return 0n;
  const B=binomBig;
  const F2=()=>{ let f=0n; for(let i=0;i<=2;i++){ if((k-i)%2===0 && k-i>=0) f+=B(2,i)*B((q-1)/2,Math.floor((k-i)/2)); } return f; };
  const FN2=()=> (k%2===0 && k<=q+1)? B((q+1)/2, k/2):0n;
  const fsd=(d)=>{ let f=0n; for(let i=0;i<=2;i++){ if((k-i)%d===0 && k-i>=0) f+=B(2,i)*B((q-1)/d,Math.floor((k-i)/d)); } return f; };
  const fnd=(d)=> (k%d===0 && k<=q+1)? B((q+1)/d, k/d):0n;
  let f_unip=0n; for(let i=0;i<=1;i++){ if((k-i)%p===0 && k-i>=0) f_unip+=B(1,i)*B(Math.floor(q/p), Math.floor((k-i)/p)); }
  let num = B(q+1,k) + BigInt(q*q-1)*f_unip;
  let ssum=0n;
  for(let d=3; d<=(q-1)/2; d++) if(((q-1)/2)%d===0) ssum += BigInt(totient(d))*fsd(d);
  for(let d=3; d<=q-1; d++) if((q-1)%d===0 && ((q-1)/2)%d!==0) ssum -= BigInt(totient(d))*fsd(d);
  ssum += (q%4===1? 1n : -1n)*F2();
  num += BigInt(q)*BigInt(q+1)/2n * ssum;
  let nsum=0n;
  for(let d=3; d<=(q+1)/2; d++) if(((q+1)/2)%d===0) nsum += BigInt(totient(d))*fnd(d);
  for(let d=3; d<=q+1; d++) if((q+1)%d===0 && ((q+1)/2)%d!==0) nsum -= BigInt(totient(d))*fnd(d);
  nsum += (q%4===3? 1n : -1n)*FN2();
  num += BigInt(q)*BigInt(q-1)/2n * nsum;
  return num / BigInt(q*(q*q-1));
}

// ---------- element-wise Burnside ----------
function elementBurnside(G, pslOnly, kmax){
  const acc=new Array(kmax+1).fill(0n); let count=0;
  for(const el of G.els){
    if(pslOnly && !el.inPSL) continue;
    count++;
    const fs=fixedSubsetCounts(cycleType(el.perm), kmax);
    for(let k=0;k<=kmax;k++) acc[k]+=fs[k];
  }
  return {acc, count};
}

// ---------- orbit census ----------
function orbitCensus(G, pslOnly, k, q){
  const N=q+1;
  const subsets=[]; const maskToIdx=new Map();
  { let idx=0; const chosen=[];
    (function rec(start, need){
      if(need===0){ const key=chosen.slice().reduce((a,b)=>a|(1<<b),0); subsets.push(key); maskToIdx.set(key, idx++); return; }
      for(let x=start; x<N-need+1; x++){ chosen.push(x); rec(x+1, need-1); chosen.pop(); }
    })(0,k);
  }
  const used=new Uint8Array(subsets.length);
  const els = pslOnly ? G.els.filter(e=>e.inPSL) : G.els;
  let orbits=0; const stack=[];
  for(let i=0;i<subsets.length;i++){
    if(used[i]) continue;
    orbits++; stack.push(subsets[i]); used[i]=1;
    while(stack.length){
      const s=stack.pop();
      const pts=[]; for(let x=0;x<N;x++) if(s>>x & 1) pts.push(x);
      for(const el of els){
        let t=0; for(const x of pts) t |= 1<<el.perm[x];
        const j=maskToIdx.get(t);
        if(!used[j]){ used[j]=1; stack.push(t); }
      }
    }
  }
  return orbits;
}

const OUTLINES = [];
function emit(line){ OUTLINES.push(line); }

// ================= fast field tables =================
function buildFast(F){
  const q = F.q;
  const mulT = new Int32Array(q*q), addT = new Int32Array(q*q), subT = new Int32Array(q*q);
  for(let a=0;a<q;a++)for(let b=0;b<q;b++){ mulT[a*q+b]=F.mul(a,b); addT[a*q+b]=F.add(a,b); subT[a*q+b]=F.sub(a,b); }
  const inv = new Int32Array(q); inv[0] = -1;
  for(let x=1;x<q;x++) inv[x] = F.inv(x);
  return {q,
    add:(a,b)=>addT[a*q+b],
    sub:(a,b)=>subT[a*q+b],
    mul:(a,b)=>mulT[a*q+b],
    inv };
}

// ================= canonical form =================
// points: 0..q-1 finite, q = infinity.
// canonKey: min over all ordered triples (x,y,z) of the subset of the packed
// sorted images of the remaining k-3 points under the unique Mobius map
// sending x -> inf, y -> 0, z -> 1.
function canonKey(pts, k, T){
  const q = T.q, INF = q;
  let best = Infinity;
  for(let xi=0; xi<k; xi++){
    const X = pts[xi];
    for(let yi=0; yi<k; yi++){
      if(yi===xi) continue;
      const Y = pts[yi];
      for(let zi=0; zi<k; zi++){
        if(zi===xi || zi===yi) continue;
        const Z = pts[zi];
        // s = (Z-X)/(Z-Y) with inf conventions; at most one of X,Y,Z is INF.
        let s;
        if(Z===INF){ s = 1; }
        else if(X===INF){ s = T.inv[T.sub(Z,Y)]; }
        else if(Y===INF){ s = T.sub(Z,X); }
        else { s = T.mul(T.sub(Z,X), T.inv[T.sub(Z,Y)]); }
        const imgs = [];
        for(let ti=0; ti<k; ti++){
          if(ti===xi||ti===yi||ti===zi) continue;
          const t = pts[ti];
          let img;
          if(t===INF){
            img = (X===INF) ? INF : s;
          } else {
            let num, den;
            if(Y===INF){ num = 1; } else { num = T.sub(t,Y); }
            if(X===INF){ den = 1; } else { den = T.sub(t,X); }
            img = T.mul(s, T.mul(num, T.inv[den]));  // den != 0 since t != X
          }
          imgs.push(img);
        }
        imgs.sort((a,b)=>a-b);
        let key = 0, m = 1;
        for(let i=0;i<imgs.length;i++){ key += imgs[i]*m; m *= 64; }
        if(key < best) best = key;
      }
    }
  }
  return best;
}

function forEachCombo(N, k, cb){
  const c = new Array(k);
  (function rec(start, depth){
    if(depth===k){ cb(c); return; }
    for(let x=start; x<N-k+1+depth; x++){ c[depth]=x; rec(x+1, depth+1); }
  })(0,0);
}

// ================= PSL generator closure (independent membership) =================
// closure of SL(2,q) generators as permutations; for GF(p^e), e>1, the two
// standard generators live in the prime subfield, so a translation by a
// primitive element is added (det 1). Avoids det-square flags entirely.
function pslClosure(F){
  const q = F.q, INF = q, N = q+1;
  function permOf(a,b,c,d){
    const perm = new Int32Array(N);
    for(let x=0;x<q;x++){
      const den = F.add(F.mul(c,x),d);
      const num = F.add(F.mul(a,x),b);
      perm[x] = (den===0)? INF : F.mul(num, F.inv(den));
    }
    perm[INF] = (c===0)? INF : F.mul(a, F.inv(c));
    return perm;
  }
  const gens = [ permOf(1,1,0,1), permOf(0,1,F.sub(0,1),0) ];
  if(F.e > 1){
    let prim = 1;
    for(let x=2;x<q;x++){
      let o=1, cur=x;
      while(cur !== 1){ cur = F.mul(cur,x); o++; if(o>q-1) break; }
      if(o === q-1){ prim = x; break; }
    }
    gens.push(permOf(1, prim, 0, 1));
  }
  const keyOf = (p)=>Array.from(p).join(',');
  const idPerm = new Int32Array(N); for(let i=0;i<N;i++) idPerm[i]=i;
  const seen = new Set([keyOf(idPerm)]);
  const stack = gens.slice();
  for(const g of gens) seen.add(keyOf(g));
  function apply(g, p){ const r=new Int32Array(N); for(let i=0;i<N;i++) r[i]=g[p[i]]; return r; }
  while(stack.length){
    const p = stack.pop();
    for(const g of gens){
      const r1 = apply(g,p), r2 = apply(p,g);
      for(const r of [r1,r2]){
        const kk = keyOf(r);
        if(!seen.has(kk)){ seen.add(kk); stack.push(r); }
      }
    }
  }
  return seen.size;
}

function lcm(a,b){ return a/gcd(a,b)*b; }
function gcd(a,b){ while(b){ const t=a%b; a=b; b=t; } return a; }

// ================= per-q,k analysis =================
function analyze(F, G, k, opts){
  const q = F.q, N = q+1;
  const T = buildFast(F);
  const pglSize = G.els.length;
  const pslEls = G.els.filter(e=>e.inPSL);

  // --- orbit decomposition by canonical form ---
  const buckets = new Map();
  forEachCombo(N, k, (pts)=>{
    const key = canonKey(pts, k, T);
    let b = buckets.get(key);
    if(!b){ b = {count:0, rep: pts.slice()}; buckets.set(key, b); }
    b.count++;
  });
  const nPGL = buckets.size;

  // --- per-orbit stabilizer scan + element-level universal laws ---
  let nsplit = 0;
  const rows = [];
  let check_orbitStab = true, check_hom = true, check_odd = true, check_inv = true, check_type = true;
  for(const [key, b] of buckets){
    const rep = b.rep;
    // w72 fix: 32-bit masks (1<<x) break for N=q+1>32 (q>=32); use a flag array instead.
    const inRep = new Uint8Array(N); for(let i=0;i<k;i++) inRep[rep[i]]=1;
    const stab = [];
    for(const el of G.els){
      let ok = true;
      for(let i=0;i<k;i++){ if(!inRep[el.perm[rep[i]]]){ ok=false; break; } }
      if(ok) stab.push(el);
    }
    if(b.count * stab.length !== pglSize){ check_orbitStab = false; rows.push('ORBITSTAB FAIL q='+q+' k='+k+' key='+key); }
    const stabPSL = stab.filter(e=>e.inPSL).length;
    if(!(stabPSL===stab.length || stabPSL*2===stab.length)){ check_hom = false; }
    for(const e of stab){
      const ct = cycleType(e.perm);
      let ord = 1; for(const L in ct){ ord = lcm(ord, +L); }
      if(ord%2===1 && !e.inPSL){ check_odd = false; }
      if(F.p!==2){
        const fp = (+ct['1']||0);
        if(ord===2){
          const expectPSL = (fp===2) ? (q%4===1) : (q%4===3);
          if(e.inPSL !== expectPSL){ check_inv = false; }
        }
        if(ord>2){
          const splitType = fp===2;
          const expectPSL = (ord%2===1) || (splitType ? ((q-1)%(2*ord)===0) : ((q+1)%(2*ord)===0));
          if(e.inPSL !== expectPSL){ check_type = false; rows.push('TYPELAW FAIL q='+q+' k='+k+' ord='+ord+' fp='+fp+' inPSL='+e.inPSL+' expect='+expectPSL); }
        }
      }
    }
    const split = F.p!==2 && stab.every(e=>e.inPSL);
    if(split) nsplit++;
    if(stab.length>1 || nPGL<=40){
      const orders = stab.map(e=>{ const ct=cycleType(e.perm); let o=1; for(const L in ct) o=lcm(o,+L); return o; });
      const ordersHist = {};
      for(const o of orders) ordersHist[o]=(ordersHist[o]||0)+1;
      const fpHist = {};
      for(const e of stab){ if(F.p===2) continue; const ct=cycleType(e.perm); const fp=+ct['1']||0; fpHist[fp]=(fpHist[fp]||0)+1; }
      rows.push('orbit stab='+stab.length+' stabPSL='+stabPSL+' split='+(split?1:0)+' count='+b.count+' orders='+JSON.stringify(ordersHist)+' fp='+JSON.stringify(fpHist)+' rep='+JSON.stringify(rep));
    }
  }

  // --- closed forms ---
  const cfPGL = NkPGL(q, F.p, k);
  const cfPSL = NkPSL(q, F.p, k);
  const cfGsplit = GsplitCF(q, F.p, k);
  const okCounts = (BigInt(nPGL)===cfPGL);
  const okPSL = (BigInt(nPGL + nsplit)===cfPSL) && (BigInt(nsplit)===cfGsplit);

  // --- independent per-orbit PSL BFS walk (small q) ---
  let walkOK = null;
  if(opts.pslWalk && F.p!==2){
    walkOK = true;
    for(const [key, b] of buckets){
      const rep = b.rep, repMask = rep.reduce((a,x)=>a|(1<<x),0);
      let splitB = true;
      for(const el of G.els){
        let ok=true;
        for(let i=0;i<k;i++){ if(!((repMask>>el.perm[rep[i]])&1)){ ok=false; break; } }
        if(ok && !el.inPSL){ splitB=false; break; }
      }
      const seen = new Set([repMask]);
      const stack=[repMask];
      while(stack.length){
        const s = stack.pop();
        for(const e of pslEls){
          let t=0; for(let x=0;x<N;x++) if((s>>x)&1) t |= 1<<e.perm[x];
          if(!seen.has(t)){ seen.add(t); stack.push(t); }
        }
      }
      const expect = splitB ? b.count/2 : b.count;
      if(seen.size !== expect){ walkOK=false; emit('   PSLWALK FAIL q='+q+' k='+k+' reached='+seen.size+' expect='+expect+' count='+b.count+' split='+splitB); }
    }
    emit('   PSLWALK per-orbit (PSL-only BFS, reached == count or count/2): '+(walkOK?'ALL OK':'!!FAIL!!'));
  }

  let verdict0 = (okCounts && okPSL && check_orbitStab && check_hom && check_odd && check_inv && check_type);
  if(walkOK!==null) verdict0 = verdict0 && walkOK;
  const verdict = verdict0 ? 'ALL OK' : '!!FAIL!!';
  emit('q='+q+' p='+F.p+' k='+k+' |PGL|='+pglSize+' |PSL|='+pslEls.length+' orbitsPGL='+nPGL+' cfPGL='+cfPGL+' nsplit='+nsplit+' orbitsPSL='+(nPGL+nsplit)+' cfPSL='+cfPSL+' cfGsplit='+cfGsplit+' '+(okCounts&&okPSL?'COUNTS OK':'COUNTS FAIL')+' orbitstab='+(check_orbitStab?'OK':'FAIL')+' hom='+(check_hom?'OK':'FAIL')+' oddlaw='+(check_odd?'OK':'FAIL')+' involaw='+(check_inv?'OK':'FAIL')+' typelaw='+(check_type?'OK':'FAIL')+' => '+verdict);
  for(const r of rows) emit('   '+r);
  return {nPGL, nsplit, verdict};
}

// ================= main =================
// usage: node w71.js <q> <k1,k2,...> [pslWalkQ=17]
function main71(){
  const args = process.argv.slice(2);
  const q = +args[0];
  const ks = args[1].split(',').map(Number);
  const pslWalkQ = args[2] ? +args[2] : 17;
  const t0 = Date.now();
  const F = makeGF(q);
  const G = enumeratePGL(F);
  if(F.p !== 2 && q <= 41){
    const closureSize = pslClosure(F);
    const expected = q*(q*q-1)/2;
    emit('q='+q+' PSL generator-closure size='+closureSize+' expected='+expected+' '+(closureSize===expected?'OK':'FAIL'));
  }
  for(const k of ks){
    analyze(F, G, k, {pslWalk: q<=pslWalkQ && k<=6});
  }
  emit('elapsed_ms='+(Date.now()-t0));
  console.log(OUTLINES.join('\n'));
}
main71();
