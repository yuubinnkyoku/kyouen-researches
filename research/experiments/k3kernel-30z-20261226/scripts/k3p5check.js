// k3p5check.js — p^5 classes (p ≡ 1 mod 12, M = p^5 <= 1e9): verify unified mod-3 type
// (all three pairs take R from the same component family => all R same parity => no gap-9)
'use strict';
function isPrime(n){if(n<2)return false;for(let i=2;i*i<=n;i++)if(n%i===0)return false;return true}
const cmul=(z,w)=>[z[0]*w[0]-z[1]*w[1], z[0]*w[1]+z[1]*w[0]];
const cpow=(z,n)=>{let r=[1,0];for(let i=0;i<n;i++)r=cmul(r,z);return r};
const cscale=(z,s)=>[z[0]*s, z[1]*s];
let all = [];
for(let p=13; p<=63; p+=12){
  if(!isPrime(p)) continue;
  let pi=null;
  for(let a=Math.floor(Math.sqrt(p)); a>=1; a--){const b2=p-a*a,b=Math.round(Math.sqrt(b2));
    if(b>=1&&a*a+b*b===p&&a>b){pi=[a,b];break;}}
  const M=p**5;
  // three representation pairs: pi^5, pi^3*p, pi*p^2 (conjugates give the pairs)
  const zs=[cpow(pi,5), cscale(cpow(pi,3),p), cscale(pi,p*p)];
  // for each pair: which component ≡ 0 mod 3 (that one is S; other is R)
  const rParities=[], fams=[];
  for(const z of zs){
    const A=Math.abs(z[0]), B=Math.abs(z[1]);
    if(B%3===0&&A%3!==0){rParities.push(A%2);fams.push('Re');}
    else if(A%3===0&&B%3!==0){rParities.push(B%2);fams.push('Im');}
    else {rParities.push(-1);fams.push('INVALID');}
  }
  // class points for both A0 (sign choice does not change parity)
  // check all R-gaps even
  let gapsOK=true, minGap=Infinity;
  for(const A0 of [1,2]){
    const target=(3-A0)%3;
    const Rv=zs.map(z=>{let R0;const A=Math.abs(z[0]),B=Math.abs(z[1]);
      R0=(B%3===0)?A:B; return ((R0%3)+3)%3===target?R0:-R0;});
    for(let i=0;i<3;i++)for(let j=i+1;j<3;j++){
      const g=Math.abs(Rv[i]-Rv[j]);minGap=Math.min(minGap,g);
      if(g%2!==0)gapsOK=false;
      if(g===9)gapsOK=false;
    }
  }
  all.push({p,M,fams,unified:new Set(fams).size===1,paritySet:[...new Set(rParities)],gapsOK,minGap});
}
console.log(JSON.stringify(all,null,1));
