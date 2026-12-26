'use strict';
// diagnostic: dump every candidate that passes integrality+domain+type+mod3+sigmaCons,
// grouped by sub-case signature, to identify the sub-cases with integral solution families.
function isPrime(n){if(n<2)return false;if(n%2===0)return n===2;if(n%3===0)return n===3;for(let i=5;i*i<=n;i+=6){if(n%i===0)return false;if(n%(i+2)===0)return false;}return true;}
function buildComponents(T,al,be,sig,abs1,abs3){
  const a2b2=al*al-be*be,tw=2*al*be,p=al*al+be*be;let R={},S={};
  if(T===1){
    R[1]=[sig[1]*tw,sig[1]*a2b2];S[1]=[abs1*a2b2,-abs1*tw];
    R[2]=[sig[2]*p,0];S[2]=[0,p];
    R[3]=[sig[3]*abs3*tw,-sig[3]*abs3*a2b2];S[3]=[a2b2,tw];
  }else{
    R[1]=[sig[1]*abs1*a2b2,-sig[1]*abs1*tw];S[1]=[tw,a2b2];
    R[2]=[0,sig[2]*p];S[2]=[p,0];
    R[3]=[sig[3]*a2b2,sig[3]*tw];S[3]=[abs3*tw,-abs3*a2b2];
  }
  return {R,S};
}
function solve2(ga,gb,za,zb,grhs,zrhs){
  const det=ga*zb-gb*za;if(det===0)return null;
  const na=grhs*zb-gb*zrhs,nb=ga*zrhs-grhs*za;
  if(na%det!==0||nb%det!==0)return null;
  return [na/det,nb/det];
}
const BMAX=parseInt(process.argv[2]||'100000',10);
const out=[];
const abIter=[];
for(const d of [1,3,9])for(let be=1;be<=BMAX;be++)abIter.push([be+d,be]);
abIter.push([8,1],[7,2],[5,4]);
for(const [al,be] of abIter){
  if(al%3===0||be%3===0)continue;
  const p=al*al+be*be;if(!isPrime(p)||p%3!==2)continue;
  const a2b2=al*al-be*be,tw=2*al*be;
  for(const T of [1,2]){
    for(const gapPair of [[1,2],[2,3]]){
      const gi=gapPair[0],gj=gapPair[1];
      for(const s1 of [1,-1])for(const s2 of [1,-1])for(const s3 of [1,-1]){
        const sig={1:s1,2:s2,3:s3};
        for(const abs1 of [1,-1])for(const abs3 of [1,-1]){
          const comp=buildComponents(T,al,be,sig,abs1,abs3);
          const R=comp.R,S=comp.S;
          for(const grhs of [9,-9]){
            const gca=R[gi][0]-R[gj][0],gcb=R[gi][1]-R[gj][1];
            for(const pp of [1,2,3])for(const qq of [1,2,3]){
              if(pp===qq)continue;
              const zca=R[pp][0]-S[pp][0]-R[qq][0]-S[qq][0];
              const zcb=R[pp][1]-S[pp][1]-R[qq][1]-S[qq][1];
              for(const zt of [-6,-12]){
                const sol=solve2(gca,gcb,zca,zcb,grhs,zt);
                if(!sol)continue;
                const a=sol[0],b=sol[1];
                if(!(a>b&&b>=1))continue;
                if(T===1){if(!(b%3===0&&a%3!==0))continue;}
                else{if(!(a%3===0&&b%3!==0))continue;}
                const rv={1:T===1?tw*a+a2b2*b:Math.abs(a2b2*a-tw*b),2:T===1?p*a:p*b,3:T===1?Math.abs(tw*a-a2b2*b):a2b2*a+tw*b};
                if(rv[1]%3===0||rv[2]%3===0||rv[3]%3===0)continue;
                let ok=false;
                for(const A0 of [1,2]){
                  let good=true;
                  for(const m of [1,2,3]){const want=(rv[m]%3===(3-A0)%3)?1:-1;if(sig[m]!==want){good=false;break;}}
                  if(good){ok=true;break;}
                }
                if(!ok)continue;
                let absOk=true;
                if((a2b2*a-tw*b)*abs1<=0)absOk=false;
                if((tw*a-a2b2*b)*abs3<=0)absOk=false;
                const q=a*a+b*b;const qp=isPrime(q);
                out.push({al,be,d:al-be,a,b,T,gap:gapPair,pp,qq,sig:[s1,s2,s3],abs:[abs1,abs3],grhs,zt,z:zt/3,absOk,qp,q,p,M:p*p*q});
              }
            }
          }
        }
      }
    }
  }
}
const groups={};
for(const o of out){
  const k=JSON.stringify([o.T,o.gap,o.pp,o.qq,o.sig,o.abs,o.grhs,o.zt,o.absOk,o.qp]);
  (groups[k]=groups[k]||[]).push(o);
}
console.log('type+mod3+sigmaCons passers:',out.length,' distinct sub-cases:',Object.keys(groups).length);
for(const k of Object.keys(groups)){
  const v=groups[k];const o=v[0];
  console.log(`T${o.T} gap(${o.gap[0]},${o.gap[1]}) p${o.pp}q${o.qq} sig[${o.sig}] abs[${o.abs}] grhs${o.grhs} z${o.z} absOk=${o.absOk} qprime=${o.qp} n=${v.length}`);
  for(const w of v.slice(0,4)) console.log(`   al,be=${w.al},${w.be} a,b=${w.a},${w.b} q=${w.q} M=${w.M}`);
}
