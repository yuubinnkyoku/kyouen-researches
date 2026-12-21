// P2 無秩序安定化群の構造確認: Stab_unord = S ∪ S·s, s = l_[[0,1],[-1,0]] κ(0,0,0)
// s の共役作用: torus 反転 (s T_a s^-1 = T_{a^-1})・Z 自明・s^2 = l_{-I} ∈ S
function makeField(q){let p=q,k=1,red=[0];if(q===4){p=2;k=2;red=[1,1];}else if(q===8){p=2;k=3;red=[1,1,0];}else if(q===9){p=3;k=2;red=[2,0];}
const digs=(e)=>{const d=[];let x=e;for(let i=0;i<k;i++){d.push(x%p);x=Math.floor(x/p);}return d;};
const undig=(d)=>d.reduce((s,v,i)=>s+v*Math.pow(p,i),0);
const powx=[1];for(let i=1;i<Math.max(1,2*k-1);i++){if(i<k)powx.push(Math.pow(p,i));else{const d=digs(powx[i-1]);const nd=new Array(k+1).fill(0);for(let j=0;j<k;j++)nd[j+1]=d[j];const top=nd[k];nd.length=k;for(let j=0;j<k;j++)nd[j]=(nd[j]+top*red[j])%p;powx.push(undig(nd));}}
const addT=[],mulT=[],subT=[];for(let a=0;a<q;a++){addT[a]=[];mulT[a]=[];subT[a]=[];for(let b=0;b<q;b++){const da=digs(a),db=digs(b),ds=[],dd=[];for(let i=0;i<k;i++){ds.push((da[i]+db[i])%p);dd.push((da[i]-db[i]+p)%p);}addT[a][b]=undig(ds);subT[a][b]=undig(dd);
const dc=new Array(2*k-1).fill(0);for(let i=0;i<k;i++)for(let j=0;j<k;j++)dc[i+j]=(dc[i+j]+da[i]*db[j])%p;const res=new Array(k).fill(0);for(let t=0;t<2*k-1;t++){if(dc[t]===0)continue;const dp=digs(powx[t]);for(let i=0;i<k;i++)res[i]=(res[i]+dc[t]*dp[i])%p;}mulT[a][b]=undig(res);}}
const inv=[];for(let a=1;a<q;a++){for(let b=1;b<q;b++)if(mulT[a][b]===1){inv[a]=b;break;}}
return {q,p,add:(a,b)=>addT[a][b],sub:(a,b)=>subT[a][b],mul:(a,b)=>mulT[a][b],inv:(a)=>inv[a],neg:(a)=>subT[0][a],elts:Array.from({length:q},(_,i)=>i)};}
for(const q of [3,4,5,7,8,9]){
  const F=makeField(q);const {add,sub,mul,inv,neg,elts}=F;
  const mm=(A,B)=>{const C=new Array(16).fill(0);for(let i=0;i<4;i++)for(let j=0;j<4;j++){let s=0;for(let t=0;t<4;t++)s=add(s,mul(A[i*4+t],B[t*4+j]));C[i*4+j]=s;}return C;};
  const lmat=(a,b,c,d)=>[a,0,b,0,0,1,0,0,c,0,d,0,0,0,0,1];
  const kmat=(c0,c2,x3)=>[1,neg(c2),0,0,0,1,0,0,0,c0,1,0,c0,x3,c2,1];
  const gm=(M,K)=>mm(lmat(...M),kmat(...K));
  const s=gm([0,1,neg(1),0],[0,0,0]);
  let ok=true;
  // s^2 = l_{-I}
  const s2=mm(s,s);
  const exp2=gm([neg(1),0,0,neg(1)],[0,0,0]);
  if(s2.join()!==exp2.join()){ok=false;console.log(`q=${q}: s^2 != l_-I FAIL`);}
  // s T_a s^-1 = T_{a^-1};  s κ(0,0,x3) s^-1 = κ(0,0,x3)
  const sinv=mm(s,s); // s is an involution up to l_-I... s^-1 =? compute properly: s^-1 satisfies s s^-1 = I
  // l_[[0,1],[-1,0]] inverse: [[0,-1],[1,0]] -> l_[[0,neg(1),1,0]]
  const sInv=gm([0,neg(1),1,0],[0,0,0]);
  if(mm(s,sInv).join()!=[1,0,0,0,0,1,0,0,0,0,1,0,0,0,0,1].join()){ok=false;console.log(`q=${q}: sInv FAIL`);}
  for(const a of elts){ if(a===0)continue;
    const T=gm([a,0,0,inv(a)],[0,0,0]);
    const conj=mm(mm(s,T),sInv);
    const Tinv=gm([inv(a),0,0,a],[0,0,0]);
    if(conj.join()!==Tinv.join()){ok=false;console.log(`q=${q}: s T_${a} s^-1 FAIL`);}
    for(const x3 of elts){
      const Z=gm([1,0,0,1],[0,0,x3]);
      const cz=mm(mm(s,Z),sInv);
      if(cz.join()!==Z.join()){ok=false;console.log(`q=${q}: s Z s^-1 FAIL`);break;}
    }
    if(!ok)break;
  }
  console.log(`q=${q}: P2-unord structure (s T_a s^-1 = T_a^-1, sZs^-1=Z, s^2=l_-I): ${ok?"PASS":"FAIL"}`);
}
