const gcd=(a,b)=>b===0n?(a<0n?-a:a):gcd(b,a%b);
const F=(a,b=1n)=>{a=BigInt(a);b=BigInt(b);if(!b)throw Error("zero denominator");let g=gcd(a,b);if(b<0n)g=-g;return[a/g,b/g]};
const plus=(a,b)=>F(a[0]*b[1]+b[0]*a[1],a[1]*b[1]),neg=a=>[-a[0],a[1]],sub=(a,b)=>plus(a,neg(b)),mul=(a,b)=>F(a[0]*b[0],a[1]*b[1]),div=(a,b)=>F(a[0]*b[1],a[1]*b[0]),eq=(a,b)=>a[0]===b[0]&&a[1]===b[1],sq=a=>mul(a,a);
const P=[F(5),F(35)],T=[F(0),F(-20)],A=F(-4),B=F(160),C=F(400);
function add(p,q){if(!p)return q;if(!q)return p;let[x,y]=p,[z,w]=q;if(eq(x,z)&&eq(y,neg(w)))return null;let m=eq(x,z)?div(plus(plus(mul(F(3),sq(x)),mul(F(-8),x)),B),mul(F(2),y)):div(sub(w,y),sub(z,x));let r=sub(sub(sub(sq(m),A),x),z),s=sub(mul(m,sub(x,r)),y);if(!eq(sq(s),plus(plus(plus(mul(sq(r),r),mul(A,sq(r))),mul(B,r)),C)))throw Error("curve");return[r,s]}
function scale(n,p){if(n<0)return scale(-n,[p[0],neg(p[1])]);let q=null;while(n){if(n&1)q=add(q,p);p=add(p,p);n>>=1}return q}
function point(k){let p=add(scale(k[0],P),scale(k[1],T));if(!p)throw Error("identity");let d=plus(p[0],F(5));return[div(F(25),d),div(p[1],d)]}
function* choose(n,k,s=0,p=[]){if(!k){yield p;return}for(let i=s;i<=n-k;i++)yield*choose(n,k-1,i+1,[...p,i])}
function det3(M){let[a,b,c]=M;return a[0]*(b[1]*c[2]-b[2]*c[1])-a[1]*(b[0]*c[2]-b[2]*c[0])+a[2]*(b[0]*c[1]-b[1]*c[0])}
function zero(L){return L.reduce((s,p)=>s+p[0],0)===0&&L.reduce((s,p)=>s+p[1],0)%5===0}
const witness=[[2,3],[0,2],[-1,2],[0,4],[-1,0],[0,3],[-1,1],[-1,4],[2,2]];
const E=["0167","0236","0457","1278","1468","3478","5678"],Q="0124",coeff=[-1,2,4,3,3,-2,-4];
for(let i=0;i<9;i++)if(5*+Q.includes(String(i))!==E.reduce((s,e,j)=>s+coeff[j]*+e.includes(String(i)),0))throw Error("certificate");
if(scale(5,T)!==null||[1,2,3,4].some(k=>!scale(k,T)))throw Error("torsion");if(!eq(add(P,P)[0],F(345,196)))throw Error("double");
let seed=9042;function rnd(){seed=(Math.imul(seed,1664525)+1013904223)>>>0;return seed/2**32}
let pool=[];for(let n=-6;n<=6;n++)for(let z=0;z<5;z++)if(n||z)pool.push([n,z]);let boards=[witness];for(let i=0;i<20;i++){let L=pool.slice();for(let j=L.length-1;j>0;j--){let k=Math.floor(rnd()*(j+1));[L[j],L[k]]=[L[k],L[j]]}boards.push(L.slice(0,5+Math.floor(rnd()*10)))}
let quads=0,quints=0,edges=0;for(let [b,L] of boards.entries()){let ps=L.map(point),D=ps.flat().reduce((s,v)=>s*v[1]/gcd(s,v[1]),1n);let pts=ps.map(p=>p.map(v=>D/v[1]*v[0]));if(new Set(pts.map(p=>p.join(","))).size!==L.length)throw Error("collision");let actual=new Set();for(let K of choose(L.length,4)){let[x,y]=pts[K[0]],M=K.slice(1).map(j=>{let[u,v]=pts[j];return[u-x,v-y,u*u+v*v-x*x-y*y]});if(M.every(r=>M[0][0]*r[1]===M[0][1]*r[0]))throw Error("4 collinear");let got=det3(M)===0n;if(got!==zero(K.map(i=>L[i])))throw Error("circle");quads++;if(got){edges++;actual.add(K.join(","))}}if(!b&&JSON.stringify([...actual].map(x=>x.replaceAll(",","")))!==JSON.stringify(E))throw Error("witness");for(let K of choose(L.length,5)){if([...choose(5,4)].every(J=>actual.has(J.map(j=>K[j]).join(","))))throw Error("5 concyclic");quints++}}
console.log(JSON.stringify({status:"PASS",boards:boards.length,quadruples:quads,quintuples:quints,edges,witness_edges:E.length,incidence_coordinates:9,torsion_order:5,double_x:"345/196"},null,2));
