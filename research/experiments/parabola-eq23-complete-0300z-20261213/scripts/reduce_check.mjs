// Verify the bijection: all solutions of x^2+7=23*2^c with c>=3 (x odd)
//   <=>  q_{c-2}=+-1 (family F1) or t_{c-2}=+-1 (family F2),
// where rho*omega^d = p_d+q_d*omega and rho*ombar^d = s_d+t_d*omega in O_K=Z[omega],
// omega^2-omega+2=0, rho=4+sqrt(-7)=3+2*omega, ombar=1-omega.
// x = +-(2*p_d+q_d) resp +-(2*s_d+t_d), c=d+2.
// Also verify q_d/t_d linear recurrences and Lucas forms.
import {qSeq,tSeq,solveExact} from './seqs.mjs';
const CMAX=600, N=CMAX-2;
// element arithmetic in Z[omega]: (a,b) ~ a+b*omega; omega*(a,b) = (-2b, a+b); ombar*(a,b) = (a+2b, -a)
const P=[3n],Q=[2n],S=[3n],T=[2n];
for(let i=1;i<=N;i++){
  {const a=P[i-1],b=Q[i-1]; P.push(-2n*b); Q.push(a+b);}       // *omega
  {const a=S[i-1],b=T[i-1]; S.push(a+2n*b); T.push(-a);}       // *ombar
}
const q=qSeq(N), t=tSeq(N);
// sanity: coefficients match the named sequences
for(let d=0;d<=N;d++){
  if(Q[d]!==q[d]) throw new Error('Q mismatch at d='+d);
  if(T[d]!==t[d]) throw new Error('T mismatch at d='+d);
}
console.log('coefficient identities Q_d==q_d, T_d==t_d: OK for d<=',N);
// Lucas check: U(P=1,Q=2): U_0=0,U_1=1,U_{n+2}=U_{n+1}-2U_n; q_d=3U_d+2U_{d+1}; t_d=-(3U_d+4U_{d-1}) for d>=1
const U=[0n,1n];
for(let i=2;i<=N+1;i++) U.push(U[i-1]-2n*U[i-2]);
for(let d=1;d<=N;d++){
  if(3n*U[d]+2n*U[d+1]!==q[d]) throw new Error('Lucas q mismatch d='+d);
  if(-(3n*U[d]+4n*U[d-1])!==t[d]) throw new Error('Lucas t mismatch d='+d);
}
console.log('Lucas identities: q_d=3U_d+2U_{d+1}, t_d=-(3U_d+4U_{d-1}): OK');
// direct solutions
const direct=solveExact(CMAX);
console.log('direct scan c<='+CMAX+': '+direct.map(([c,x])=>'('+x+','+c+')').join(' '));
// family hits
const hits=[];
for(let d=0;d<=N;d++){
  if(q[d]===1n||q[d]===-1n) hits.push(['q',d,q[d]]);
  if(t[d]===1n||t[d]===-1n) hits.push(['t',d,t[d]]);
}
console.log('family hits (family,d,value): '+hits.map(h=>h.join(',')).join(' | '));
let ok=true;
// every family hit => a genuine solution with c=d+2
for(const [fam,d] of hits){
  const x=fam==='q'?2n*P[d]+Q[d]:2n*S[d]+T[d];
  const c=d+2;
  if(x*x+7n!==23n*2n**BigInt(c)){ok=false;console.log('BAD hit',fam,d);}
  else console.log('  family '+fam+' d='+d+' => x='+x+' c='+c+' : verified x^2+7=23*2^'+c);
}
// every direct solution c>=3 => a family hit at d=c-2
for(const [c,xs] of direct){
  if(c<3) continue;
  const x=xs<0n?-xs:xs, d=Number(c)-2;
  const x1=2n*P[d]+Q[d], x2=2n*S[d]+T[d];
  const hit=(x1===x||x1===-x||x2===x||x2===-x);
  const cond=(q[d]===1n||q[d]===-1n||t[d]===1n||t[d]===-1n);
  if(!(hit&&cond)){ok=false;console.log('MISS for c='+c);}
}
console.log(ok?'BIJECTION CHECK: PASS (both directions, c<=600)':'BIJECTION CHECK: FAIL');
