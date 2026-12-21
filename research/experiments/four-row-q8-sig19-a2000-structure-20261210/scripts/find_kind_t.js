// Determine (kind, ipos, t) for the found match of slope (A,B,case) by re-scanning.
'use strict';
function isqrt(n){const r=Math.floor(Math.sqrt(n));while((r+1)*(r+1)<=n)r++;while(r*r>n)r--;return r;}
const A=1985,B=252,c=3;
const g=1, P=A*A-B*B, Q=(A*A-9*B*B)/(g*g);
const N = c===2 ? 8*Q : -8*P;
const K = c===2 ? Q : P;
const Dt = 81*P*Q;
const a0 = isqrt(Dt);
const VSET = new Map();
const lamMax = isqrt(Math.abs(N));
for (let lam=1; lam<=lamMax; lam++) if (N%(lam*lam)===0) VSET.set(N/(lam*lam), lam);
const m1=a0, d1=Dt-a0*a0, a1=Math.floor((a0+m1)/d1);
let m=m1,d=d1,a=a1,dprev=d1;
let p_im2=1%K, p_im1=a0%K, sign=-1, i=1, steps=0;
let answer=null;
function tryCand(v,pc,kind,t){
  const lam=VSET.get(v);
  if(lam===undefined) return false;
  if((lam*pc)%K===0){answer={kind,ipos:i,t,lam,v,pc};return true;}
  return false;
}
while(!answer){
  if(tryCand(sign*d, p_im1, 'conv', 0)) break;
  if(a>1){
    if(i===1){
      for(const [v,lam] of VSET){
        const disc=a0*a0-d1*(v-1);
        if(disc<0)continue;
        const s=isqrt(disc);
        if(s*s!==disc)continue;
        for(const sgn of [1,-1]){
          const num=a0+sgn*s;
          if(num%d1!==0)continue;
          const t=num/d1;
          if(t>=1&&t<=a-1){ if(tryCand(v,(1+t*a0)%K,'semiconv',t)) break; }
        }
        if(answer)break;
      }
    } else {
      const base=-dprev, dd=d, mm=m;
      for(let t=1;t<=Math.min(a-1,4096);t++){
        if(tryCand(sign*(t*t*dd-2*t*mm+base),(p_im2+t*p_im1)%K,'semiconv',t)) break;
      }
      if(answer)break;
    }
  }
  // advance
  const ai=a;
  const m_n=d*ai-m, d_n=(Dt-m_n*m_n)/d, a_n=Math.floor((a0+m_n)/d_n);
  dprev=d; m=m_n; d=d_n; a=a_n;
  const p_i=(ai*p_im1+p_im2)%K;
  p_im2=p_im1; p_im1=p_i;
  sign=-sign; i++; steps++;
  if(steps%500000===0)console.error('steps',steps);
  if(steps>3000000){console.log('CAP');process.exit(1);}
}
console.log(JSON.stringify({P,Q,Dt,N,K,a0,answer}));
