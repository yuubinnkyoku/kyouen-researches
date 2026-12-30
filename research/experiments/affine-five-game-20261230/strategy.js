function strategyAudit(){
 const n=25,N=1<<n,F=N-1,V=Array.from({length:n},(_,i)=>[-2*(i%5)-Math.floor(i/5),-(i%5)+Math.floor(i/5)]),idx=x=>31-Math.clz32(x&-x),E=[];
 const d3=(a,b,c,d,e,f,g,h,i)=>a*(e*i-f*h)-b*(d*i-f*g)+c*(d*h-e*g);
 for(let i=0;i<n;i++)for(let j=i+1;j<n;j++)for(let k=j+1;k<n;k++)for(let l=k+1;l<n;l++){
  const [X,Y]=V[i],u=V[j][0]-X,v=V[j][1]-Y,w=V[k][0]-X,z=V[k][1]-Y,s=V[l][0]-X,t=V[l][1]-Y;
  if(d3(u,v,u*u+v*v,w,z,w*w+z*z,s,t,s*s+t*t)===0)E.push(1<<i|1<<j|1<<k|1<<l);
 }
 if(E.length!==233)throw Error("geometry");const set=new Set(E);
 function rot(x){let y=0;for(let m=x;m;m&=m-1)y|=1<<(24-idx(m));return y;}
 for(const e of E)if(!set.has(rot(e)))throw Error("half-turn");
 const inc=Array.from({length:n},()=>[]);for(const e of E)for(let m=e;m;m&=m-1)inc[idx(m)].push(e);
 const legalChild=(s,b)=>!inc[idx(b)].some(e=>((s|b)&e)===e);
 const results=[];
 for(const fold of [false,true]){
  const canon=s=>fold?Math.min(s,rot(s)):s;
  const memo=new Map(),choice=new Map();let requests=0;
  function win(s){
   s=canon(s);if(memo.has(s))return memo.get(s);requests++;
   for(let m=F^s;m;m&=m-1){const b=m&-m;if(!legalChild(s,b))continue;if(!win(s|b)){choice.set(s,idx(b));memo.set(s,1);return 1;}}
   memo.set(s,0);return 0;
  }
  if(win(0)!==0)throw Error("expected loss");
  const cert=new Map(),todo=[0];let arcs=0,p=0,w=0;
  while(todo.length){const s=todo.pop();if(cert.has(s))continue;const z=memo.get(s);if(z===undefined)throw Error("missing");const m=z?choice.get(s):-1;cert.set(s,z?m:-1);if(z)w++;else p++;
   const kids=new Set();if(z)kids.add(canon(s|(1<<m)));else for(let a=F^s;a;a&=a-1){let b=a&-a;if(legalChild(s,b))kids.add(canon(s|b));}
   arcs+=kids.size;for(const t of kids)todo.push(t);
  }
  // Independent proof checker uses direct full forbidden-set testing, not memo or incident edges.
  const checked=new Set(),stack=[[0,0]],bits=x=>{let r=0;for(;x;x&=x-1)r++;return r;};let verifiedArcs=0;
  while(stack.length){const [s,z]=stack.pop();if(!cert.has(s)||E.some(e=>(e&s)===e))throw Error("invalid state");let q=cert.get(s);if((q>=0?1:0)!==z)throw Error("wrong label");if(checked.has(s))continue;checked.add(s);
   const kids=new Set();
   if(z){const b=1<<q,t=s|b;if(s&b||E.some(e=>(e&t)===e))throw Error("illegal response");kids.add(canon(t));}
   else for(let m=F^s;m;m&=m-1){const t=s|(m&-m);if(!E.some(e=>(t&e)===e))kids.add(canon(t));}
   verifiedArcs+=kids.size;for(const t of kids){if(bits(t)!==bits(s)+1)throw Error("rank");stack.push([t,1-z]);}
  }
  if(checked.size!==cert.size||arcs!==verifiedArcs)throw Error("coverage");
  const responses=Array.from({length:n},(_,i)=>{const s=1<<i,c=canon(s),q=cert.get(c);if(q===undefined||q<0)throw Error("response");return c===s?q:24-q;});
  results.push({fold,requests,states:cert.size,p,w,arcs,responses,verified:true,certificate:fold?Array.from(cert).sort((a,b)=>a[0]-b[0]):undefined});
 }
 return results;
}
const fs=require('fs');const result=strategyAudit();
if(process.argv[2]) fs.writeFileSync(process.argv[2], JSON.stringify(result.find(x=>x.fold).certificate));
console.log(JSON.stringify(result.map(({certificate,...x})=>x),null,2));
