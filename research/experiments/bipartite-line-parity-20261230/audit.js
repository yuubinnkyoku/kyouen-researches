function lineAudit(casesText){
 const bits=x=>{const z=[];for(;x;x&=x-1)z.push(31-Math.clz32(x&-x));return z;};
 function recognize(n,E,U){
  if(E.some(x=>bits(x).length!==2))return null;
  const adj=Array(n).fill(0);for(const e of E){const [u,v]=bits(e);adj[u]|=1<<v;adj[v]|=1<<u;}
  const cliques=new Set();
  for(const e of E){const [u,v]=bits(e),K=(adj[u]|1<<u)&(adj[v]|1<<v);for(const z of bits(K))if(((adj[z]|1<<z)&K)!==K)return null;cliques.add(K);}
  const C=[...cliques],H=[];let h=C.length;
  for(const v of bits(U)){const ends=[];for(let i=0;i<C.length;i++)if(C[i]>>v&1)ends.push(i);if(ends.length>2)return null;while(ends.length<2)ends.push(h++);
   if(H.some(e=>e[0]===ends[0]&&e[1]===ends[1]))return null;H.push(ends);}
  for(let i=0;i<H.length;i++)for(let j=0;j<i;j++){const vs=bits(U);const actual=!!(adj[vs[i]]>>vs[j]&1);if(actual!==H[i].some(x=>H[j].includes(x)))return null;}
  const A=Array.from({length:h},()=>[]);for(const [u,v] of H){A[u].push(v);A[v].push(u);}
  const col=Array(h).fill(-1),cs=[];
  for(let u=0;u<h;u++){if(col[u]!==-1)continue;col[u]=0;const Q=[u],X=[],Y=[];for(let k=0;k<Q.length;k++){const v=Q[k];(col[v]?Y:X).push(v);for(const w of A[v]){if(col[w]===col[v])return null;if(col[w]===-1){col[w]=1-col[v];Q.push(w);}}}cs.push([X,Y]);}
  function cover(targets,exclude){const match=new Map();function aug(x,seen){for(const y of A[x])if(y!==exclude&&!seen.has(y)){seen.add(y);if(!match.has(y)||aug(match.get(y),seen)){match.set(y,x);return true;}}return false;}return targets.every(x=>aug(x,new Set()));}
  let z=0;
  for(let [X,Y] of cs){if(!cover(X,-1)){if(!cover(Y,-1))return {recognized:true,cert:null};[X,Y]=[Y,X];}
   if(X.some(x=>cover(A[x],x)))return {recognized:true,cert:null};z^=X.length%2;}
  return {recognized:true,cert:z};
 }
 let summary={legal:0,binary:0,recognized:0,cert:0,certRoot:0,largeCert:0};
 function audit(n,E){
  const F=(1<<n)-1,memo=new Map();
  function sg(s){if(memo.has(s))return memo.get(s);let a=0;for(let m=F^s;m;m&=m-1){let t=s|(m&-m);if(E.some(e=>(t&e)===e))continue;a|=1<<sg(t);}let i=0;while(a>>i&1)i++;memo.set(s,i);return i;}
  const root=sg(0);
  for(const[s,v] of memo){summary.legal++;let D=[...new Set(E.map(e=>e&~s))],dead=0;for(const e of D)if(bits(e).length===1)dead|=e;let U=F&~(s|dead);D=D.filter(x=>!(x&~U));D=D.filter(x=>!D.some(y=>y!==x&&(x&y)===y));
   if(D.some(x=>bits(x).length!==2))continue;summary.binary++;const r=recognize(n,D,U);if(!r)continue;summary.recognized++;if(r.cert!==null){if(r.cert!==v)throw Error("SG mismatch");summary.cert++;if(!s)summary.certRoot++;if(bits(U).length>=6)summary.largeCert++;}}
  return root;
 }
 const cases=casesText.trim().split(/\r?\n/);cases.shift();for(const l of cases){const [_,n,m,...E]=l.split(/\s+/).map(Number);if(E.length!==m)throw Error("count");audit(n,E);}
 // All bipartite 3x3 and 3x4 graphs, verify reconstruction and theorem against exhaustive matchings.
 const synthetic=[];
 for(const [nx,ny] of [[3,3],[3,4]]){let good=0,eligible=0,cert=0,allEquimatchable=0;
  for(let mask=0;mask<(1<<(nx*ny));mask++){
   const H=[];for(let i=0;i<nx*ny;i++)if(mask>>i&1)H.push([Math.floor(i/ny),i%ny]);
   const n=H.length,U=(1<<n)-1,E=[];for(let i=0;i<n;i++)for(let j=0;j<i;j++)if(H[i][0]===H[j][0]||H[i][1]===H[j][1])E.push(1<<i|1<<j);
   const terminals=new Set(),seen=new Set();
   function rec(a,b,k){const key=a*(1<<ny)+b;if(seen.has(key))return;seen.add(key);let any=false;for(const[x,y]of H)if(!(a>>x&1)&&!(b>>y&1)){any=true;rec(a|1<<x,b|1<<y,k+1);}if(!any)terminals.add(k);}
   rec(0,0,0);const r=recognize(n,E,U);if(!r)throw Error("true line graph rejected");good++;if(terminals.size===1)allEquimatchable++;
   if(Math.max(...terminals)===nx)eligible++;
   if(r.cert!==null){cert++;if(terminals.size!==1||r.cert!==([...terminals][0]%2))throw Error("terminal mismatch");}
  }
  synthetic.push({nx,ny,graphs:1<<(nx*ny),recognized:good,saturatedX:eligible,cert,allEquimatchable});
 }
 return {summary,synthetic};
}
const fs=require('fs');console.log(JSON.stringify(lineAudit(fs.readFileSync(process.argv[2],'utf8')),null,2));
