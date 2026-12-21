// verify3013.js: census-side extension of K2083 to spans 38 and 39.
// (K2084; inputs = counter133.js DUMPCLASSES dumps at m=39 and m=40,
//  each a single-m complete enumeration of all (1,3,3) classes with
//  span <= m-1. Family side is the universal Theorem-A generator of
//  verify3012.js, reused verbatim.)
//
// Checks:
//   V0: cross-dump consistency m=39 vs m=40 for spans <= 38
//       (same class set, same span, same perU; independent runs).
//   V1: family-vs-census set equality at s=38 (m=39 dump) and
//       s=39 (m=40 dump) for perU (0,6,4,0) + pattern (3,0|1,2)/(1,2|3,0).
//   V2: zero exceptions at s=38,39: every family class is in-pattern
//       with perU (0,6,4,0); no (6,13,5,0) class appears (the K2083
//       Diophantine analysis predicts no extra-211 solutions there).
//   V3: N(s) formula: N(38)=N(39)=64, per-pattern split exactly 32/32.
//   V4: staircase reconstruction T(m) = sum (m-span)*perUsum from each
//       dump; new census points A(38), A(39), ncls(38), ncls(39),
//       T(39), T(40).
//
// Usage: node verify3013.js [dump39] [dump40]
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
log('verify3013: K2083 census extension to spans 38, 39');
log('  dump39: '+dump39+' ('+cls39.length+' classes)');
log('  dump40: '+dump40+' ('+cls40.length+' classes)');

// ---- perU + pattern of a 7-point union (verbatim from verify3012.js) ----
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
// ---- family generator (Theorem A form, verbatim from verify3012.js) ----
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

// ---- V0: cross-dump consistency (spans <= 38) ----
log('V0: cross-dump consistency m=39 vs m=40, spans <= 38');
{
  const m39=new Map(), m40=new Map();
  for(const c of cls39) m39.set(c.cls,c);
  for(const c of cls40) m40.set(c.cls,c);
  let spanMismatch=0, perUMismatch=0, only39=0, only40=0;
  for(const [k,c] of m39){
    if(c.span>38) { only39++; continue; }
    const d=m40.get(k);
    if(!d){ only39++; continue; }
    if(d.span!==c.span){ spanMismatch++; if(spanMismatch<3)log('  span mismatch '+k+' '+c.span+' vs '+d.span); }
    if(JSON.stringify(d.perU)!==JSON.stringify(c.perU)){ perUMismatch++; if(perUMismatch<3)log('  perU mismatch '+k); }
  }
  for(const [k,d] of m40){ if(d.span<=38 && !m39.has(k)) only40++; }
  if(spanMismatch||perUMismatch||only39||only40){
    log('  V0 FAIL: spanMismatch='+spanMismatch+' perUMismatch='+perUMismatch+' only39='+only39+' only40='+only40); bad++;
  } else log('  V0 OK: identical class sets, spans and perU for all span<=38 classes (independent runs)');
}

// ---- V1/V2/V3: family vs census at s=38, 39 ----
const censusOf = (cls) => { const M=new Map(); for(const c of cls){ if(!M.has(c.span))M.set(c.span,new Map()); M.get(c.span).set(c.cls,c.perU);} return M; };
const cen39=censusOf(cls39), cen40=censusOf(cls40);
let totPat=0;
const NS=[];
for(const [s,cen] of [[38,cen39],[39,cen40]]){
  const fam=genFamily(s);
  const inPat=new Set(); const excs=[];
  let patA=0, patB=0;
  for(const [k,v] of fam){
    const an=analyze(v.rows); const pk=patKey(an,v.rows);
    const isT=JSON.stringify(an.perU)===JSON.stringify([0,6,4,0])&&pk&&(pk==='3,0|1,2'||pk==='1,2|3,0');
    if(isT){ inPat.add(k); if(pk==='3,0|1,2')patA++; else patB++; }
    else excs.push({cls:k,a:v.a-v.u,b:v.b-v.u,c:v.c-v.u,arr:v.arr.join(''),perU:an.perU});
  }
  const cenPat=new Set(); let cenA=0, cenB=0;
  for(const [c,pu] of cen.get(s)||[]){
    if(JSON.stringify(pu)!==JSON.stringify([0,6,4,0]))continue;
    const rows=c.split('|').map(x=>x.split(',').map(Number));
    const an=analyze(rows); const pk=patKey(an,rows);
    if(pk==='3,0|1,2'||pk==='1,2|3,0'){ cenPat.add(c); if(pk==='3,0|1,2')cenA++; else cenB++; }
  }
  const missing=[...cenPat].filter(x=>!inPat.has(x));
  const extra=[...inPat].filter(x=>!cenPat.has(x));
  if(missing.length||extra.length){ log('  V1 FAIL s='+s+' missing='+JSON.stringify(missing.slice(0,3))+' extra='+JSON.stringify(extra.slice(0,3))); bad++; }
  else log('  V1 OK s='+s+': set equality, '+inPat.size+' classes');
  if(excs.length){ log('  V2 FAIL s='+s+' unexpected exceptions: '+JSON.stringify(excs)); bad++; }
  else log('  V2 OK s='+s+': 0 exceptions (all family classes in-pattern, perU (0,6,4,0))');
  if(inPat.size!==64){ log('  V3 FAIL s='+s+' N='+inPat.size+' != 64'); bad++; }
  else if(patA!==32||patB!==32){ log('  V3 FAIL s='+s+' split '+patA+'/'+patB+' != 32/32'); bad++; }
  else log('  V3 OK s='+s+': N=64, per-pattern split 32/32 (family) / census '+cenA+'/'+cenB);
  totPat+=inPat.size;
  NS.push({s,N:inPat.size});
}
log('  total new-span classes: '+totPat+' (formula predicts 128 = 64+64)');

// ---- V4: staircase totals + new census points ----
log('V4: staircase reconstruction and new census points');
for(const [m,cls] of [[39,cls39],[40,cls40]]){
  let T=0, ncls=0; const A={};
  for(const c of cls){
    const pu=c.perU[0]+c.perU[1]+c.perU[2]+c.perU[3];
    T += (m-c.span)*pu; ncls++;
    A[c.span]=(A[c.span]||0)+pu;
  }
  log('  m='+m+': T('+m+')='+T+', classes='+ncls);
  if(m===39) log('    A(38)='+A[38]+' ncls(38)='+cls39.filter(c=>c.span===38).length);
  if(m===40) log('    A(39)='+A[39]+' ncls(39)='+cls40.filter(c=>c.span===39).length);
}
log(bad===0?'ALL CHECKS PASS':'FAILURES: '+bad);
