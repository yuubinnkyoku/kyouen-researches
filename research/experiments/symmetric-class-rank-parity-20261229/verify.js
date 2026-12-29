const pop=x=>{let n=0;for(;x;x&=x-1)n++;return n};
const mex=a=>{let i=0;while(a.has(i))i++;return i};
const contexts=Array.from({length:16},(_,i)=>Array.from({length:i},(_,j)=>j).filter(j=>(i>>j)&1));
function direct(n,k,types){
 const N=n+k,M=1<<N,E=[];
 for(const [a,b] of types) for(let x=0;x<(1<<k);x++)if(pop(x)===a)E.push(b|(x<<n));
 const legal=Array.from({length:M},(_,s)=>E.every(e=>(s&e)!==e));
 const cache=[new Int16Array(M*16).fill(-1),new Int16Array(M*16).fill(-1)];
 function val(s,h,mi){
  const idx=s*16+h,c=cache[mi];if(c[idx]>=0)return c[idx];
  const A=new Set();for(let i=0;i<N;i++)if(!(s>>i&1)&&legal[s|1<<i])A.add(val(s|1<<i,h,mi));
  for(const j of contexts[h])A.add(val(s,j,mi));
  return c[idx]=A.size?mex(A):mi;
 }
 return [0,1].map(mi=>contexts.map((_,h)=>val(0,h,mi)));
}
const eq=(a,b)=>JSON.stringify(a)===JSON.stringify(b);
function types(n,r){let L=[];for(let a=0;a<=r;a++)for(let b=0;b<(1<<n);b++)if(a+pop(b)>=2)L.push([a,b]);return L}
let count=0,tests=0,scopes={};
function check(n,r,T,scope){
 if(!T.some(t=>t[0]===r))return;
 for(let k of [r,r+1]){if(!eq(direct(n,k,T),direct(n,k+2,T)))throw Error(JSON.stringify({n,r,T,k}));tests+=32}
 count++;scopes[scope]=(scopes[scope]||0)+1;
}
for(let n=0;n<=2;n++)for(let r=1;r<=(n<=1?4:2);r++){
 let L=types(n,r);for(let mask=0;mask<(1<<L.length);mask++)check(n,r,L.filter((_,j)=>mask>>j&1), 'exhaustive-n'+n+'-r'+r);
}
let seed=20261229;function rand(){seed=(Math.imul(seed,1664525)+1013904223)>>>0;return seed}
for(let r=2;r<=4;r++){let L=types(3,r);for(let i=0;i<64;i++){let T=L.filter(()=>rand()%7<3);if(!T.some(t=>t[0]===r))T.push([r,0]);check(3,r,T,'sample-n3-r'+r)}}
let sharp=[];
for(let r=2;r<=7;r++){let T=[[0,3],[r,1],[r-1,2]];let a=direct(2,r+1,T)[0][0],b=direct(2,r-1,T)[0][0];if(a===b)throw Error('sharp');sharp.push({r,large:a,small:b})}
const abstract={profiles:count,exact_context_value_comparisons:tests,scopes,sharp,contexts:16,seed:20261229,status:'PASS'};
const P=[[5,0],[-5,0],[3,4],[3,-4],[-3,4],[-3,-4],[11,13],[17,23]];
function det(A){if(A.length===1)return A[0][0];let v=0n;for(let j=0;j<A.length;j++)v+=(j%2?-1n:1n)*A[0][j]*det(A.slice(1).map(row=>row.filter((_,k)=>k!==j)));return v}
let geoChecks=0,geoEdges=0;
for(let a=0;a<8;a++)for(let b=a+1;b<8;b++)for(let c=b+1;c<8;c++)for(let d=c+1;d<8;d++){
 const I=[a,b,c,d],A=I.map(i=>{let [x,y]=P[i].map(BigInt);return [x*x+y*y,x,y,1n]});
 const forb=det(A)===0n;if(forb!==(d<6))throw Error('geometry');geoChecks++;geoEdges+=forb;
}
if(!eq(direct(2,6,[[4,0]]),direct(2,4,[[4,0]])))throw Error('geometry h');
const geometry={geometryPoints:P,quadruples:geoChecks,forbidden:geoEdges,contextValuesCompared:32,status:'PASS'};
console.log(JSON.stringify({abstract,geometry},null,2));
