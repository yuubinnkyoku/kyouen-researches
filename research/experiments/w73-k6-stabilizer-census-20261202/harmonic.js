// harmonic criterion check for octahedral set O = {0,inf,1,-1,alpha,-alpha}
for (const q of [13,17,29,37,41]){
  const inv=new Int32Array(q);inv[1]=1;for(let x=2;x<q;x++){const v=-(q/x|0)*inv[q%x]%q;inv[x]=v<0?v+q:v;}
  let alpha;for(let x=2;x<q;x++)if((x*x)%q===q-1){alpha=x;break;}
  const pts=[0,q,1,q-1,alpha,(q-alpha)%q]; // q = infinity
  const cr=(u,v,w,z)=>{ // cr(u,v;w,z) with points in {0..q-1, q=inf}
    const f=(x,y)=>{ // (x - y) as projective-ish difference; use homogeneous reps
      // represent point p as [p0:p1]: affine x -> [x:1], inf -> [1:0]
      const P=p=>p===q?[1n,0n]:[BigInt(p),1n];
      const [u0,u1]=P(u),[v0,v1]=P(v),[w0,w1]=P(w),[z0,z1]=P(z);
      const mul=(a,b)=>[a[0]*b[1]-a[1]*b[0], 0]; // not used
      // cr(u,v;w,z) = ((w-u)(z-v))/((w-v)(z-u)) in homogeneous: use cross products
      const det=(a,b,c,d)=>a*d-b*c;
      const num = det(w0,w1,u0,u1)*det(z0,z1,v0,v1);
      const den = det(w0,w1,v0,v1)*det(z0,z1,u0,u1);
      if(den===0n) return null;
      return (num * BigInt(inv[Number(den % BigInt(q))]) ) % BigInt(q); // careful: den may exceed q
    };
    return f(u,v,w,z);
  };
  // simpler: use homogeneous cross-ratio with modular inverse of den mod q (den nonzero scalar)
  const P=p=>p===q?[1n,0n]:[BigInt(p),1n];
  const det=(a,b,c,d)=>a*d-b*c;
  const crv=(u,v,w,z)=>{
    const [u0,u1]=P(u),[v0,v1]=P(v),[w0,w1]=P(w),[z0,z1]=P(z);
    const num=det(w0,w1,u0,u1)*det(z0,z1,v0,v1);
    const den=det(w0,w1,v0,v1)*det(z0,z1,u0,u1);
    const m=(x)=>{let r=x%BigInt(q); if(r<0n)r+=BigInt(q); return r;};
    if(m(den)===0n)return null;
    return Number(m(m(num)*BigInt(inv[Number(m(den))])));
  };
  const Q=q-1;
  const oppositePairs=[[0,q],[1,Q],[alpha,(q-alpha)%q]];
  const isOpp=(u,v)=>oppositePairs.some(([a,b])=>(u===a&&v===b)||(u===b&&v===a));
  let bad=0, results=[];
  for(let i=0;i<6;i++)for(let j=i+1;j<6;j++){
    const u=pts[i],v=pts[j];
    let cnt=0;
    const rest=pts.filter(p=>p!==u&&p!==v);
    for(let a=0;a<4;a++)for(let b=a+1;b<4;b++){
      if(crv(u,v,rest[a],rest[b])===Q) cnt++; // -1 = q-1
    }
    results.push((isOpp(u,v)?'OPP':'non')+' cnt='+cnt);
    if(isOpp(u,v)!==(cnt>=2)) bad++;
  }
  console.log('q='+q+' alpha='+alpha+' harmonic-criterion mismatches='+bad+' :: '+results.join(', '));
}
