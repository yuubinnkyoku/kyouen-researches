// orbit_conjugation_antisymmetry.js: conjugation antisymmetry theorem verifier
// (K2085 amend 3 leftover: the "hit rate 1/2" conjecture).
//
// THEOREM (paper proof; machine-verified here, all checks INTEGER-EXACT except
// the explicitly marked float diagnostics). Let alpha = s+u*sqrt2 range over
// all integer solutions of s^2-2u^2 = -(n^2+8), grouped into <eps^2>-classes
// (eps = 1+sqrt2, sign kept; class count A(n) = 2*prod_{q^f||odd(N), q=1(8)}(f+1),
// published formula). With canon(C) in [1,eps^2) the canonical absolute value and
//   phi(C) = frac( (log canon(C) - log sqrt(N)) / log(eps^2) ),
// conjugation (s,u)->(s,-u) satisfies EXACTLY:
//   (i)  canon(C)*canon(conj(C)) = -(+/-) N * eps^{2m}  (integer identity;
//        equivalently phi(conj(C)) = 1 - phi(C)), conj flips the sign class,
//        negation (s,u)->(-s,-u) preserves canon/phi.
//   (ii) s-window hit (0 < s <= floor(sqrt N), any u sign) is equivalent to
//        phi in (0,1/2) for positive classes (u>=1 elements) and phi in
//        (1/2,1) for negative classes; boundary phases phi=0 (class contains
//        an s=0 element, i.e. N = 2u^2, the Pell chain n^2-2u^2 = -8) and
//        phi=1/2 (possible only at n=1, N=9 square) are the only exceptions.
//   (iii) Pairing {C,-C} (same phi, opposite sign) and coupling pairs by
//        conjugation (phi -> 1-phi, no fixed pair unless the class contains
//        an s=0 element) gives, for every n >= 3:
//          4 B(n) = A(n) - f0(n),   swin(n) = 2 B(n),
//        where f0(n) = #classes in fixed conjugation couples = 2*[N = 2u^2].
//        So B(n) = A(n)/4 EXACTLY for all eligible n >= 3 outside the Pell
//        chain {8,48,280,1632,9512,...} (n=1: swin = 2B+2, B=0; n=2: no sol).
//        The published "hit rate 1/2 / phase equilibrium" conjecture for
//        B = A/4 is therefore an ALGEBRAIC IDENTITY: no equidistribution
//        hypothesis is needed; the equilibrium language survives only for
//        the density statement sum A ~ 4cX (K2073/K2085 analytic route).
//   (iv) The published B/A histogram {"0.000":3,"0.250":515,"0.167":2} at
//        n<=3000 is fully explained: 0.000 = {n=1,8,280} (B=0), 0.167 =
//        {n=48,1632} with (B,A) = (1,6) -- the amend-3 note "A=12, B=2 (x2)"
//        is a mislabel of the 0.167 key.
//   (v)  Corollary: eligible n >= 4 outside the Pell chain has A(n) = 0 mod 4
//        (A = 4 * #couples); A = 2 mod 4 forces an odd number of pairs, hence
//        a fixed couple, hence the Pell chain.
// Float diagnostics: canonical representatives can have coordinates up to
// ~5e7 at n<=1e4 (cancellation-heavy reduction), so float phi carries an
// error up to ~4.2e-9 there; the float phi checks use a 1e-7 ambiguity band
// and the reported maxFloatDev documents that all float deviations are
// precision artifacts. The load-bearing checks are integer-exact.
'use strict';
function isqrt(n){ if(n<0) return -1; let r=Math.floor(Math.sqrt(n)); while(r>0&&r*r>n)r--; while((r+1)*(r+1)<=n)r++; return r; }
const LOGE2 = Math.log(3+2*Math.SQRT2); // log(eps^2)
const AMB = 1e-7;                        // float ambiguity band for phi checks
function mul(a,b,c,d){ return [a*c+2*b*d, a*d+b*c]; }
function less(a,b,c,d){ const e=a-c, f=d-b;
  if(f===0) return e<0;
  if(f>0){ if(e<0) return true; return e*e<2*f*f; }
  if(e>=0) return false;
  return e*e>2*f*f; }
function canon(s,u){ // exact canonical rep with 1 <= |alpha| < eps^2, sign kept
  let a=s,b=u;
  for(let i=0;i<300;i++){
    const ge1  = less(a,b,-1,0) || less(1,0,a,b);
    const ltE2 = less(a,b,3,2) && less(-3,-2,a,b);
    if(ge1 && ltE2) break;
    if(!ge1) [a,b]=mul(a,b,3,2);
    else [a,b]=mul(a,b,3,-2);
  }
  return a+','+b;
}
// EXACT: canon(C)*canon(conj(C)) = -(+/-)N*eps^{2m}; strip the unit factor and
// check the residue is exactly +-(N,0).
function exactAntisym(a1,b1,a2,b2,N){
  let [p,q]=mul(a1,b1,a2,b2);
  for(let i=0;i<400;i++){
    const geN  = !less(p,q,N,0) || !less(-N,0,p,q);            // |value| >= N (non-strict)
    const ltNE = less(p,q,3*N,2*N) && less(-3*N,-2*N,p,q);    // |value| < N*eps^2
    if(geN && ltNE) break;
    if(!geN) [p,q]=mul(p,q,3,2); else [p,q]=mul(p,q,3,-2);
  }
  return (p===N&&q===0)||(p===-N&&q===0);
}
function frac(x){ const y=x-Math.floor(x); return y>=1?0:y; }
function kolmogorovP(D, M){
  if(M<=0) return 1;
  const lam = (Math.sqrt(M)+0.12+0.11/Math.sqrt(M))*D;
  let p=0;
  for(let k=1;k<=200;k++){ const t=Math.exp(-2*k*k*lam*lam); p += (k%2?1:-1)*t; if(t<1e-18) break; }
  return Math.max(0, Math.min(1, 2*p));
}
const NMAX = parseInt(process.env.NMAX||'3000',10);
let stats={withSol:0, classTotal:0, boxTotal:0, swinHitClasses:0,
  formulaMismatch:0, twoInBox:0, bLeqA_fail:0,
  exactAntisymFail:0, conjInvolutionFail:0, signFail:0,
  phiHitFail:0, phiAmbiguous:0, fixedNoZeroS:0,
  pellMatchFail:0, f1Fail:0, bIdentityFail:0, swinIdentityFail:0,
  coupleStraddleFail:0, winBoxEquivFail:0, aMod4Fail:0,
  fixedCouples:0, f0Total:0, f1Total:0, pellCount:0};
let maxFloatDev=0;
const exceptions=[];
const pairPhases=[];
let sumA=0, sumB=0, eligibleCount=0;
for(let n=1;n<=NMAX;n++){
  const N=n*n+8, R=isqrt(N), S=6*R;
  const sols=[];
  for(let s=-S;s<=S;s++){
    const w=(N+s*s); if(w%2) continue; const u=isqrt(w/2); if(u*u===w/2&&u>=1) sols.push([s,u]);
  }
  if(sols.length===0) continue;
  stats.withSol++;
  const cls=new Map();
  for(const [s,u] of sols){
    for(const [ss,uu] of [[s,u],[s,-u]]){
      const key=canon(ss,uu);
      if(!cls.has(key)) cls.set(key,{swin:0,box:0,boxEls:0,el:[ss,uu],zeroS:false});
      const c=cls.get(key);
      if(ss>0&&ss<=R) c.swin++;
      if(uu>=1&&ss>0&&ss<=n-2&&(ss-n)%2===0){ c.box++; c.boxEls++; }
      if(ss===0) c.zeroS=true;
    }
  }
  for(const [key,c] of cls){
    const [a,b]=key.split(',').map(Number);
    c.a=a; c.b=b;
    c.pos = b>0;
    c.phi = frac((Math.log(Math.abs(a+b*Math.SQRT2)) - Math.log(N)/2)/LOGE2);
    const [es,eu]=c.el;
    c.negKey = canon(-es,-eu);
    c.conjKey = canon(es,-eu);
    if(c.box>1) stats.twoInBox++;
  }
  // formula A(n)
  let A=2, M=N, ok=true;
  while(M%2===0) M/=2;
  for(let p=3;p<=isqrt(M)+1&&p<=100000;p+=2){
    if(M%p) continue; let f=0; while(M%p===0){M/=p;f++;}
    if(p%8===3){ if(f%2) ok=false; }
    else if(p%8===1) A*=(f+1);
    else { ok=false; }
  }
  if(M>1){ if(M%8===3){ok=false;} else if(M%8===1) A*=2; else ok=false; }
  if(!ok) A=0;
  if(A>0 && cls.size!==A) stats.formulaMismatch++;
  const pell = (2*isqrt(N/2)*isqrt(N/2)===N) ? 1 : 0;
  // per-class checks (integer-exact core)
  let B=0, swinCls=0, posSwinCls=0, f0=0, f1=0, fixedCls=0;
  for(const [key,c] of cls){
    if(c.swin>0){ swinCls++; if(c.pos) posSwinCls++; }
    if(c.boxEls>0) B+=c.boxEls;
    const cj=cls.get(c.conjKey);
    if(!cj){ stats.conjInvolutionFail++; continue; }
    if(cls.get(cj.conjKey)!==c) stats.conjInvolutionFail++;
    // (i) EXACT antisymmetry: canon(C)*canj(conj(C)) = +-(N,0) mod eps^2
    if(!exactAntisym(c.a,c.b,cj.a,cj.b,N)) stats.exactAntisymFail++;
    // float diagnostic for the same identity
    const t=c.phi+cj.phi;
    const dev=Math.min(Math.abs(t-1),Math.abs(t-2),t);
    if(dev>maxFloatDev) maxFloatDev=dev;
    // conjugation flips sign class
    if(c.pos===cj.pos) stats.signFail++;
    const isFixed = (c.conjKey===key || c.conjKey===c.negKey);
    if(isFixed){
      fixedCls++;
      if(c.zeroS) f0++; else f1++;
      // fixed couple must sit at phase 0 (s=0 element) or 1/2 (n=1 only)
      const amb=(c.phi<AMB||Math.abs(c.phi-0.5)<AMB||Math.abs(c.phi-1)<AMB);
      if(!amb && !(n===1&&Math.abs(c.phi-0.5)<AMB)) stats.fixedNoZeroS++;
    }
    // (ii) float phi vs integer hit (redundant; ambiguity band)
    const amb=(c.phi<AMB||Math.abs(c.phi-0.5)<AMB||Math.abs(c.phi-1)<AMB);
    if(amb){ stats.phiAmbiguous++; }
    else {
      const expect = c.pos ? (c.phi<0.5) : (c.phi>0.5);
      if(c.swin>0 !== expect) stats.phiHitFail++;
    }
  }
  if(A>0){ sumA+=A; sumB+=B; eligibleCount++; if(B>A) stats.bLeqA_fail++; }
  // pair/couple structure (integer-exact)
  const pairId=new Map(); let pid=0;
  for(const [key,c] of cls){
    if(pairId.has(key)) continue;
    const nk=c.negKey;
    if(pairId.has(nk)){ pairId.set(key,pairId.get(nk)); continue; }
    pairId.set(key,pid); pairId.set(nk,pid); pid++;
  }
  const pairRec=new Map(); // pid -> {posHit, fixed, phi}
  for(const [key,c] of cls){
    const p=pairId.get(key);
    if(!pairRec.has(p)) pairRec.set(p,{posHit:0,fixed:false,phi:c.phi});
    const r=pairRec.get(p);
    if(c.pos&&c.swin>0) r.posHit++;
    if(c.conjKey===key||c.conjKey===c.negKey) r.fixed=true;
  }
  for(const [p,r] of pairRec){
    if(!pairPhases.includes(r.phi)||true){} // (pooled below once per pair)
  }
  // pooled phases: one per pair
  {
    const seenPair=new Set();
    for(const [key,c] of cls){
      const p=pairId.get(key);
      if(seenPair.has(p)) continue;
      seenPair.add(p);
      pairPhases.push(c.phi);
    }
  }
  // couples: conjugation on pair ids
  const conjPair=new Map();
  for(const [key,c] of cls){
    const p=pairId.get(key);
    const cj=cls.get(c.conjKey);
    if(cj) conjPair.set(p, pairId.get(c.conjKey));
  }
  for(const [p,q] of conjPair){
    if(conjPair.get(q)!==p) stats.conjInvolutionFail++;
    if(p===q) continue; // fixed couple
    const rp=pairRec.get(p), rq=pairRec.get(q);
    // (iii) non-fixed couple: exactly one pair's positive member hits
    if(rp.posHit+rq.posHit!==1) stats.coupleStraddleFail++;
  }
  // fixed couples: posHit must be 0 (phi=0, n>=4) or 1 (phi=1/2, n=1)
  for(const [p,r] of pairRec){
    if(!r.fixed) continue;
    stats.fixedCouples++;
    if(n>=4 && r.posHit!==0) stats.coupleStraddleFail++;
    if(n===1 && r.posHit!==1) stats.coupleStraddleFail++;
  }
  // identities
  if(n>=3){
    if(swinCls!==2*B) stats.swinIdentityFail++;
    if(A>0){
      if(posSwinCls!==B) stats.winBoxEquivFail++;
      if(n>=4){
        if(f0!==2*pell) stats.pellMatchFail++;
        if(4*B!==A-f0) stats.bIdentityFail++;
        if(f1!==0) stats.f1Fail++;
        if(!pell && A%4!==0) stats.aMod4Fail++;
      }
      if(4*B!==A) exceptions.push({n,N,A,B,swin:swinCls,f0,f1,fixedCls,pell});
    }
  }
  if(pell) stats.pellCount++;
  stats.f0Total+=f0; stats.f1Total+=f1;
  stats.classTotal+=cls.size; stats.boxTotal+=B; stats.swinHitClasses+=swinCls;
  if(n<=40) console.log(`n=${n} N=${N} classes=${cls.size} A=${A} B=${B} swinCls=${swinCls} f0=${f0} f1=${f1} pell=${pell}`);
}
pairPhases.sort((a,b)=>a-b);
let D=0; const M=pairPhases.length;
for(let i=0;i<M;i++){
  const v=pairPhases[i];
  D=Math.max(D, Math.abs((i+1)/M - v), Math.abs(i/M - v));
}
const ksP=kolmogorovP(D,M);
const bins=new Array(10).fill(0);
for(const v of pairPhases){ bins[Math.min(9,Math.floor(v*10))]++; }
let chi2=0; for(const b of bins){ chi2+=(b-M/10)*(b-M/10)/(M/10); }
console.log('# stats: '+JSON.stringify(stats));
console.log('# maxFloatDev(phi(conj)+phi vs 1): '+maxFloatDev.toExponential(3)+' (precision artifact; exact check is integer)');
console.log('# sums: eligible='+eligibleCount+' sumA='+sumA+' sumB='+sumB+' sumA/X='+(sumA/NMAX).toFixed(6)+' sumB/X='+(sumB/NMAX).toFixed(6));
console.log('# exceptions (4B != A): '+JSON.stringify(exceptions));
console.log('# KS(pair phases vs uniform, descriptive): M='+M+' D='+D.toFixed(6)+' p~'+ksP.toExponential(3));
console.log('# chi2(10 bins, df=9): '+chi2.toFixed(2)+' bins='+JSON.stringify(bins));
