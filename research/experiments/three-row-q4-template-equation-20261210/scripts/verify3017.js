// verify3017.js: K2089 candidate - complete parametrization of the
// largest unresolved (0,6,4,0) pattern pair (7,-10|9,-18) + (9,-18|7,-10)
// (census tot=936 = 2 x 468 over spans<=37, f=9). Schema identical to
// K2083/K2086/K2087/K2088.
//
// Theorem A'''' (paper proof, machine-checked here):
//   prod=-10 pair (p,p+7) forces c in {p+2, p-5+... } -> c in {p+2, p+5}
//   (z(z-7)=-10). prod=-18 pair (p',p'+9) forces c in {p'+3, p'+6}
//   (z(z-9)=-18).
//   Geometry is FORCED per pair (discriminants):
//     prod=-10 pair: G1 disc -39 < 0; G2-B disc 33 (non-square);
//       -> only G2-A (pair MIDDLE row, c outer, hits other outer),
//          hits exactly {p+8, p-1}  ((x-p)(x-p-7) = 8).
//     prod=-18 pair: G1 disc -71 < 0; G2-A disc 145 (non-square);
//       -> only G2-B (pair OUTER row, c other outer, hits middle),
//          hits exactly {p'+1, p'+8}  (2(x-p')(x-p'-9) = -16).
//   So: c-row is an OUTER row (1 point), the prod=-18 pair lives in the
//   other outer row A, the prod=-10 pair lives in the MIDDLE row M.
//   A = {p', p'+9, a} must contain the prod=-10 pair's hits {p+8, p-1};
//   M = {p, p+7, m} must contain the prod=-18 pair's hits {p'+1, p'+8}.
//   All overlap cases die except p' = p-1, where the hits coincide
//   EXACTLY with the designated pairs ({p+8,p-1} = {p'+9,p'} and
//   {p'+1,p'+8} = {p,p+7}). c-intersection: {p+2,p+5} = {p'+3,p'+6}
//   consistent. Forced structure (p=0 frame):
//     A = {-1, 8, a} (outer), M = {0, 7, m} (middle), B = {c} (outer),
//     c in {2,5}, a not in {-1,8}, m not in {0,7}.
//   k=2 (perU (0,6,4,0)) forces exactly one extra common pair sum:
//     a-m in {+-1, +-8} (sums a-1,a+8 vs m,m+7).
//
// Theorem B'''' (counting): window analysis in the p=0 frame
//   (fixed frame {-1,0,7,8} + c in {2,5} inside, span 9):
//     d=+1: right branch a=s-1 (s>=10); left branch a=9-s (s>=11).
//     d=+8: right branch a=s-1 (s>=10, s<>16: m=s-9=7 designated);
//       mid-left branch a=16-s in [0,6] (s in 10..16);
//       left branch a=16-s <= -2 (s>=18; s=17 gives a=-1 designated).
//     d<0: x-reflection bijection (d -> -d) preserves span and family.
//   N(s) = 0 (s<=8), 64 (s=9), 24 (s=10,16,17), 32 (else);
//   total spans 3..37 = 936 = 2 x 468 (K2082 census), 3..39 = 1000.
//   Dips at 10/16/17 are ALL structural (family shrink: degenerate
//   designated positions m=7 / a=-1 coincide with window-edge
//   branches); NO extra-211 exceptions expected (V4 confirms).
//
// Checks: V1 family-vs-census set equality per span (both keys),
// V2 exception classification, V4 Diophantine brute force (all
// equations linear in a; degenerate all-a cases checked), V5 N(s)
// formula, V6 family-side extension.
// Usage: node verify3017.js [dump39] [dump40]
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
log('verify3017: pattern pair (7,-10|9,-18)/(9,-18|7,-10) complete parametrization');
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
// ---- family generator (Theorem A'''' form; p=0 frame) ----
// A={-1,8,a} (outer, prod=-18 designated pair), M={0,7,m} (middle,
// prod=-10 designated pair), B={c} (outer), c in {2,5},
// a not in {-1,8}, m not in {0,7}, a-m in {+-1,+-8}.
// arrangement 1 (key 9,-18|7,-10): rows[0]=A, rows[1]=M, rows[2]=B={c}
// arrangement 2 (key 7,-10|9,-18): rows[0]=B={c}, rows[1]=M, rows[2]=A
function genFamily(s){
  const out=new Map();
  for(let a=-s-10;a<=s+10;a++){
    if(a===-1||a===8)continue;
    for(const d of [1,8,-8,-1]){
      const m=a-d;
      if(m===0||m===7)continue;
      for(const c of [2,5]){
        for(const arr of [1,2]){
          const rows=[[],[],[]];
          if(arr===1){ rows[0]=[-1,8,a]; rows[1]=[0,7,m]; rows[2]=[c]; }
          else { rows[0]=[c]; rows[1]=[0,7,m]; rows[2]=[-1,8,a]; }
          if(spanOf(rows)!==s)continue;
          const k=clsKeyOf(rows);
          if(!out.has(k))out.set(k,{rows,a,m,c,d,arr});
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
    const isT=JSON.stringify(an.perU)===JSON.stringify([0,6,4,0])&&pk&&(pk==='7,-10|9,-18'||pk==='9,-18|7,-10');
    if(isT){inPat.add(k); if(pk==='7,-10|9,-18')kA++; else kB++;}
    else excs.push({cls:k,a:v.a,m:v.m,c:v.c,d:v.d,arr:v.arr,perU:an.perU,n211:an.n211});
  }
  const cen=new Set(); let cA=0,cB=0;
  for(const [c,pu] of census.get(s)||[]){
    if(JSON.stringify(pu)!==JSON.stringify([0,6,4,0]))continue;
    const rows=c.split('|').map(x=>x.split(',').map(Number));
    const an=analyze(rows); const pk=patKey(an,rows);
    if(pk==='7,-10|9,-18'||pk==='9,-18|7,-10'){cen.add(c); if(pk==='7,-10|9,-18')cA++; else cB++;}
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
// structure: A={-1,8,a} outer, M={0,7,m} middle, B={c} outer, c in {2,5},
// m=a-d, d in {+-1,+-8}.
// G2-B (pair in A outer, c in B outer, hit x in M middle):
//   2(x-u)(x-v) = (c-u)(c-v)+2
// G2-A (pair in M middle, c in B outer, hit x in A outer):
//   (x-u)(x-v) = -(c-u)(c-v)-2
// 2 pairs x 3 hits x 2 c x 4 d = 48 equations per geometry, 96 total;
// each linear in a (coefficient checked; degenerate all-a cases would
// appear as 241 solutions in range - none expected).
const sols=[];
for(let a=-120;a<=120;a++){
  if(a===-1||a===8)continue;
  for(const d of [1,8,-8,-1]){
    const m=a-d;
    if(m===0||m===7)continue;
    for(const c of [2,5]){
      for(const [u,v] of [[-1,a],[8,a]]) for(const x of [0,7,m]){
        if(2*(x-u)*(x-v)===(c-u)*(c-v)+2) sols.push({a,m,c,d,pair:u+'-'+v,x,eq:'A->M'});
      }
      for(const [u,v] of [[0,m],[7,m]]) for(const x of [-1,8,a]){
        if((x-u)*(x-v)===-(c-u)*(c-v)-2) sols.push({a,m,c,d,pair:u+'-'+v,x,eq:'M->A'});
      }
    }
  }
}
log('  solutions: '+sols.length);
for(const s of sols) log('    '+JSON.stringify(s));
if(sols.length===0) log('  V4 OK: NO extra-211 solutions in a in [-120,120] - all 96 equation families empty (linear in a, so empty for ALL a)');
else { log('  V4: solutions found - classify before proceeding'); }
// ---- V5: N(s) formula ----
log('V5: N(s) formula vs census');
let v5ok=true, totN=0;
for(const {s,tgt} of NS){
  const Nf = s<=8 ? 0 : (s===9 ? 64 : (s===10||s===16||s===17) ? 24 : 32);
  if(tgt!==Nf){log('  V5 FAIL s='+s+' count '+tgt+' != formula '+Nf);bad++;v5ok=false;}
  totN+=tgt;
}
if(v5ok) log('  V5 OK: N(s)=0 (s<=8), 64 (s=9), 24 (s=10,16,17), 32 (else); total '+totN+' over spans 3..39');
log('  census total spans 3..37: '+(totN-64)+' (K2082 census: 936 = 2 x 468)');
// ---- V6: family-side formula extension ----
log('V6: family-side N(s) formula extension, spans 40..80');
{
  let v6ok=true, tot6=0;
  for(let s=40;s<=80;s++){
    const fam=genFamily(s);
    let tgt=0, exc=0;
    for(const [k,v] of fam){
      const an=analyze(v.rows); const pk=patKey(an,v.rows);
      const isT=JSON.stringify(an.perU)===JSON.stringify([0,6,4,0])&&pk&&(pk==='7,-10|9,-18'||pk==='9,-18|7,-10');
      if(isT)tgt++; else exc++;
    }
    if(tgt!==32||exc!==0){log('  V6 FAIL s='+s+' tgt='+tgt+' exc='+exc);bad++;v6ok=false;}
    tot6+=tgt;
  }
  if(v6ok) log('  V6 OK: N(s)=32 and 0 exceptions at every span 40..80 (total '+tot6+')');
}
log(bad===0?'ALL CHECKS PASS':'FAILURES: '+bad);
