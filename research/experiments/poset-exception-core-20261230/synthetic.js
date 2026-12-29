function trial(n,adj,H){
const C=(a,b)=>a<b&&(a<0||b===n||adj[a][b]),X=S=>{let i=0;while(S.includes(i))i++;return i},M=f=>{let m=new Map;return (...a)=>{let k=JSON.stringify(a);if(!m.has(k))m.set(k,f(...a));return m.get(k)}},inside=(a,b)=>Array.from({length:n},(_,i)=>i).filter(i=>C(a,i)&&C(i,b)),B=H.reduce((a,b)=>a|b,0);
let g=M((a,b)=>X(inside(a,b).map(x=>g(a,x)^g(x,b))));
let norm=(t,I)=>{let z=0,A=[];for(let [a,b] of I){if(inside(a,b).some(x=>B>>x&1))A.push([a,b]);else z^=g(a,b)}return z^v(t,A)};
let v=M((t,I)=>{let vals=[];for(let j=0;j<I.length;j++){let [a,b]=I[j];for(let x of inside(a,b)){let u=t|(B&(1<<x));if(H.some(e=>(u&e)===e))continue;vals.push(norm(u,[...I.slice(0,j),[a,x],[x,b],...I.slice(j+1)]))}}return X(vals)});
let o=M(t=>{let vals=[];for(let x=0;x<n;x++){if(t>>x&1)continue;let u=t|1<<x;if(H.some(e=>(u&e)===e))continue;if(Array.from({length:n},(_,y)=>y).some(y=>(t>>y&1)&&!(C(x,y)||C(y,x))))continue;vals.push(o(u))}return X(vals)});
let a=norm(0,[[-1,n]]),b=o(0);if(a!==b)throw Error([a,b]);return a}
let seed=123,r=()=>((seed=Math.imul(seed,1664525)+1013904223>>>0)/4294967296);let wins=0;for(let k=0;k<200;k++){let n=8,P=Array.from({length:n},()=>r()),adj=P.map(a=>P.map(b=>a<b)),H=[];for(let i=0;i<n;i++)for(let j=i+1;j<n;j++)for(let l=j+1;l<n;l++)if(adj[i][j]&&adj[j][l]&&r()<.3)H.push(1<<i|1<<j|1<<l);wins+=!!trial(n,adj,H)}console.log(JSON.stringify({cases:200,nonzero:wins}))
