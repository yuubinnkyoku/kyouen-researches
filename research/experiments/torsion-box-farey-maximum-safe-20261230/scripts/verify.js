const gcd=(a,b)=>b===0n?(a<0n?-a:a):gcd(b,a%b);
const F=(a,b=1n)=>{a=BigInt(a);b=BigInt(b);if(!b)throw Error("zero denominator");let g=gcd(a,b);if(b<0n)g=-g;return[a/g,b/g]};
const addF=(a,b)=>F(a[0]*b[1]+b[0]*a[1],a[1]*b[1]),negF=a=>[-a[0],a[1]],subF=(a,b)=>addF(a,negF(b)),mulF=(a,b)=>F(a[0]*b[0],a[1]*b[1]),divF=(a,b)=>F(a[0]*b[1],a[1]*b[0]),eq=(a,b)=>a[0]===b[0]&&a[1]===b[1],sq=a=>mulF(a,a);
const P=[F(-147),F(2205)],Q=[F(-90),F(1728)],T1=[F(-42),F(0)],T2=[F(-252),F(0)],A=F(-75852),B=F(-3111696);
function add(p,q){if(!p)return q;if(!q)return p;let[x,y]=p,[z,w]=q;if(eq(x,z)&&eq(y,negF(w)))return null;let m=eq(x,z)?divF(addF(mulF(F(3),sq(x)),A),mulF(F(2),y)):divF(subF(w,y),subF(z,x));let r=subF(subF(sq(m),x),z),s=subF(mulF(m,subF(x,r)),y);if(!eq(sq(s),addF(addF(mulF(sq(r),r),mulF(A,r)),B)))throw Error("curve");return[r,s]}
function scale(n,p){if(n<0)return scale(-n,[p[0],negF(p[1])]);let q=null;while(n){if(n&1)q=add(q,p);p=add(p,p);n>>=1}return q}
function point([a,b,z]){let p=add(add(scale(a,P),scale(b,Q)),add(z&1?T1:null,z&2?T2:null));if(!p)throw Error("identity");return[divF(F(1764),p[0]),divF(p[1],p[0])]}
function* choose(n,k,s=0,p=[]){if(!k){yield p;return}for(let i=s;i<=n-k;i++)yield*choose(n,k-1,i+1,[...p,i])}
function det3(M){let[a,b,c]=M;return a[0]*(b[1]*c[2]-b[2]*c[1])-a[1]*(b[0]*c[2]-b[2]*c[0])+a[2]*(b[0]*c[1]-b[1]*c[0])}
function zero(L){return L.reduce((s,p)=>s+p[0],0)===0&&L.reduce((s,p)=>s+p[1],0)===0&&L.reduce((s,p)=>s^p[2],0)===0}
const key=(x,y)=>x+","+y;
function reps(m){let R=[];for(let x=0;x<=m;x++)for(let y=-m;y<=m;y++)if(x>0||y>0)R.push([x,y]);return R}
function safe(A){let S=new Set(A.map(p=>key(...p))),pair=new Set();for(let i=0;i<A.length;i++)for(let j=i;j<A.length;j++){let x=A[i][0]+A[j][0],y=A[i][1]+A[j][1];if(S.has(key(-x,-y)))return false;pair.add(key(x,y))}for(let s of pair){let[x,y]=s.split(",").map(Number);if(pair.has(key(-x,-y)))return false}return true}
const gcdN=(a,b)=>b?gcdN(b,a%b):a;
function linear(m){let slopes=[[1,0],[0,1]];for(let a=1;a<=m;a++)for(let b=1;b<=m;b++)if(gcdN(a,b)===1)slopes.push([a,b]);
 slopes.sort((p,q)=>p[1]*q[0]-q[1]*p[0]);let R=reps(m),sets=new Map();
 for(let j=0;j+1<slopes.length;j++){let [a,b]=[slopes[j][0]+slopes[j+1][0],slopes[j][1]+slopes[j+1][1]];
  for(let sx of [-1,1])for(let sy of [-1,1]){let L=R.map(([x,y])=>{let v=sx*b*x+sy*a*y;if(!v)throw Error("tie");return v>0?[x,y]:[-x,-y]});let k=L.map(p=>key(...p)).join(";");sets.set(k,L)}}
 return sets}
let counts=[];
for(let m=1;m<=8;m++){let R=reps(m),S=linear(m),phi=0;for(let j=1;j<=m;j++)for(let i=1;i<=j;i++)if(gcdN(i,j)===1)phi++;
 if(S.size!==8*phi)throw Error("count");
 for(let L of S.values())if(!safe(L))throw Error("linear orientation");
 let exhaustive=null;
 if(m<=2){exhaustive=0;for(let b=0;b<1<<R.length;b++){let L=R.map(([x,y],i)=>b>>i&1?[-x,-y]:[x,y]);if(safe(L)){exhaustive++;if(!S.has(L.map(p=>key(...p)).join(";")))throw Error("nonlinear")}}if(exhaustive!==S.size)throw Error("exhaustive")}
 counts.push({m,points:4*(2*m+1)**2-1,capacity:2*(2*m+1)**2+1,orientations:S.size,exhaustive})}
let L=[];for(let a=-1;a<=1;a++)for(let b=-1;b<=1;b++)for(let z=0;z<4;z++)if(a||b||z)L.push([a,b,z]);let ps=L.map(point),D=ps.flat().reduce((s,v)=>s*v[1]/gcd(s,v[1]),1n),pts=ps.map(p=>p.map(v=>v[0]*(D/v[1])));let edges=[],quads=0;
for(let J of choose(L.length,4)){let[x,y]=pts[J[0]],M=J.slice(1).map(j=>{let[u,v]=pts[j];return[u-x,v-y,u*u+v*v-x*x-y*y]});if(M.every(r=>M[0][0]*r[1]===M[0][1]*r[0]))throw Error("collinear");let got=det3(M)===0n;if(got!==zero(J.map(i=>L[i])))throw Error("geometry");quads++;if(got)edges.push(J)}
for(let orient of linear(1).values()){let S=new Set(orient.map(p=>key(...p)));let Fset=new Set(L.map(([a,b,z],i)=>(a===0&&b===0||S.has(key(a,b)))?i:-1).filter(i=>i>=0));if(Fset.size!==19||edges.some(J=>J.every(i=>Fset.has(i))))throw Error("max safe geometry")}
console.log(JSON.stringify({status:"PASS",counts,geometry:{points:L.length,quadruples:quads,edges:edges.length,max_sets_verified:linear(1).size}},null,2));
