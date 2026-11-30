// K1445 probe: char-2 diagonal-line theorem and universal u=4 absence
// Deterministic (LCG seeds fixed). No randomness beyond seeded LCG.
'use strict';
const fs = require('fs');

const POLYS = {2:0b111,3:0b1011,4:0b10011,5:0b100101,6:0b1000011,7:0b10001001,
               8:0b100011101,9:0b1000010001,10:0b10000001001,11:0b100000000101};
function GF(h){
  const n=1<<h, poly=POLYS[h];
  const exp=new Array(2*n).fill(0), log=new Array(n).fill(-1);
  let x=1;
  for(let i=0;i<n-1;i++){ exp[i]=x; log[x]=i; x<<=1; if(x&n) x^=poly; }
  for(let i=n-1;i<2*n;i++) exp[i]=exp[i-(n-1)];
  const seen=new Set(exp.slice(0,n-1));
  if(seen.size!==n-1) throw new Error(`2 not primitive for h=${h}`);
  const mul=(a,b)=> (a===0||b===0)?0:exp[log[a]+log[b]];
  const inv=a=> exp[n-1-log[a]];
  const tr=a=>{let r=0,y=a;for(let i=0;i<h;i++){r^=y;y=mul(y,y);}return r;};
  return {h,n,mul,inv,tr};
}
// LCG
function rng(seed){ let s=seed>>>0; return ()=>{ s=(s*1664525+1013904223)>>>0; return s; }; }

// projective helpers over GF(2^h)
function makePG(g){
  const cross=(p,q)=>[g.mul(p[1],q[2])^g.mul(p[2],q[1]),
                      g.mul(p[2],q[0])^g.mul(p[0],q[2]),
                      g.mul(p[0],q[1])^g.mul(p[1],q[0])];
  const on=(p,l)=> (g.mul(l[0],p[0])^g.mul(l[1],p[1])^g.mul(l[2],p[2]))===0;
  return {cross,on};
}
// prime field PG for odd contrast
function makePGp(p){
  const m=(a,b)=>Number((BigInt(a)*BigInt(b))%BigInt(p));
  const cross=(u,v)=>[ (m(u[1],v[2])-m(u[2],v[1])+p*p)%p,
                      (m(u[2],v[0])-m(u[0],v[2])+p*p)%p,
                      (m(u[0],v[1])-m(u[1],v[0])+p*p)%p ];
  const on=(pt,l)=> (m(l[0],pt[0])+m(l[1],pt[1])+m(l[2],pt[2]))%p===0;
  return {cross,on,m};
}

const out={checks:{}, data:{}};
function check(name, val){ out.checks[name]= !!val; }

// ---------- P1: diagonal collinearity + distinctness, char 2, q=4..256 ----------
function P1(){
  const res={};
  for(const h of [2,3,4,5,6,7,8]){
    const g=GF(h), pg=makePG(g), q=g.n, r=rng(12345+h);
    let col=0, noncol=0, distinct=0, arcs=0;
    for(let t=0;t<3000;t++){
      const pts=[];
      const seen=new Set();
      while(pts.length<4){
        const p=[r()%q, r()%q, r()%q];
        const k=p.join(',');
        if(!(p[0]===0&&p[1]===0&&p[2]===0) && !seen.has(k)){seen.add(k);pts.push(p);}
      }
      let bad=false;
      for(const [i,j,k] of [[0,1,2],[0,1,3],[0,2,3],[1,2,3]])
        if(pg.on(pts[i], pg.cross(pts[j],pts[k]))) bad=true;
      if(bad) continue;
      arcs++;
      const D1=pg.cross(pg.cross(pts[0],pts[1]), pg.cross(pts[2],pts[3]));
      const D2=pg.cross(pg.cross(pts[0],pts[2]), pg.cross(pts[1],pts[3]));
      const D3=pg.cross(pg.cross(pts[0],pts[3]), pg.cross(pts[1],pts[2]));
      if(!(D1[0]||D1[1]||D1[2])||!(D2[0]||D2[1]||D2[2])||!(D3[0]||D3[1]||D3[2])) { noncol+=0; distinct+=0; continue; }
      const nz=(D)=>!(D[0]===0&&D[1]===0&&D[2]===0);
      if(nz(D1)&&nz(D2)&&nz(D3)) distinct++;
      const c=pg.on(D3, pg.cross(D1,D2));
      if(c) col++; else noncol++;
    }
    res[q]={arcs, collinear:col, noncollinear:noncol, nonzero_diag_triples:distinct};
  }
  out.data.P1=res;
  check('P1_diag_collinear_all_char2', Object.values(res).every(v=>v.noncollinear===0 && v.collinear>0));
  check('P1_diag_distinct_all_char2', Object.values(res).every(v=>v.nonzero_diag_triples===v.arcs));
}

// ---------- P2: #held in {0,1,3}, and u = 6-#held, random arc+line ----------
function P2(){
  const res={};
  for(const h of [3,4,5,6,7]){
    const g=GF(h), pg=makePG(g), q=g.n, r=rng(999+h);
    const hist={}; let uMism=0, samples=0;
    for(let t=0;t<6000;t++){
      const pts=[]; const seen=new Set();
      while(pts.length<4){
        const p=[r()%q, r()%q, r()%q];
        const k=p.join(',');
        if(!(p[0]===0&&p[1]===0&&p[2]===0)&&!seen.has(k)){seen.add(k);pts.push(p);}
      }
      let bad=false;
      for(const [i,j,k] of [[0,1,2],[0,1,3],[0,2,3],[1,2,3]])
        if(pg.on(pts[i], pg.cross(pts[j],pts[k]))) bad=true;
      if(bad) continue;
      const l=[r()%q, r()%q, r()%q];
      if(l[0]===0&&l[1]===0&&l[2]===0) continue;
      if(pts.some(p=>pg.on(p,l))) continue;
      const D=[pg.cross(pg.cross(pts[0],pts[1]), pg.cross(pts[2],pts[3])),
               pg.cross(pg.cross(pts[0],pts[2]), pg.cross(pts[1],pts[3])),
               pg.cross(pg.cross(pts[0],pts[3]), pg.cross(pts[1],pts[2]))];
      const held=D.filter(d=>pg.on(d,l)).length;
      hist[held]=(hist[held]||0)+1; samples++;
      // u via distinct intersection points of the 6 secants with l
      const dirs=new Set();
      for(let i=0;i<4;i++)for(let j=i+1;j<4;j++){
        const pt=pg.cross(pg.cross(pts[i],pts[j]), l);
        // normalize
        let k2=0; while(k2<3 && pt[k2]===0) k2++;
        if(k2<3){ const inv=g.inv(pt[k2]); dirs.add(pt.map(v=>g.mul(v,inv)).join(',')); }
      }
      if(dirs.size !== 6-held) uMism++;
    }
    res[q]={samples, hist, u_mismatch:uMism};
  }
  out.data.P2=res;
  check('P2_held_in_{0,1,3}', Object.values(res).every(v=>Object.keys(v.hist).every(k=>['0','1','3'].includes(k))));
  check('P2_u_equals_6_minus_held', Object.values(res).every(v=>v.u_mismatch===0));
  check('P2_held_1_and_3_observed_pooled', Object.values(res).some(v=>v.hist['1']>0));
}

// ---------- P3/P4/P6: hyperoval external chart exhaustive ----------
// H = {P(t)=(t^2,t,1)} U {INF=(1,0,0), N=(0,1,0)}; external l: X+Y+cZ=0, Tr(c)=1
function P3(){
  const res={};
  for(const h of [3,4]){   // all external charts all c
    const g=GF(h), pg=makePG(g), q=g.n;
    for(let c=0;c<q;c++){
      if(g.tr(c)!==1) continue;
      const l=[1,1,c];
      const F=[]; for(let t=0;t<q;t++) F.push([g.mul(t,t),t,1]);
      const INF=[1,0,0], N=[0,1,0];
      const pts=[...F, INF, N];
      const hist={}; let u4=0, held2=0, u3deltaMismatch=0, labelMismatch=0, held3=0;
      const combos=[];
      const idx=[];
      const n=pts.length;
      const choose=(start,rem,acc)=>{
        if(rem===0){ idx.push(acc.slice()); return; }
        for(let i=start;i<n;i++){ acc.push(i); choose(i+1,rem-1,acc); acc.pop(); }
      };
      choose(0,4,[]);
      for(const quad of idx){
        const S=quad.map(i=>pts[i]);
        // 3 collinear check (should never trigger: hyperoval is arc)
        let bad=false;
        for(const [i,j,k] of [[0,1,2],[0,1,3],[0,2,3],[1,2,3]])
          if(pg.on(S[i], pg.cross(S[j],S[k]))) bad=true;
        if(bad){ throw new Error('3 collinear in hyperoval!'); }
        const D=[pg.cross(pg.cross(S[0],S[1]), pg.cross(S[2],S[3])),
                 pg.cross(pg.cross(S[0],S[2]), pg.cross(S[1],S[3])),
                 pg.cross(pg.cross(S[0],S[3]), pg.cross(S[1],S[2]))];
        const held=D.filter(d=>pg.on(d,l)).length;
        hist[held]=(hist[held]||0)+1;
        if(held===2) held2++;
        // u via distinct directions
        const dirs=new Set();
        for(let i=0;i<4;i++)for(let j=i+1;j<4;j++){
          const pt=pg.cross(pg.cross(S[i],S[j]), l);
          let k2=0; while(k2<3&&pt[k2]===0)k2++;
          if(k2<3){const iv=g.inv(pt[k2]); dirs.add(pt.map(v=>g.mul(v,iv)).join(','));}
        }
        if(dirs.size===4) u4++;
        // u=3 <=> diagonal line = l
        if(held===3){
          held3++;
          const dl=pg.cross(D[0],D[1]);
          const same=(a,b)=>{ // lines equal up to scalar
            // cross of two equal lines is zero vector; also check proportional via any nonzero coord
            const c0=pg.cross(a,b);
            if(c0[0]||c0[1]||c0[2]) return false;
            // nonzero check
            return (a[0]||a[1]||a[2]);
          };
          if(!same(dl,l)) u3deltaMismatch++;
        }
        // label-vs-diagonal equivalence: lambda labels from Lemma L
        const lab=(A,B)=>{
          const isF=p=>p[2]===1&&p[1]!==undefined&&p[0]===g.mul(p[1],p[1]);
          const fA=isF(A), fB=isF(B);
          if(fA&&fB){
            const s=A[1], t=B[1]; const den=s^t^1;
            if(den===0) return 'INF';
            return g.mul(g.mul(s,t)^c, g.inv(den));
          }
          if(fA&&B===N||fB&&A===N){ const s=fA?A[1]:B[1]; return g.mul(s,s)^c; }
          if(fA&&B===INF||fB&&A===INF){ return fA?A[1]:B[1]; }
          if((A===INF&&B===N)||(A===N&&B===INF)) return 'INF';
          throw new Error('bad pair');
        };
        const L={};
        for(let i=0;i<4;i++)for(let j=i+1;j<4;j++) L[[i,j]]=lab(S[i],S[j]);
        const Ms=[[[0,1],[2,3]],[[0,2],[1,3]],[[0,3],[1,2]]];
        const heldLab=Ms.filter(M=>L[M[0]]===L[M[1]]).length;
        if(heldLab!==held) labelMismatch++;
      }
      res[`q${q}_c${c}`]={hist, held2, u4, held3, u3_delta_mismatch:u3deltaMismatch, label_vs_diag_mismatch:labelMismatch};
    }
  }
  // q=32 first external chart: count3 check
  {
    const h=5, g=GF(h), pg=makePG(g), q=g.n;
    const c=[...Array(q).keys()].find(cc=>g.tr(cc)===1);
    const l=[1,1,c];
    const F=[]; for(let t=0;t<q;t++) F.push([g.mul(t,t),t,1]);
    const pts=[...F,[1,0,0],[0,1,0]];
    let held3=0, held2=0, tot=0;
    const idx=[]; const n=pts.length;
    const choose=(start,rem,acc)=>{ if(rem===0){idx.push(acc.slice());return;} for(let i=start;i<n;i++){acc.push(i);choose(i+1,rem-1,acc);acc.pop();} };
    choose(0,4,[]);
    for(const quad of idx){
      const S=quad.map(i=>pts[i]);
      const D=[pg.cross(pg.cross(S[0],S[1]), pg.cross(S[2],S[3])),
               pg.cross(pg.cross(S[0],S[2]), pg.cross(S[1],S[3])),
               pg.cross(pg.cross(S[0],S[3]), pg.cross(S[1],S[2]))];
      const held=D.filter(d=>pg.on(d,l)).length;
      tot++;
      if(held===3) held3++;
      if(held===2) held2++;
    }
    res['q32_first_c']={c, tot, held3, held2, expect_count3:(q+1)/3};
    check('P3_q32_count3', held3===(q+1)/3 && held2===0);
  }
  out.data.P3=res;
  const all=Object.entries(res).filter(([k])=>k!=='q32_first_c');
  check('P3_held2_zero_all_external_charts', all.every(([,v])=>v.held2===0));
  check('P3_u4_zero_all_external_charts', all.every(([,v])=>v.u4===0));
  check('P3_held_in_{0,1,3}', all.every(([,v])=>Object.keys(v.hist).every(k=>['0','1','3'].includes(k))));
  check('P3_u3_iff_diagline', all.every(([,v])=>v.u3_delta_mismatch===0));
  check('P3_label_equiv_diag', all.every(([,v])=>v.label_vs_diag_mismatch===0));
}

// ---------- P5: odd characteristic contrast ----------
function P5(){
  const res={};
  for(const p of [3,5,7,11]){
    const pgp=makePGp(p), r=rng(777+p);
    let col=0, noncol=0, held2=0, samples=0, heldHist={};
    for(let t=0;t<40000;t++){
      const pts=[]; const seen=new Set();
      while(pts.length<4){
        const pt=[r()%p, r()%p, r()%p];
        const k=pt.join(',');
        if(!seen.has(k) && (pt[0]||pt[1]||pt[2])){seen.add(k);pts.push(pt);}
      }
      let bad=false;
      for(const [i,j,k] of [[0,1,2],[0,1,3],[0,2,3],[1,2,3]])
        if(pgp.on(pts[i], pgp.cross(pts[j],pts[k]))) bad=true;
      if(bad) continue;
      const l=[r()%p, r()%p, r()%p];
      if(l[0]===0&&l[1]===0&&l[2]===0) continue;
      if(pts.some(pt=>pgp.on(pt,l))) continue;
      const D=[pgp.cross(pgp.cross(pts[0],pts[1]), pgp.cross(pts[2],pts[3])),
               pgp.cross(pgp.cross(pts[0],pts[2]), pgp.cross(pts[1],pts[3])),
               pgp.cross(pgp.cross(pts[0],pts[3]), pgp.cross(pts[1],pts[2]))];
      if(D.some(d=>d[0]===0&&d[1]===0&&d[2]===0)) continue;
      const coll=pgp.on(D[2], pgp.cross(D[0],D[1]));
      if(coll) col++; else noncol++;
      const held=D.filter(d=>pgp.on(d,l)).length;
      heldHist[held]=(heldHist[held]||0)+1;
      if(held===2) held2++;
      samples++;
    }
    res[p]={collinear:col, noncollinear:noncol, held2, samples, heldHist};
  }
  out.data.P5=res;
  check('P5_odd_diag_never_collinear', Object.values(res).every(v=>v.collinear===0&&v.noncollinear>0));
  check('P5_odd_u4_exists', Object.values(res).every(v=>v.held2>0));
}

// ---------- P6: ffff sum identity E1+E2=(a+e)(b+d) on external chart ----------
function P6(){
  let mism=0;
  for(const h of [3,4,5,6]){
    const g=GF(h), q=g.n, r=rng(555+h);
    for(let t=0;t<20000;t++){
      const a=r()%q,b=r()%q,d=r()%q,e=r()%q,c=r()%q;
      const E1=g.mul(g.mul(a,b)^c, d^e^1)^g.mul(g.mul(d,e)^c, a^b^1);
      const E2=g.mul(g.mul(a,d)^c, b^e^1)^g.mul(g.mul(b,e)^c, a^d^1);
      const lhs=E1^E2;
      const rhs=g.mul(a^e, b^d);
      if(lhs!==rhs) mism++;
    }
  }
  out.data.P6={sum_identity_mismatches:mism};
  check('P6_ffff_sum_identity', mism===0);
}

// ---------- P8: constructive u=5 witness for external h even (closes K1444 Thm C external cell) ----------
function P8(){
  const res={};
  // h=2 exhaustive: INff must contain held=1 sets
  {
    const g=GF(2), pg=makePG(g), q=4;
    for(let c=0;c<q;c++){
      if(g.tr(c)!==1) continue;
      const l=[1,1,c];
      const F=[]; for(let t=0;t<q;t++) F.push([g.mul(t,t),t,1]);
      const pts=[...F,[1,0,0],[0,1,0]];
      const idx=[]; const nn=pts.length;
      const choose=(start,rem,acc)=>{ if(rem===0){idx.push(acc.slice());return;} for(let i=start;i<nn;i++){acc.push(i);choose(i+1,rem-1,acc);acc.pop();} };
      choose(0,4,[]);
      let held1=0, held2=0;
      for(const quad of idx){
        const S=quad.map(i=>pts[i]);
        const D=[pg.cross(pg.cross(S[0],S[1]), pg.cross(S[2],S[3])),
                 pg.cross(pg.cross(S[0],S[2]), pg.cross(S[1],S[3])),
                 pg.cross(pg.cross(S[0],S[3]), pg.cross(S[1],S[2]))];
        const held=D.filter(d=>pg.on(d,l)).length;
        if(held===1) held1++;
        if(held===2) held2++;
      }
      res[`q4_c${c}`]={held1, held2};
    }
  }
  // h even >=4: constructive witness {P(t), P(t^2+c), INF, N}
  for(const h of [4,6,8,10]){
    const g=GF(h), pg=makePG(g), q=g.n;
    const c=[...Array(q).keys()].find(cc=>g.tr(cc)===1);
    // count bad t (t^4+t+c^2+c == 0) and also t^2+t == c impossible (Tr), t^2+t==1+c impossible (h even)
    let bad=0;
    for(let t=0;t<q;t++){ if(g.mul(g.mul(g.mul(t,t),g.mul(t,t))^t ^ g.mul(c,c)^c,1)===0) bad++; }
    let t=0;
    for(;t<q;t++){
      const x=g.mul(g.mul(g.mul(t,t),g.mul(t,t))^t ^ g.mul(c,c)^c);
      if(x!==0) break;
    }
    const s=g.mul(t,t)^c;
    const S=[[g.mul(t,t),t,1],[g.mul(s,s),s,1],[1,0,0],[0,1,0]];
    const l=[1,1,c];
    const D=[pg.cross(pg.cross(S[0],S[1]), pg.cross(S[2],S[3])),
             pg.cross(pg.cross(S[0],S[2]), pg.cross(S[1],S[3])),
             pg.cross(pg.cross(S[0],S[3]), pg.cross(S[1],S[2]))];
    const held=D.filter(d=>pg.on(d,l)).length;
    res[`q${q}_constructive`]={c, t, s, bad_t_count:bad, held, distinct: S[0].join(',')!==S[1].join(',')};
  }
  out.data.P8=res;
  const q4ok=Object.entries(res).filter(([k])=>k.startsWith('q4')).every(([,v])=>v.held1>0&&v.held2===0);
  const conok=Object.entries(res).filter(([k])=>k.includes('constructive')).every(([,v])=>v.held===1&&v.distinct===true&&v.bad_t_count<=4);
  check('P8_external_heven_u5_witness', q4ok&&conok);
}

// ---------- P7: tangent/secant chart #held spectra cross-check ----------
// tangent: l=Z=0 is NOT tangent; use tangent at P(t0): line = ? For chart C=H\l we use
// K1443 normal forms: tangent l: X + t0^2 Z ... tangent at P(t0)=(t0^2,t0,1) is
// X + (t0^2) Z ... we instead test: secant X+Y=0 (through P(0),P(1)); tangent at N:
// the tangent to H at N=(0,1,0): line Y=0? Check: secants through N are tangents at N
// iff line meets H only at N. Line aX+bY+cZ: passes N iff b=1... we compute empirically.
function P7(){
  const res={};
  for(const h of [3,4,5,6]){
    const g=GF(h), pg=makePG(g), q=g.n;
    const F=[]; for(let t=0;t<q;t++) F.push([g.mul(t,t),t,1]);
    const INF=[1,0,0], N=[0,1,0];
    const pts=[...F,INF,N];
    const isH=p=>pts.some(x=>x[0]===p[0]&&x[1]===p[1]&&x[2]===p[2]);
    // secant chart l: X+Y=0
    for(const [name,l] of [['secant',[1,1,0]]]){
      const chart=pts.filter(p=>!pg.on(p,l));
      const hist={}; let held2=0;
      const idx=[]; const nn=chart.length;
      const choose=(start,rem,acc)=>{ if(rem===0){idx.push(acc.slice());return;} for(let i=start;i<nn;i++){acc.push(i);choose(i+1,rem-1,acc);acc.pop();} };
      choose(0,4,[]);
      for(const quad of idx){
        const S=quad.map(i=>chart[i]);
        const D=[pg.cross(pg.cross(S[0],S[1]), pg.cross(S[2],S[3])),
                 pg.cross(pg.cross(S[0],S[2]), pg.cross(S[1],S[3])),
                 pg.cross(pg.cross(S[0],S[3]), pg.cross(S[1],S[2]))];
        const held=D.filter(dd=>pg.on(dd,l)).length;
        hist[held]=(hist[held]||0)+1;
        if(held===2) held2++;
      }
      res[`q${q}_${name}`]={hist, held2};
    }
    // tangent chart: tangent line at N is X=0? test: line through N meeting H only at N
    for(const l of [[1,0,0],[0,1,0],[1,0,1],[0,1,1]]){
      const meet=pts.filter(p=>pg.on(p,l)).length;
      if(meet===1){
        const chart=pts.filter(p=>!pg.on(p,l));
        const hist={}; let held2=0, tot=0;
        const idx=[]; const nn=chart.length;
        const choose=(start,rem,acc)=>{ if(rem===0){idx.push(acc.slice());return;} for(let i=start;i<nn;i++){acc.push(i);choose(i+1,rem-1,acc);acc.pop();} };
        choose(0,4,[]);
        for(const quad of idx){
          const S=quad.map(i=>chart[i]);
          const D=[pg.cross(pg.cross(S[0],S[1]), pg.cross(S[2],S[3])),
                   pg.cross(pg.cross(S[0],S[2]), pg.cross(S[1],S[3])),
                   pg.cross(pg.cross(S[0],S[3]), pg.cross(S[1],S[2]))];
          const held=D.filter(dd=>pg.on(dd,l)).length;
          hist[held]=(hist[held]||0)+1; tot++;
          if(held===2) held2++;
        }
        res[`q${q}_tangent_l${l.join('')}`]={line:l, hist, held2, tot};
      }
    }
  }
  out.data.P7=res;
  const entries=Object.values(res);
  check('P7_held2_zero_secant_tangent', entries.every(v=>v.held2===0));
  // tangent charts should have hist only {0,3} (K1444 Thm A refinement)
  const tangents=Object.entries(res).filter(([k])=>k.includes('tangent'));
  check('P7_tangent_held_in_{0,3}', tangents.every(([,v])=>Object.keys(v.hist).every(k=>['0','3'].includes(k))));
  const secants=Object.entries(res).filter(([k])=>k.includes('secant'));
  check('P7_secant_held_in_{0,1,3}', secants.every(([,v])=>Object.keys(v.hist).every(k=>['0','1','3'].includes(k))));
}

P8(); P1(); P2(); P3(); P5(); P6(); P7();
out.generated_at='2026-11-30';
out.all_ok=Object.values(out.checks).every(Boolean);
fs.mkdirSync('out',{recursive:true});
fs.writeFileSync('out/probe_k1445.json', JSON.stringify(out,null,1));
console.log(JSON.stringify(out.checks,null,1));
console.log('ALL_OK=', out.all_ok);
