// Spot verification of the three new 9e7 frontier spans with the
// constructive BigInt combo system (third independent system).
'use strict';
const cw = require('./combo_windows.js');

// BigInt Pollard-rho factorization
function gcd(a,b){while(b){[a,b]=[b,a%b];}return a;}
function powmod(b,e,m){b%=m;let r=1n;while(e>0n){if(e&1n)r=r*b%m;b=b*b%m;e>>=1n;}return r;}
function isPrime(n){
  if(n<2n)return false;
  for(const p of [2n,3n,5n,7n,11n,13n,17n,19n,23n,29n,31n,37n]){if(n===p)return true;if(n%p===0n)return false;}
  let d=n-1n,r=0n;while(d%2n===0n){d/=2n;r++;}
  for(const a of [2n,3n,5n,7n,11n,13n,17n,19n,23n,29n,31n,37n]){
    let x=powmod(a,d,n);if(x===1n||x===n-1n)continue;
    let ok=false;for(let i=1n;i<r;i++){x=x*x%n;if(x===n-1n){ok=true;break;}}
    if(!ok)return false;
  }
  return true;
}
function pollard(n){
  if(n%2n===0n)return 2n;
  let c=1n;
  while(true){
    let x=2n,y=2n,d=1n;
    while(d===1n){x=(x*x+c)%n;y=(y*y+c)%n;y=(y*y+c)%n;d=gcd(x>y?x-y:y-x,n);}
    if(d!==n)return d;
    c++;
  }
}
function factor(n){
  if(n===1n)return[];
  if(isPrime(n))return[n];
  const d=pollard(n);
  return[...factor(d),...factor(n/d)].sort((a,b)=>a<b?-1:1);
}
function factorPairs(n){
  const f=factor(n);const out=[];let i=0;
  while(i<f.length){let j=i;while(j<f.length&&f[j]===f[i])j++;out.push([f[i],j-i]);i=j;}
  return out;
}

const spans=[73923069,63977712,64888833];
for(const s of spans){
  const n=BigInt(s)*BigInt(s)+8n;
  const fp=factorPairs(n);
  // D,S from factorization
  let D=1,S=1,v2=0;const split=[];const fac=[];
  for(const [p,e] of fp){fac.push([p,e].map(x=>x));}
  for(const [p,e] of fp){
    if(p===2n){v2=Number(e);continue;}
    const m8=Number(p%8n);
    if(m8===1){D*=e+1;split.push([p,e]);if(e%2===1)S=0;}
    else if(m8===3){if(e%2===1){console.log('s='+s+' INERT ODD - impossible');}}
    else console.log('s='+s+' IMPOSSIBLE residue p='+p);
  }
  const multFormula=(D-S)/2;
  // constructive system
  const facNum=fp.map(([p,e])=>[Number(p),Number(e)]);
  const r=cw.spanCombos(s,n,facNum);
  // verify each hit: norm + window conditions
  let normOK=0,winOK=0;
  for(const h of r.hits){
    if(h.X*h.X-2n*h.W*h.W===n)normOK++;
    if(h.W>0n&&h.W<h.X/2n&&BigInt(s)<h.X&&h.X<2n*BigInt(s)&&h.X%2n===BigInt(s)%2n&&h.W>=h.X-BigInt(s))winOK++;
  }
  console.log('s='+s+' n='+n);
  console.log('  fac='+fp.map(([p,e])=>p+'^'+e).join(' * ')+'  v2='+v2);
  console.log('  split='+split.map(([p,e])=>p+'^'+e).join(' * ')+' D='+D+' S='+S+' -> formula mult='+multFormula);
  console.log('  constructive: combos='+r.combos+' hits='+r.hits.length+' losers='+r.losers+' selfConj='+r.selfConj+' normOK='+normOK+' winOK='+winOK);
  console.log('  MATCH='+(r.hits.length===multFormula&&normOK===r.hits.length&&winOK===r.hits.length));
  for(const h of r.hits)console.log('    hit: X='+h.X+' W='+h.W+' -> (a1,a2)=('+h.a1+','+h.a2+')'+(h.self?' SELF':''));
}
