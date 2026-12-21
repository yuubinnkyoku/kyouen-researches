// Shared definitions for the eq23 reduction.
// Parabola zero-sum board context (K2223): survivors need
//   (2k-5)^2 + 7 = 23*2^{a+2}, i.e. x^2+7 = 23*2^c, x=2k-5 odd, c>=3.
// Reduction (proved in README): in K=Q(sqrt(-7)), O_K=Z[omega], omega=(1+sqrt(-7))/2,
// class number 1, units +-1. 2=omega*ombar, 23=(4+sqrt(-7))(4-sqrt(-7))=rho*rhobar.
// For x odd, c>=3:  x+sqrt(-7) = +- rho^e * rhobar^(1-e) * omega^a * ombar^b, a+b=c, a,b>=1.
// Writing y=(x+sqrt(-7))/2 = +- rho^e rhobar^(1-e) omega^(a-1) ombar^(b-1),
// the sqrt(-7)-coefficient condition forces min(a-1,b-1)=0 (else factor 2^min).
// WLOG families (conjugate pairs give the same x):
//   F1: y = +-rho * omega^d        (d=c-2), rho=4+sqrt(-7)=3+2omega
//   F2: y = +-rho * ombar^d        (d=c-2)
// rho*omega^d = p_d + q_d*omega,  q_d = 3U_d + 2U_{d+1},  U=Lucas(P=1,Q=2)
// rho*ombar^d = s_d + t_d*omega,   t_d = -(3U_d + 4U_{d-1}) = 4U_{d-1}-(-3U_d)... computed directly
// Solution iff q_d=+-1 (x=+-(2 p_d+q_d)) or t_d=+-1 (x=+-(2 s_d+t_d)), with c=d+2.
// Recurrences: q_0=2,q_1=5,q_{n+2}=q_{n+1}-2q_n ; t_0=2,t_1=-3,t_{n+2}=t_{n+1}-2t_n
export function qSeq(n){ // exact BigInt q_0..q_n
  const q=[2n,5n];
  for(let i=2;i<=n;i++) q.push(q[i-1]-2n*q[i-2]);
  return q;
}
export function tSeq(n){
  const t=[2n,-3n];
  for(let i=2;i<=n;i++) t.push(t[i-1]-2n*t[i-2]);
  return t;
}
export function solveExact(cmax){ // direct x^2+7=23*2^c scan, BigInt
  const out=[];
  for(let c=0n;c<=BigInt(cmax);c++){
    const rhs=23n*2n**c-7n;
    // integer sqrt
    let x=sqrtBig(rhs);
    if(x*x===rhs){out.push([c, x]);out.push([c,-x]);}
  }
  return out;
}
export function sqrtBig(n){
  if(n<0n) throw new Error('neg');
  if(n<2n) return n;
  let x=1n<<BigInt(Math.ceil(Number(n.toString(2).length)/2));
  while(true){
    const y=(x+n/x)>>1n;
    if(y>=x) break; x=y;
  }
  return x;
}
