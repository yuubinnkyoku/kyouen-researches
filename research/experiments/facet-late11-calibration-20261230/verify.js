const fs=require('fs'),rows=fs.readFileSync(process.argv[2],'utf8').trim().split('\n').slice(1).map(s=>s.trim().split(/\s+/).map(Number)),mex=a=>{let i=0;while(a.has(i))i++;return i},pop=x=>{let c=0;while(x){x&=x-1;c++}return c};
function audit(n,E){
 let full=(1<<n)-1,M=new Map,F=[];
 function sg(S){if(M.has(S))return M.get(S);let a=new Set,legal=0;for(let x=0;x<n;x++)if(!(S>>x&1)){let T=S|1<<x;if(E.every(e=>(T&e)!==e)){legal++;a.add(sg(T))}}if(!legal)F.push(S);let v=mex(a);M.set(S,v);return v}
 let root=sg(0);let signs=Array.from({length:n},(_,x)=>F.reduce((j,f,i)=>j|((f>>x&1)?1n<<BigInt(i):0n),0n)), H=new Map,I=new Map,Z=(1n<<BigInt(F.length))-1n;
 function intersect(J){if(I.has(J))return I.get(J);let p=full;for(let i=0;i<F.length;i++)if(J>>BigInt(i)&1n)p&=F[i];I.set(J,p);return p}
 function ng(J){if(H.has(J))return H.get(J);let free=pop(intersect(J)),a=new Set;for(let s of signs){let L=J&s;if(L&&L!==J)a.add(ng(L)^((pop(intersect(L))-free-1)&1))}let v=mex(a);H.set(J,v);return v}
 for(let [S,v] of M){let J=Z;for(let x=0;x<n;x++)if(S>>x&1)J&=signs[x];if((ng(J)^((pop(intersect(J))-pop(S))&1))!==v)throw Error('mismatch')}
 return {n,facets:F.length,raw:M.size,normalized:H.size,root};
}
console.log(JSON.stringify(rows.map(([suite,n,m,...E])=>{if(m!==E.length)throw Error('bad input');return {suite,...audit(n,E)}})));
