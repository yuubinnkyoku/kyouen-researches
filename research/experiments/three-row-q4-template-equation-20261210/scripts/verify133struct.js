// verify133struct.js: structural identities and censuses of the (1,3,3) family
// (K2082; input = counter133.js DUMPCLASSES dump, default m=38 ext dump).
//
// Independent re-derivation: k (#common pair sums of the two 3-rows) and
// v (#valid 211s) are recomputed from the class rows with a from-scratch
// det4zero; perU comes from the dump (counter133.js). Checks:
//   T1: perU[3] == 0 and perU[2] == C(k,2)*v for EVERY class.
//       Proof: 220s avoid the 1-row (comp3 impossible); #220s = k (pair sums
//       of a sorted 3-set are distinct); two distinct 220s have distinct sums
//       hence distinct A-pairs and B-pairs, and two distinct pairs of a
//       3-set union to it, so any two distinct 220s cover A u B; every 211
//       contains the 1-row point c; so comp2 covering triples <-> (unordered
//       pair of distinct 220s) x (valid 211) = C(k,2)*v.
//   T2: rigid (perU == [0,0,1,0]) <=> k == 2 and v == 1.
//       Proof: comp0 needs 3 distinct 211s, comp1 needs 2, so v == 1 kills
//       both; then perU[2] = C(k,2) == 1 forces k == 2. Converse immediate.
// Censuses (finite facts of the dump, spans 2..37):
//   C1: (perU | k,v) histogram (13 tuples; perU does NOT determine (k,v)).
//   C2: rigid 9-type x span table; A_rigid(s); orbit equalities under
//       <column reflection, 3-row swap>: {MM,HH; LL,MM}, {ML,HM; LM,MH},
//       {ML,HH; LL,MH; LM,HH; LL,HM}, {LL,HH}.
//   C3: (0,6,4,0) decomposition: every class has exactly one A-side pair and
//       one B-side pair, each with exactly 2 singles (v = 2+2); pattern key
//       (dA,prodA | dB,prodB), d = pair distance, prod = (c-p)(c-q);
//       per-pattern per-span table, activation span f, first-span spike,
//       mirror-pair equality, total sum check.
//   C4: (0,12,12,0) per-span count constancy (8 classes at every span).
// Usage: node verify133struct.js [dump.json]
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
const cls = JSON.parse(fs.readFileSync(dump,'utf8'));
const t0 = Date.now();
let badT1=0, badT2=0;
const kvHist=new Map(), typeSpan=new Map(), arigid=new Map();
const patSpan=new Map(), patTot=new Map(); let irregular0640=0;
const span0640=new Map(), span1212=new Map();
const POS={'01':'L','02':'M','12':'H'};
const ORBITS=[['MM,HH','LL,MM'],['ML,HM','LM,MH'],['ML,HH','LL,MH','LM,HH','LL,HM'],['LL,HH']];
for(const c of cls){
  const rows=c.cls.split('|').map(s=>s.split(',').map(Number));
  const r1=rows.findIndex(r=>r.length===1), [P,Q]=[0,1,2].filter(i=>i!==r1);
  const A=rows[P], B=rows[Q], cc=rows[r1][0];
  const sa=new Map(); for(let i=0;i<3;i++)for(let j=i+1;j<3;j++)sa.set(A[i]+A[j],POS[i+''+j]);
  const sb=new Map(); for(let i=0;i<3;i++)for(let j=i+1;j<3;j++)sb.set(B[i]+B[j],POS[i+''+j]);
  const common=[...sa.keys()].filter(x=>sb.has(x)).sort((a,b)=>a-b);
  const k=common.length;
  let v=0; const sides={};
  for(const [R,S,T] of [[P,Q,r1],[Q,P,r1]]){
    const rowR=rows[R], rowS=rows[S]; const hits=[];
    for(let i=0;i<3;i++)for(let j=i+1;j<3;j++){
      const xs=[];
      for(let x=0;x<3;x++) if(det4zero(rowR[i],R,rowR[j],R,rowS[x],S,cc,T)) xs.push(rowS[x]);
      if(xs.length) hits.push({p:rowR[i],q:rowR[j],xs});
    }
    v+=hits.reduce((a,h)=>a+h.xs.length,0);
    sides[R===P?'A':'B']=hits;
  }
  const perU=c.perU;
  if(perU[3]!==0 || perU[2]!==k*(k-1)/2*v){ badT1++; if(badT1<4)console.log('T1 FAIL '+c.cls+' perU='+perU+' k='+k+' v='+v); }
  const isRigid=perU[0]===0&&perU[1]===0&&perU[2]===1&&perU[3]===0;
  if(isRigid!==(k===2&&v===1)){ badT2++; if(badT2<4)console.log('T2 FAIL '+c.cls+' perU='+perU+' k='+k+' v='+v); }
  const kvk=perU.join(',')+' | k='+k+',v='+v;
  kvHist.set(kvk,(kvHist.get(kvk)||0)+1);
  if(isRigid){
    const sig=common.map(x=>sa.get(x)+sb.get(x)).join(',');
    typeSpan.set(sig+'@'+c.span,(typeSpan.get(sig+'@'+c.span)||0)+1);
    arigid.set(c.span,(arigid.get(c.span)||0)+1);
  }
  const tk=perU.join(',');
  if(tk==='0,6,4,0'){
    span0640.set(c.span,(span0640.get(c.span)||0)+1);
    if(sides.A.length===1&&sides.B.length===1&&sides.A[0].xs.length===2&&sides.B[0].xs.length===2){
      const mk=h=>(h.q-h.p)+','+((cc-h.p)*(cc-h.q));
      const key=mk(sides.A[0])+' | '+mk(sides.B[0]);
      patSpan.set(key+'@'+c.span,(patSpan.get(key+'@'+c.span)||0)+1);
      patTot.set(key,(patTot.get(key)||0)+1);
    } else irregular0640++;
  }
  if(tk==='0,12,12,0') span1212.set(c.span,(span1212.get(c.span)||0)+1);
}
console.log('verify133struct.js  dump='+dump+'  classes='+cls.length+'  elapsed='+(Date.now()-t0)+'ms');
console.log('[T1] perU[3]==0 and perU[2]==C(k,2)*v for every class: '+(badT1===0?'PASS ('+cls.length+'/'+cls.length+')':'FAIL ('+badT1+' bad)'));
console.log('[T2] rigid <=> (k==2 and v==1) for every class: '+(badT2===0?'PASS ('+cls.length+'/'+cls.length+')':'FAIL ('+badT2+' bad)'));
console.log('[C1] (perU | k,v) census:');
for(const [kk,n] of Array.from(kvHist.entries()).sort((a,b)=>b[1]-a[1])) console.log('  '+kk+' -> '+n);
console.log('[C2] A_rigid(s), s=3..37:');
let line=''; for(let s=3;s<=37;s++) line+=s+':'+(arigid.get(s)||0)+' ';
console.log('  '+line);
let orbOk=true;
for(const orb of ORBITS){
  for(let s=3;s<=37;s++){
    const vals=orb.map(t=>typeSpan.get(t+'@'+s)||0);
    if(!vals.every(x=>x===vals[0])){ orbOk=false; console.log('  ORBIT FAIL '+orb+' s='+s+' '+vals); }
  }
}
console.log('[C2] rigid type orbits equal at every span: '+(orbOk?'PASS':'FAIL'));
console.log('[C2] rigid type x span table (span: LL,HH LL,HM LL,MH LL,MM LM,HH LM,MH ML,HH ML,HM MM,HH):');
for(let s=3;s<=37;s++){
  let r='  '+s+':';
  for(const t of ['LL,HH','LL,HM','LL,MH','LL,MM','LM,HH','LM,MH','ML,HH','ML,HM','MM,HH']) r+=' '+(typeSpan.get(t+'@'+s)||0);
  console.log(r);
}
console.log('[C3] (0,6,4,0): total='+ (span0640.size? [...span0640.values()].reduce((a,b)=>a+b,0):0) +'  irregular='+irregular0640+'  patterns='+patTot.size);
const pats=new Map();
for(const [k2,n] of patSpan){ const [p,s]=k2.split('@'); if(!pats.has(p))pats.set(p,new Array(38).fill(0)); pats.get(p)[+s]+=n; }
const arr=Array.from(pats.entries()).map(([p,tab])=>{let f=38;for(let s=2;s<=37;s++)if(tab[s]){f=s;break;}return {p,tab,first:f};}).sort((a,b)=>a.first-b.first||a.p<b.p?-1:1);
console.log('[C3] pattern (dA,prodA | dB,prodB): first span f, total, per-span s=25..37');
for(const {p,tab,first} of arr){
  let s=''; for(let sp=25;sp<=37;sp++) s+=(tab[sp]||0)+',';
  console.log('  ['+p+'] f='+first+' tot='+patTot.get(p)+' :: '+s);
}
// mirror-pair equality
let mirOk=true;
for(const {p} of arr){
  const [l,r]=p.split(' | ');
  const q=r+' | '+l;
  if(patTot.has(q) && patTot.get(q)!==patTot.get(p)) { mirOk=false; console.log('  MIRROR FAIL '+p); }
}
console.log('[C3] A<->B mirror pairs have equal totals: '+(mirOk?'PASS':'FAIL'));
console.log('[C4] (0,12,12,0) per-span class counts (s=3..37):');
line=''; for(let s=3;s<=37;s++) line+=s+':'+(span1212.get(s)||0)+' ';
console.log('  '+line);
const vals1212=new Set(); for(let s=20;s<=37;s++) vals1212.add(span1212.get(s)||0);
console.log('[C4] (0,12,12,0) constant over s=20..37: '+(vals1212.size===1?'PASS ('+[...vals1212][0]+' classes/span)':'FAIL '+[...vals1212]));
