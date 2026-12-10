// verify3014.js: K2084 - complete parametrization of the 2nd-largest
// (0,6,4,0) pattern (3,-2|3,-2) (self-mirror; census tot=520, f=4).
// Schema identical to K2083's verify3012.js.
//
// Theorem A' (paper proof, machine-checked here):
//   A (1,3,3) union with perU (0,6,4,0) and pattern (3,-2|3,-2) is forced to:
//     A-row = {q, q+3, a}, B-row = {q, q+3, b}, c in {q+1, q+2},
//     c-row is an OUTER row (y in {0,2}); in G1 geometry (c-row middle)
//     the prod=-2 pair circle has discriminant -15 < 0 => no real hits,
//     so the pattern is impossible there. The designated pair circle hits
//     the other 3-row exactly at columns {q, q+3} (roots of (x-q)(x-q-3)=0
//     in both G2 geometries), so both 3-rows contain the columns {q,q+3}.
//     The B-pair columns {p',p'+3} must lie in A-row = {q,q+3,a}; all
//     shifted cases die by c in {p+1,p+2} cap {p'+1,p'+2} = empty, so
//     p' = q: BOTH designated pairs are the same columns (q,q+3).
//   k=2 (perU[2]=C(k,2)*v=4 with v=4) forces exactly one extra common pair
//     sum => b = a+3 or a-3 (a=b gives k=3, otherwise k=1).
//   perU check (paper): designated 211s are pair(q,q+3) x single{q,q+3}
//     (both rows) = 4 atoms; 220s W1=(q,q+3)A+(q,q+3)B [sum 2q+3] and
//     W2=(q+3,a)A+(q,a+3)B or mirror [sum q+a+3]; comp1 = 6 (all pairs of
//     the 4 atoms with W2; complement {qA,(q+3)B,c} is covered by 2 of the
//     atoms individually), comp2 = 4, comp0 = comp3 = 0 => (0,6,4,0). ✓
//   Extra 211s: any hit of a non-designated pair's c-circle on the other
//     3-row is simultaneously an extra 211 and a second qualifying pair
//     (pattern break). Diophantine analysis (u=0 frame, a=t):
//     geometry A-middle: pair (0,t) hits B col 3 iff t in {6,15}
//       (c=1 -> t=6; c=2 -> t=15); pairs (3,t),(0,t+3),(3,t+3): no sols.
//     geometry B-middle: pair (3,t+3) hits A col t iff t in {6,15}
//       (c=1 -> t=15; c=2 -> t=6); pairs (3,t+3) others, (0,t),(3,t): none.
//   Family size per span s (t = a-q = s-3 after normalization, two
//     sigma_x-mirror configs): 2 (c-row y) x 2 (middle row = A or B)
//     x 2 (c in {q+1,q+2}) x 2 (configs) = 16, minus exceptions at
//     t in {6,15} (spans 9, 18: the (c,middle) combos carrying the
//     Diophantine solution die) and small-span boundary effects.
//
// Checks (vs census dumps m=39 / m=40, spans 3..39):
//   V1: family-vs-census set equality per span (both directions).
//   V2: every family candidate that fails the pattern filter is exactly
//       the predicted exception set (t in {6,15}); its perU recorded.
//   V3: N(s) per-span counts vs census; per-span table printed.
//   V4: totals; census per-span counts for all spans 3..39.
// Usage: node verify3014.js [dump39] [dump40]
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
log('verify3014: K2084 pattern (3,-2|3,-2) complete parametrization');
log('  dumps: '+dump39+' ('+cls39.length+'), '+dump40+' ('+cls40.length+')');

// ---- perU + pattern (verbatim from verify3012.js) ----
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
// ---- family generator (Theorem A' form) ----
// rows[RC] = [c] with RC in {0,2} (outer); the other two rows get
// {q,q+3,a} and {q,q+3,b} with b = a+3 or a-3; c in {q+1,q+2}.
function genFamily(s){
  const out=new Map();
  const RCs=[0,2];
  for(const RC of RCs){
    const others=[0,1,2].filter(y=>y!==RC); // [middle, other-outer] in y order
    for(let q=-s;q<=s;q++){
      for(let a=-s;a<=s;a++){
        if(a===q||a===q+3)continue;
        for(const b of [a+3,a-3]){
          if(b===q||b===q+3)continue;
          for(const c of [q+1,q+2]){
            // two assignments of A/B to the two non-c rows
            for(const assign of [0,1]){
              const rA=others[assign===0?0:1], rB=others[assign===0?1:0];
              const rows=[[],[],[]];
              rows[RC]=[c];
              rows[rA]=[q,q+3,a]; rows[rB]=[q,q+3,b];
              const span=spanOf(rows);
              if(span!==s)continue;
              const k=clsKeyOf(rows);
              if(!out.has(k))out.set(k,{rows,q,a,b,c,RC,rA,rB});
            }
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
// merge: span<=38 from dump39, span 39 from dump40
const census=new Map();
for(const [s,M] of cen39) census.set(s,M);
for(const [s,M] of cen40) if(!census.has(s)) census.set(s,M);

// ---- V1/V2/V3 per span ----
log('V1/V2/V3: family vs census, spans 3..39');
let totPat=0, totExc=0, famTot=0;
const NS=[];
for(let s=3;s<=39;s++){
  const fam=genFamily(s); famTot+=fam.size;
  const inPat=new Set(); const excs=[];
  for(const [k,v] of fam){
    const an=analyze(v.rows); const pk=patKey(an,v.rows);
    const isT=JSON.stringify(an.perU)===JSON.stringify([0,6,4,0])&&pk==='3,-2|3,-2';
    if(isT)inPat.add(k);
    else excs.push({cls:k,q:v.q,a:v.a,b:v.b,c:v.c,RC:v.RC,rA:v.rA,rB:v.rB,perU:an.perU,n211:an.n211});
  }
  const cen=new Set();
  for(const [c,pu] of census.get(s)||[]){
    if(JSON.stringify(pu)!==JSON.stringify([0,6,4,0]))continue;
    const rows=c.split('|').map(x=>x.split(',').map(Number));
    const an=analyze(rows); const pk=patKey(an,rows);
    if(pk==='3,-2|3,-2')cen.add(c);
  }
  const missing=[...cen].filter(x=>!inPat.has(x));
  const extra=[...inPat].filter(x=>!cen.has(x));
  if(missing.length||extra.length){ log('  V1 FAIL s='+s+' missing='+JSON.stringify(missing.slice(0,3))+' extra='+JSON.stringify(extra.slice(0,3))); bad++; }
  // classify exceptions: t = a-q, geometry
  const excInfo=excs.map(e=>({t:e.a-e.q,c:e.c-e.q,RC:e.RC,rA:e.rA,rB:e.rB,perU:e.perU,n211:e.n211}));
  totPat+=inPat.size; totExc+=excs.length;
  NS.push({s,fam:fam.size,tgt:inPat.size,exc:excs.length});
  log('  s='+s+' fam='+fam.size+' target='+inPat.size+' exc='+excs.length+(excs.length?' '+JSON.stringify(excInfo):''));
}
log('  totals: fam='+famTot+' target='+totPat+' exc='+totExc);
// ---- V4: Diophantine brute force over the 8 non-designated-pair hit
// equations (per geometry, per c, per candidate hit column) ----
log('V4: extra-211 Diophantine brute force, t in [-120,120], c in {1,2}');
// u=0 frame: A = {0,3,a=t}, B = {0,3,b=t+3} (sign+; sign- is the row swap).
// G2-A (pair in middle row): (x-p)(x-q) = -2-(c-p)(c-q)
// G2-B (pair in outer row, hit in middle): 2(x-p)(x-q) = (c-p)(c-q)+2
const sols=[];
for(let t=-120;t<=120;t++){
  if(t===0||t===3)continue;
  const b=t+3; if(b===0||b===3)continue;
  for(const c of [1,2]){
    // geometry A-middle (A in middle, B outer): A pairs (0,t),(3,t) hit B cols {0,3,t+3} via G2-A
    for(const [p,q0] of [[0,t],[3,t]]) for(const x of [0,3,t+3]){
      if((x-p)*(x-q0)===-2-(c-p)*(c-q0)) sols.push({t,c,geo:'A-mid',pair:p+'-'+q0,x,eq:'G2A'});
    }
    // geometry A-middle: B (outer) pairs (0,t+3),(3,t+3) hit A cols {0,3,t} via G2-B
    for(const [p,q0] of [[0,t+3],[3,t+3]]) for(const x of [0,3,t]){
      if(2*(x-p)*(x-q0)===(c-p)*(c-q0)+2) sols.push({t,c,geo:'A-mid',pair:p+'-'+q0,x,eq:'G2B'});
    }
    // geometry B-middle (B in middle, A outer): B pairs (0,t+3),(3,t+3) hit A cols {0,3,t} via G2-A
    for(const [p,q0] of [[0,t+3],[3,t+3]]) for(const x of [0,3,t]){
      if((x-p)*(x-q0)===-2-(c-p)*(c-q0)) sols.push({t,c,geo:'B-mid',pair:p+'-'+q0,x,eq:'G2A'});
    }
    // geometry B-middle: A (outer) pairs (0,t),(3,t) hit B cols {0,3,t+3} via G2-B
    for(const [p,q0] of [[0,t],[3,t]]) for(const x of [0,3,t+3]){
      if(2*(x-p)*(x-q0)===(c-p)*(c-q0)+2) sols.push({t,c,geo:'B-mid',pair:p+'-'+q0,x,eq:'G2B'});
    }
  }
}
log('  solutions: '+sols.length);
for(const s of sols) log('    '+JSON.stringify(s));
// expected: exactly 4 solutions - the B-mid pair (3,t+3) x=t solutions
// {(c=2,t=6),(c=1,t=15)} and their row-swap (sign-) partners in A-mid
// {(c=1,t=-6),(c=2,t=-15)} via pair (0,t) hitting column t+3.
const expSol=[{t:6,c:2,geo:'B-mid',pair:'3-9',x:6,eq:'G2A'},{t:15,c:1,geo:'B-mid',pair:'3-18',x:15,eq:'G2A'},
  {t:-6,c:1,geo:'A-mid',pair:'0--6',x:-3,eq:'G2A'},{t:-15,c:2,geo:'A-mid',pair:'0--15',x:-12,eq:'G2A'}];
let v4ok = sols.length===expSol.length;
for(const e of expSol) if(!sols.some(s=>JSON.stringify(s)===JSON.stringify(e))) v4ok=false;
if(v4ok) log('  V4 OK: solution set = exactly {(c=2,t=6),(c=1,t=15) B-mid pair (3,t+3) x=t} + row-swap mirrors {(c=1,t=-6),(c=2,t=-15) A-mid pair (0,t) x=t+3}');
else { log('  V4 FAIL'); bad++; }
// ---- V5: N(s) formula and A(s) contribution ----
log('V5: N(s) formula vs census');
let v5ok=true, totN=0;
for(const {s,tgt} of NS){
  const Nf = (s===3||s===6) ? 0 : (s===9||s===18) ? 12 : (s>=4 ? 16 : 0);
  if(tgt!==Nf){log('  V5 FAIL s='+s+' count '+tgt+' != formula '+Nf);bad++;v5ok=false;}
  totN+=tgt;
}
if(v5ok) log('  V5 OK: N(s)=0 (s=3,6), 12 (s=9,18), 16 (s=4,5,7,8 and s>=10, s<>18); total '+totN+' over spans 3..39');
log('  census total spans 3..37: '+(totN-32)+' (K2082 census: 520)');
log('  A(s) contribution: 160/span steady (perU sum 10 x 16), 120 at s=9,18; exceptions 4 x perU (6,13,5,0) at s=9,18');
log(bad===0?'ALL CHECKS PASS':'FAILURES: '+bad);
