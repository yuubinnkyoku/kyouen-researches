'use strict';
// k3dep.js — analyze the dependent (det == 0) sub-cases: z-eq = lambda(beta)*gap-eq.
// Solutions need zt = lambda(beta)*grhs, i.e. lambda(beta) in {+-2/3, +-4/3}.
// lambda = z_a/g_a = z_b/g_b (rational function). Find all integer beta >= 1
// with 3*z_a = k*g_a and 3*z_b = k*g_b for k in {+-2, +-4} (cross-multiplied,
// consistent with zt/grhs = k/3). Report feasible beta per sub-case.
function padd(p,q){const r=new Array(Math.max(p.length,q.length)).fill(0);for(let i=0;i<p.length;i++)r[i]+=p[i];for(let i=0;i<q.length;i++)r[i]+=q[i];return r;}
function pmul(p,q){const r=new Array(p.length+q.length-1).fill(0);for(let i=0;i<p.length;i++)for(let j=0;j<q.length;j++)r[i+j]+=p[i]*q[j];return r;}
function pscale(p,c){return p.map(x=>x*c);}
function psub(p,q){return padd(p,pscale(q,-1));}
function pdeg(p){for(let i=p.length-1;i>=0;i--)if(p[i]!==0)return i;return -1;}
function peval(p,x){let v=0;for(let i=p.length-1;i>=0;i--)v=v*x+p[i];return v;}
function pstr(p){const d=pdeg(p);if(d<0)return '0';const parts=[];for(let i=d;i>=0;i--){if(p[i]===0)continue;parts.push(p[i]+(i===0?'':i===1?'*be':'*be^'+i));}return parts.join(' + ');}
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
// integer roots of polynomial with integer coeffs, scan up to Cauchy bound
function cauchyBound(p){
  const d=pdeg(p);if(d<0)return 0;
  let lead=p[d];if(lead<0)lead=-lead;
  let mx=0;for(let i=0;i<d;i++){const v=Math.abs(p[i]);if(v>mx)mx=v;}
  return Math.floor(mx/lead)+1;
}
function intRoots(p){
  const d=pdeg(p);if(d<0)return [];
  const B=cauchyBound(p);const roots=[];
  for(let x=1;x<=B;x++)if(peval(p,x)===0)roots.push(x);
  return roots;
}
let depTotal=0, depFeasible=0, depFeasibleList=[];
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
                if(pdeg(det)>=0)continue;
                depTotal++;
                // dependent: need zt = lambda*grhs with lambda = za/ga = zb/gb.
                // cross-multiplied integer conditions: k = 3*zt/grhs in {+-2,+-4}
                const k=3*zt/grhs; // integer in {2,-2,4,-4}
                // conditions: 3*za(beta) = k*ga(beta) and 3*zb(beta) = k*gb(beta)
                const pa=psub(pscale(za,3),pscale(ga,k));
                const pb=psub(pscale(zb,3),pscale(gb,k));
                const ra=intRoots(pa),rb=intRoots(pb);
                const common=ra.filter(x=>rb.includes(x));
                if(common.length){
                  depFeasible++;
                  depFeasibleList.push({d,T,gi,gj,s:[s1,s2,s3],a:[a1,a3],grhs,zt,k,beta:common,ga:pstr(ga),gb:pstr(gb),za:pstr(za),zb:pstr(zb)});
                }
              }
            }
          }
        }
      }
    }
  }
}
console.log('dependent sub-cases:',depTotal);
console.log('with feasible integer beta:',depFeasible);
for(const f of depFeasibleList.slice(0,50)){
  console.log(`d${f.d} T${f.T} gap(${f.gi},${f.gj}) s[${f.s}] a[${f.a}] g${f.grhs} z${f.zt/3} k=${f.k} beta=${f.beta}`);
  console.log(`   gap: ${f.ga} a + ${f.gb} b = ${f.grhs}`);
  console.log(`   z  : ${f.za} a + ${f.zb} b = ${f.zt}`);
}
