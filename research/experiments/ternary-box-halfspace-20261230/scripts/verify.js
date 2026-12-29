'use strict';

function run(d) {
  let D=[];
  function f(v) {
    if(v.length===d) {
      if(v.find(x=>x)>0)D.push(v);
      return;
    }
    for(let x=-1;x<=1;x++)f([...v,x]);
  }
  f([]);
  let n=D.length,key=v=>v.join(','),neg=v=>v.map(x=>-x),
      index=new Map(),V=[];
  D.forEach((v,i)=>{
    index.set(key(v),2*i);
    index.set(key(neg(v)),2*i+1);
    V.push(v,neg(v));
  });
  let sums=new Map,clauses=new Set;
  const addcl=l=>{
    l=[...new Set(l)].sort((a,b)=>a-b);
    if(l.some(x=>l.includes(x^1)))return;
    clauses.add(l.join(','));
  };
  let z=Array(d).fill(0);
  for(let i=0;i<V.length;i++)for(let j=i;j<V.length;j++){
    let s=V[i].map((x,k)=>x+V[j][k]),t=key(neg(s));
    if(index.has(t))addcl([i,j,index.get(t)]);
    if(!sums.has(key(s)))sums.set(key(s),[]);
    sums.get(key(s)).push([i,j]);
  }
  for(let [s,pairs]of sums){
    let t=key(neg(s.split(',').map(Number)));
    if(s>t)continue;
    let opp=sums.get(t)||[];
    for(let p of pairs)for(let q of opp)addcl([...p,...q]);
  }
  let C=[...clauses].map(s=>s.split(',').map(Number)),
      I=Array.from({length:2*n},()=>[]);
  for(let c of C)for(let l of c)I[l].push(c);
  let a=new Int8Array(n).fill(-1),trail=[],sol=[],nodes=0;
  function force(l){
    let i=l>>1,b=l&1;
    if(a[i]!==-1)return a[i]===b;
    a[i]=b;trail.push(l);
    for(let c of I[l]){
      let un=-1,count=0;
      for(let t of c){
        let q=a[t>>1];
        if(q!==-1&&q!==(t&1)){count=-1;break;}
        if(q===-1){un=t;count++;}
      }
      if(count===0)return false;
      if(count===1&&!force(un^1))return false;
    }
    return true;
  }
  function undo(h){while(trail.length>h)a[trail.pop()>>1]=-1;}
  for(let i=0;i<d;i++){
    let v=z.slice();v[i]=1;
    if(!force(index.get(key(v))))throw Error('seed');
    for(let j=i+1;j<d;j++){
      let u=v.slice();u[j]=-1;
      if(!force(index.get(key(u))))throw Error('seed2');
    }
  }
  function dfs(){
    nodes++;
    let x=-1,best=-1;
    for(let i=0;i<n;i++)if(a[i]===-1){
      let score=I[2*i].length+I[2*i+1].length;
      if(score>best){best=score;x=i;}
    }
    if(x===-1){sol.push([...a]);return;}
    let h=trail.length;
    for(let b=0;b<2;b++){
      if(force(2*x+b))dfs();
      undo(h);
    }
  }
  dfs();
  return {d,D,C:C.length,nodes,sol};
}

function classify(r){
  let {d,D,sol}=r,
      dot=(v,w)=>v.reduce((s,x,i)=>s+x*w[i],0),
      gcd=(a,b)=>b?gcd(b,a%b):Math.abs(a),
      norm=v=>{let g=v.reduce((a,b)=>gcd(a,b),0);return v.map(x=>x/g);},
      key=v=>v.join(','),
      rank=A=>{
        A=A.map(v=>v.slice());
        let row=0;
        for(let col=0;col<d&&row<A.length;col++){
          let i=A.findIndex((v,k)=>k>=row&&v[col]!==0);
          if(i<0)continue;
          [A[i],A[row]]=[A[row],A[i]];
          for(let j=row+1;j<A.length;j++)if(A[j][col]){
            let u=A[j][col],v=A[row][col];
            A[j]=norm(A[j].map((x,k)=>v*x-u*A[row][k]));
            if(A[j].some(Number.isNaN))A[j]=Array(d).fill(0);
          }
          row++;
        }
        return row;
      };
  let failures=[],maxW=0,checks=0;
  for(let s of sol){
    let A=D.map((v,i)=>v.map(x=>x*(s[i]?-1:1)));
    let unit=Array.from({length:d},(_,i)=>
      Array.from({length:d},(_,j)=>Number(i===j))),
        R=unit.slice(),processed=unit.slice();
    let order=A.slice().sort((v,w)=>
      v.filter(x=>x).length-w.filter(x=>x).length);
    for(let v of order){
      let P=R.filter(w=>dot(v,w)>0),
          N=R.filter(w=>dot(v,w)<0);
      let keep=R.filter(w=>dot(v,w)>=0);
      if(N.length){
        let candidates=new Map(keep.map(w=>[key(w),w]));
        for(let p of P)for(let n of N){
          let q=norm(p.map((x,i)=>-dot(v,n)*x+dot(v,p)*n[i]));
          let k=key(q);
          if(candidates.has(k))continue;
          if(rank(processed.filter(u=>dot(u,q)===0))>=d-2)
            candidates.set(k,q);
        }
        R=[...candidates.values()];
      }
      processed.push(v);
      if(!R.length)break;
    }
    let w=R.reduce((a,b)=>a.map((x,i)=>x+b[i]),Array(d).fill(0));
    checks++;
    if(!w.every(Number.isSafeInteger)||!A.every(v=>dot(v,w)>0)){
      failures.push({s,A,w,R});
    }else {
      // Explicit integer certificate check, independent of cone construction arithmetic.
      if(!A.every(v=>v.reduce((sum,a,i)=>sum+BigInt(a)*BigInt(w[i]),0n)>0n))throw Error('integer witness');
      maxW=Math.max(maxW,...w);
    }
  }
  return {checks,maxW,failures};
}

function audit(d){
  let r=run(d),t=classify(r),direct=0;
  const key=v=>v.join(','),neg=v=>v.map(x=>-x),
        sum=(u,v)=>u.map((x,i)=>x+v[i]);
  for(let a of r.sol){
    let A=r.D.map((v,i)=>a[i]?neg(v):v),
        S=new Set(A.map(key)),P=new Set;
    for(let i=0;i<A.length;i++)for(let j=i;j<A.length;j++){
      let s=sum(A[i],A[j]);
      if(S.has(key(neg(s))))throw Error('triple');
      P.add(key(s));direct++;
    }
    for(let s of P)
      if(P.has(key(neg(s.split(',').map(Number)))))throw Error('quad');
  }
  if(t.failures.length)throw Error('not separated');
  let factor=2**d;
  for(let i=1;i<=d;i++)factor*=i;
  return {d,pairs:r.D.length,clauses:r.C,nodes:r.nodes,
    normalized:r.sol.length,total:factor*r.sol.length,
    witnesses:t.checks,maxW:t.maxW,direct_pair_checks:direct};
}
const results=[];
for(let d=1;d<=5;d++)results.push(audit(d));
const expected=[2,8,96,5376,1981440];
if(results.some((r,i)=>r.total!==expected[i]))throw Error('count');
console.log(JSON.stringify({status:'PASS',results},null,2));
