class Z {
 constructor(n,cap=100000){this.n=n;this.cap=cap;this.nodes=[null,null];this.uniq=new Map;this.U=new Map;this.D=new Map;this.S=new Map;this.L=new Map;this.C=new Map;this.H=new Map;}
 mk(v,a,b){if(!b)return a;let k=[v,a,b].join();if(this.uniq.has(k))return this.uniq.get(k);if(this.nodes.length-2>=this.cap)throw Error('node cap');let u=this.nodes.length;this.nodes.push([v,a,b]);this.uniq.set(k,u);return u;}
 top(u){return u>1?this.nodes[u][0]:this.n}
 split(u,v){return this.top(u)===v?this.nodes[u].slice(1):[u,0]}
 apply(a,b,minus=false){if(!a)return minus?0:b;if(!b)return a;if(a===b)return minus?0:a;let M=minus?this.D:this.U,k=a+','+b;if(M.has(k))return M.get(k);let v=Math.min(this.top(a),this.top(b)),[a0,a1]=this.split(a,v),[b0,b1]=this.split(b,v),r=this.mk(v,this.apply(a0,b0,minus),this.apply(a1,b1,minus));M.set(k,r);return r}
 sh(u){if(u<2)return 0;if(this.S.has(u))return this.S.get(u);let[v,a,b]=this.nodes[u],r=this.mk(v,this.apply(this.sh(a),b),this.sh(b));this.S.set(u,r);return r}
 layer(u,k){if(!u||k<0)return 0;if(u===1)return +(k===0);let key=u+','+k;if(this.L.has(key))return this.L.get(key);let[v,a,b]=this.nodes[u],r=this.mk(v,this.layer(a,k),this.layer(b,k-1));this.L.set(key,r);return r}
 count(u){if(u<2)return BigInt(u);if(this.C.has(u))return this.C.get(u);let[,a,b]=this.nodes[u],r=this.count(a)+this.count(b);this.C.set(u,r);return r}
 height(u){if(u<2)return u?0:-1;if(this.H.has(u))return this.H.get(u);let[,a,b]=this.nodes[u],r=Math.max(this.height(a),1+this.height(b));this.H.set(u,r);return r}
 has(u,s){while(u>1){let[v,a,b]=this.nodes[u],bit=1n<<BigInt(v);if(s&bit){s^=bit;u=b}else u=a}return u===1&&s===0n}
 reach(roots){let q=[...roots],seen=new Set;while(q.length){let u=q.pop();if(u<2||seen.has(u))continue;seen.add(u);q.push(...this.nodes[u].slice(1))}return seen.size}
 build(F){let M=new Map;this.buildCalls=0;let sort=E=>[...new Set(E)].sort((a,b)=>a<b?-1:a>b?1:0);let rec=(i,E)=>{if(E[0]===0n)return 0;if(i===this.n)return 1;let k=i+';'+E.join();if(M.has(k))return M.get(k);if(++this.buildCalls>this.cap)throw Error('build cap');let bit=1n<<BigInt(i),r=this.mk(i,rec(i+1,E.filter(e=>!(e&bit))),rec(i+1,sort(E.map(e=>e&~bit))));M.set(k,r);return r};return rec(0,sort(F))}
 solve(F){let safe=this.build(F),h=this.height(safe),P=[],next=0;for(let k=h;k>=0;k--){P[k]=this.apply(this.layer(safe,k),this.sh(next),true);next=P[k]}let row={n:this.n,height:h,safe:this.count(safe).toString(),losing:P.reduce((s,u)=>s+this.count(u),0n).toString(),rootP:this.has(P[0],0n),safeNodes:this.reach([safe]),losingNodes:this.reach(P),allocated:this.nodes.length-2,buildCalls:this.buildCalls};return [safe,P,row]}
}
function pop(s){let n=0;while(s){s&=s-1n;n++}return n}
function audit(n,F,check=false){let z=new Z(n),[safe,P,row]=z.solve(F);if(check){let M=new Map;function g(s){if(M.has(s))return M.get(s);let A=new Set;for(let i=0;i<n;i++){let b=1n<<BigInt(i);if(!(s&b)&&!F.some(e=>((s|b)&e)===e))A.add(g(s|b))}let j=0;while(A.has(j))j++;M.set(s,j);return j}g(0n);let total=0;for(let x=0;x<1<<n;x++){let s=BigInt(x),ok=!F.some(e=>(s&e)===e);if(z.has(safe,s)!==ok)throw Error('safe mismatch');if(ok){total++;if(z.has(P[pop(s)],s)!==(g(s)===0))throw Error('P mismatch')}}if(total!==M.size||BigInt(total)!==BigInt(row.safe))throw Error('count')}
return row}
function combos(a,k){let out=[];function rec(i,s){if(!k||s.length===k){out.push(s);return}for(let j=i;j<=a.length-(k-s.length);j++)rec(j+1,[...s,a[j]])}rec(0,[]);return out}
function board(n){let xy=Array.from({length:n*n},(_,i)=>[i%n,Math.floor(i/n)]),C=new Map;function gcd(a,b){return b?gcd(b,a%b):Math.abs(a)}
for(let i=0;i<xy.length;i++)for(let j=i+1;j<xy.length;j++)for(let k=j+1;k<xy.length;k++){let[x,y]=xy[i],[X,Y]=xy[j],[u,v]=xy[k],p=x*x+y*y,q=X*X+Y*Y,r=u*u+v*v,a=(X-x)*(v-y)-(u-x)*(Y-y),b,c;if(a){b=(q-p)*(v-y)-(r-p)*(Y-y);c=(X-x)*(r-p)-(u-x)*(q-p)}else{b=Y-y;c=x-X}let d=a*p-b*x-c*y,g=gcd(gcd(gcd(a,b),c),d)*((a||b||c)>0?1:-1),key=[a/g,b/g,c/g,d/g].join();if(!C.has(key))C.set(key,new Set);C.get(key).add(i).add(j).add(k)}
let E=[];for(let s of C.values())if(s.size>=4)E.push(...combos([...s].sort((a,b)=>a-b),4));return E}
function residual(V,E,S){let selected=new Set(S),ban=new Set,G=Array.from({length:5},()=>new Map);for(let e of E){let t=e.filter(x=>!selected.has(x));if(!t.length)throw Error('unsafe');if(t.length===1)ban.add(t[0]);else G[t.length].set(t.join(),t)}let A=Array.from({length:5},()=>new Map);for(let r=2;r<=4;r++)for(let e of G[r].values()){if(e.some(x=>ban.has(x)))continue;let bad=false;for(let k=2;k<r;k++)if(combos(e,k).some(t=>A[k].has(t.join())))bad=true;if(!bad)A[r].set(e.join(),e)}return [V.filter(x=>!selected.has(x)&&!ban.has(x)),A.flatMap(a=>[...a.values()])]}
function enc(H){let [V,E]=H,idx=new Map(V.map((v,i)=>[v,i]));return [V.length,E.map(e=>e.reduce((s,v)=>s|1n<<BigInt(idx.get(v)),0n))]}
let seed=9069;function rnd(){seed=(Math.imul(seed,1664525)+1013904223)>>>0;return seed/4294967296}
function choose(a){return a[Math.floor(rnd()*a.length)]}
function summary(rows){let s={positions:rows.length,safe:'0',losing:'0',safeNodes:0,losingNodes:0,allocated:0,buildCalls:0};for(let r of rows){for(let key of ['safe','losing'])s[key]=(BigInt(s[key])+BigInt(r[key])).toString();for(let key of ['safeNodes','losingNodes','allocated','buildCalls'])s[key]+=r[key]}return s}
let random=[];for(let i=0;i<200;i++){let n=1+Math.floor(rnd()*10),F=[];for(let r=2;r<=4;r++)for(let e of combos(Array.from({length:n},(_,i)=>i),r))if(rnd()<.08)F.push(e.reduce((s,v)=>s|1n<<BigInt(v),0n));random.push(audit(n,F,true))}
let small=[],E=board(5);for(let i=0;i<80;i++){let H=[Array.from({length:25},(_,j)=>j),E];while(H[0].length>12)H=residual(...H,[choose(H[0])]);small.push(audit(...enc(H),true))}
let paths=[];for(let n of [10,20,30,40,60]){try{paths.push(audit(n,Array.from({length:n-1},(_,i)=>3n<<BigInt(i)),n<=10))}catch(e){if(!['node cap','build cap'].includes(e.message))throw e;paths.push({n,capped:e.message})}}
let anchor=[];for(let m of [4,8,16,32]){try{anchor.push(audit(2*m+1,Array.from({length:m},(_,i)=>1n|1n<<BigInt(2*i+1)|1n<<BigInt(2*i+2)),m<=4))}catch(e){if(!['node cap','build cap'].includes(e.message))throw e;anchor.push({m,capped:e.message})}}
seed=9069;E=board(11);if(E.length!==95670||new Set(E.map(e=>e.join())).size!==95670)throw Error('edge count');let late=[];
for(let root of [[60,27],[0,12,20,60,93],[10,12,20,26,60,93]]){let H0=residual(Array.from({length:121},(_,i)=>i),E,root),rows=[],ext=[];for(let i=0;i<3;i++){let H=H0,S=[];while(H[0].length>16){let v=choose(H[0]);S.push(v);H=residual(...H,[v])}let row=audit(...enc(H),true);rows.push(row);ext.push({S,...row})}late.push({root,summary:summary(rows),extensions:ext})}
console.log(JSON.stringify({random:summary(random),small:summary(small),paths,anchor,late},null,2));
