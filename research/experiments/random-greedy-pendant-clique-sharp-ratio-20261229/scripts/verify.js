const gcd=(a,b)=>b?gcd(b,a%b):a<0n?-a:a;
const Q=(a,b=1n)=>{a=BigInt(a);b=BigInt(b);let g=gcd(a,b);if(!b)throw Error("zero divisor");if(b<0n)g=-g;return[a/g,b/g]};
const add=(a,b)=>Q(a[0]*b[1]+b[0]*a[1],a[1]*b[1]),mul=(a,b)=>Q(a[0]*b[0],a[1]*b[1]),eq=(a,b)=>a[0]===b[0]&&a[1]===b[1],sum=xs=>xs.reduce(add,Q(0)),assert=(c,m)=>{if(!c)throw Error(m)};
const put=(M,k,v)=>M.set(k,add(M.get(k)||Q(0),v));
const P=[new Map([[0,Q(1)]]),new Map([[1,Q(1)]])];
for(let n=2;n<=100;n++){let M=new Map();for(let[k,p]of P[n-1])put(M,k+1,mul(p,Q(2,n+1)));for(let[k,p]of P[n-2])put(M,k,mul(p,Q(n-1,n+1)));P.push(M)}
const H=n=>sum(Array.from({length:n},(_,i)=>Q(1,i+1)));
function comb(n,k){if(k<0||k>n)return 0n;let a=1n;for(let i=1;i<=k;i++)a=a*BigInt(n-i+1)/BigInt(i);return a}
let fac=1n;
for(let n=1;n<=100;n++){fac*=BigInt(n+1);let M=P[n];assert(eq(sum([...M.values()]),Q(1)),"normalization");assert([...M.keys()].every(k=>k%2===n%2),"parity");let mu=sum([...M].map(([k,p])=>mul(p,Q(k))));let want=add(add(mul(Q(2),H(n)),mul(Q(-1),H(n>>1))),add(Q(-1),n%2?Q(0):Q(1,n+1)));assert(eq(mu,want),"mean");assert(eq(M.get(n),Q(2n**BigInt(n),fac)),"maximum");if(!(n%2))assert(eq(M.get(0),Q(1,n+1)),"minimum");for(let z=1;z<=5;z++){let rhs=0n;for(let j=0;j<=Math.min(z,n+1);j++)rhs+=comb(z,j)*comb(z+n-j,n+1-j);let lhs=mul(Q(2*z),sum([...M].map(([k,p])=>mul(p,Q(BigInt(z)**BigInt(k))))));assert(eq(lhs,Q(rhs)),"pgf")}}
let states=0;
for(let n=1;n<=8;n++){let es=[];for(let u=0;u<n;u++){for(let v=u+1;v<n;v++)es.push([(1<<u)|(1<<v),0]);es.push([(1<<u)|(1<<(u+n)),1])}let memo=new Map();function dp(mask){if(memo.has(mask))return memo.get(mask);let legal=es.filter(([e])=>(e&mask)===e),M=new Map();if(!legal.length)M.set(0,Q(1));else for(let[e,l]of legal)for(let[k,p]of dp(mask^e))put(M,k+l,mul(p,Q(1,legal.length)));memo.set(mask,M);return M}let M=dp((1<<(2*n))-1);assert(M.size===P[n].size&&[...M].every(([k,p])=>eq(p,P[n].get(k))),"direct");states+=memo.size}
console.log(JSON.stringify({recurrence_n_max:100,direct_n_max:8,direct_states:states,pgf_eval_checks:500,status:"PASS"},null,2));
