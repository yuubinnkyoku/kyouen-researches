// w65c: numeric independent check of the proof's explicit identities, for all fields q<=25 in run list.
function fieldSpec(q){const m={2:[2,1,null],3:[3,1,null],5:[5,1,null],7:[7,1,null],11:[11,1,null],13:[13,1,null],4:[2,2,[1,1,1]],8:[2,3,[1,1,0,1]],9:[3,2,[1,0,1]],16:[2,4,[1,1,0,0,1]],25:[5,2,[2,0,1]]};return m[q];}
for (const q of [2,3,4,5,7,8,9,11,13,16,25]) {
  const [P,DEG,modpoly]=fieldSpec(q);
  const digits=(x)=>{const d=[];for(let i=0;i<DEG;i++){d.push(x%P);x=Math.floor(x/P);}return d;};
  const fromDigits=(d)=>{let v=0;for(let i=DEG-1;i>=0;i--)v=v*P+d[i];return v;};
  const addT=[],mulT=[];for(let a=0;a<q;a++){addT.push(new Array(q));mulT.push(new Array(q));}
  if(DEG===1){for(let a=0;a<q;a++)for(let b=0;b<q;b++){addT[a][b]=(a+b)%q;mulT[a][b]=(a*b)%q;}}
  else{for(let a=0;a<q;a++)for(let b=0;b<q;b++){const da=digits(a),db=digits(b);let s=new Array(DEG).fill(0);for(let i=0;i<DEG;i++)s[i]=(da[i]+db[i])%P;addT[a][b]=fromDigits(s);}
    const pmul=(a,b)=>{const da=digits(a),db=digits(b);const r=new Array(2*DEG).fill(0);for(let i=0;i<DEG;i++)for(let j=0;j<DEG;j++)r[i+j]=(r[i+j]+da[i]*db[j])%P;for(let i=r.length-1;i>=DEG;i--){const c=r[i];if(!c)continue;for(let j=0;j<=DEG;j++)r[i-DEG+j]=(r[i-DEG+j]-c*modpoly[j]+c*P*P)%P;}return fromDigits(r.slice(0,DEG));};
    for(let a=0;a<q;a++)for(let b=0;b<q;b++)mulT[a][b]=pmul(a,b);}
  const add=(a,b)=>addT[a][b],mul=(a,b)=>mulT[a][b];const negT=[];for(let b=0;b<q;b++)for(let n=0;n<q;n++)if(addT[b][n]===0)negT[b]=n;const sub=(a,b)=>addT[a][negT[b]];const neg=(x)=>negT[x];
  const inv=[];for(let a=1;a<q;a++)for(let b=1;b<q;b++)if(mulT[a][b]===1)inv[a]=b;
  const U=(t)=>[[1,t],[0,1]],L=(t)=>[[1,0],[t,1]];
  const m2=(X,Y)=>[[add(mul(X[0][0],Y[0][0]),mul(X[0][1],Y[1][0])),add(mul(X[0][0],Y[0][1]),mul(X[0][1],Y[1][1]))],[add(mul(X[1][0],Y[0][0]),mul(X[1][1],Y[1][0])),add(mul(X[1][0],Y[0][1]),mul(X[1][1],Y[1][1]))]];
  const eq=(X,Y)=>X[0][0]===Y[0][0]&&X[0][1]===Y[0][1]&&X[1][0]===Y[1][0]&&X[1][1]===Y[1][1];
  const det=(X)=>sub(mul(X[0][0],X[1][1]),mul(X[0][1],X[1][0]));
  let fail=0,nchk=0,fD=0,fJ=0,fDec=0,fV4=0;
  // D(t) identity for all t in F_q^*
  for(let t=1;t<q;t++){const lhs=m2(m2(m2(U(1),L(sub(t,1))),U(neg(inv[t]))),L(neg(mul(t,sub(t,1)))));const rhs=[[t,0],[0,inv[t]]];nchk++;if(!eq(lhs,rhs)){fail++;fD++;}}
  // anti-diagonal identity U(x)L(-x^-1)U(-x^-1) = [[0,x],[-x^-1,0]]
  for(let x=1;x<q;x++){const y=neg(inv[x]);const z=x;const lhs=m2(m2(U(x),L(y)),U(z));const rhs=[[0,x],[y,0]];nchk++;if(!eq(lhs,rhs)){fail++;fJ++;}}
  // decompositions over ALL A in SL(2,q)
  let sl2n=0;
  for(let a=0;a<q;a++)for(let b=0;b<q;b++)for(let c=0;c<q;c++)for(let d=0;d<q;d++){
    if(det([[a,b],[c,d]])!==1)continue;sl2n++;nchk++;
    let rec;
    if(a!==0)rec=m2(m2(L(mul(c,inv[a])),[[mul(a,1),0],[0,inv[a]]]),U(mul(b,inv[a])));
    else{const bInv=b===0?null:inv[b];const rec2=m2([[0,b],[neg(inv[b]),0]],U(neg(mul(b,d))));rec=rec2;}
    if(!eq(rec,[[a,b],[c,d]])){fail++;fDec++;}
  }
  // stab V4 closure via (A,a) pairs: composition (A,a)*(A',a')=(AA', aA'+a'), test M1*W1==W2 with c a rep
  for(let c=1;c<q;c++){
    const nI=[[neg(1),0],[0,neg(1)]],Jc=[[0,c],[neg(inv[c]),0]],Jnc=[[0,neg(c)],[inv[c],0]];
    const av=(a0,a2)=>[a0,a2];
    const comp=(A1,p1,A2,p2)=>{const A=m2(A1,A2);const pr=[add(mul(p1[0],A2[0][0]),mul(p1[1],A2[1][0])),add(mul(p1[0],A2[0][1]),mul(p1[1],A2[1][1]))];return [A,[add(pr[0],p2[0]),add(pr[1],p2[1])]];};
    const M1=[nI,[neg(1),neg(c)]],W1=[Jc,[neg(1),0]],W2=[Jnc,[0,neg(c)]];
    const lhs=comp(M1[0],M1[1],W1[0],W1[1]);
    nchk++;
    if(!(eq(lhs[0],W2[0])&&lhs[1][0]===W2[1][0]&&lhs[1][1]===W2[1][1])){fail++;fV4++;}
  }
  console.log(`q=${q}: checks=${nchk} fails=${fail} (D=${fD} J=${fJ} dec=${fDec} V4=${fV4}) |SL2|=${sl2n}`);
}
