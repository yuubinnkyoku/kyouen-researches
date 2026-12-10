// verify3015.js: K2087 candidate - complete parametrization of the
// 3rd-largest (0,6,4,0) pattern pair (3,18|7,8) + (7,8|3,18)
// (census tot=482 each, f=8). Schema identical to K2083/K2086.
//
// Theorem A'' (paper proof, machine-checked here):
//   prod=18 pair (p,p+3) forces c in {p+6, p-3}; its c-circle hits the
//   other 3-row only in G2-B geometry (outer pair, middle hit row) at
//   columns {p-2, p+5} (disc 49; G1 disc 145 non-square, G2-A disc < 0).
//   prod=8 pair (p',p'+7) forces c in {p'+8, p'-1}; hits only in G2-A
//   (middle pair) at {p'+2, p'+5} (disc 9; G1 disc < 0).
//   Hence A-row (d3) outer, B-row (d7) middle, c-row outer, and the
//   B-row must contain {p-2, p+5}: all assignments but p'=p-2 die by
//   empty c-intersection. So the structure is FORCED:
//     rows: {p,p+3,a} (outer) / {p-2,p+5,b} (middle) / {c} (outer),
//     c in {p+6, p-3}, a not in {p,p+3}, b not in {p-2,p+5}.
//   k=2 forces exactly one extra common pair sum: |a-b| in {2,5}.
//   Row order: pattern (3,18|7,8) iff c-row is BELOW both 3-rows
//   (y=2); the y-mirror (c-row y=0) gives pattern (7,8|3,18).
//
// Checks: V1 family-vs-census set equality per span (both keys),
// V2 exception classification, V4 Diophantine brute force over the
// non-designated-pair hit equations, V5 N(s) formula.
// Usage: node verify3015.js [dump39] [dump40]
'use strict';
const fs = require('fs');
function det4zero(x1,y1,x2,y2,x3,y3,x4,y4){
  const r=[[x1*x1+y1*y1,x1,y1,1],[x2*x2+y2*y2,x2,y2,1],[x3*x3+y3*y3,x3,y3,1],[x4*x4+y4*y4,x4,y4,1]];
  let d=0;
  for(let j=0;j<4;j++){
    const m=[];
    for(let rr=1;rr<4;rr++){const row=[];for(let kk=0;kk<4;kk++)if(kk!==j)row.push(r[rr][kk]);m.push(row);}
    const d3=m[0][0]*(m[1][1]*m[2][2]-m[1][2]*m[2][1])-m[0][1]*(m[1][0]*m[2][2]-m[1][2]*m[2][0])+m[0][2]*(m[1][0]*m[2][1]-m[1][1]*m[2][0]);
    d += ((j%2===0)?1:-1)*r[0][j]*d3;
  }
  return d===0;
}
const dump39 = process.argv[2] || 'output/classes133_39.json';
const dump40 = process.argv[3] || 'output/classes133_40.json';
const cls39 = JSON.parse(fs.readFileSync(dump39,'utf8'));
const cls40 = JSON.parse(fs.readFileSync(dump40,'utf8'));
let bad = 0;
const log = (s) => console.log(s);
log('verify3015: pattern pair (3,18|7,8)/(7,8|3,18) complete parametrization');
log('  dumps: '+dump39+' ('+cls39.length+'), '+dump40+' ('+cls40.length+')');

function analyze(rows){
  const r3a=rows.findIndex(r=>r.length===3);
  const r3b=rows.findIndex((r,i)=>r.length===3&&i!==r3a);
  const r1=rows.findIndex(r=>r.length===1);
  const cc=rows[r1][0];
  const atoms=[];
  for(const P of [r3a,r3b]){
    const O=P===r3a?r3b:r3a; const rP=rows[P], rO=rows[O];
    for(let i=0;i<3;i++)for(let j=i+1;j<3;j++)for(let ii=0;ii<3;ii++)
      if(det4zero(rP[i],P,rP[j],P,rO[ii],O,cc,r1))
        atoms.push({w:0,pts:[[rP[i],P],[rP[j],P],[rO[ii],O],[cc,r1]]});
  }
  { const A=rows[r3a],B=rows[r3b];
    for(let i=0;i<3;i++)for(let j=i+1;j<3;j++){const sa=A[i]+A[j];
      for(let k=0;k<3;k++)for(let l=k+1;l<3;l++)if(B[k]+B[l]===sa)
        atoms.push({w:1,pts:[[A[i],r3a],[A[j],r3a],[B[k],r3b],[B[l],r3b]]});}}
  const uSet=[]; rows.forEach((r,y)=>r.forEach(x=>uSet.push(x+','+y)));
  const keyOf=pts=>{const s=new Set(pts.map(p=>p[0]+','+p[1]));let m=0;uSet.forEach((u,i)=>{if(s.has(u))m|=1<<i;});return m;};
  const masks=atoms.map(a=>({m:keyOf(a.pts),w:a.w}));
  const full=(1<<7)-1; const comps=[0,0,0,0];
  for(let i=0;i<masks.length;i++)for(let j=i+1;j<masks.length;j++){
    const mij=masks[i].m|masks[j].m;
    for(let k=j+1;k<masks.length;k++)if((mij|masks[k].m)===full)comps[masks[i].w+masks[j].w+masks[k].w]++;}
  const pat={};
  for(const P of [r3a,r3b]){
    const O=P===r3a?r3b:r3a; const rP=rows[P],rO=rows[O]; const hits=[];
    for(let i=0;i<3;i++)for(let j=i+1;j<3;j++){
      const xs=rO.filter(x=>det4zero(rP[i],P,rP[j],P,x,O,cc,r1));
      if(xs.length)hits.push({p:Math.min(rP[i],rP[j]),q:Math.max(rP[i],rP[j]),xs});}
    pat[P]=hits;}
  return {perU:comps,pat,n211:atoms.filter(a=>a.w===0).length};
}
function patKey(an,rows){
  const r3a=rows.findIndex(r=>r.length===3);
  const r3b=rows.findIndex((r,i)=>r.length===3&&i!==r3a);
  const r1=rows.findIndex(r=>r.length===1);
  const cc=rows[r1][0];
  const hA=an.pat[r3a],hB=an.pat[r3b];
  if(!(hA.length===1&&hB.length===1&&hA[0].xs.length===2&&hB[0].xs.length===2))return null;
  const mk=h=>(h.q-h.p)+','+((cc-h.p)*(cc-h.q));
  return mk(hA[0])+'|'+mk(hB[0]);
}
function clsKeyOf(rows){
  let mn=Infinity; rows.forEach(r=>r.forEach(c=>{if(c<mn)mn=c;}));
  return rows.map(r=>r.slice().sort((a,b)=>a-b).map(c=>c-mn).join(',')).join('|');
}
function spanOf(rows){
  let mn=Infinity,mx=-Infinity; rows.forEach(r=>r.forEach(c=>{if(c<mn)mn=c;if(c>mx)mx=c;}));
  return mx-mn;
}
// ---- family generator (Theorem A'' form) ----
// arrangement 1 (key 3,18|7,8): rows[0]={p,p+3,a}, rows[1]={p-2,p+5,b}, rows[2]={c}
// arrangement 2 (key 7,8|3,18): rows[0]={c}, rows[1]={p-2,p+5,b}, rows[2]={p,p+3,a}
function genFamily(s){
  const out=new Map();
  for(let p=-s;p<=s;p++){
    for(let a=-s-3;a<=s+3;a++){
      if(a===p||a===p+3)continue;
      for(let b=-s-3;b<=s+3;b++){
        if(b===p-2||b===p+5)continue;
        const dab=Math.abs(a-b);
        if(dab!==2&&dab!==5)continue;
        for(const c of [p+6,p-3]){
          for(const arr of [1,2]){
            const rows=[[],[],[]];
            if(arr===1){ rows[0]=[p,p+3,a]; rows[1]=[p-2,p+5,b]; rows[2]=[c]; }
            else { rows[0]=[c]; rows[1]=[p-2,p+5,b]; rows[2]=[p,p+3,a]; }
            if(spanOf(rows)!==s)continue;
            const k=clsKeyOf(rows);
            if(!out.has(k))out.set(k,{rows,p,a,b,c,arr});
          }
        }
      }
    }
  }
  return out;
}
// ---- census ----
const censusOf=(cls)=>{const M=new Map();for(const c of cls){if(!M.has(c.span))M.set(c.span,new Map());M.get(c.span).set(c.cls,c.perU);}return M;};
const cen39=censusOf(cls39), cen40=censusOf(cls40);
const census=new Map();
for(const [s,M] of cen39) census.set(s,M);
for(const [s,M] of cen40) if(!census.has(s)) census.set(s,M);

log('V1/V2: family vs census, spans 3..39');
let totPat=0, totExc=0, famTot=0;
const NS=[];
for(let s=3;s<=39;s++){
  const fam=genFamily(s); famTot+=fam.size;
  const inPat=new Set(); const excs=[];
  let kA=0,kB=0;
  for(const [k,v] of fam){
    const an=analyze(v.rows); const pk=patKey(an,v.rows);
    const isT=JSON.stringify(an.perU)===JSON.stringify([0,6,4,0])&&pk&&(pk==='3,18|7,8'||pk==='7,8|3,18');
    if(isT){inPat.add(k); if(pk==='3,18|7,8')kA++; else kB++;}
    else excs.push({cls:k,p:v.p,a:v.a-v.p,b:v.b-v.p,c:v.c-v.p,arr:v.arr,perU:an.perU,n211:an.n211});
  }
  const cen=new Set(); let cA=0,cB=0;
  for(const [c,pu] of census.get(s)||[]){
    if(JSON.stringify(pu)!==JSON.stringify([0,6,4,0]))continue;
    const rows=c.split('|').map(x=>x.split(',').map(Number));
    const an=analyze(rows); const pk=patKey(an,rows);
    if(pk==='3,18|7,8'||pk==='7,8|3,18'){cen.add(c); if(pk==='3,18|7,8')cA++; else cB++;}
  }
  const missing=[...cen].filter(x=>!inPat.has(x));
  const extra=[...inPat].filter(x=>!cen.has(x));
  if(missing.length||extra.length){ log('  V1 FAIL s='+s+' missing='+JSON.stringify(missing.slice(0,3))+' extra='+JSON.stringify(extra.slice(0,3))); bad++; }
  totPat+=inPat.size; totExc+=excs.length;
  NS.push({s,fam:fam.size,tgt:inPat.size,exc:excs.length});
  log('  s='+s+' fam='+fam.size+' target='+inPat.size+' ('+kA+'/'+kB+') exc='+excs.length+(excs.length?' '+JSON.stringify(excs.slice(0,6)):''));
}
log('  totals: fam='+famTot+' target='+totPat+' exc='+totExc);
// ---- V4: Diophantine brute force over the non-designated-pair hit equations ----
log('V4: extra-211 Diophantine brute force, a in [-120,120] (p=0 frame)');
// structure: A-row (outer) {0,3,a}, B-row (middle) {-2,5,b}, c in {6,-3}, |a-b| in {2,5}
// A-pairs (outer) hit B (middle) via G2-B: 2(x-p)(x-q) = (c-p)(c-q)+2
// B-pairs (middle) hit A (outer) via G2-A: (x-p)(x-q) = -2-(c-p)(c-q)
const sols=[];
for(let a=-120;a<=120;a++){
  if(a===0||a===3)continue;
  for(const db of [2,5]) for(const sgn of [1,-1]){
    const b=a+sgn*db; if(b===-2||b===5)continue;
    for(const c of [6,-3]){
      // A-row pairs (0,a),(3,a): hits x in B-row {-2,5,b} via G2-B
      for(const [p,q] of [[0,a],[3,a]]) for(const x of [-2,5,b]){
        if(2*(x-p)*(x-q)===(c-p)*(c-q)+2) sols.push({a,b,c,pair:p+'-'+q,x,eq:'G2B/A'});
      }
      // B-row pairs (-2,b),(5,b): hits x in A-row {0,3,a} via G2-A
      for(const [p,q] of [[-2,b],[5,b]]) for(const x of [0,3,a]){
        if((x-p)*(x-q)===-2-(c-p)*(c-q)) sols.push({a,b,c,pair:p+'-'+q,x,eq:'G2A/B'});
      }
    }
  }
}
log('  solutions: '+sols.length);
for(const s of sols) log('    '+JSON.stringify(s));
// expected: exactly 2 - pair (0,a) hitting x=b at (a,b,c)=(15,13,6),
// and pair (3,a) hitting x=b at (a,b,c)=(-12,-10,-3)
const exp=[{a:15,b:13,c:6,pair:'0-15',x:13,eq:'G2B/A'},{a:-12,b:-10,c:-3,pair:'3--12',x:-10,eq:'G2B/A'}];
let v4ok=sols.length===exp.length;
for(const e of exp) if(!sols.some(s=>JSON.stringify(s)===JSON.stringify(e))) v4ok=false;
if(v4ok) log('  V4 OK: solution set = exactly {(a,b,c)=(15,13,6) pair (p,a)->b} and {(a,b,c)=(-12,-10,-3) pair (p+3,a)->b}');
else { log('  V4 FAIL'); bad++; }
// ---- V5: N(s) formula ----
log('V5: N(s) formula vs census');
let v5ok=true, totN=0;
const FORM={8:64,9:28,10:24,11:28,12:28,13:28,17:28};
for(const {s,tgt} of NS){
  const Nf = s<=7 ? 0 : (FORM[s]!==undefined ? FORM[s] : 32);
  if(tgt!==Nf){log('  V5 FAIL s='+s+' count '+tgt+' != formula '+Nf);bad++;v5ok=false;}
  totN+=tgt;
}
if(v5ok) log('  V5 OK: N(s)=0 (s<=7), 64 (s=8), 28 (s=9), 24 (s=10), 28 (s=11,12,13), 32 (s>=14, s<>17), 28 (s=17); total '+totN+' over spans 3..39');
log('  census total spans 3..37: '+(totN-64)+' (K2082 census: 964 = 2 x 482)');
// ---- V6: family-side formula extension (no census needed; Theorem A'' is
// universal, so the family generator + pattern filter is valid at any span) ----
log('V6: family-side N(s) formula extension, spans 40..80');
{
  let v6ok=true, tot6=0;
  for(let s=40;s<=80;s++){
    const fam=genFamily(s);
    let tgt=0, exc=0;
    for(const [k,v] of fam){
      const an=analyze(v.rows); const pk=patKey(an,v.rows);
      const isT=JSON.stringify(an.perU)===JSON.stringify([0,6,4,0])&&pk&&(pk==='3,18|7,8'||pk==='7,8|3,18');
      if(isT)tgt++; else exc++;
    }
    if(tgt!==32||exc!==0){log('  V6 FAIL s='+s+' tgt='+tgt+' exc='+exc);bad++;v6ok=false;}
    tot6+=tgt;
  }
  if(v6ok) log('  V6 OK: N(s)=32 and 0 exceptions at every span 40..80 (total '+tot6+')');
}
log(bad===0?'ALL CHECKS PASS':'FAILURES: '+bad);
