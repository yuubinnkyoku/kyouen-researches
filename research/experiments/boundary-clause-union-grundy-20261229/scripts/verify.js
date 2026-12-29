const pop=x=>{let n=0;while(x){x&=x-1;n++}return n};
const mex=a=>{let i=0;while(a.has(i))i++;return i};
function compressed(k,core,types){
 const b=[...new Set(types.flat())], Bmask=types.map(T=>T.reduce((m,x)=>m|1<<b.indexOf(x),0)),cnt=new Map();
 for(let x of Bmask)cnt.set(x,(cnt.get(x)||0)+1);
 const sums=new Array(1<<b.length).fill(0);
 for(let [m,n] of cnt)sums[m]=n;
 for(let i=0;i<b.length;i++)for(let m=0;m<sums.length;m++)if(m>>i&1)sums[m]+=sums[m^(1<<i)];
 const covered=Array.from({length:1<<k},(_,C)=>b.reduce((m,e,j)=>m|((e&C)===e?1<<j:0),0)),ok=Array.from({length:1<<k},(_,C)=>!core.some(e=>(e&C)===e));
 const memo=new Map(),safe=(C,B)=>ok[C]&&!(covered[C]&B);
 function g(C,B){const key=C+","+B;if(memo.has(key))return memo.get(key);const ch=new Set();
  for(let j=0;j<k;j++)if(!(C>>j&1)&&safe(C|1<<j,B))ch.add(g(C|1<<j,B));
  for(let [T,num] of cnt)if((T&B)!==T&&safe(C,B|T)){const Z=B|T,inc=sums[Z]-sums[B]-1;ch.add(g(C,Z)^(inc&1))}
  let val=mex(ch);memo.set(key,val);return val
 }
 function val(S){let C=S&((1<<k)-1),B=0;for(let j=0;j<types.length;j++)if(S>>(k+j)&1)B|=Bmask[j];let f=0;for(let j=0;j<types.length;j++)if(!(S>>(k+j)&1)&&(Bmask[j]&B)===Bmask[j])f++;return g(C,B)^(f&1)}
 return{val,g,memo,b:b.length}
}
function direct(k,core,types){const N=k+types.length,E=[...core];for(let j=0;j<types.length;j++)for(let c of types[j])E.push(c|1<<(k+j));const m=new Map();for(let S=(1<<N)-1;S>=0;S--){if(E.some(e=>(e&S)===e))continue;let ch=new Set();for(let j=0;j<N;j++)if(!(S>>j&1)&&m.has(S|1<<j))ch.add(m.get(S|1<<j));m.set(S,mex(ch))}return m}
let seed=9051;const rnd=()=>{seed=(Math.imul(seed,1664525)+1013904223)>>>0;return seed/2**32};
let boards=0,states=0,compressedStates=0;const start=Date.now();
for(let k=1;k<=4;k++)for(let z=0;z<120;z++){let core=[],clauses=[];for(let C=1;C<1<<k;C++){if(pop(C)>=2&&rnd()<.22)core.push(C);if(pop(C)<=3)clauses.push(C)}
 let types=Array.from({length:1+Math.floor(rnd()*7)},()=>clauses.filter(()=>rnd()<.3));let m=direct(k,core,types),c=compressed(k,core,types);for(let [S,v] of m)if(c.val(S)!==v)throw Error("mismatch");boards++;states+=m.size;compressedStates+=c.memo.size}
const smallMs=Date.now()-start;let large=[];
for(let [k,q] of [[5,2],[4,3],[5,3]]){let clauses=[];for(let C=1;C<1<<k;C++)if(pop(C)===q-1)clauses.push(C);let types=[];for(let t=1;t<1<<clauses.length;t++)types.push(clauses.filter((_,i)=>t>>i&1));let start=Date.now(),c=compressed(k,[],types),g=c.g(0,0);large.push({k,q,b:clauses.length,N:k+types.length,t:types.length,g,states:c.memo.size,elapsed_ms:Date.now()-start})}
console.log(JSON.stringify({status:"PASS",boards,states,compressedStates,small_ms:smallMs,large},null,2));
