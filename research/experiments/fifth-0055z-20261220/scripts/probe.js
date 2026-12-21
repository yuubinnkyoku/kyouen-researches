// achieving-set 探索プローブ
const { model_points, cipow } = require('./model.js');
function sOf(A,B){return Math.round(Math.PI/(2*Math.atan(B/A)));}
function epSign(A,B,s){const re=cipow([BigInt(A),BigInt(B)],s)[0];return re<0n?1:-1;}
function gcd(a,b){while(b){const t=a%b;a=b;b=t;}return a;}
function atoms(i){ // index -> atom label
  if(i===0)return 'apex+'; if(i===1)return 'apex-';
  const j=i-2, r=Math.floor(j/4)+1, t=j%4;
  return ['a','b','c','d'][t]+r+'('+['(+X,+H)','(+X,-H)','(-X,+H)','(-X,-H)'][t]+')';
}
function valSet(A,B,s){
  const k=s/2+1, N=BigInt(A*A+B*B), Ab=BigInt(A), Bb=BigInt(B), z=[Ab,Bb];
  const [reSp2,imSp2]=cipow(z,s+2), [reS,imS]=cipow(z,s), [reSm2,imSm2]=cipow(z,s-2);
  const [reSm4,imSm4]=cipow(z,s-4), [reSm6,imSm6]=cipow(z,s-6), [re4,im4]=cipow(z,4), [re2,im2]=cipow(z,2), [re6,im6]=cipow(z,6);
  const E1=(imSp2-reSp2)-N**3n*(imSm4-reSm4);
  const E2=N**2n*(imSm2+reSm2)-N**3n*(imSm4-reSm4);
  const ep=epSign(A,B,s);
  const near=ep>0?E2:E1, far=ep>0?E1:E2;
  const o={N,ep,E1,E2,near,far,
    apex2:2n*N**BigInt(k-2)*im4,
    sr1:2n*N**BigInt(k-1)*re2, sr2:2n*N**BigInt(k-2)*re4, sr3:2n*N**BigInt(k-3)*re6,
    box_q0: ep>0?2n*imSp2:(reSp2+imSp2)+N**BigInt(k-1)*(BigInt(A*A-B*B)+2n*Ab*Bb)};
  if(s>=8){o.cross=N*(imS+reS)-N**4n*(imSm6-reSm6); o.crossF=N*(imS-reS)-N**4n*(imSm6-reSm6);}
  return o;
}
function probe(A,B,s){
  const k=s/2+1, v=valSet(A,B,s), pts=model_points(k,A,B), n=pts.length;
  const U=pts.map(p=>p[0]-p[1]), V=pts.map(p=>p[0]+p[1]);
  const counts=new Map(), setsOf=new Map();
  for(let a=0;a<n-4;a++)for(let b=a+1;b<n-3;b++)for(let c=b+1;c<n-2;c++)for(let d=c+1;d<n-1;d++)for(let e=d+1;e<n;e++){
    let ulo=U[a],uhi=ulo,vlo=V[a],vhi=vlo;
    for(const i of[b,c,d,e]){if(U[i]<ulo)ulo=U[i];else if(U[i]>uhi)uhi=U[i];if(V[i]<vlo)vlo=V[i];else if(V[i]>vhi)vhi=V[i];}
    const bx=(uhi-ulo)>(vhi-vlo)?(uhi-ulo):(vhi-vlo);
    counts.set(bx,(counts.get(bx)||0)+1);
    if(!setsOf.has(bx))setsOf.set(bx,[]);
    setsOf.get(bx).push([a,b,c,d,e]);
  }
  const vals=[...counts.keys()].sort((x,y)=>x<y?-1:x>y?1:0);
  console.log(`\n=== (A,B,s)=(${A},${B},${s}) k=${k} ep=${v.ep>0?'+':'-'} npts=${n} nvals=${vals.length}`);
  const tag=val=>{for(const[nm,x]of Object.entries(v)){if(x===val)return nm;}return 'other';};
  vals.slice(0,10).forEach((val,i)=>{
    const ss=setsOf.get(val);
    console.log(`  rank${i+1} = ${tag(val)} x${counts.get(val)}  sets(sample):`, ss.slice(0,3).map(ix=>ix.map(atoms).join('|')));
  });
  // canonical set candidates pin
  const cand={
    'E1setA{a(k-3),a(k-2),b(k-2),a(k-1),a(k)}':[4*(k-3)-2,4*(k-2)-2,4*(k-2)-1,4*(k-1)-2,4*k-2],
    'E2setA{a(k-3),a(k-2),b(k-2),a(k-1),b(k-1)}':[4*(k-3)-2,4*(k-2)-2,4*(k-2)-1,4*(k-1)-2,4*(k-1)-1],
    'apexSet{apex+,apex-,a(k-3),c(k-3),?}':null,
    'sr3set{a3,b3,a4,b4,a(k-1)}':[4*3-2,4*3-1,4*4-2,4*4-1,4*(k-1)-2],
  };
  const box5=(idx)=>{const Us=[],Vs=[];for(const i of idx){Us.push(U[i]);Vs.push(V[i]);}
    const mn=a=>a.reduce((x,y)=>x<y?x:y); const mx=a=>a.reduce((x,y)=>x>y?y?y:x:y>x?y:x,a[0]);const mx2=a=>a.reduce((x,y)=>y>x?y:x,a[0]);
    return mx2(Us)-mn(Us)>mx2(Vs)-mn(Vs)?mx2(Us)-mn(Us):mx2(Vs)-mn(Vs);};
  for(const[nm,idx]of Object.entries(cand)){if(!idx)continue;
    const val=box5(idx);console.log(`  pin ${nm}: box=${val} === ${tag(val)}? ${Object.entries(v).some(([nm2,x])=>x===val)?tag(val):'NO-MATCH'}`);}
  // apex2 achieving sets
  const ap=setsOf.get(v.apex2);
  if(ap)console.log('  apex2 sets:', ap.slice(0,6).map(ix=>ix.map(atoms).join('|')), 'total', ap.length);
  else console.log('  apex2 NOT achieved');
  // near/far achieving sets sample
  for(const nm of ['near','far','sr1','sr2','sr3','cross']){
    if(typeof v[nm]==='undefined')continue;
    const ss2=setsOf.get(v[nm]);
    if(ss2)console.log(`  ${nm} sets(${ss2.length}):`, ss2.slice(0,4).map(ix=>ix.map(atoms).join('|')));
    else console.log(`  ${nm} NOT achieved`);
  }
}
[[5,1,8],[16,3,8],[6,1,10],[4,1,6],[15,4,6],[7,2,6],[22,3,12],[23,3,12],[13,1,20],[149,12,20]].forEach(([A,B,s])=>{
  if(sOf(A,B)!==s){console.log(`skip ${A},${B}: sOf=${sOf(A,B)} != ${s}`);return;}
  probe(A,B,s);
});
