function periodOf(A,B,m){
  let a=((A%m)+m)%m, b=((B%m)+m)%m;
  const a0=a,b0=b;
  let d=0;
  do{
    const nb=(((b-2n*a)%m)+m)%m; a=b; b=nb; d++;
    if(d>2000000) throw new Error('period too long m='+m);
  }while(!(a===a0&&b===b0));
  return d;
}
function passSet(A,B,m,Pi){
  let a=((A%m)+m)%m, b=((B%m)+m)%m;
  const pass=[];
  for(let d=0;Number(d)<Pi;d++){
    if(a===1n||a===m-1n) pass.push(Number(d));
    const nb=(((b-2n*a)%m)+m)%m; a=b; b=nb;
  }
  return pass;
}
function v2(n){let c=0;while(n%2===0){c++;n/=2;}return c;}
const primes=[3,5,7,11,13,17,19,23,29,31,37,41,43,47,53,59,61,67,71,73,79,83,89,97,101,103,107,109,113,127,131,137,139,149,151,157,163,167,173,179,181,191,193,197,199,211,223,227,229,233,239,241,251,257,263,269,271,277,281,283,293];
for(const fam of ['q','t']){
  const A=2n, B=fam==='q'?5n:-3n;
  console.log('=== family '+fam+' ===');
  for(const m of primes){
    const M=BigInt(m);
    try{
      const Pi=periodOf(A,B,M);
      const pass=passSet(A,B,M,Pi);
      const v=v2(Pi);
      const oddPass=pass.filter(r=>r%2===1).length;
      const modrv=new Set(); for(const r of pass){modrv.add(r%Math.min(2**v,1048576));}
      console.log('m='+m,'Pi='+Pi,'v2='+v,'pass='+pass.length,'odd='+oddPass,
        'passMod2v='+JSON.stringify([...modrv].sort((a,b)=>a-b)));
    }catch(e){console.log('m='+m,'ERR',e.message);}
  }
}
