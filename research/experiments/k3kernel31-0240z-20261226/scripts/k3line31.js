'use strict';
// k3line31.js — dependent line analysis restricted to zt = -6 (B3 (3,1) kernel; superset check: no shape condition, so emptiness closes (3,1) a fortiori).
// Fix vs k3line.js: canonical particular solution a0 in [0, |da|) so that
// |a0| <= |GB/g| and |b0| <= |GA| + 9 (<= ~280). All filter thresholds
// (linear inequalities in t with coefficients <= ~270 and constants <= ~10^5)
// are then bounded by ~10^5, so scanning t in [-TB, TB] with TB = 150000
// covers every possible threshold; emptiness on this range + periodicity of
// the mod-3 conditions implies global emptiness.
function isPrime(n){if(n<2)return false;if(n%2===0)return n===2;if(n%3===0)return n===3;for(let i=5;i*i<=n;i+=6){if(n%i===0)return false;if(n%(i+2)===0)return false;}return true;}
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
function cauchyBound(p){const d=pdeg(p);if(d<0)return 0;const lead=Math.abs(p[d]);if(lead===0)return 0;let mx=0;for(let i=0;i<d;i++){const v=Math.abs(p[i]);if(v>mx)mx=v;}return 1+Math.floor(mx/lead);}
function intRoots(p){const d=pdeg(p);if(d<0)return [];const B=cauchyBound(p);const roots=[];for(let x=1;x<=B;x++)if(peval(p,x)===0)roots.push(x);return roots;}
function gcd2(x,y){x=Math.abs(x);y=Math.abs(y);while(y){const t=x%y;x=y;y=t;}return x;}

const TB=parseInt(process.argv[2]||'150000',10);
let depFeasible=0, skippedAB=0, linesEmpty=0, linesWithPoints=0;
const danger=[];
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
              for(const zt of [-6]){
                const det=psub(pmul(ga,zb),pmul(gb,za));
                if(pdeg(det)>=0)continue;
                const k=3*zt/grhs;
                const pa=psub(pscale(za,3),pscale(ga,k));
                const pb=psub(pscale(zb,3),pscale(gb,k));
                const common=intRoots(pa).filter(x=>intRoots(pb).includes(x));
                if(!common.length)continue;
                depFeasible++;
                for(const be of common){
                  const al=be+d;
                  if(al%3===0||be%3===0){skippedAB++;continue;}
                  const p=al*al+be*be;
                  if(!isPrime(p)||p%3!==2){skippedAB++;continue;}
                  const GA=peval(ga,be),GB=peval(gb,be);
                  const g=gcd2(GA,GB);
                  if(grhs%g!==0){linesEmpty++;continue;}
                  const da=GB/g; // a-step
                  // canonical particular solution: a0 in [0, |da|)
                  let a0=0,b0=0,found=false;
                  const daAbs=Math.abs(da)===0?1:Math.abs(da);
                  for(let x=0;x<daAbs;x++){
                    if(GB!==0&&(grhs-GA*x)%GB===0){a0=x;b0=(grhs-GA*x)/GB;found=true;break;}
                    if(GB===0&&GA*x===grhs){a0=x;b0=0;found=true;break;}
                  }
                  if(!found){linesEmpty++;continue;}
                  const db=-GA/g;
                  const a2b2=al*al-be*be,tw=2*al*be;
                  let pass=[];
                  for(let t=-TB;t<=TB;t++){
                    const a=a0+da*t,b=b0+db*t;
                    if(!(a>b&&b>=1))continue;
                    if(T===1){if(!(b%3===0&&a%3!==0))continue;}else{if(!(a%3===0&&b%3!==0))continue;}
                    const rv1=T===1?tw*a+a2b2*b:Math.abs(a2b2*a-tw*b);
                    const rv2=T===1?p*a:p*b;
                    const rv3=T===1?Math.abs(tw*a-a2b2*b):a2b2*a+tw*b;
                    if(rv1===0||rv2===0||rv3===0)continue;
                    if(rv1%3===0||rv2%3===0||rv3%3===0)continue;
                    let ok=false;
                    for(const A0 of [1,2]){let good=true;for(const m of [1,2,3]){const rv=m===1?rv1:m===2?rv2:rv3;const sm=m===1?s1:m===2?s2:s3;const want=(rv%3===(3-A0)%3)?1:-1;if(sm!==want){good=false;break;}}if(good){ok=true;break;}}
                    if(!ok)continue;
                    if((a2b2*a-tw*b)*a1<=0)continue;
                    if((tw*a-a2b2*b)*a3<=0)continue;
                    pass.push({t,a,b});
                  }
                  if(pass.length===0){linesEmpty++;}
                  else{
                    linesWithPoints++;
                    danger.push({d,T,gi,gj,s:[s1,s2,s3],a:[a1,a3],grhs,zt,be,al,p,GA,GB,a0,b0,da,db,n:pass.length,tmin:pass[0].t,tmax:pass[pass.length-1].t,sample:pass.slice(0,5)});
                  }
                }
              }
            }
          }
        }
      }
    }
  }
}
console.log('TB='+TB);
console.log('feasible dependent instances:',depFeasible,' skipped (invalid alpha,beta):',skippedAB);
console.log('lines empty after domain+type+mod3+sigma+abs:',linesEmpty);
console.log('lines with passing points:',linesWithPoints);
for(const L of danger){
  console.log(`d${L.d} T${L.T} gap(${L.gi},${L.gj}) s[${L.s}] a[${L.a}] g${L.grhs} z${L.zt/3} be=${L.be} al=${L.al} p=${L.p} line ${L.GA}a+${L.GB}b=${L.grhs} base(${L.a0},${L.b0}) step(${L.da},${L.db}) npass=${L.n} t in [${L.tmin},${L.tmax}]`);
  for(const s of L.sample)console.log(`   t=${s.t} a,b=${s.a},${s.b} q=${s.a*s.a+s.b*s.b}`);
}
