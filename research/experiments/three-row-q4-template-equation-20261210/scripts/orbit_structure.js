// orbit_structure.js: unit-orbit structure of B(n) (K2085 next task 1).
// Solutions of s^2-2u^2 = -(n^2+8) form unit orbits under <eps^2>, eps=1+sqrt2.
// BOX elements (0 < s <= n-2, u >= 1) all lie in the alpha-window
// (sqrt N, (1+sqrt2) sqrt N] of ratio 1+sqrt2 < eps^2 = (1+sqrt2)^2,
// hence each <eps^2>-orbit contributes AT MOST ONE box element (theorem).
// This script: (1) enumerates all solutions with |s| <= 6 sqrt N,
// (2) groups them into <eps^2>-classes via exact canonical reduction,
// (3) verifies <=1 box hit per class, (4) measures s-window hit rates,
// (5) fits the class-count formula A(n) = 2 * prod_{q^f || N_odd, q split} (f+1)
//     (2-adic: v2(N) in {0,3} only; n odd -> a=0, n=4m -> a=3, both give
//      the same formula), and (6) tests B(n) <= A(n) and box/s-window stats.
'use strict';
function isqrt(n){ if(n<0) return -1; let r=Math.floor(Math.sqrt(n)); while(r>0&&r*r>n)r--; while((r+1)*(r+1)<=n)r++; return r; }
const LOGE2 = Math.log(3+2*Math.SQRT2); // log(eps^2)
function mul(a,b,c,d){ return [a*c+2*b*d, a*d+b*c]; } // (a+b rt2)(c+d rt2)
// exact compare a+b*rt2 < c+d*rt2 (any integer signs)
function less(a,b,c,d){ const e=a-c, f=d-b; // e < f*rt2 ?
  if(f===0) return e<0;
  if(f>0){ if(e<0) return true; return e*e<2*f*f; }   // e>=0: e<f rt2 iff e^2<2f^2
  if(e>=0) return false;                              // f<0: f rt2<0<=e
  return e*e>2*f*f; }                                 // e<0: e<f rt2 iff e^2>2f^2
function canon(s,u){ // exact canonical rep with 1 <= |alpha| < eps^2, sign kept
  let a=s,b=u;
  for(let i=0;i<300;i++){
    const ge1  = less(a,b,-1,0) || less(1,0,a,b);  // |alpha| >= 1 (sign-aware!)
    const ltE2 = less(a,b,3,2) && less(-3,-2,a,b);  // |alpha| < eps^2
    if(ge1 && ltE2) break;
    if(!ge1) [a,b]=mul(a,b,3,2);   // |alpha| < 1: multiply by eps^2
    else [a,b]=mul(a,b,3,-2);      // |alpha| >= eps^2: multiply by eps^{-2}
  }
  return a+','+b;
}
const NMAX = parseInt(process.env.NMAX||'1000',10);
let stats={n:0, withSol:0, boxTotal:0, classTotal:0, boxHitClasses:0, swinHitClasses:0, formulaMismatch:0, twoInBox:0, bLeqA_fail:0};
const hist={}; // B vs A/2 relation samples
for(let n=1;n<=NMAX;n++){
  const N=n*n+8, R=isqrt(N), S=6*R;
  const sols=[]; // [s,u] with u>=1, |s|<=S  (u>=1 only; u<0 classes are mirrors)
  for(let s=-S;s<=S;s++){
    const w=(N+s*s); if(w%2) continue; const u=isqrt(w/2); if(u*u===w/2&&u>=1) sols.push([s,u]);
  }
  if(sols.length===0) continue;
  stats.withSol++;
  // group by canonical class of alpha=s+u rt2 (u>=1 branch) AND alpha=s-u rt2 (u<=0 branch = conjugates)
  const cls=new Map(); // key -> {box:0, swin:0}
  for(const [s,u] of sols){
    for(const [ss,uu] of [[s,u],[s,-u]]){ // both signs of u are separate classes' elements
      const key=canon(ss,uu);
      if(!cls.has(key)) cls.set(key,{box:0,swin:0,el:[]});
      const c=cls.get(key); c.el.push([ss,uu]);
      if(uu>=1&&s>0&&s<=n-2&&(s-n)%2===0) c.box++;
      if(s>0&&s<=R) c.swin++;
    }
  }
  let boxHits=0, boxClasses=0, swinClasses=0;
  for(const c of cls.values()){ if(c.box>0){boxClasses++; boxHits+=c.box;} if(c.box>1) stats.twoInBox++; if(c.swin>0) swinClasses++; }
  stats.boxTotal+=boxHits; stats.classTotal+=cls.size; stats.boxHitClasses+=boxClasses; stats.swinHitClasses+=swinClasses;
  // formula: A(n) = 2*prod(f+1) over split primes of N (q=1,7 mod 8); 0 if inert odd
  let A=2, M=N, ok=true;
  while(M%2===0) M/=2; // 2-part contributes no split factor (v2 in {0,3} when eligible)
  for(let p=3;p<=isqrt(M)+1&&p<=100000;p+=2){
    if(M%p) continue; let f=0; while(M%p===0){M/=p;f++;}
    if(p%8===3){ if(f%2) ok=false; }        // inert: even power required
    else if(p%8===1) A*=(f+1);              // split
    else { ok=false; }                      // 5,7 mod 8: impossible (sanity)
  }
  if(M>1){ if(M%8===3){ok=false;} else if(M%8===1) A*=2; else ok=false; }
  if(!ok) A=0;
  const Bn=boxHits;
  if(A>0){ if(Bn>A) stats.bLeqA_fail++; const r=(Bn/A).toFixed(3); hist[r]=(hist[r]||0)+1; }
  // class count check: #classes (u>=1 and u<=0 branches) should equal 2*A? (u-sign x ...)
  if(A>0 && cls.size!==A) stats.formulaMismatch++;
  if(n<=40||n%100===0) console.log(`n=${n} N=${N} sols=${sols.length} classes=${cls.size} A=${A} B=${Bn} boxCls=${boxClasses} swinCls=${swinClasses}`);
}
console.log('# stats: '+JSON.stringify(stats));
console.log('# B/A histogram: '+JSON.stringify(hist));
