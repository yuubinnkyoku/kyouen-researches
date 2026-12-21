// mod72_infinite_families.js (v2, rigorous): proves each of the 25 mod-72
// support classes contains INFINITELY many n with B(n) >= 1, via six
// explicit quadratic families (paper derivation in K2085 amend 2).
//
// Construction (template equation x^2+y^2+4 = u^2, n = x+y, 1 <= y < x):
//  O-branch (y odd):  pick odd d and residue r with r^2 = -4 (mod d);
//    y = r + d*t (odd), e = (y^2+4)/d (odd), x = (e-d)/2, u = (e+d)/2.
//    Identity x^2+y^2+4 = u^2 holds algebraically ((e-d)^2/4 + y^2 + 4
//    = (e+d)^2/4 because ed = y^2+4).
//  E-odd branch (y = 2z, z even): pick odd d' and r' with r'^2 = -1 (mod d');
//    z = r' + d'*t (even), e' = (z^2+1)/d' (odd), x = e'-d', u = e'+d'.
//    Identity: x^2 + 4z^2 + 4 = u^2 because d'e' = z^2+1.
//  On the valid sublattice (fixed parity of t) each family gives an explicit
//  quadratic n(s); n(s+Q) = n(s) mod 72 with the stated period Q because the
//  difference is LINEAR in s and vanishes mod 72 (checked at 3 consecutive s,
//  which is complete by linearity). Class coverage is then a finite complete
//  check over one period. x > y holds for all s >= s0 (quadratic growth,
//  checked at s0 and monotone beyond).
'use strict';
function isqrt(n){ if(n<0) return -1; let r=Math.floor(Math.sqrt(n)); while(r>0&&r*r>n)r--; while((r+1)*(r+1)<=n)r++; return r; }

// family = { name, branch, s0, Q, n(s), x(s), y(s), u(s) }
const F = [
  { name:'O1  (d=1,  y=2k-1)',            s0:1, Q:72, n:s=>2*s*s+1,               x:s=>2*s*s-2*s+2,   y:s=>2*s-1,   u:s=>2*s*s-2*s+3 },
  { name:'O5  (d=5,  y=10s+1)',           s0:2, Q:36, n:s=>10*s*s+12*s-1,         x:s=>10*s*s+2*s-2,  y:s=>10*s+1,  u:s=>10*s*s+2*s+3 },
  { name:'O13 (d=13, y=26s+3)',           s0:2, Q:36, n:s=>26*s*s+32*s-3,         x:s=>26*s*s+6*s-6,  y:s=>26*s+3,  u:s=>26*s*s+6*s+7 },
  { name:'O17 (d=17, y=34s+25)',          s0:1, Q:36, n:s=>34*s*s+84*s+35,        x:s=>34*s*s+50*s+10,y:s=>34*s+25, u:s=>34*s*s+50*s+27 },
  { name:'E1  (d\'=1, z=2m)',             s0:2, Q:18, n:s=>4*s*s+4*s,             x:s=>4*s*s,         y:s=>4*s,     u:s=>4*s*s+2 },
  { name:'E5  (d\'=5, z=10s+2)',          s0:2, Q:18, n:s=>20*s*s+28*s,           x:s=>20*s*s+8*s-4,  y:s=>20*s+4,  u:s=>20*s*s+8*s+6 },
];
const SUPPORT=[0,1,3,8,9,15,17,19,21,24,27,33,35,37,39,45,48,51,53,55,57,63,64,69,71];

// independent B(n) counter: #{(s,u): n^2+s^2+8=2u^2, 0<s<=n-2, s=n mod 2}
function B(n){ let c=0; for(let s=(n%2===0?2:1); s<=n-2; s+=2){ const w=(n*n+s*s+8)/2; const u=isqrt(w); if(u*u===w) c++; } return c; }

const cover=new Map(); let fails=0;
console.log('# mod72_infinite_families.js v2 -- six explicit quadratic families');
console.log('# support classes (25): '+JSON.stringify(SUPPORT));
for(const f of F){
  // (1) solution identity + box constraints on 200 samples from s0
  for(let s=f.s0; s<f.s0+200; s++){
    const x=f.x(s), y=f.y(s), u=f.u(s), n=f.n(s);
    if(!(x*x+y*y+4===u*u && y>=1 && x>y && n===x+y)){ console.log('FAIL identity '+f.name+' s='+s); fails++; break; }
  }
  // (2) periodicity: n(s+Q)-n(s) is linear in s; check 3 consecutive s (complete by linearity)
  for(let s=f.s0; s<f.s0+3; s++){
    if(((f.n(s+f.Q)-f.n(s))%72+72)%72!==0){ console.log('FAIL period '+f.name+' s='+s); fails++; }
  }
  // (3) validity x>y for all s in [s0, s0+Q+3) (one full period + margin)
  for(let s=f.s0; s<f.s0+f.Q+3; s++){ if(!(f.x(s)>f.y(s))){ console.log('FAIL box '+f.name+' s='+s); fails++; } }
  // (4) class coverage over one full period [s0, s0+Q): finite complete check
  const cls=new Set();
  for(let s=f.s0; s<f.s0+f.Q; s++) cls.add(((f.n(s)%72)+72)%72);
  for(const c of cls){ if(!cover.has(c)) cover.set(c,[]); cover.get(c).push(f.name.trim()); }
  // (5) independent B(n) >= 1 on first 3 members
  const members=[f.n(f.s0), f.n(f.s0+1), f.n(f.s0+2)];
  const bvals=members.map(n=>B(n));
  const ok=bvals.every(b=>b>=1);
  console.log(`${f.name}: s0=${f.s0} Q=${f.Q} classes=${JSON.stringify([...cls].sort((a,b)=>a-b))} members(n,B)=${JSON.stringify(members.map((n,i)=>[n,bvals[i]]))} B>=1:${ok?'PASS':'FAIL'}`);
  if(!ok) fails++;
}
const missing=SUPPORT.filter(c=>!cover.has(c));
const extra=[...cover.keys()].filter(c=>!SUPPORT.includes(c));
console.log('# coverage: '+cover.size+'/25  missing='+JSON.stringify(missing)+'  extra(should be empty)='+JSON.stringify(extra.sort((a,b)=>a-b)));
console.log('# per-class witnesses:');
for(const c of SUPPORT) console.log(`#   ${c} <- ${JSON.stringify(cover.get(c)||[])}`);
console.log(fails===0 && missing.length===0 && extra.length===0 ? 'ALL CHECKS PASS' : 'FAILURES: '+fails);
