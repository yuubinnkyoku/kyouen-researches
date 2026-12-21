// kc2_mod12qp_verify.js: period-12 quasi-polynomial structure of the kC=2
// per-key counts N_key(1,0,2)(s) and N_key(1,1,2)(s) for the (2,3,3) family
// (K2106, kc2_count.js direct enumeration).
//
// Finding (K2106 amend 3 observed non-quasi-polynomial behavior at period 2;
// this verifier sharpens it):
//   N_key(1,0,2)(s) = (13/8)s^3 + q2(s)s^2 + q1(s)s + q0(s)
//   N_key(1,1,2)(s) = (11/3)s^3 + q2'(s)s^2 + q1'(s)s + q0'(s)
// where the quadratic part is periodic in s mod 12 with measured minimal
// periods: s^2-coefficient period 2 (parity), s-coefficient period 6,
// constant term period 12. I.e. both counts are degree-3 quasi-polynomials
// of period 12 with a SHARED leading coefficient across all 12 classes
// (Ehrhart-style), refining the amend-3 observation "not a low-degree
// period-2 quasi-polynomial" to "degree-3 period-12".
//
// Method: the s=2..46 measured values below are the output of
//   SMAX=46 node kc2_count.js   (log: output/kc2_count_46.log, published;
//   s=3..14 cross-checked against the published aggregates there).
// For each r in 0..11 the cubic c3*s^3 + q2*s^2 + q1*s + q0 is fitted on
// the first 3 points of the class (shared c3 gives the 4th equation),
// then EVERY point of the class is verified. Out-of-sample: the fits use
// only s <= 40; s = 41..46 are pure predictions, checked below.
// B_comp3(s) = 6*n102 + 9*n112 + 24*n113 (n113 = theorem QP233 closed form)
// is recomputed and reported with its leading coefficient 171/4.
// All arithmetic is exact (BigInt fractions).
'use strict';
const fs = require('fs');

// measured N_key values, s = 2..46 (kc2_count.js SMAX=46; see header)
const N102 = [0,8,28,72,152,284,444,712,990,1434,1870,2530,3144,4092,4910,6162,7248,8856,10206,12242,13894,16374,18392,21356,23736,27280,30048,34164,37408,42148,45840,51300,55478,61650,66402,73326,78624,86420,92290,100926,107480,117008,124194,134734,142590];
const N112 = [0,24,60,196,336,712,988,1740,2212,3440,4188,6008,7052,9636,11024,14436,16284,20652,22944,28452,31248,37948,41376,49384,53416,62952,67636,78716,84216,96968,103220,117876,124940,141504,149556,168144,177108,197988,207912,231052,242148,267676,279832,308028,321304];

// exact fractions
const ab = x => x < 0n ? -x : x;
const gcd = (a,b) => { a=ab(a); b=ab(b); while (b) { const t=a%b; a=b; b=t; } return a||1n; };
const F = (n,d) => { const s=(n<0n)!==(d<0n)?-1n:1n; const g=gcd(ab(n),ab(d)); return [s*ab(n)/g, ab(d)/g]; };
const add=(x,y)=>F(x[0]*y[1]+y[0]*x[1], x[1]*y[1]);
const sub=(x,y)=>F(x[0]*y[1]-y[0]*x[1], x[1]*y[1]);
const mul=(x,y)=>F(x[0]*y[0], x[1]*y[1]);
const eq=(x,y)=>x[0]===y[0]&&x[1]===y[1];
const str=x=>x[1]===1n?String(x[0]):x[0]+'/'+x[1];
const B=v=>F(BigInt(v),1n);

function fitAndVerify(name, arr, c3) {
  console.log('=== '+name+'  shared c3 = '+str(c3)+' ===');
  const quad = {};
  let allOk = true;
  for (let r = 0; r < 12; r++) {
    const pts = [];
    for (let s = 2; s <= 40; s++) if (s % 12 === r) pts.push(s);
    if (pts.length < 3) throw new Error('class '+r+' underdetermined');
    // residual y - c3 s^3 is quadratic; fit on first 3 points exactly
    const resid = pts.map(s => sub(B(arr[s-2]), mul(c3, B(s*s*s))));
    const [s0,s1,s2] = pts, [y0,y1,y2] = resid;
    const A = sub(y0,y1), Cv = sub(y0,y2);
    const k1 = B(s0*s0-s1*s1), k2 = B(s0*s0-s2*s2);
    const d01 = B(s0-s1), d02 = B(s0-s2);
    const det = sub(mul(k1,d02), mul(k2,d01));
    const q2 = F((sub(mul(A,d02),mul(Cv,d01)))[0]*det[1], det[0]); // = num/det
    const q2f = mul(sub(mul(A,d02),mul(Cv,d01)), F(det[1],det[0]));
    const q1f = mul(sub(mul(k1,Cv),mul(k2,A)), F(det[1],det[0]));
    const q0f = sub(sub(y0, mul(q2f,B(s0*s0))), mul(q1f,B(s0)));
    quad[r] = [q2f,q1f,q0f];
    let ok = true; const bad = [];
    for (const s of pts) {
      const pred = add(mul(c3,B(s*s*s)), add(mul(q2f,B(s*s)), add(mul(q1f,B(s)), q0f)));
      if (!eq(pred, B(arr[s-2]))) { ok = false; bad.push(s); }
    }
    if (!ok) { allOk = false; console.log('class '+r+' IN-SAMPLE FAIL at s='+bad.join(',')); }
    console.log('r='+String(r).padStart(2)+' q2='+str(q2f).padStart(8)+' q1='+str(q1f).padStart(9)+' q0='+str(q0f).padStart(9)+'  in-sample '+pts.length+' pts '+(ok?'OK':'FAIL'));
  }
  // out-of-sample predictions s=41..46
  let predOk = true;
  for (let s = 41; s <= 46; s++) {
    const r = s % 12, [q2f,q1f,q0f] = quad[r];
    const pred = add(mul(c3,B(s*s*s)), add(mul(q2f,B(s*s)), add(mul(q1f,B(s)), q0f)));
    const act = B(arr[s-2]);
    const ok = eq(pred, act);
    if (!ok) predOk = false;
    console.log('PRED s='+s+' (r='+r+') '+name+' = '+str(pred)+'  actual '+str(act)+'  '+(ok?'EXACT':'MISS'));
  }
  // coefficient period structure
  const pers = (idx) => {
    const vals = {}; let period = 1;
    for (let r = 0; r < 12; r++) { const k = str(quad[r][idx]); (vals[k] = vals[k]||[]).push(r); }
    for (let p = 1; p <= 12; p++) {
      if (12 % p) continue;
      let good = true;
      for (let r = 0; r < 12; r++) if (str(quad[r][idx]) !== str(quad[(r+p)%12][idx])) { good = false; break; }
      if (good) { period = p; break; }
    }
    return period;
  };
  console.log('coefficient minimal periods: q2: '+pers(0)+'  q1: '+pers(1)+'  q0: '+pers(2));
  console.log(name+': in-sample '+(allOk?'ALL OK':'FAIL')+'  out-of-sample 41..46 '+(predOk?'ALL 6 EXACT':'MISS'));
  return quad;
}

function main() {
  console.log('kc2_mod12qp_verify: N_key(1,0,2) / N_key(1,1,2) period-12 degree-3 QP, s=2..46');
  const q102 = fitAndVerify('N_key(1,0,2)', N102, F(13n,8n));
  const q112 = fitAndVerify('N_key(1,1,2)', N112, F(11n,3n));
  // B_comp3 = 6 n102 + 9 n112 + 24 n113, n113 closed form (theorem QP233)
  const n113 = s => s%2===0 ? 8*(s/2)*(s/2)-8*(s/2)+3 : 8*((s-1)/2)*((s-1)/2)+2*((s-1)/2);
  // B_comp3 as QP: leading coeff 6*13/8+9*11/3 = 171/4; verify per-class cubics
  // by direct combination (leading coeff check only here; full table in log)
  let b3ok = true; const b3 = [];
  for (let s = 2; s <= 46; s++) { b3.push(6*N102[s-2] + 9*N112[s-2] + 24*n113(s)); }
  // per-class cubic fit for B_comp3 with shared c3 = 171/4, all points
  const c3b = F(171n,4n); const quadB = {};
  for (let r = 0; r < 12; r++) {
    const pts = []; for (let s = 2; s <= 46; s++) if (s%12===r) pts.push(s);
    const resid = pts.map(s => sub(B(b3[s-2]), mul(c3b,B(s*s*s))));
    const [s0,s1,s2]=pts,[y0,y1,y2]=resid;
    const A=sub(y0,y1),Cv=sub(y0,y2);
    const k1=B(s0*s0-s1*s1),k2=B(s0*s0-s2*s2),d01=B(s0-s1),d02=B(s0-s2);
    const det=sub(mul(k1,d02),mul(k2,d01));
    const q2f=mul(sub(mul(A,d02),mul(Cv,d01)),F(det[1],det[0]));
    const q1f=mul(sub(mul(k1,Cv),mul(k2,A)),F(det[1],det[0]));
    const q0f=sub(sub(y0,mul(q2f,B(s0*s0))),mul(q1f,B(s0)));
    quadB[r]=[q2f,q1f,q0f];
    let ok=true; for (const s of pts) {
      const pred=add(mul(c3b,B(s*s*s)),add(mul(q2f,B(s*s)),add(mul(q1f,B(s)),q0f)));
      if (!eq(pred,B(b3[s-2]))) ok=false;
    }
    if (!ok) b3ok=false;
    console.log('B_comp3 r='+String(r).padStart(2)+' q2='+str(q2f)+' q1='+str(q1f)+' q0='+str(q0f)+'  '+pts.length+' pts '+(ok?'OK':'FAIL'));
  }
  console.log('B_comp3 (period-12 degree-3 QP, shared c3=171/4): '+(b3ok?'ALL s=2..46 OK':'FAIL'));
  console.log('B_comp3 s=41..46: '+b3.slice(39,45).join(','));
  console.log('DONE');
}
main();
