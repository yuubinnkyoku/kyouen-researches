function gateAudit(casesText, rotations=9){
 const count=x=>{let c=0;for(;x;x&=x-1)c++;return c;},least=x=>31-Math.clz32(x&-x);
 const combo=(n,k)=>{let z=1;for(let i=1;i<=k;i++)z=z*(n-i+1)/i;return Math.round(z);};
 const lines=casesText.trim().split(/\r?\n/),total=Number(lines.shift()),cases=lines.map(l=>l.split(/\s+/).map(Number));if(cases.length!==total)throw Error("cases");
 function gate(n,E,s,route){
  const F=(1<<n)-1;
  let D=[...new Set(E.map(e=>e&~s))],dead=0;
  for(const x of D)if(count(x)===1)dead|=x;
  const U=F&~(s|dead);D=D.filter(x=>!(x&~U));
  if(!D.length)return count(U)%2;
  if(route===1)return -1;
  D=D.filter(x=>!D.some(y=>y!==x&&(y&x)===y));
  const blocks=new Map();
  for(let m=U;m;m&=m-1){
   const b=m&-m,inc=D.filter(x=>x&b);
   let B=b,r=1;
   if(inc.length){
    r=count(inc[0])-1;if(r<1||(route===2&&r!==1)||inc.some(x=>count(x)!==r+1))continue;
    for(const e of inc)B|=e;
    if(D.filter(e=>count(e)===r+1&&(e&B)===e).length!==combo(count(B),r+1))continue;
   }
   const k=B+":"+r,old=blocks.get(k)||{B,r,f:0};old.f++;blocks.set(k,old);
  }
  if(route<4){
   let union=0,par=0;
   for(const{B,r,f}of blocks.values()){if(f<r||(union&B))return -1;union|=B;par^=r&1;}
   return union===U?par:-1;
  }
  const basis=Array(n).fill(null);
  for(const{B,r,f}of blocks.values())if(f>=r){let x=B,y=r&1;while(x){const i=least(x);if(basis[i]){x^=basis[i][0];y^=basis[i][1];}else{basis[i]=[x,y];break;}}if(!x&&y)throw Error("inconsistent");}
  let v=U,z=0;while(v){const i=least(v);if(!basis[i])return -1;v^=basis[i][0];z^=basis[i][1];}return z;
 }
 function run(route,children){
  let requests=0,hits=0,childTests=0,failed=0,gateMicros=0;
  const digest=[];
  for(const[,n,m,...E]of cases){
   if(E.length!==m)throw Error("edges");
   const F=(1<<n)-1,inc=Array.from({length:n},()=>[]),pair=new Uint32Array(n);
   for(const e of E)for(let x=e;x;x&=x-1){let j=least(x);if(count(e)===2)pair[j]|=e^(1<<j);else inc[j].push(e);}
   const memo=new Uint8Array(F+1);memo.fill(255);
   function win(s){
    if(memo[s]!==255)return memo[s];
    requests++;
    if(route){const p=gate(n,E,s,route);if(p>=0){hits++;return memo[s]=p;}failed++;}
    for(let x=F^s;x;x&=x-1){const b=x&-x,i=least(b);childTests++;if(pair[i]&s)continue;const t=s|b;let ok=true;for(const e of inc[i])if((e&t)===e){ok=false;break;}if(ok&&!win(t))return memo[s]=1;}
    return memo[s]=0;
   }
   const root=win(0);let d=0;if(children)for(let i=0;i<n;i++)d|=win(1<<i)<<i;digest.push([root,d]);
  }
  return {requests,hits,failed,childTests,digest};
 }
 const baseline=[],stats=[],times=Array.from({length:2},()=>Array.from({length:5},()=>[]));
 for(let task=0;task<2;task++){for(let route=0;route<5;route++){const r=run(route,task);if(route===0)baseline[task]=JSON.stringify(r.digest);else if(JSON.stringify(r.digest)!==baseline[task])throw Error("outcome mismatch");stats.push({task,route,...r});}
 for(let rep=0;rep<rotations;rep++)for(let j=0;j<5;j++){const route=(j+rep)%5,t=Date.now(),r=run(route,task);times[task][route].push(Date.now()-t);if(JSON.stringify(r.digest)!==baseline[task])throw Error("repeat");}}
 return {stats,times_ms_median:times.map(t=>t.map(a=>a.sort((x,y)=>x-y)[Math.floor(a.length/2)]))};
}
const fs=require('fs');console.log(JSON.stringify(gateAudit(fs.readFileSync(process.argv[2],'utf8')),null,2));
