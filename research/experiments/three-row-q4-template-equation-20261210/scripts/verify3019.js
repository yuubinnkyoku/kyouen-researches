// verify3019.js: K2090 candidate - complete parametrization of the
// 6th-ranked (0,6,4,0) pattern pair (11,-28|15,-54) + (15,-54|11,-28)
// (census tot=856 = 2 x 428 over spans<=37). Schema identical to
// K2083/K2086/K2087/K2088/K2089.
//
// Theorem A5 (paper proof, machine-checked here):
//   prod=26 pair (p,p+11) forces c in {p+13, p-2} (z(z-11)=26).
//     G1 disc 321 (non-square), G2-B disc 177 (non-square)
//     -> only G2-A (pair MIDDLE row): hits exactly {p+4, p+7}
//        ((x-p)(x-p-11) = -28, z(z-11)=-28, disc 9).
//   prod=54 pair (p',p'+3) forces c in {p'+9, p'-6} (z(z-3)=54).
//     G1 disc 433, G2-A disc -215 -> only G2-B (pair OUTER row,
//     c other outer): hits exactly {p'-4, p'+7}
//     (2(x-p')(x-p'-3)=56, z(z-3)=28, disc 121).
//   So c-row (1 pt) is OUTER, prod=54 pair in outer row A,
//   prod=26 pair in middle row M.
//   Hit containment {p+4,p+7} <= A={p',p'+3,a} and
//   {p'-4,p'+7} <= M={p,p+11,m}: only p'=p+4 survives (mutual hit
//   coincidence: {p+4,p+7}={p',p'+3}, {p'-4,p'+7}={p,p+11});
//   c-cross {p+13,p-2} = {p'+9,p'-6} exact.
//   Structure (p=0 frame): A={4,7,a}, M={0,11,m}, B={c},
//   c in {13,-2}, a not in {4,7}, m not in {0,11}.
//   k=2 forces exactly one extra common pair sum: a-m in {+-4,+-7}.
//
// Theorem C6 (sporadic enrichment, universal, exact 2-point linear solve):
//   the ONLY extra-211 solutions in the entire family (all a in Z) are
//     a=1  (c=4, d=-2, m=3):  pair {-2,1}  hits x=m=3  (span 15)
//     a=10 (c=7, d= 2, m=8):  pair {13,10} hits x=m=8  (x-mirror, span 15)
//   i.e. the enrichment sits AT THE ACTIVATION SPAN s=15 itself:
//   family(15) = 112 = 108 pure + 4 enriched (perU (6,13,5,0), n211=5).
//   Contrast K2092: enrichment far away at s=55. V4b brute-force agrees.
//   Method: generic 2-point linearity F(0),F(1) -> p,q -> root = -q/p
//   (no hand-derived formulas; K2092's two derivation bugs eliminated).
//
// Usage: node verify3019.js [dump39] [dump40]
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
log('verify3019: pattern pair (11,-28|15,-54)/(15,-54|11,-28) complete parametrization');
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
// verify3019.js: K2093 candidate - complete parametrization of the
// 6th-ranked (0,6,4,0) pattern pair (11,-28|15,-54) + (15,-54|11,-28)
// (census tot=788 = 2 x 394 over spans<=37). Schema identical to
// K2083/K2086/K2087/K2088/K2089/K2092.
//
// Theorem A6 (paper proof, machine-checked here):
//   prod=-28 pair (p,p+11) forces c in {p+4, p+7} (z(z-11)=-28, disc 9).
//     G1 disc -111 < 0, G2-B disc 69 (non-square)
//     -> only G2-A (pair MIDDLE row): hits exactly {p+13, p-2}
//        ((x-p)(x-p-11) = 26, disc 225 = 15^2).
//   prod=-54 pair (p',p'+15) forces c in {p'+6, p'+9} (z(z-15)=-54, disc 9).
//     G1 disc -215 < 0, G2-A disc 433 (non-square)
//     -> only G2-B (pair OUTER row, c other outer): hits exactly
//        {p'+13, p'+2} (2(x-p')(x-p'-15) = -52, disc 121 = 11^2).
//   So c-row (1 pt) is OUTER, prod=-54 pair in outer row A,
//   prod=-28 pair in middle row M.
//   Hit containment {p+13,p-2} <= A={p',p'+15,a} and
//   {p'+13,p'+2} <= M={p,p+11,m}: only p'=p-2 survives (mutual hit
//   coincidence: {p+13,p-2}={p',p'+15}, {p'+13,p'+2}={p,p+11});
//   c-cross {p+4,p+7} = {p'+6,p'+9} exact.
//   Structure (p=0 frame): A={-2,13,a}, M={0,11,m}, B={c},
//   c in {4,7}, a not in {-2,13}, m not in {0,11}.
//   k=2 forces exactly one extra common pair sum: a-m in {+-2,+-13}.
//
// Theorem B6: N(s) = 0 (s<=14), 108 (s=15), 32 (s=16, 18..25, 27, >=29),
//   24 (s=17, 26, 28). All dips family-shrink:
//   s=17: d=2 left branch (a=-2 designated) and d=-2 right branch
//         (a=13 designated) both skip; d=-2 left contributes a=-4
//         (m=-2, min=a not m!).
//   s=26: d=13 right dies (m=s-15=11 designated), d=-13 left dies
//         (m=0 at a=-13 designated).
//   s=28: d=13 left dies (a=26-s=-2 designated), d=-13 right dies
//         (a=s-15=13 designated).
//
// Usage: node verify3019.js [dump39] [dump40]
// family: A={-2,13,a} outer, M={0,11,m} middle, B={c} outer,
// c in {4,7}, a not in {-2,13}, m not in {0,11}, a-m in {+-2,+-13}
// arr=1 (key 15,-54|11,-28): rows[0]=A, rows[1]=M, rows[2]=B
// arr=2 (key 11,-28|15,-54): rows[0]=B, rows[1]=M, rows[2]=A
function genFamily(s){
  const out=new Map();
  for(let a=-s-15;a<=s+15;a++){
    if(a===-2||a===13)continue;
    for(const d of [2,-2,13,-13]){
      const m=a-d;
      if(m===0||m===11)continue;
      for(const c of [4,7]){
        for(const arr of [1,2]){
          const rows=[[],[],[]];
          if(arr===1){ rows[0]=[-2,13,a]; rows[1]=[0,11,m]; rows[2]=[c]; }
          else { rows[0]=[c]; rows[1]=[0,11,m]; rows[2]=[-2,13,a]; }
          if(spanOf(rows)!==s)continue;
          const k=clsKeyOf(rows);
          if(!out.has(k))out.set(k,{rows,a,m,c,d,arr});
        }
      }
    }
  }
  return out;
}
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
    const isT=JSON.stringify(an.perU)===JSON.stringify([0,6,4,0])&&pk&&(pk==='11,-28|15,-54'||pk==='15,-54|11,-28');
    if(isT){inPat.add(k); if(pk==='11,-28|15,-54')kA++; else kB++;}
    else excs.push({cls:k,a:v.a,m:v.m,c:v.c,d:v.d,arr:v.arr,perU:an.perU,n211:an.n211});
  }
  const cen=new Set(); let cA=0,cB=0;
  for(const [c,pu] of census.get(s)||[]){
    if(JSON.stringify(pu)!==JSON.stringify([0,6,4,0]))continue;
    const rows=c.split('|').map(x=>x.split(',').map(Number));
    const an=analyze(rows); const pk=patKey(an,rows);
    if(pk==='11,-28|15,-54'||pk==='15,-54|11,-28'){cen.add(c); if(pk==='11,-28|15,-54')cA++; else cB++;}
  }
  const missing=[...cen].filter(x=>!inPat.has(x));
  const extra=[...inPat].filter(x=>!cen.has(x));
  if(missing.length||extra.length){ log('  V1 FAIL s='+s+' missing='+JSON.stringify(missing.slice(0,3))+' extra='+JSON.stringify(extra.slice(0,3))); bad++; }
  totPat+=inPat.size; totExc+=excs.length;
  NS.push({s,fam:fam.size,tgt:inPat.size,exc:excs.length});
  log('  s='+s+' fam='+fam.size+' target='+inPat.size+' ('+kA+'/'+kB+') exc='+excs.length+(excs.length?' '+JSON.stringify(excs.slice(0,6)):''));
}
log('  totals: fam='+famTot+' target='+totPat+' exc='+totExc);
// ---- V4: exact universal solve of all extra-211 equations ----
// GENERIC 2-point evaluation: each equation F(a) = LHS-RHS is linear in a
// (x=m=a-d paired with v=a gives constant factor -d; constant hits give
// linear), so p = F(1)-F(0), q = F(0) determine it exactly. No hand
// derivation -> no sign/unknown bugs (K2092 lessons).
log('V4: extra-211 equations, exact universal solve via 2-point linearity (all a in Z, p=0 frame)');
// structure: A={-2,13,a} outer, M={0,11,m} middle, B={c} outer,
// c in {4,7}, m=a-d, d in {2,-2,13,-13}.
// G2-B (pair {u,v} in A outer, c in B outer, hit x in M middle):
//   2(x-u)(x-v) = (c-u)(c-v)+2
// G2-A (pair {u,v} in M middle, c in B outer, hit x in A outer):
//   (x-u)(x-v) = -(c-u)(c-v)-2
function gcdF(x,y){x=Math.abs(x);y=Math.abs(y);while(y){const t=x%y;x=y;y=t;}return x||1;}
function frac(n,d){if(d<0){n=-n;d=-d;}const g=gcdF(n,d);return{n:n/g,d:d/g};}
const eqSpecs=[];
for(const d of [2,-2,13,-13]) for(const c of [4,7]){
  for(const u of [-2,13]) for(const xk of [0,11,'m']){
    eqSpecs.push({geo:'B',u,unk:'a',xk,d,c}); // unknown a, pair {u,a}
  }
  for(const u of [0,11]) for(const xk of [-2,13,'a']){
    eqSpecs.push({geo:'A',u,unk:xk==='a'?'a':'m',xk,d,c}); // pair {u,m}, unknown a or m
  }
}
const sols=[]; let allA=0;
for(const eq of eqSpecs){
  const F=(av)=>{
    const mv=av-eq.d;
    const v = eq.geo==='B' ? av : mv;          // pair {u, v}
    const x = eq.xk==='m' ? mv : (eq.xk==='a' ? av : eq.xk);
    const lhs = eq.geo==='B' ? 2*(x-eq.u)*(x-v) : (x-eq.u)*(x-v);
    const rhs = eq.geo==='B' ? (eq.c-eq.u)*(eq.c-v)+2 : -((eq.c-eq.u)*(eq.c-v))-2;
    return lhs-rhs;
  };
  const q=F(0), p=F(1)-q;
  if(p===0){ if(q===0){sols.push({type:'ALL',eq});allA++;} continue; }
  const f=frac(-q,p);
  if(f.d===1) sols.push({type:'INT',val:f.n,eq});
}
log('  equations: '+eqSpecs.length+' (each linear in the unknown -> exact rational solution)');
if(allA>0){log('  ALL-solution equations: '+allA);bad++;}
const valid2=[];
for(const s of sols){
  if(s.type==='ALL')continue;
  const {u,unk,d,c,geo,xk}=s.eq;
  let a,m;
  if(unk==='a'){a=s.val;m=a-d;}else{a=s.val;m=a-d;} // root is always in av-space: m = av* - d
  const exA=(a===-2||a===13), exM=(m===0||m===11);
  valid2.push({a,m,c,d,geo,u,xk,exA,exM});
}
log('  integer solutions: '+valid2.length);
for(const v of valid2) log('    a='+v.a+' m='+v.m+' c='+v.c+' d='+v.d+' ['+v.geo+' u='+v.u+' x='+v.xk+']'+(v.exA?' EXCL-A':'')+(v.exM?' EXCL-M':''));
const keep=valid2.filter(v=>!v.exA&&!v.exM);
log('  valid (non-excluded) extra-211 solutions: '+keep.length);
for(const v of keep) log('    a='+v.a+' m='+v.m+' c='+v.c+' d='+v.d+' ['+v.geo+' u='+v.u+' x='+v.xk+'] span='+(Math.max(v.a,v.m,13)-Math.min(v.a,v.m,-2)));
// ---- V4b: brute-force cross-check ----
log('V4b: brute-force cross-check, a in [-120,120]');
{
  const bs=[];
  for(let a=-120;a<=120;a++){
    if(a===-2||a===13)continue;
    for(const d of [2,-2,13,-13]){
      const m=a-d; if(m===0||m===11)continue;
      for(const c of [4,7]){
        for(const [u,v] of [[-2,a],[13,a]]) for(const x of [0,11,m]){
          if(2*(x-u)*(x-v)===(c-u)*(c-v)+2) bs.push({a,m,c,d,pair:u+','+v,x,geo:'B'});
        }
        for(const [u,v] of [[0,m],[11,m]]) for(const x of [-2,13,a]){
          if((x-u)*(x-v)===-(c-u)*(c-v)-2) bs.push({a,m,c,d,pair:u+','+v,x,geo:'A'});
        }
      }
    }
  }
  const bvalid=bs.filter(s=>!(s.a===-2||s.a===13||s.m===0||s.m===11));
  log('  brute-force valid solutions: '+bvalid.length);
  for(const s of bvalid) log('    '+JSON.stringify(s));
  // cross-check: same (a,c,d,geo) sets
  const key=v=>v.a+','+v.c+','+v.d+','+v.geo;
  const setExact=new Set(keep.map(key));
  const setBrute=new Set(bvalid.map(key));
  let same = setExact.size===setBrute.size;
  for(const k of setExact) if(!setBrute.has(k)) same=false;
  for(const k of setBrute) if(!setExact.has(k)) same=false;
  if(same) log('  V4b OK: exact solve and brute force agree on '+setExact.size+' solution(s)');
  else { log('  V4b FAIL: exact vs brute mismatch'); bad++; }
}
// ---- V5: N(s) formula ----
log('V5: N(s) formula vs census');
let v5ok=true, totN=0;
for(const {s,tgt} of NS){
  const Nf = s<=14 ? 0 : (s===15 ? 108 : ((s===17||s===26||s===28) ? 24 : 32));
  if(tgt!==Nf){log('  V5 FAIL s='+s+' count '+tgt+' != formula '+Nf);bad++;v5ok=false;}
  totN+=tgt;
}
if(v5ok) log('  V5 OK: N(s)=0 (s<=14), 108 (s=15), 24 (s=17,26,28), 32 (other s>=16); total '+totN+' over spans 3..39');
log('  census total spans 3..37: '+(totN-64)+' (K2082 census: 788 = 2 x 394; spans 38,39 contribute 64)');
// ---- V6: family-side extension ----
log('V6: family-side extension, spans 40..80 (expect 32; sporadic enrichments per V4)');
{
  let tot6=0; const enrich=[];
  for(let s=40;s<=80;s++){
    const fam=genFamily(s);
    let tgt=0, exc=0; const exD=[];
    for(const [k,v] of fam){
      const an=analyze(v.rows); const pk=patKey(an,v.rows);
      const isT=JSON.stringify(an.perU)===JSON.stringify([0,6,4,0])&&pk&&(pk==='11,-28|15,-54'||pk==='15,-54|11,-28');
      if(isT)tgt++; else {exc++; exD.push({a:v.a,d:v.d,c:v.c,arr:v.arr,perU:an.perU});}
    }
    if(exc>0){ log('  s='+s+' tgt='+tgt+' exc='+exc); for(const e of exD) log('    enriched: a='+e.a+' d='+e.d+' c='+e.c+' arr='+e.arr+' perU='+JSON.stringify(e.perU)); enrich.push(s); }
    else if(tgt!==32){ log('  V6 FAIL s='+s+' tgt='+tgt+' exc=0 (expect 32)'); bad++; }
    tot6+=tgt+exc;
  }
  log('  V6: enriched spans: '+(enrich.length?JSON.stringify(enrich):'none')+'; total classes 40..80: '+tot6);
}
log(bad===0?'ALL CHECKS PASS':'FAILURES: '+bad);
