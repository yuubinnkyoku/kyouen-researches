'use strict';
// Count m=h^2 root-2-integral solutions per even h two ways:
// (1) direct sigma-scan enumeration, (2) divisor-pair formula:
//     N(h) = #{(e,f): 1 <= e <= 2a-1, f | u^2, 2^e*f < 2^a*u} where h = 2^a*u, u odd
// (d = t-h = 2^e*f even divisor of h^2 with d < h; b-h = h^2/d; parity forces v2(d) in [1,2a-1])
function divisors(n){const out=[];for(let i=1;i*i<=n;i++){if(n%i===0){out.push(i);if(i!==n/i)out.push(n/i);}}return out;}
function formula(h){let a=0,u=h;while(u%2===0){u/=2;a++;}
  if(a===0)return 0; // odd h: no solutions
  const u2=u*u; let cnt=0;
  for(const f of divisors(u2))for(let e=1;e<=2*a-1;e++){const d=Math.pow(2,e)*f;if(d<h&&d>0)cnt++;}
  return cnt;}
function scanCount(h){let cnt=0;const sig=h; // m=h^2 => sigma=h (must be even => h even)
  if(h%2!==0)return 0;
  const den0=2*h-sig; if(den0<=0)return 0;
  const pole=sig*h/den0, tStart=Math.floor(pole)+1;
  for(let t=tStart;t<1e9;t++){const den=den0*t-sig*h;if(den<=0)continue;
    const num=h*sig*(t+h-sig);
    if(num<=0){if(t>tStart+2&&t+h-sig<=0)break;continue;}
    if(num%den!==0){if(t-tStart>2e6)break;continue;}
    const b=num/den;
    if(b<=t){if(t-tStart>1000)break;continue;}
    if((b-t)%2!==0)continue;
    if((sig-t-b)%2!==0)continue;
    if(h*sig===h*h)cnt++;
    if(t-tStart>5e6)break;}
  return cnt;}
let mism=0, totS=0, totF=0;
const per=[];
for(let h=2;h<=200;h+=2){const s=scanCount(h), f=formula(h); totS+=s; totF+=f;
  if(s!==f){mism++;if(mism<5)per.push({h,s,f});}}
console.log(JSON.stringify({hmax:200, totScan:totS, totFormula:totF, mismatches:mism, examples:per}));
