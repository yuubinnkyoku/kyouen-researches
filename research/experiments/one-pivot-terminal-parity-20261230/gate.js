'use strict';
// A stand-alone, no-search certificate generator/checker. Vertices are local
// integers 0,...,n-1. All are individually playable; input is a residual game.
const fs=require('node:fs');
function data(n,edges){
 if(!Number.isSafeInteger(n)||n<0)throw Error('invalid n');
 const V=Array.from({length:n},(_,i)=>i), bit=i=>1n<<BigInt(i), inc=V.map(()=>[]);
 const E=edges.map((a,j)=>{if(!Array.isArray(a)||a.length<2||new Set(a).size!==a.length||a.some(i=>!Number.isInteger(i)||i<0||i>=n))throw Error('invalid residual edge');
   for(const i of a)inc[i].push(j);return a.reduce((m,i)=>m|bit(i),0n)});
 const rows=[];for(const i of V)if(!inc[i].length)rows.push([bit(i),1,{isolated:i}]);
 for(let j=0;j<E.length;j++){let ok=true;const a=edges[j];for(let u=0;u<a.length;u++)for(let v=0;v<u;v++)if(!inc[a[u]].every(k=>(E[k]&bit(a[v]))!==0n)&&!inc[a[v]].every(k=>(E[k]&bit(a[u]))!==0n))ok=false;
 if(ok)rows.push([E[j],(a.length-1)%2,{edge:j}])}
 return {V,bit,rows,full:bit(n)-1n}}
function recognize(n,edges){
 const {V,bit,rows,full}=data(n,edges),B=new Map();
 const red=(v,h,u)=>{for(let i=n-1;i>=0;i--){if((v&bit(i))!==0n&&B.has(i)){const e=B.get(i);v^=e[0];h^=e[1];u^=e[2]}}return [v,h,u]};
 for(let k=0;k<rows.length;k++){let v=red(rows[k][0],rows[k][1],bit(k));if(v[0])B.set(v[0].toString(2).length-1,v)}
 for(const z of [null,...V]){const [r,b,ids]=red(full^(z===null?0n:bit(z)),0,0n);if(!r)return {z,b,rows:rows.filter((_x,k)=>(ids&bit(k))!==0n).map(r=>r[2])}}
 return null}
function check(n,edges,cert){
 const {V,bit,rows,full}=data(n,edges);if(!cert||!(cert.z===null||V.includes(cert.z))||![0,1].includes(cert.b)||!Array.isArray(cert.rows))throw Error('bad certificate');
 const R=new Map(rows.map(r=>[JSON.stringify(r[2]),r]));let m=0n,b=0;
 for(let x of cert.rows){let r=R.get(JSON.stringify(x));if(!r)throw Error('unjustified terminal constraint');m^=r[0];b^=r[1]}
 if(m!==(full^(cert.z===null?0n:bit(cert.z)))||b!==cert.b)throw Error('wrong parity combination');
 if(cert.z===null)return {win:!!b,sg:b,reason:'constant'};
 if(!b)return {win:true,move:cert.z,reason:'take-pivot'};
 const edge=edges.find(e=>e.length===2&&e.includes(cert.z));
 return edge?{win:true,move:edge.find(x=>x!==cert.z),reason:'disable-pivot'}:{win:false,reason:'no-killer'};}
module.exports={recognize,check};
if(require.main===module){let {n,edges}=JSON.parse(fs.readFileSync(0,'utf8')),certificate=recognize(n,edges);console.log(JSON.stringify({certificate,outcome:certificate?check(n,edges,certificate):null}));}
