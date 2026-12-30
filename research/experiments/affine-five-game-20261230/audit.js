function audit(){
 const n=25,N=1<<n,F=N-1,V=Array.from({length:n},(_,i)=>[i%5,Math.floor(i/5)]);
 const d3=(a,b,c,d,e,f,g,h,i)=>a*(e*i-f*h)-b*(d*i-f*g)+c*(d*h-e*g);
 const lowIndex=x=>31-Math.clz32(x&-x);
 const result=[];
 for(const A of [[1,0,0,1],[-2,-1,-1,1]]){
  const [a,b,c,d]=A,G=[a*a+c*c,a*b+c*d,b*b+d*d],T=V.map(([x,y])=>[a*x+b*y,c*x+d*y]);
  const E1=[],E2=[];
  for(let i=0;i<n;i++)for(let j=i+1;j<n;j++)for(let k=j+1;k<n;k++)for(let l=k+1;l<n;l++){
   const [x,y]=V[i],p=[V[j][0]-x,V[j][1]-y],q=[V[k][0]-x,V[k][1]-y],r=[V[l][0]-x,V[l][1]-y];
   const cr=(u,v)=>u[0]*v[1]-u[1]*v[0];
   const f=([u,v])=>G[0]*u*u+2*G[1]*u*v+G[2]*v*v;
   const coef=cr(p,q)*f(r)-cr(p,r)*f(q)+cr(q,r)*f(p);
   const [X,Y]=T[i],u=T[j][0]-X,v=T[j][1]-Y,w=T[k][0]-X,z=T[k][1]-Y,s=T[l][0]-X,t=T[l][1]-Y;
   const direct=d3(u,v,u*u+v*v,w,z,w*w+z*z,s,t,s*s+t*t);
   if((coef===0)!==(direct===0))throw Error("geometry");
   const m=(1<<i)|(1<<j)|(1<<k)|(1<<l);if(coef===0)E1.push(m);if(direct===0)E2.push(m);
  }
  // Bottom-up: subset zeta Boolean propagation of forbidden-state markers.
  const g=new Uint8Array(N);
  for(const e of E2)g[e]=255;
  for(let h=1;h<N;h*=2)for(let i=0;i<N;i+=h*2)for(let j=i;j<i+h;j++)g[j+h]|=g[j];
  let legal=0;
  for(let s=F;s>=0;s--){if(g[s]===255)continue;let seen=0;for(let m=F^s;m;m&=m-1){const z=g[s|(m&-m)];if(z!==255)seen|=1<<z;}g[s]=lowIndex(~seen);legal++;}
  // Top-down: test only original forbidden edges incident to added point.
  const inc=Array.from({length:n},()=>[]);for(const e of E1)for(let m=e;m;m&=m-1)inc[lowIndex(m)].push(e);
  const memo=new Uint8Array(N);memo.fill(255);let visited=0;
  function sg(s){if(memo[s]!==255)return memo[s];let seen=0;for(let m=F^s;m;m&=m-1){const bit=m&-m,i=lowIndex(bit),t=s|bit;let ok=true;for(const e of inc[i])if((t&e)===e){ok=false;break;}if(ok)seen|=1<<sg(t);}visited++;return memo[s]=lowIndex(~seen);}
  const root=sg(0);if(root!==g[0]||visited!==legal)throw Error("root/count");for(let i=0;i<N;i++)if(g[i]!==memo[i])throw Error("state mismatch "+i);
  const winningMoves=V.map((_,i)=>i).filter(i=>g[1<<i]===0);
  result.push({A,G,edges:E1.length,legal,root,winningMoves,allStatesMatch:true});
 }
 return result;
}
console.log(JSON.stringify(audit(),null,2));
