// Explore the eventual (post-preperiod) structure of q_d and t_d mod 2^k.
function analyze(A,B,Mod){
  const m=1n<<BigInt(Mod);
  let a=((A%m)+m)%m, b=((B%m)+m)%m;
  const seen=new Map(); const states=[];
  let d=0;
  while(true){
    const sk=a.toString()+','+b.toString();
    if(seen.has(sk)){ var preEnd=seen.get(sk); var period=d-preEnd; break; }
    seen.set(sk,d); states.push([a,b]);
    const nb=(((b-2n*a)%m)+m)%m; a=b; b=nb; d++;
    if(d>30000000) throw new Error('cycle too long k='+Mod);
  }
  const passPre=[], passCyc=[];
  for(let i=0;i<states.length;i++){
    const v=states[i][0];
    if(!(v===1n||v===m-1n)) continue;
    if(i<preEnd) passPre.push(i); else passCyc.push(i);
  }
  return {sigma:preEnd, period, passPre, passCyc};
}
for(const fam of ['q','t']){
  for(let k=3;k<=22;k++){
    const A=2n, B=fam==='q'?5n:-3n;
    const r=analyze(A,B,k);
    console.log(fam,'2^'+k+': sigma='+r.sigma+' period='+r.period+
      ' passPre='+JSON.stringify(r.passPre)+
      ' passCycCount='+r.passCyc.length+
      (r.passCyc.length<=10?(' passCyc='+JSON.stringify(r.passCyc)):''));
  }
}
