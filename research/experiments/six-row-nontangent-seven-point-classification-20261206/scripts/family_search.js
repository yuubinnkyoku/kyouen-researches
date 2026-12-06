// family_search.js — complete search for non-tangent exactly-7 circle families on 6×m.
// Enumerates by the two largest distinct chords (t*, t'), row-gap g in {1,2,3} between
// them, and which side of the max row the second-max lies:
//   branch A (second at d*+2g): t*^2-t'^2 = 4g(d*+g)  -> d* = (t*^2-t'^2)/(4g)-g
//   branch B (second across 0): t*^2-t'^2 = 4g(g-d*)  -> d* = g-(t*^2-t'^2)/(4g) (0<=d*<g)
// (branch B with t'=t* is the tied-max pair at d=+-g.)
// Candidate (R,d*) -> chord profile at d=d*+2k (k in [-8,8]) -> placements b=2y*+-d*,
// dedupe (R,b), evaluate exactly-7 non-tangent counts for m in [mMin,mMax].
'use strict';
function isqrt(n){if(n<0)return -1;let r=Math.floor(Math.sqrt(n));while(r*r>n)r--;while((r+1)*(r+1)<=n)r++;return r;}
function search(T){
  const seen=new Set(),cands=[];let pairs=0,hits=0;
  function add(ts,dst){
    pairs++;
    const tsq=ts*ts,R=tsq+dst*dst,prof=[];
    for(let k=-8;k<=8;k++){const d=dst+2*k,q2=R-d*d;
      if(q2>=0){const r=isqrt(q2);if(r*r===q2)prof.push({k,t:r});}}
    if(prof.length<4)return;
    let any=false;
    for(let lo=-8;lo<=3;lo++){let occ=0,tang=false;
      for(let k=lo;k<lo+6;k++){const p=prof.find(x=>x.k===k);
        if(p){if(p.t===0)tang=true;else occ++;}}
      if(occ>=4&&!tang)any=true;}
    if(!any)return;
    hits++;
    for(let ys=0;ys<=5;ys++)for(const sgn of[1,-1]){
      const b=2*ys-sgn*dst,key=R+':'+b;
      if(seen.has(key))continue;seen.add(key);
      cands.push({R,b,tstar:ts,dstar:dst});}
  }
  for(let ts=3;ts<=T;ts++){const tsq=ts*ts;
    for(let tp=1;tp<=ts;tp++){const diff=tsq-tp*tp;
      if(diff===0){for(let g=1;g<=3;g++)add(ts,g);continue;}
      for(let g=1;g<=3;g++){const q=4*g;
        if(diff%q!==0)continue;
        const h=diff/q;
        if(h-g>=0)add(ts,h-g);
        if(h>0&&h<=g)add(ts,g-h);}}}
  return {cands,pairs,hits};
}
function evalFamily(R,b,mMin,mMax){
  const t=new Array(6).fill(null);let tangent=false;
  for(let y=0;y<6;y++){const d=2*y-b,q=R-d*d;
    if(q>=0){const r=isqrt(q);if(r*r===q){t[y]=r;if(r===0)tangent=true;}}}
  if(tangent)return{tangent:true,counts:null};
  const occ=[];for(let y=0;y<6;y++)if(t[y]!==null&&t[y]>0)occ.push(t[y]);
  if(occ.length<4)return{tangent:false,counts:null};
  occ.sort((a,b2)=>a-b2);
  const counts={};
  for(let m=mMin;m<=mMax;m++){const S=2*(m-1);let c=0;
    for(let s=0;s<=S;s++){let N=0;
      for(const tt of occ){if(tt%2===s%2){if(tt<=s)N++;if(tt<=S-s)N++;}}
      if(N===7)c++;}
    counts[m]=c;}
  return{tangent:false,occ,counts};
}
const T=parseInt(process.argv[2]||'6000',10),mMin=parseInt(process.argv[3]||'11',10),mMax=parseInt(process.argv[4]||'6000',10);
const t0=Date.now();
const {cands,pairs,hits}=search(T);
const out=[];
for(const c of cands){const ev=evalFamily(c.R,c.b,mMin,mMax);
  if(ev.counts){const entries=Object.entries(ev.counts).filter(e=>e[1]>0);
    const total=entries.reduce((a,e)=>a+e[1],0);
    if(total>0)out.push({R:c.R,b:c.b,tstar:c.tstar,dstar:c.dstar,occ:ev.occ,r2:c.R/4,
      firstM:Math.min(...entries.map(e=>+e[0])),
      maxC:Math.max(...Object.values(ev.counts)),atMax:ev.counts[mMax],
      curve:Object.fromEntries(entries)});}}
out.sort((a,b2)=>a.R-b2.R||a.b-b2.b);
console.error(`T=${T} pairs=${pairs} hits=${hits} cands=${cands.length} familiesWith7=${out.length} time=${((Date.now()-t0)/1000).toFixed(1)}s`);
console.log(JSON.stringify(out));
