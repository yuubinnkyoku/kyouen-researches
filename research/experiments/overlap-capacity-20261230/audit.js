function run(casesText) {
 const pc=x=>{let c=0;for(;x;x&=x-1)c++;return c;};
 const choose=(n,k)=>{let a=1;for(let j=1;j<=k;j++)a=a*(n-j+1)/j;return Math.round(a);};
 const least=x=>31-Math.clz32(x&-x);
 function status(n,E,s) {
  const F=(1<<n)-1;
  let D=[...new Set(E.map(e=>e&~s))],dead=0;
  if(D.includes(0))throw Error("illegal input");
  for(const x of D)if(pc(x)===1)dead|=x;
  const U=F&~(s|dead);
  D=D.filter(x=>!(x&~U));D=D.filter(x=>!D.some(y=>y!==x&&(y&x)===y));
  const blocks=new Map();
  for(let m=U;m;m&=m-1){
   const b=m&-m,inc=D.filter(x=>x&b);
   let B=b,r=1;
   if(inc.length){
    r=pc(inc[0])-1;
    if(r<1||inc.some(x=>pc(x)!==r+1))continue;
    for(const e of inc)B|=e;
    if(D.filter(e=>pc(e)===r+1&&(e&B)===e).length!==choose(pc(B),r+1))continue;
   }
   const key=B+":"+r,old=blocks.get(key)||{B,r,fill:0};
   old.fill++;blocks.set(key,old);
  }
  const all=[...blocks.values()];
  let union=0,disjoint=true,par=0;
  for(const {B,r,fill} of all){if(fill<r||union&B)disjoint=false;union|=B;par^=r&1;}
  const base=disjoint&&union===U?par:null;
  const rows=all.filter(x=>x.fill>=x.r),basis=Array(n).fill(null);
  for(const {B,r} of rows){
   let x=B,y=r&1;
   while(x){const i=least(x);if(basis[i]){x^=basis[i][0];y^=basis[i][1];}
    else{basis[i]=[x,y];break;}}
   if(!x&&y)throw Error("inconsistent saturated equations");
  }
  let v=U,ans=0;
  while(v){const i=least(v);if(!basis[i])break;v^=basis[i][0];ans^=basis[i][1];}
  const improved=v?null:ans;
  if(base!==null&&base!==improved)throw Error("partition not generalized");
  return {base,improved,live:pc(U),rows:rows.length};
 }
 function check(n,E){
  const memo=new Map(),F=(1<<n)-1;
  function sg(s){
   if(memo.has(s))return memo.get(s);
   let seen=0;
   for(let m=F^s;m;m&=m-1){const t=s|(m&-m);if(E.some(e=>(t&e)===e))continue;seen|=1<<sg(t);}
   const z=least(~seen);memo.set(s,z);return z;
  }
  const root=sg(0),out={states:memo.size,base:0,gf2:0,added:0,largeAdded:0,baseRoots:0,gf2Roots:0,root,addedLive:{}};
  for(const [s,z] of memo){const a=status(n,E,s);
   if(a.base!==null){if(a.base!==z)throw Error("base mismatch");out.base++;if(!s)out.baseRoots++;}
   if(a.improved!==null){if(a.improved!==z)throw Error("GF2 mismatch "+s);out.gf2++;if(!s)out.gf2Roots++;}
   if(a.base===null&&a.improved!==null){out.added++;if(a.live>=6)out.largeAdded++;out.addedLive[a.live]=(out.addedLive[a.live]||0)+1;}
  }
  return out;
 }
 const lines=casesText.trim().split(/\r?\n/),num=Number(lines.shift()),cases=lines.map(l=>l.trim().split(/\s+/).map(Number));if(num!==cases.length)throw Error("count");
 const real=cases.map(([suite,n,m,...E])=>{if(E.length!==m)throw Error("edge count");return check(n,E);});
 const sum={states:0,base:0,gf2:0,added:0,largeAdded:0,baseRoots:0,gf2Roots:0};
 for(const row of real)for(const k of Object.keys(sum))sum[k]+=row[k];
 // Star of k overlapping uniform capacity r blocks: r private vertices and common center.
 const synth=[];
 for(const r of [1,2,3])for(const k of [2,3,4,5]){
  const n=r*k+1;if(n>16)continue;
  const E=Array.from({length:k},(_,i)=>1|(((1<<r)-1)<<(1+i*r)));
  const a=status(n,E,0);if((a.improved!==null)!==(k%2===1))throw Error("odd cover");
  if(a.improved!==null&&a.improved!==(r*k)%2)throw Error("odd parity");
  synth.push({r,k,n,rootCertificate:a.improved,...check(n,E)});
 }
 return {sum,real,synth};
}
const fs=require('fs');
console.log(JSON.stringify(run(fs.readFileSync(process.argv[2],'utf8')),null,2));
