let counter=0,oldcount=0,oldactive=0;
function old(n,adj,H){
const C=(a,b)=>a<b&&(a<0||b===n||adj[a][b]),X=S=>{let i=0;while(S.includes(i))i++;return i},M=f=>{let m=new Map;return (...a)=>{let k=JSON.stringify(a);if(!m.has(k))m.set(k,f(...a));return m.get(k)}},inside=(a,b)=>Array.from({length:n},(_,i)=>i).filter(i=>C(a,i)&&C(i,b)),B=H.reduce((a,b)=>a|b,0);
let g=M((a,b)=>X(inside(a,b).map(x=>g(a,x)^g(x,b))));
let norm=(t,I)=>{let z=0,A=[];for(let [a,b] of I){if(inside(a,b).some(x=>B>>x&1))A.push([a,b]);else z^=g(a,b)}return z^v(t,A)};
let v=M((t,I)=>{oldcount++;if(I.length)oldactive++;let vals=[];for(let j=0;j<I.length;j++){let [a,b]=I[j];for(let x of inside(a,b)){let u=t|(B&(1<<x));if(H.some(e=>(u&e)===e))continue;vals.push(norm(u,[...I.slice(0,j),[a,x],[x,b],...I.slice(j+1)]))}}return X(vals)});
let o=M(t=>{let vals=[];for(let x=0;x<n;x++){if(t>>x&1)continue;let u=t|1<<x;if(H.some(e=>(u&e)===e))continue;if(Array.from({length:n},(_,y)=>y).some(y=>(t>>y&1)&&!(C(x,y)||C(y,x))))continue;vals.push(o(u))}return X(vals)});
let a=norm(0,[[-1,n]]),b=o(0);if(a!==b)throw Error([a,b]);return a}
function trial(n,adj,H){
const C=(a,b)=>a<b&&(a<0||b===n||adj[a][b]),X=S=>{let i=0;while(S.includes(i))i++;return i},M=f=>{let m=new Map;return (...a)=>{let k=JSON.stringify(a);if(!m.has(k))m.set(k,f(...a));return m.get(k)}},inside=(a,b)=>Array.from({length:n},(_,i)=>i).filter(i=>C(a,i)&&C(i,b)),B=H.reduce((a,b)=>a|b,0);
let g=M((a,b)=>X(inside(a,b).map(x=>g(a,x)^g(x,b))));
let norm=(edges,I)=>{let z=0, masks=I.map(([a,b])=>inside(a,b).reduce((s,x)=>s|1<<x,0)),U=masks.reduce((s,x)=>s|x,0);edges=edges.filter(e=>(e&U)==e&&!edges.some(f=>f!=e&&(f&e)==f));let groups=I.map((_,i)=>[i]);for(let e of edges){let touched=groups.filter(g=>g.some(i=>masks[i]&e));groups=groups.filter(g=>!touched.includes(g)).concat([touched.flat()])}for(let group of groups){let W=group.reduce((s,i)=>s|masks[i],0),hs=edges.filter(e=>e&W),gaps=group.sort((a,b)=>a-b).map(i=>I[i]);if(!hs.length){for(let [a,b] of gaps)z^=g(a,b)}else z^=v(hs,gaps)}return z};
let v=M((edges,I)=>{counter++;let vals=[];for(let j=0;j<I.length;j++){let [a,b]=I[j];for(let x of inside(a,b)){let e=edges.map(f=>f&~(1<<x));if(e.includes(0))continue;vals.push(norm(e,[...I.slice(0,j),[a,x],[x,b],...I.slice(j+1)]))}}return X(vals)});
let o=M(t=>{let vals=[];for(let x=0;x<n;x++){if(t>>x&1)continue;let u=t|1<<x;if(H.some(e=>(u&e)===e))continue;if(Array.from({length:n},(_,y)=>y).some(y=>(t>>y&1)&&!(C(x,y)||C(y,x))))continue;vals.push(o(u))}return X(vals)});
let a=norm(H,[[-1,n]]),b=o(0);if(a!==b)throw Error([a,b]);return a}
function audit(cases,trial){
 const pop=x=>{let c=0;while(x){x&=x-1;c++}return c}, mex=s=>{let i=0;while(s.has(i))i++;return i};
 const rows=cases.trim().split("\n").slice(1).map(x=>x.trim().split(/\s+/).map(Number));
 let stats={queries:0,binary:0,certifiedBinary:0,binaryRoots:0,binaryChildren:0,unknownBinary:0,certifiedAll:0,withHigher:0,withHigherRoots:0,unknownAll:0,maxB:0,bSizes:{}};
 function orient(V,adj){
 let n=V.length,e=Array.from({length:n},(_,i)=>Array.from({length:n},(_,j)=>i!==j&&adj(V[i],V[j]))),a=Array.from({length:n},()=>Array(n).fill(false));
 while(true){let p;for(let i=0;i<n&&!p;i++)for(let j=i+1;j<n;j++)if(e[i][j]){p=[i,j];break}if(!p)break;
 let C=Array.from({length:n},()=>Array(n).fill(false)),todo=[p];while(todo.length){let [i,j]=todo.pop();if(C[i][j])continue;if(C[j][i])return null;C[i][j]=true;for(let k=0;k<n;k++)if(k!==i&&k!==j){if(e[i][k]&&!e[j][k])todo.push([i,k]);if(e[j][k]&&!e[i][k])todo.push([k,j])}}
 for(let i=0;i<n;i++)for(let j=0;j<n;j++)if(C[i][j]){a[i][j]=true;e[i][j]=e[j][i]=false}
 }
 for(let i=0;i<n;i++)for(let j=0;j<n;j++)if(a[i][j])for(let k=0;k<n;k++)if(a[j][k]&&!a[i][k])return null;
 let q=Array.from({length:n},(_,i)=>i).sort((i,j)=>a.reduce((s,r)=>s+Number(r[i])-Number(r[j]),0));
 for(let i=0;i<n;i++)for(let j=i+1;j<n;j++)if(a[q[j]][q[i]])throw Error("bad topo");return q.map(i=>V[i])
 }
 for(const [grp,n,m,...E] of rows){
 let O=new Map;function oracle(s){if(O.has(s))return O.get(s);let C=new Set;for(let i=0;i<n;i++)if(!(s>>i&1)){let t=s|1<<i;if(!E.some(e=>(t&e)===e))C.add(oracle(t))}let v=mex(C);O.set(s,v);return v}
 for(const S of [0,...Array.from({length:n},(_,i)=>1<<i)]){
 stats.queries++;
 let V=Array.from({length:n},(_,i)=>i).filter(i=>!(S>>i&1)&&!E.some(e=>((S|1<<i)&e)===e)),W=V.reduce((s,i)=>s|1<<i,0);
 let es=[...new Set(E.map(e=>e&~S).filter(e=>(e&~W)===0))];es=es.filter(e=>!es.some(f=>f!==e&&(f&e)===f));
 let bin=es.every(e=>pop(e)===2);if(bin)stats.binary++;let q=orient(V,(i,j)=>i!==j&&!es.includes(1<<i|1<<j));if(!q){stats.unknownAll++;if(bin)stats.unknownBinary++;continue}
 stats.certifiedAll++;let adj=q.map((i,l)=>q.map((j,k)=>l<k&&!es.includes(1<<i|1<<j))),H=es.filter(e=>pop(e)>2).map(e=>q.reduce((s,i,k)=>s|((e>>i&1)<<k),0));let b=pop(H.reduce((s,e)=>s|e,0));stats.maxB=Math.max(stats.maxB,b);stats.bSizes[b]=(stats.bSizes[b]??0)+1;
 let v=trial(q.length,adj,H);old(q.length,adj,H);if(v!==oracle(S))throw Error("root mismatch");
 if(bin){stats.certifiedBinary++;if(!S)stats.binaryRoots++;stats.binaryChildren+=V.length;let g=new Map();function gap(i,j){let key=i+":"+j;if(g.has(key))return g.get(key);let a=new Set;for(let k=i+1;k<j;k++)if((i===-1||adj[i][k])&&(j===q.length||adj[k][j]))a.add(gap(i,k)^gap(k,j));let v=mex(a);g.set(key,v);return v}for(let k=0;k<q.length;k++)if((gap(-1,k)^gap(k,q.length))!==oracle(S|1<<q[k]))throw Error("child mismatch")}
 else {stats.withHigher++;if(!S)stats.withHigherRoots++}
 }
 }
 return stats;
}
console.log(JSON.stringify({audit:audit(require('fs').readFileSync(process.argv[2],'utf8'),trial),counter,oldcount,oldactive}));
