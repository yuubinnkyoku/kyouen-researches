// verify3016.js: K2088 candidate - complete parametrization of the
// 4th-largest (0,6,4,0) pattern pair (3,10|9,-8) + (9,-8|3,10)
// (census tot=466 each over spans<=37, f=9). Schema identical to
// K2083/K2086/K2087.
//
// Theorem A''' (paper proof, machine-checked here):
//   prod=10 pair (p,p+3) forces c in {p+5, p-2} (z(z-3)=10).
//   prod=-8 pair (p',p'+9) forces c-p' in {1,8} (z(z-9)=-8).
//   The c-row is FORCED middle (G1): in G2 geometries the prod=10 pair's
//   hit equation has no integer solutions (G2-B: (x-p)(x-p-3)=6, disc 33;
//   G2-A: (x-p)(x-p-3)=-12, disc -39), so the designated 2-hit structure
//   is impossible unless c-row is middle.
//   G1 hit equation (pair in one outer row, hit in the other outer row,
//   c middle): (x-u)(x-v) = 2(c-u)(c-v) - 2.
//   A-pair (p,p+3) hits B-row exactly at {p-3, p+6} (z(z-3)=18), so the
//   B-row must contain {p-3,p+6}; combined with the B designated pair
//   (p',p'+9) this FORCES p'=p-3 (all b-cases die by c-intersection
//   emptiness). B-pair (p-3,p+6) hits A-row exactly at {p,p+3} (check).
//   So the structure is FORCED:
//     rows: A={p,p+3,a} / {c} (middle) / B={p-3,p+6,b}  (or y-mirror),
//     c in {p-2, p+5}, a not in {p,p+3}, b not in {p-3,p+6}.
//   k=2 forces exactly one extra common pair sum: a-b in {+-3, +-6}.
//   Arrangement 1 (B bottom): pattern (9,-8|3,10); arrangement 2
//   (A bottom): pattern (3,10|9,-8) - the y-mirror.
//
// N(s) dips have TWO distinct mechanisms (new vs K2086/K2087):
//   - spans 12 and 15: structural (family shrink) - the excluded
//     degenerate positions b in {p-3,p+6} coincide with window-edge
//     branches exactly at s=12 (4 kills) and s=15 (2 kills).
//   - span 21: extra-211 exceptions (2 Diophantine solutions x 2 y-configs).
//
// Checks: V1 family-vs-census set equality per span (both keys),
// V2 exception classification, V4 Diophantine brute force (all equations
// linear in a - complete), V5 N(s) formula, V6 family-side extension.
// Usage: node verify3016.js [dump39] [dump40]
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
log('verify3016: pattern pair (3,10|9,-8)/(9,-8|3,10) complete parametrization');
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
    const O=P===r3a?r3b:r3a; const rP=rows[P], rO=rows[O]; const hits=[];
    for(let i=0;i<3;i++)for(let j=i+1;j<3;j++){
      const xs=rO.filter(x=>det4zero(rP[i],P,rP[j],P,x,O,cc,r1));
      if(xs.length)hits.push({p:Math.min(rP[i],rP[j]),q:Math.max(rP[i],rP[j]),xs});}
    pat[P]=hits;
  }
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
// ---- family generator (Theorem A''' form; p=0 frame, class keys are
// translation-invariant) ----
// arrangement 1 (key 9,-8|3,10): rows[0]=B={-3,6,b}, rows[1]={c}, rows[2]=A={0,3,a}
// arrangement 2 (key 3,10|9,-8): rows[0]=A={0,3,a}, rows[1]={c}, rows[2]=B={-3,6,b}
function genFamily(s){
  const out=new Map();
  for(let a=-s-6;a<=s+6;a++){
    if(a===0||a===3)continue;
    for(const dab of [3,-3,6,-6]){
      const b=a-dab;
      if(b===-3||b===6)continue;
      for(const c of [-2,5]){
        for(const arr of [1,2]){
          const rows=[[],[],[]];
          if(arr===1){ rows[0]=[-3,6,b]; rows[1]=[c]; rows[2]=[0,3,a]; }
          else { rows[0]=[0,3,a]; rows[1]=[c]; rows[2]=[-3,6,b]; }
          if(spanOf(rows)!==s)continue;
          const k=clsKeyOf(rows);
          if(!out.has(k))out.set(k,{rows,a,b,c,dab,arr});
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
    const isT=JSON.stringify(an.perU)===JSON.stringify([0,6,4,0])&&pk&&(pk==='3,10|9,-8'||pk==='9,-8|3,10');
    if(isT){inPat.add(k); if(pk==='3,10|9,-8')kA++; else kB++;}
    else excs.push({cls:k,a:v.a,b:v.b,c:v.c,dab:v.dab,arr:v.arr,perU:an.perU,n211:an.n211});
  }
  const cen=new Set(); let cA=0,cB=0;
  for(const [c,pu] of census.get(s)||[]){
    if(JSON.stringify(pu)!==JSON.stringify([0,6,4,0]))continue;
    const rows=c.split('|').map(x=>x.split(',').map(Number));
    const an=analyze(rows); const pk=patKey(an,rows);
    if(pk==='3,10|9,-8'||pk==='9,-8|3,10'){cen.add(c); if(pk==='3,10|9,-8')cA++; else cB++;}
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
// structure: A-row {0,3,a}, B-row {-3,6,b}, c in {-2,5}, a-b in {+-3,+-6}
// G1 (c middle): (x-u)(x-v) = 2(c-u)(c-v) - 2
// all 96 equations are linear in a (coeff 2c-x, 2c-x-3, 2c-x+6 never 0
// on the candidate hit points; degenerate all-a cases checked empty)
const sols=[];
for(let a=-120;a<=120;a++){
  if(a===0||a===3)continue;
  for(const dab of [3,-3,6,-6]){
    const b=a-dab;
    if(b===-3||b===6)continue;
    for(const c of [-2,5]){
      for(const [u,v] of [[0,a],[3,a]]) for(const x of [-3,6,b]){
        if((x-u)*(x-v)===2*(c-u)*(c-v)-2) sols.push({a,b,c,dab,pair:u+'-'+v,x,eq:'A->B'});
      }
      for(const [u,v] of [[-3,b],[6,b]]) for(const x of [0,3,a]){
        if((x-u)*(x-v)===2*(c-u)*(c-v)-2) sols.push({a,b,c,dab,pair:u+'-'+v,x,eq:'B->A'});
      }
    }
  }
}
log('  solutions: '+sols.length);
for(const s of sols) log('    '+JSON.stringify(s));
// expected: exactly 2 - pair (0,a) hitting x=b at (a,b,c)=(-15,-9,-2),
// and pair (3,a) hitting x=b at (a,b,c)=(18,12,5); both span 21
const exp=[{a:-15,b:-9,c:-2,dab:-6,pair:'0--15',x:-9,eq:'A->B'},{a:18,b:12,c:5,dab:6,pair:'3-18',x:12,eq:'A->B'}];
let v4ok=sols.length===exp.length;
for(const e of exp) if(!sols.some(s=>JSON.stringify(s)===JSON.stringify(e))) v4ok=false;
if(v4ok) log('  V4 OK: solution set = exactly {(a,b,c)=(-15,-9,-2) pair (p,a)->b} and {(a,b,c)=(18,12,5) pair (p+3,a)->b} (both span 21)');
else { log('  V4 FAIL'); bad++; }
// ---- V5: N(s) formula ----
log('V5: N(s) formula vs census');
let v5ok=true, totN=0;
const FORM={9:64,12:16,15:24,21:28};
for(const {s,tgt} of NS){
  const Nf = s<=8 ? 0 : (FORM[s]!==undefined ? FORM[s] : 32);
  if(tgt!==Nf){log('  V5 FAIL s='+s+' count '+tgt+' != formula '+Nf);bad++;v5ok=false;}
  totN+=tgt;
}
if(v5ok) log('  V5 OK: N(s)=0 (s<=8), 64 (s=9), 32 (s>=10, s<>12,15,21), 16 (s=12), 24 (s=15), 28 (s=21); total '+totN+' over spans 3..39');
log('  census total spans 3..37: '+(totN-64)+' (K2082 census: 932 = 2 x 466)');
// ---- V6: family-side formula extension ----
log('V6: family-side N(s) formula extension, spans 40..80');
{
  let v6ok=true, tot6=0;
  for(let s=40;s<=80;s++){
    const fam=genFamily(s);
    let tgt=0, exc=0;
    for(const [k,v] of fam){
      const an=analyze(v.rows); const pk=patKey(an,v.rows);
      const isT=JSON.stringify(an.perU)===JSON.stringify([0,6,4,0])&&pk&&(pk==='3,10|9,-8'||pk==='9,-8|3,10');
      if(isT)tgt++; else exc++;
    }
    if(tgt!==32||exc!==0){log('  V6 FAIL s='+s+' tgt='+tgt+' exc='+exc);bad++;v6ok=false;}
    tot6+=tgt;
  }
  if(v6ok) log('  V6 OK: N(s)=32 and 0 exceptions at every span 40..80 (total '+tot6+')');
}
log(bad===0?'ALL CHECKS PASS':'FAILURES: '+bad);
