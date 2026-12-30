#!/usr/bin/env node
// Independent randomized profile-vs-raw audit; no unrestricted three-carrier mixed clauses.
const audit = ()=>{
let seed=123049;const rnd=()=>((seed=(Math.imul(1664525,seed)+1013904223)>>>0)/2**32),pop=x=>{let s=0;for(;x;x&=x-1)s++;return s},mex=s=>{let v=0;while(s.has(v))v++;return v};
const stats={cases:0,legal_states:0,root_and_first_moves:0,max_colors:0};
for(let t=0;t<400;t++){
 const n=4+Math.floor(rnd()*6),k=Math.floor(rnd()*5),cm=(1<<n)-1,jm=(1<<k)-1,all=(1<<(n+k))-1,E=[],cap=2+Math.floor(2*rnd());
 for(let m=1;m<=all;m++){if(pop(m&cm)===cap+1&&!(m&~cm))E.push(m);else if(pop(m)<=4&&pop(m&cm)<=2&&rnd()<.008)E.push(m)}
 const L=(c,j)=>!E.some(e=>(e&(c|(j<<n)))===e),P=c=>{let p=0;for(let j=0;j<=jm;j++)if(L(c,j))p|=1<<j;return p>>>0};
 const memo=new Map,R=(c,j)=>{if(!L(c,j))return -1;let m=c|(j<<n);if(memo.has(m))return memo.get(m);let S=new Set;for(let i=0;i<n+k;i++)if(!(m&(1<<i))){let x=m|(1<<i),v=R(x&cm,x>>>n);if(v>=0)S.add(v)}let v=mex(S);memo.set(m,v);return v};
 const tm=new Map,T=(p,j)=>{if(!((p>>>j)&1))return -1;let h=p+':'+j;if(tm.has(h))return tm.get(h);let S=new Set;for(let i=0;i<k;i++)if(!(j&(1<<i))){let v=T(p,j|(1<<i));if(v>=0)S.add(v)}let v=mex(S);tm.set(h,v);return v};
 let A=Array.from({length:n},()=>Array(n)),C=new Set;for(let a=0;a<n;a++)for(let b=a+1;b<n;b++){let p=P((1<<a)|(1<<b));A[a][b]=A[b][a]=p;C.add(p)}
 let rows=new Map;for(let p of C){let row=Array(n).fill(0);for(let a=0;a<n;a++)for(let b=0;b<n;b++)if(a!==b&&A[a][b]===p)row[a]|=1<<b;rows.set(p,row)}
 let Y=new Map;for(let a=0;a<n;a++)for(let b=a+1;b<n;b++){let S=new Set;for(let p of C)for(let q of C)if(rows.get(p)[a]&rows.get(q)[b])S.add((p&q&A[a][b])>>>0);Y.set((1<<a)|(1<<b),S)}
 let z=new Map,F=(c,j)=>{if(!L(c,j))return -1;let m=c|(j<<n);if(z.has(m))return z.get(m);let l=pop(c);if(l===cap){let p=P(c);if(l===3){let a=[];for(let i=0;i<n;i++)if(c&(1<<i))a.push(i);let q=(A[a[0]][a[1]]&A[a[1]][a[2]]&A[a[0]][a[2]])>>>0;if(q!==p)throw Error("profile");p=q}return T(p,j)}let S=new Set;for(let i=0;i<k;i++)if(!(j&(1<<i))){let v=F(c,j|(1<<i));if(v>=0)S.add(v)}if(l===2){for(let p of Y.get(c)){let v=T(p,j);if(v>=0)S.add(v)}}else for(let i=0;i<n;i++)if(!(c&(1<<i))){let v=F(c|(1<<i),j);if(v>=0)S.add(v)}let v=mex(S);z.set(m,v);return v};
 for(let c=0;c<=cm;c++)if(pop(c)<=cap)for(let j=0;j<=jm;j++){let a=R(c,j),b=F(c,j);if(a!==b)throw Error(JSON.stringify({t,n,k,c,j,a,b,E}));if(a>=0)stats.legal_states++}
 stats.cases++;stats.root_and_first_moves+=1+n+k;stats.max_colors=Math.max(stats.max_colors,C.size)
}return stats};
console.log(JSON.stringify(audit()));
