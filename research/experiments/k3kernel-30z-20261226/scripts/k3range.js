'use strict';
// k3range.js — exact per-sub-case beta bounds for the BOUNDED grind sub-cases.
// For each sub-case with det != 0 (as polynomial in beta, family alpha=beta+d):
//   a = num_a/det, b = num_b/det must be integers with a >= 2, b >= 1.
//   - If deg(det) > deg(num_a): |a| < 2 beyond all roots of Q_a = 4 det^2 - num_a^2.
//   - If deg(det) == deg(num_a): |a - c_a| < 1/2 beyond roots of
//     P_a = dl^2 det^2 - 4 (num_a dl - nl det)^2, so a in {floor(c_a), ceil(c_a)};
//     then a = a* forces num_a - a* det = 0: bounded by Cauchy.
//   Same for b with threshold 1.
// beta_bound(sub-case) = max applicable Cauchy bound; global max over all.
function padd(p,q){const r=new Array(Math.max(p.length,q.length)).fill(0);for(let i=0;i<p.length;i++)r[i]+=p[i];for(let i=0;i<q.length;i++)r[i]+=q[i];return r;}
function pmul(p,q){const r=new Array(p.length+q.length-1).fill(0);for(let i=0;i<p.length;i++)for(let j=0;j<q.length;j++)r[i+j]+=p[i]*q[j];return r;}
function pscale(p,c){return p.map(x=>x*c);}
function psub(p,q){return padd(p,pscale(q,-1));}
function pdeg(p){for(let i=p.length-1;i>=0;i--)if(p[i]!==0)return i;return -1;}
function peval(p,x){let v=0;for(let i=p.length-1;i>=0;i--)v=v*x+p[i];return v;}
function coeffs(d){return {tw:[0,2*d,2],a2b2:[d*d,2*d],p:[d*d,2*d,2]};}
function build(T,d,s1,s2,s3,a1,a3){
  const c=coeffs(d);const R={},S={};
  if(T===1){
    R[1]=[pscale(c.tw,s1),pscale(c.a2b2,s1)];S[1]=[pscale(c.a2b2,a1),pscale(c.tw,-a1)];
    R[2]=[pscale(c.p,s2),[0]];S[2]=[[0],pscale(c.p,1)];
    R[3]=[pscale(c.tw,s3*a3),pscale(c.a2b2,-s3*a3)];S[3]=[c.a2b2,c.tw];
  }else{
    R[1]=[pscale(c.a2b2,s1*a1),pscale(c.tw,-s1*a1)];S[1]=[c.tw,c.a2b2];
    R[2]=[[0],pscale(c.p,s2)];S[2]=[pscale(c.p,1),[0]];
    R[3]=[pscale(c.a2b2,s3),pscale(c.tw,s3)];S[3]=[pscale(c.tw,a3),pscale(c.a2b2,-a3)];
  }
  return {R,S};
}
function cauchyBound(p){
  // all real roots rho satisfy |rho| <= 1 + max|c_i|/|c_n|
  const d=pdeg(p);if(d<0)return 0;
  const lead=Math.abs(p[d]);if(lead===0)return 0;
  let mx=0;for(let i=0;i<d;i++){const v=Math.abs(p[i]);if(v>mx)mx=v;}
  return 1+Math.floor(mx/lead);
}
let globalMax=0, nBounded=0, hist={};
const details=[];
for(const d of [1,3,9]){
  for(const T of [1,2]){
    for(const gi of [1,2]){
      const gj=gi===1?2:3;
      for(const s1 of [1,-1])for(const s2 of [1,-1])for(const s3 of [1,-1]){
        for(const a1 of [1,-1])for(const a3 of [1,-1]){
          const {R,S}=build(T,d,s1,s2,s3,a1,a3);
          for(const grhs of [9,-9]){
            const ga=psub(R[gi][0],R[gj][0]),gb=psub(R[gi][1],R[gj][1]);
            for(const pp of [1,2,3])for(const qq of [1,2,3]){
              if(pp===qq)continue;
              const za=psub(psub(psub(R[pp][0],S[pp][0]),R[qq][0]),S[qq][0]);
              const zb=psub(psub(psub(R[pp][1],S[pp][1]),R[qq][1]),S[qq][1]);
              for(const zt of [-6,-12]){
                const det=psub(pmul(ga,zb),pmul(gb,za));
                const num_a=psub(pscale(zb,grhs),pscale(gb,zt));
                const num_b=psub(pscale(ga,zt),pscale(za,grhs));
                const dd=pdeg(det),da=pdeg(num_a),db=pdeg(num_b);
                if(dd<0)continue; // dependent, handled separately
                if(da>dd||db>dd)throw new Error('dangerous?! '+[d,T,gi,s1,s2,s3,a1,a3,grhs,pp,qq,zt]);
                nBounded++;
                let betaBound=0;
                // a >= 2 condition
                if(dd>da){
                  const Q=psub(pmul(pscale(det,4),det),pmul(num_a,num_a));
                  betaBound=Math.max(betaBound,cauchyBound(Q));
                }else{
                  // dd == da (da <= dd and not >): c_a = nl/dl
                  const nl=num_a[da],dl=det[dd];
                  // P = dl^2 det^2 - 4 (num_a*dl - nl*det)^2
                  const W=psub(pscale(num_a,dl),pscale(det,nl)); // deg <= dd-1
                  const P=psub(pmul(pscale(det,dl*dl),det),pscale(pmul(W,W),4));
                  betaBound=Math.max(betaBound,cauchyBound(P));
                  // candidate a* values: integers within 1/2 of c_a = nl/dl
                  const ca=nl/dl;
                  const lo=Math.floor(ca-0.5),hi=Math.ceil(ca+0.5);
                  for(let as=lo;as<=hi;as++){
                    if(as<2)continue;
                    const Pa=psub(num_a,pscale(det,as));
                    betaBound=Math.max(betaBound,cauchyBound(Pa));
                  }
                }
                // b >= 1 condition
                if(dd>db){
                  const Q=psub(pmul(det,det),pmul(num_b,num_b));
                  betaBound=Math.max(betaBound,cauchyBound(Q));
                }else{
                  const nl=num_b[db],dl=det[dd];
                  const W=psub(pscale(num_b,dl),pscale(det,nl));
                  const P=psub(pmul(pscale(det,dl*dl),det),pscale(pmul(W,W),4));
                  betaBound=Math.max(betaBound,cauchyBound(P));
                  const cb=nl/dl;
                  const lo=Math.floor(cb-0.5),hi=Math.ceil(cb+0.5);
                  for(let bs=lo;bs<=hi;bs++){
                    if(bs<1)continue;
                    const Pb=psub(num_b,pscale(det,bs));
                    betaBound=Math.max(betaBound,cauchyBound(Pb));
                  }
                }
                if(betaBound>globalMax)globalMax=betaBound;
                const bucket=betaBound<=10?'<=10':betaBound<=100?'<=100':betaBound<=1000?'<=1000':betaBound<=10000?'<=1e4':betaBound<=100000?'<=1e5':betaBound<=1000000?'<=1e6':'>1e6';
                hist[bucket]=(hist[bucket]||0)+1;
                if(betaBound>100000)details.push({d,T,gi,s:[s1,s2,s3],a:[a1,a3],grhs,pp,qq,zt,betaBound});
              }
            }
          }
        }
      }
    }
  }
}
console.log('bounded sub-cases:',nBounded);
console.log('global max beta bound:',globalMax);
console.log('histogram:',JSON.stringify(hist));
for(const x of details.slice(0,20))console.log('LARGE bound:',JSON.stringify(x));
