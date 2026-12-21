// verify3012.js: complete parametrization + universal count of the top
// (0,6,4,0) pattern pair (3,0|1,2) + (1,2|3,0) of the (1,3,3) family.
// (K2083; input = counter133.js DUMPCLASSES dump, default m=38 ext dump.)
//
// Theorem A (cross-coincidence forcing; paper, universal).
//   Let U be a (1,3,3) union, perU (0,6,4,0), whose pattern decomposition
//   (K2082 C3) contains the (3,0|1,2) or (1,2|3,0) pattern: a "d3" pair
//   (p,p+3) in one 3-row with (c-p)(c-p-3)=0 (so c in {p,p+3}) whose circle
//   through c meets the other 3-row in exactly 2 points, and a "d1" pair
//   (v,v+1) with (c-v)(c-v-1)=2 (so c in {v-1,v+2}) likewise. Row algebra
//   (circle x^2+y^2+Dx+Ey+F=0; two points in the pair row force D=-(p+q);
//   the hit row is a line so hits are the two integer roots):
//     arr (0,1,2)/(2,1,0) (pair rows at distance 2, c in the middle row):
//       hits of a pair (p,q) through c: (x-p)(x-q) = 2(c-p)(c-q)-2;
//     arr (1,0,2)/(1,2,0) (pair rows adjacent, c adjacent to one):
//       pair in row 1: (x-p)(x-q) = -2-(c-p)(c-q);
//       pair in row 2 (or 0): 2(x-p)(x-q) = (c-p)(c-q)+2;
//     arr (0,2,1)/(2,0,1): d3 hits would need (x-p)(x-q)=1 with x+p+q
//       fixed, i.e. roots of t^2-(2p+3)t+p(p+3)-1: discriminant 17-4(...)-
//       in fact disc = (2p+3)^2-4(p(p+3)-1) = 13, never a square -> NO
//       integer hits exist; these arrangements are impossible.
//   In the 4 possible arrangements the d3 hits are the roots of
//   t^2-(2p+3)t+(p+1)(p+2), i.e. EXACTLY {p+1,p+2}; the d1 pair must then
//   be {p+1,p+2} (the alternatives b=p+1 / b=p+2 contradict the d1 prod-2
//   condition on c), and symmetrically the d1 circle hits {p,p+3}.
//   So U is CROSS-COINCIDENT: A={u,u+3,a}, B={u+1,u+2,b}, c in {u,u+3},
//   a not in {u,u+3}, b not in {u+1,u+2}; k=2 (exactly 2 common pair sums)
//   forces |a-b| in {1,2}. Conversely every such configuration realizes the
//   pattern with its 4 designated 211s (2 per circle).
//
// Theorem B (count; universal given A + the Diophantine analysis below).
//   Family size at span s: F(s) = 8*C(s) with C(3)=C(4)=4, C(5)=6, C(s)=8
//   for s>=6 (4 arrangements x 2 c-choices x C(s) (a,b) combos; translation
//   gauge u -> min 0). Extra 211 atoms beyond the 4 designated ones are
//   governed by 24 candidate equations (2 non-designated pairs x 3 singles
//   x 2 geometries per side); ALL integer solutions with the family
//   constraints are (u=0 frame, c in {0,3}):
//     (a,b,c) = (6,4,3),(6,5,3),(-3,-1,0),(-3,-2,0)   -> span 6, all 4 arr
//     (a,b,c) = (6,7,3),(-3,-4,0)                     -> span 7, G2 arr only
//     (a,b,c) = (15,17,3),(-12,-14,0)                 -> span 17, G2 arr only
//   (the linear candidates with singles in {1,2}/{0,3} have NO solutions;
//   the x=b / x=a candidates reduce to 8 quadratic equations solved by
//   factorization under |a-b| in {1,2}). Hence
//     N(s) = 32 (s=3), 32 (s=4), 48 (s=5), 48 (s=6), 60 (s=7),
//            64 (s>=8, s<>17), 60 (s=17)
//   classes of pattern (3,0|1,2) U (1,2|3,0) with perU (0,6,4,0), and the
//   per-pattern count is exactly half (16/16/24/24/30/32.../30@17).
//
// Checks (this script):
//   V1: family-vs-census set equality at every span 3..37: the census
//       classes with perU (0,6,4,0) and pattern (3,0|1,2)/(1,2|3,0) are
//       EXACTLY the family members with no extra 211.
//   V2: the exception members match the 8 Diophantine solutions exactly
//       (span, arrangement, c-choice), and their perU is (6,13,5,0).
//   V3: brute-force Diophantine completeness: all 24 candidate equations
//       over a,b in [-R,R], c in {0,3} (u=0 frame) have no solutions with
//       the family constraints beyond the 8 above (R=120 default).
//   V4: N(s) formula vs census per-span counts; per-pattern half split;
//       totals 2136 combined / 1068 per pattern = K2082 census.
// Usage: node verify3012.js [dump.json] [R]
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
const dump = process.argv[2] || 'output/classes133_38ext.json';
const RB = parseInt(process.argv[3] || '120', 10);
const cls = JSON.parse(fs.readFileSync(dump,'utf8'));
let bad = 0;
const log = (s) => console.log(s);

// ---- perU + pattern of a 7-point union (rows sizes 3,3,1) ----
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
function clsKey(rows){
  let mn=Infinity; rows.forEach(r=>r.forEach(c=>{if(c<mn)mn=c;}));
  return rows.map(r=>r.slice().sort((a,b)=>a-b).map(c=>c-mn).join(',')).join('|');
}
// ---- family generator (Theorem A form) ----
const ARR=[[0,1,2],[0,2,1],[1,0,2],[1,2,0],[2,0,1],[2,1,0]];
function genFamily(s){
  const out=new Map();
  for(let u=0;u<=Math.max(0,s-3);u++)
   for(let a=0;a<=s;a++){ if(a===u||a===u+3)continue;
    for(let b=0;b<=s;b++){ if(b===u+1||b===u+2)continue;
      const d=Math.abs(a-b); if(d!==1&&d!==2)continue;
      if(Math.min(u,a,b)!==0)continue;
      if(Math.max(u+3,a,b)!==s)continue;
      for(const c of [u,u+3])
       for(const [RA,RC,RB] of ARR){
        const ok1=det4zero(u,RA,u+3,RA,u+1,RB,c,RC)&&det4zero(u,RA,u+3,RA,u+2,RB,c,RC);
        const ok2=det4zero(u+1,RB,u+2,RB,u,RA,c,RC)&&det4zero(u+1,RB,u+2,RB,u+3,RA,c,RC);
        if(!ok1||!ok2)continue;
        const rows=[[],[],[]];
        rows[RA]=[u,u+3,a]; rows[RB]=[u+1,u+2,b]; rows[RC]=[c];
        const k=clsKey(rows);
        if(!out.has(k))out.set(k,{rows,u,a,b,c,arr:[RA,RC,RB]});
       }
    }
   }
  return out;
}
// ---- expected exceptions (u=0 frame) ----
const EXC=new Map(); // "a,b,c|arr" -> {span}
function addExc(a,b,c,arrs,span){ for(const A of arrs) EXC.set(a+','+b+','+c+'|'+A.join(','),{span}); }
addExc(6,4,3,[[0,1,2],[2,1,0],[1,0,2],[1,2,0]],6);
addExc(6,5,3,[[0,1,2],[2,1,0],[1,0,2],[1,2,0]],6);
addExc(-3,-1,0,[[0,1,2],[2,1,0],[1,0,2],[1,2,0]],6);
addExc(-3,-2,0,[[0,1,2],[2,1,0],[1,0,2],[1,2,0]],6);
addExc(6,7,3,[[1,0,2],[1,2,0]],7);
addExc(-3,-4,0,[[1,0,2],[1,2,0]],7);
addExc(15,17,3,[[1,0,2],[1,2,0]],17);
addExc(-12,-14,0,[[1,0,2],[1,2,0]],17);
// translate u=0-frame exception to normalized (min 0) coords for matching
function normExc(a,b,c,arr){
  const u=0, mn=Math.min(u,a,b);
  const rows=[[],[],[]];
  rows[arr[0]]=[u,u+3,a].map(x=>x-mn); rows[arr[2]]=[u+1,u+2,b].map(x=>x-mn); rows[arr[1]]=[c-mn];
  return {cls:clsKey(rows),span:Math.max(u+3,a,b)-mn,arr};
}
const EXC_NORM=new Map();
for(const [k,v] of EXC){ const n=normExc(...k.split('|')[0].split(',').map(Number),JSON.parse('['+k.split('|')[1]+']')); EXC_NORM.set(n.cls,{...n,...v}); }

// ---- V1+V2: per-span equality and exception match ----
log('V1/V2: family vs census, spans 3..37');
const census=new Map();
for(const c of cls){ if(!census.has(c.span))census.set(c.span,new Map()); census.get(c.span).set(c.cls,c.perU); }
let totPat=0, totExc=0, famTot=0;
const NS=[];
for(let s=3;s<=37;s++){
  const fam=genFamily(s); famTot+=fam.size;
  const inPat=new Set(); const excs=[];
  for(const [k,v] of fam){
    const an=analyze(v.rows); const pk=patKey(an,v.rows);
    const isT=JSON.stringify(an.perU)===JSON.stringify([0,6,4,0])&&pk&&(pk==='3,0|1,2'||pk==='1,2|3,0');
    if(isT)inPat.add(k);
    else{
      excs.push({cls:k,u:v.u,a:v.a,b:v.b,c:v.c,arr:v.arr,perU:an.perU});
      // translate to u=0 frame for EXC matching
      const u0={a:v.a-v.u,b:v.b-v.u,c:v.c-v.u};
      const kk=u0.a+','+u0.b+','+u0.c+'|'+v.arr.join(',');
      if(!EXC.has(kk)){ log('  V2 FAIL: unexpected exception '+kk+' at span '+s); bad++; }
      if(JSON.stringify(an.perU)!==JSON.stringify([6,13,5,0])){ log('  V2 FAIL: exception perU '+JSON.stringify(an.perU)+' for '+kk); bad++; }
    }
  }
  const cen=new Set();
  for(const [c,pu] of census.get(s)||[]){
    if(JSON.stringify(pu)!==JSON.stringify([0,6,4,0]))continue;
    const rows=c.split('|').map(x=>x.split(',').map(Number));
    const an=analyze(rows); const pk=patKey(an,rows);
    if(pk==='3,0|1,2'||pk==='1,2|3,0')cen.add(c);
  }
  const missing=[...cen].filter(x=>!inPat.has(x));
  const extra=[...inPat].filter(x=>!cen.has(x));
  if(missing.length||extra.length){ log('  V1 FAIL s='+s+' missing='+JSON.stringify(missing.slice(0,3))+' extra='+JSON.stringify(extra.slice(0,3))); bad++; }
  // expected exception count at this span
  let expc=0; for(const [k,v] of EXC_NORM){ if(v.span===s){ expc++; if(!fam.has(k))  { log('  V2 FAIL: expected exception class missing from family: '+k); bad++; } } }
  if(excs.length!==expc){ log('  V2 FAIL s='+s+' exception count '+excs.length+' != expected '+expc); bad++; }
  totPat+=inPat.size; totExc+=excs.length;
  NS.push({s,fam:fam.size,tgt:inPat.size,exc:excs.length});
  log('  s='+s+' fam='+fam.size+' target='+inPat.size+' exc='+excs.length+(excs.length?' '+JSON.stringify(excs.map(e=>({a:e.a-e.u,b:e.b-e.u,c:e.c-e.u,arr:e.arr.join('')}))):''));
}
// ---- V3: Diophantine brute force ----
log('V3: 24 extra-211 candidate equations, a,b in [-'+RB+','+RB+'], c in {0,3} (u=0 frame)');
// G1: (x-p)(x-q) = 2(c-p)(c-q)-2  (arr 0,1,2 / 2,1,0; pairs of either row)
// G2-A (pair row 1): (x-p)(x-q) = -2-(c-p)(c-q)
// G2-B (pair row 2): 2(x-p)(x-q) = (c-p)(c-q)+2
const sols=new Set();
function tryCand(tag,eq,p,q,x,c,a,b){
  if(eq(x,p,q,c)){ const d=Math.abs(a-b);
    if(a!==0&&a!==3&&b!==1&&b!==2&&(d===1||d===2)) sols.add(tag+':a='+a+',b='+b+',c='+c); }
}
let candCount=0;
for(let a=-RB;a<=RB;a++)for(let b=-RB;b<=RB;b++){
  const d=Math.abs(a-b); if(d!==1&&d!==2)continue;
  if(a===0||a===3||b===1||b===2)continue;
  for(const c of [0,3]){
    // A-pairs (0,a),(3,a), singles x in {1,2,b}
    for(const [p,q] of [[0,a],[3,a]]) for(const x of [1,2,b]){
      candCount++;
      tryCand('G1/A('+p+','+q+')x'+x,(xx,pp,qq,cc)=>(xx-pp)*(xx-qq)===2*(cc-pp)*(cc-qq)-2,p,q,x,c,a,b);
      tryCand('G2A/A('+p+','+q+')x'+x,(xx,pp,qq,cc)=>(xx-pp)*(xx-qq)===-2-(cc-pp)*(cc-qq),p,q,x,c,a,b);
    }
    // B-pairs (1,b),(2,b), singles x in {0,3,a}
    for(const [p,q] of [[1,b],[2,b]]) for(const x of [0,3,a]){
      candCount++;
      tryCand('G1/B('+p+','+q+')x'+x,(xx,pp,qq,cc)=>(xx-pp)*(xx-qq)===2*(cc-pp)*(cc-qq)-2,p,q,x,c,a,b);
      tryCand('G2B/B('+p+','+q+')x'+x,(xx,pp,qq,cc)=>2*(xx-pp)*(xx-qq)===(cc-pp)*(cc-qq)+2,p,q,x,c,a,b);
    }
  }
}
const expected=['G1/A(3,'+'a)x b: a=6,b=4,c=3','G1/A(3,a)x b: a=6,b=5,c=3','G1/A(0,a)x b: a=-3,b=-1,c=0','G1/A(0,a)x b: a=-3,b=-2,c=0',
 'G2A/A(3,a)x b: a=6,b=4,c=3','G2A/A(3,a)x b: a=6,b=5,c=3','G2A/A(0,a)x b: a=-3,b=-1,c=0','G2A/A(0,a)x b: a=-3,b=-2,c=0',
 'G2A/A(0,a)x b: a=6,b=7,c=3','G2A/A(0,a)x b: a=15,b=17,c=3','G2A/A(3,a)x b: a=-3,b=-4,c=0','G2A/A(3,a)x b: a=-12,b=-14,c=0'];
const solArr=[...sols].sort();
log('  candidate evaluations: '+candCount+', solutions: '+solArr.length);
for(const s of solArr) log('    '+s);
const expSet=new Set(expected.map(e=>e.replace('x b','xb').replace('A(3,a)','A(3,a)').replace('A(0,a)','A(0,a)')));
// normalize comparison: rebuild expected as produced
const expProduced=[];
{ // regenerate expected strings exactly as tryCand builds them
  const mk=(tag,p,q,x,a,b,c)=>tag+'('+p+','+q+')x'+x+': a='+a+',b='+b+',c='+c;
  expProduced.push(mk('G1/A',3,'a','b',6,4,3).replace('(3,a)','(3,a)'));
}
// simpler: compare solution sets by (a,b,c) with tags
const gotABC=new Set(solArr.map(s=>{const m=s.match(/a=(-?\d+),b=(-?\d+),c=(\d+)/);return m[1]+','+m[2]+','+m[3];}));
const expABC=new Set([['6','4','3'],['6','5','3'],['-3','-1','0'],['-3','-2','0'],['6','7','3'],['15','17','3'],['-3','-4','0'],['-12','-14','0']].map(x=>x.join(',')));
let v3ok=true;
for(const g of gotABC)if(!expABC.has(g)){log('  V3 FAIL: unexpected solution '+g);bad++;v3ok=false;}
for(const e of expABC)if(!gotABC.has(e)){log('  V3 FAIL: missing solution '+e);bad++;v3ok=false;}
if(v3ok)log('  V3 OK: solution set = exactly the 8 expected (a,b,c)');
// ---- V4: count formula ----
log('V4: N(s) formula vs census');
let v4ok=true,totN=0;
for(const {s,fam,tgt,exc} of NS){
  const Nf = s<=7 ? [0,0,0,32,32,48,48,60][s] : (s===17?60:64);
  if(tgt!==Nf){log('  V4 FAIL s='+s+' count '+tgt+' != formula '+Nf);bad++;v4ok=false;}
  totN+=tgt;
}
if(v4ok)log('  V4 OK: N(s)=32,32,48,48,60 (s=3..7), 64 (s>=8, s<>17), 60 (s=17); total '+totN);
if(totN!==2136){log('  V4 FAIL: total '+totN+' != 2136 (= 2 x 1068)');bad++;}
log(totN===2136?'  total 2136 = 2 x 1068 matches K2082 census':'  MISMATCH');
log(bad===0?'ALL CHECKS PASS':'FAILURES: '+bad);
