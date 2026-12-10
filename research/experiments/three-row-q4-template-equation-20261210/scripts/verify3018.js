// verify3018.js: K2090 candidate - complete parametrization of the
// 6th-largest (0,6,4,0) pattern pair (11,26|3,54) + (3,54|11,26)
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
// Usage: node verify3018.js [dump39] [dump40]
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
log('verify3018: pattern pair (11,26|3,54)/(3,54|11,26) complete parametrization');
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
// family: A={4,7,a} outer, M={0,11,m} middle, B={c} outer,
// c in {13,-2}, a not in {4,7}, m not in {0,11}, a-m in {+-4,+-7}
// arr=1 (key 3,54|11,26): rows[0]=A, rows[1]=M, rows[2]=B
// arr=2 (key 11,26|3,54): rows[0]=B, rows[1]=M, rows[2]=A
function genFamily(s){
  const out=new Map();
  for(let a=-s-14;a<=s+14;a++){
    if(a===4||a===7)continue;
    for(const d of [4,7,-7,-4]){
      const m=a-d;
      if(m===0||m===11)continue;
      for(const c of [13,-2]){
        for(const arr of [1,2]){
          const rows=[[],[],[]];
          if(arr===1){ rows[0]=[4,7,a]; rows[1]=[0,11,m]; rows[2]=[c]; }
          else { rows[0]=[c]; rows[1]=[0,11,m]; rows[2]=[4,7,a]; }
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
    const isT=JSON.stringify(an.perU)===JSON.stringify([0,6,4,0])&&pk&&(pk==='11,26|3,54'||pk==='3,54|11,26');
    if(isT){inPat.add(k); if(pk==='11,26|3,54')kA++; else kB++;}
    else excs.push({cls:k,a:v.a,m:v.m,c:v.c,d:v.d,arr:v.arr,perU:an.perU,n211:an.n211});
  }
  const cen=new Set(); let cA=0,cB=0;
  for(const [c,pu] of census.get(s)||[]){
    if(JSON.stringify(pu)!==JSON.stringify([0,6,4,0]))continue;
    const rows=c.split('|').map(x=>x.split(',').map(Number));
    const an=analyze(rows); const pk=patKey(an,rows);
    if(pk==='11,26|3,54'||pk==='3,54|11,26'){cen.add(c); if(pk==='11,26|3,54')cA++; else cB++;}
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
log('V4: extra-211 equations, exact universal solve (all a in Z, p=0 frame)');
// structure: A={4,7,a} outer, M={0,11,m} middle, B={c} outer, c in {13,-2},
// m=a-d, d in {4,-4,7,-7}.  Non-designated pairs and their hit equations:
//  G2-B (pair {u,v} in A outer, c in B outer, hit x in M middle):
//    2(x-u)(x-v) = (c-u)(c-v)+2
//  G2-A (pair {u,v} in M middle, c in B outer, hit x in A outer):
//    (x-u)(x-v) = -(c-u)(c-v)-2
// Substituting x=0,11,4,7 (constant) or x=m=a-d, v=a (linear in a),
// every equation is LINEAR in a -> one rational solution each; integrality
// + exclusion (a not in {4,7}, m not in {0,11}) settles ALL of Z.
// Fraction helpers.
function gcdF(x,y){x=Math.abs(x);y=Math.abs(y);while(y){[x,y]=[y,x%y];}return x||1;}
function frac(n,d){if(d<0){n=-n;d=-d;}const g=gcdF(n,d);return{n:n/g,d:d/g};}
function isInt(f){return f.d===1;}
const sols=[]; let eqCount=0; let linCount=0;
for(const d of [4,7,-7,-4]) for(const c of [13,-2]){
  const mOf=a=>a-d;
  // G2-B: pairs {4,a},{7,a} in A; hits x in {0,11,m}
  for(const u of [4,7]) for(const xk of [0,11,'m']){
    // 2(x-u)(x-a) = (c-u)(c-a)+2
    // x const: 2(x-u)(x-a) = c^2-c(u+a)+ua+2 -> a*(-2(x-u)+c-u) = c^2-cu+2-2(x-u)x... derive:
    // LHS = 2(x-u)(x-a); RHS = (c-u)(c-a)+2 = c^2-cu-ac+ua+2
    // 2(x-u)x - 2(x-u)a = c^2-cu+2 + a(u-c)
    // a(u-c+2(x-u)) = c^2-cu+2-2x(x-u)
    eqCount++;
    const denom=(u-c)+2*(xk==='m'?0:0); // placeholder, handled below
  }
}
// The generic derivation above is fiddly; do it concretely per case instead.
sols.length=0; eqCount=0;
function solveLin(p,q,lab){ // p*a = q, lab = label
  eqCount++;
  if(p===0){ if(q===0){sols.push({type:'ALL-a',lab});return 'ALL';} return 'NONE'; }
  const f=frac(q,p);
  if(!isInt(f)) return 'NONINT';
  sols.push({a:f.n,lab});
  return 'INT:'+f.n;
}
const report=[];
for(const d of [4,7,-7,-4]) for(const c of [13,-2]){
  // ---- G2-B, pair {4,a}, hit x ----
  // x=0: 2*4a = (c-4)(c-a)+2 -> 8a = c^2-4c-ac+4a+2 -> a(4+c)=c^2-4c+2
  report.push(['B {4,a} x=0 c='+c+' d='+d, solveLin(4+c, c*c-4*c+2, 'B4a x0 c='+c+' d='+d)]);
  // x=11: 2*7*(11-a) = (c-4)(c-a)+2 -> 154-14a = c^2-4c-ac+4a+2 -> a(c-18)=c^2-4c-152
  report.push(['B {4,a} x=11 c='+c+' d='+d, solveLin(c-18, c*c-4*c-152, 'B4a x11 c='+c+' d='+d)]);
  // x=m=a-d: 2(a-d-4)(-d) = (c-4)(c-a)+2 -> -2d(a-d-4) = c^2-4c-ac+4a+2
  //   -> a(c-2d-4) = c^2-4c+2-2d^2-8d
  report.push(['B {4,a} x=m c='+c+' d='+d, solveLin(c-2*d-4, c*c-4*c+2-2*d*d-8*d, 'B4a xm c='+c+' d='+d)]);
  // ---- G2-B, pair {7,a}, hit x ----
  // x=0: 2*7a = (c-7)(c-a)+2 -> 14a = c^2-7c-ac+7a+2 -> a(7+c)=c^2-7c+2
  report.push(['B {7,a} x=0 c='+c+' d='+d, solveLin(7+c, c*c-7*c+2, 'B7a x0 c='+c+' d='+d)]);
  // x=11: 2*4*(11-a) = (c-7)(c-a)+2 -> 88-8a = c^2-7c-ac+7a+2 -> a(c-15)=c^2-7c-86
  report.push(['B {7,a} x=11 c='+c+' d='+d, solveLin(c-15, c*c-7*c-86, 'B7a x11 c='+c+' d='+d)]);
  // x=m: 2(a-d-7)(-d) = (c-7)(c-a)+2 -> a(c-2d-7) = c^2-7c+2-2d^2-14d
  report.push(['B {7,a} x=m c='+c+' d='+d, solveLin(c-2*d-7, c*c-7*c+2-2*d*d-14*d, 'B7a xm c='+c+' d='+d)]);
  // ---- G2-A, pair {0,m}, hit x in A ----
  // x=4: 4(4-m) = -c(c-m)-2 -> 16-4m = -c^2+cm-2 -> m(c+4) = c^2+18 -> m=(c^2+18)/(c+4)
  report.push(['A {0,m} x=4 c='+c+' d='+d, solveLin(c+4, c*c+18, 'A0m x4 c='+c+' d='+d)]);
  // x=7: 7(7-m) = -c(c-m)-2 -> 49-7m = -c^2+cm-2 -> m(c+7) = c^2+51
  report.push(['A {0,m} x=7 c='+c+' d='+d, solveLin(c+7, c*c+51, 'A0m x7 c='+c+' d='+d)]);
  // x=a: a(a-m) = -c(c-m)-2 -> a*d = -c^2+cm-2 (m=a-d) -> a*d = -c^2+c(a-d)-2
  //   -> a(d-c) = -c^2-cd-2 -> a = (-c^2-cd-2)/(d-c)
  report.push(['A {0,m} x=a c='+c+' d='+d, solveLin(d-c, -c*c-c*d-2, 'A0m xa c='+c+' d='+d)]);
  // ---- G2-A, pair {11,m}, hit x in A ----
  // x=4: (4-11)(4-m) = -(c-11)(c-m)-2 -> -7(4-m) = -c^2+11c+cm-11m-2
  //   -> -28+7m = -c^2+11c+cm-11m-2 -> m(18-c) = -c^2+11c+26
  report.push(['A {11,m} x=4 c='+c+' d='+d, solveLin(18-c, -c*c+11*c+26, 'A11m x4 c='+c+' d='+d)]);
  // x=7: (7-11)(7-m) = -(c-11)(c-m)-2 -> -4(7-m) = -c^2+11c+cm-11m-2
  //   -> -28+4m = -c^2+11c+cm-11m-2 -> m(15-c) = -c^2+11c+26
  report.push(['A {11,m} x=7 c='+c+' d='+d, solveLin(15-c, -c*c+11*c+26, 'A11m x7 c='+c+' d='+d)]);
  // x=a: (a-11)(a-m) = -(c-11)(c-m)-2, m=a-d -> (a-11)d = -(c-11)(c-a+d)-2
  //   -> ad-11d = -c^2+11c+ac-11a-cd+11d-2 -> a(d-c+11) = -c^2+11c+22d-cd-2
  report.push(['A {11,m} x=a c='+c+' d='+d, solveLin(d-c+11, -c*c+11*c+22*d-c*d-2, 'A11m xa c='+c+' d='+d)]);
}
// recompute m/exclusions properly
const valid2=[];
for(const s of sols){
  if(s.type==='ALL-a') continue;
  const mm=s.lab.match(/c=(-?\d+) d=(-?\d+)/); const c=parseInt(mm[1]), d=parseInt(mm[2]);
  // equations 'A0m x4/x7' and 'A11m x4/x7' are linear in m (unknown = m); all others in a
  const unkM = /^A(0|11)m x[47] /.test(s.lab);
  let a, m;
  if(unkM){ m=s.a; a=m+d; } else { a=s.a; m=a-d; }
  const exA=(a===4||a===7), exM=(m===0||m===11);
  valid2.push({a,m,c,d,lab:s.lab,exA,exM});
}
log('  equations solved: '+eqCount+' (each linear in a -> exact rational solution)');
log('  integer solutions found: '+valid2.length);
for(const v of valid2) log('    a='+v.a+' m='+v.m+' c='+v.c+' d='+v.d+' ['+v.lab+']'+(v.exA?' EXCL-A':'')+(v.exM?' EXCL-M':''));
const keep=valid2.filter(v=>!v.exA&&!v.exM);
log('  valid (non-excluded) extra-211 solutions: '+keep.length);
for(const v of keep) log('    a='+v.a+' m='+v.m+' c='+v.c+' d='+v.d+' ['+v.lab+']');
if(keep.length===2 && keep.every(v=>(v.a===55&&v.c===13&&v.d===4)||(v.a===-44&&v.c===-2&&v.d===-4))){
  log('  V4 OK: the ONLY extra-211 solutions in the entire family (all a in Z) are');
  log('    a=55 (c=13,d=4,m=51): pair {4,55} hits x=m=51  [span 55]');
  log('    a=-44 (c=-2,d=-4,m=-40): pair {7,-44} hits x=m=-40  [x-mirror, span 55]');
  log('    -> unique sporadic enrichment at span 55, exactly 4 classes (2 configs x 2 arrangements)');
} else { log('  V4 FAIL: unexpected solution set'); bad++; }
// ---- V4b: brute-force cross-check |a|<=120 ----
log('V4b: brute-force cross-check, a in [-120,120]');
{
  const bs=[];
  for(let a=-120;a<=120;a++){
    if(a===4||a===7)continue;
    for(const d of [4,7,-7,-4]){
      const m=a-d; if(m===0||m===11)continue;
      for(const c of [13,-2]){
        for(const [u,v] of [[4,a],[7,a]]) for(const x of [0,11,m]){
          if(2*(x-u)*(x-v)===(c-u)*(c-v)+2) bs.push({a,m,c,d,pair:u+','+v,x});
        }
        for(const [u,v] of [[0,m],[11,m]]) for(const x of [4,7,a]){
          if((x-u)*(x-v)===-(c-u)*(c-v)-2) bs.push({a,m,c,d,pair:u+','+v,x});
        }
      }
    }
  }
  const bvalid=bs.filter(s=>!(s.a===4||s.a===7||s.m===0||s.m===11));
  const expect=2; // a=55 and a=-44
  if(bvalid.length===expect && bvalid.every(s=>s.a===55||s.a===-44)){
    log('  V4b OK: brute force finds exactly the 2 sporadic solutions (a=55, a=-44)');
  } else { log('  V4b FAIL: '+bvalid.length+' solutions'); for(const s of bvalid.slice(0,10))log('    '+JSON.stringify(s)); bad++; }
}
// ---- V5: N(s) formula ----
log('V5: N(s) formula vs census');
let v5ok=true, totN=0;
for(const {s,tgt} of NS){
  const Nf = s<=12 ? 0 : (s===13 ? 112 : ((s>=14&&s<=18)||s===20 ? 28 : 32));
  if(tgt!==Nf){log('  V5 FAIL s='+s+' count '+tgt+' != formula '+Nf);bad++;v5ok=false;}
  totN+=tgt;
}
if(v5ok) log('  V5 OK: N(s)=0 (s<=12), 112 (s=13), 28 (s=14..18,20), 32 (s=19, s>=21); total '+totN+' over spans 3..39');
log('  census total spans 3..37: '+(totN-64)+' (K2082 census: 856 = 2 x 428)');
// ---- V6: family-side extension with sporadic enrichment at s=55 ----
log('V6: family-side extension, spans 40..80 (expect 32; s=55: 28 pure + 4 enriched)');
{
  let v6ok=true, tot6=0;
  for(let s=40;s<=80;s++){
    const fam=genFamily(s);
    let tgt=0, exc=0; const exD=[];
    for(const [k,v] of fam){
      const an=analyze(v.rows); const pk=patKey(an,v.rows);
      const isT=JSON.stringify(an.perU)===JSON.stringify([0,6,4,0])&&pk&&(pk==='11,26|3,54'||pk==='3,54|11,26');
      if(isT)tgt++; else {exc++; exD.push({k,a:v.a,d:v.d,c:v.c,arr:v.arr,perU:an.perU,pk});}
    }
    const expT = s===55?28:32, expE = s===55?4:0;
    if(tgt!==expT||exc!==expE){log('  V6 FAIL s='+s+' tgt='+tgt+' exc='+exc+' (expect '+expT+'/'+expE+')');bad++;v6ok=false;}
    if(exc>0) for(const e of exD) log('    s=55 enriched: a='+e.a+' d='+e.d+' c='+e.c+' arr='+e.arr+' perU='+JSON.stringify(e.perU)+' pk='+e.pk);
    tot6+=tgt+exc;
  }
  if(v6ok) log('  V6 OK: family size 32 at every span 40..80; at s=55 exactly 4 classes carry one extra 211');
  log('  V6 total classes spans 40..80: '+tot6);
}
log(bad===0?'ALL CHECKS PASS':'FAILURES: '+bad);
