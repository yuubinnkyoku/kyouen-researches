function fastGateAudit(casesText,rotations=11){
 const idx=x=>31-Math.clz32(x&-x),pc=x=>{let z=0;for(;x;x&=x-1)z++;return z;}
 const ls=casesText.trim().split(/\r?\n/);ls.shift();const C=ls.map(l=>l.trim().split(/\s+/).map(Number));
 function run(route,children){
  let nodes=0,hits=0,requests=0,updates=0,gateEdges=0,failures=0;
  const digest=[];
  for(const[,n,m,...E]of C){
   if(m!==E.length)throw Error("m");const F=(1<<n)-1;
   const pair=new Uint32Array(n),inc=Array.from({length:n},()=>[]);
   for(const e of E)for(let x=e;x;x&=x-1){let i=idx(x);if(pc(e)===2)pair[i]|=e^(1<<i);else inc[i].push(e);}
   const memo=new Uint8Array(F+1);memo.fill(255);
   // Residual live set determined by s, passed incrementally.
   function childLive(t,A,b,i){let B=A&~(b|pair[i]);for(const e of inc[i]){let x=e&~t;updates++;if(x&&!(x&(x-1)))B&=~x;}return B;}
   function gate(s,A,kind){
    // All currently live vertices legal; any residual edge meeting dead is irrelevant.
    if(kind===1){for(const e of E){gateEdges++;let r=e&~s;if(!(r&~A))return -1;}return pc(A)&1;}
    const adj=new Uint32Array(n),H=[];
    for(const e of E){gateEdges++;const r=e&~s;if(r&~A)continue;if(!r||!(r&(r-1)))throw Error("live invariant");
     const x=r&-r,t=r^x;if(!(t&(t-1))){adj[idx(x)]|=t;adj[idx(t)]|=x;}else H.push(r);}
    let high=0;
    for(const e of H){let covered=false;for(let x=e;x;x&=x-1)if(adj[idx(x)]&e){covered=true;break;}if(!covered)high|=e;}
    let union=0,par=0;
    const Bset=new Set();for(let x=A&~high;x;x&=x-1){const b=x&-x,B=adj[idx(b)]|b;let ok=true;for(let y=B;y;y&=y-1){const c=y&-y;if(((adj[idx(c)]|c)&B)!==B){ok=false;break;}}if(ok)Bset.add(B);}
    if(kind===2){for(const B of Bset){if(union&B)return -1;union|=B;par^=1;}return union===A?par:-1;}
    const basis=Array(n).fill(null);
    for(const B of Bset){let x=B,z=1;while(x){const j=idx(x);if(basis[j]){x^=basis[j][0];z^=basis[j][1];}else{basis[j]=[x,z];break;}}if(!x&&z)throw Error("inconsistent");}
    let v=A,z=0;while(v){const j=idx(v);if(!basis[j])return -1;v^=basis[j][0];z^=basis[j][1];}return z;
   }
   function win(s,A){
    requests++;if(memo[s]!==255)return memo[s];nodes++;
    if(route){const z=gate(s,A,route);if(z>=0){hits++;return memo[s]=z;}failures++;}
    for(let x=A;x;x&=x-1){const b=x&-x,i=idx(b),t=s|b;if(!win(t,childLive(t,A,b,i)))return memo[s]=1;}return memo[s]=0;
   }
   const z=win(0,F);let ds=0;if(children)for(let i=0;i<n;i++){const b=1<<i;ds|=win(b,childLive(b,F,b,i))<<i;}digest.push([z,ds]);
  }
  return {nodes,hits,failures,requests,updates,gateEdges,digest};
 }
 // Independent exact all-state check of incremental legal-mask update.
 let checked=0;
 for(const[,n,m,...E]of C){
  const F=(1<<n)-1,seen=new Map(),pair=new Uint32Array(n),inc=Array.from({length:n},()=>[]);
  for(const e of E)for(let x=e;x;x&=x-1){let i=idx(x);if(pc(e)===2)pair[i]|=e^(1<<i);else inc[i].push(e);}
  function visit(s,A){if(seen.has(s)){if(seen.get(s)!==A)throw Error("path-dependent");return;}seen.set(s,A);checked++;
   let direct=0;for(let x=F^s;x;x&=x-1){const b=x&-x,t=s|b;if(!E.some(e=>(t&e)===e))direct|=b;}if(direct!==A)throw Error("live mismatch");
   for(let x=A;x;x&=x-1){const b=x&-x,t=s|b,i=idx(b);let B=A&~(b|pair[i]);for(const e of inc[i]){const r=e&~t;if(r&&!(r&(r-1)))B&=~r;}visit(t,B);}
  }
  visit(0,F);
 }
 const stats=[],times=Array.from({length:2},()=>Array.from({length:4},()=>[]));
 for(let t=0;t<2;t++){const base=JSON.stringify(run(0,t).digest);for(let r=0;r<4;r++){const a=run(r,t);if(JSON.stringify(a.digest)!==base)throw Error("gate result");stats.push({task:t,route:r,...a});}
 for(let i=0;i<rotations;i++)for(let j=0;j<4;j++){const r=(i+j)%4,t0=Date.now(),x=run(r,t);times[t][r].push(Date.now()-t0);if(JSON.stringify(x.digest)!==base)throw Error("repeat");}}
 return {checked,stats,times_ms_median:times.map(t=>t.map(x=>x.sort((a,b)=>a-b)[Math.floor(x.length/2)]))};
}
const fs=require('fs');console.log(JSON.stringify(fastGateAudit(fs.readFileSync(process.argv[2],'utf8')),null,2));
