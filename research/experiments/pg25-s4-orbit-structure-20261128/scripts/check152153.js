/* verify conic-count (6-arcs in S) is constant on orbits 15-2 and 15-3 (samples) */
'use strict';
const fs = require('fs');
const Q = 5;
const pts = [];
for (let a = 0; a < Q; a++) for (let b = 0; b < Q; b++) for (let c = 0; c < Q; c++) {
  if (!a && !b && !c) continue;
  if (!(a === 1 || (!a && b === 1) || (!a && !b && c === 1))) continue;
  pts.push([a, b, c]);
}
const N = 31;
const idx = new Map(); pts.forEach((p, i) => idx.set(p.join(','), i));
const lineMasks = [];
for (let a = 0; a < Q; a++) for (let b = 0; b < Q; b++) for (let c = 0; c < Q; c++) {
  if (!a && !b && !c) continue;
  if (!(a === 1 || (!a && b === 1) || (!a && !b && c === 1))) continue;
  let m = 0;
  for (let p = 0; p < N; p++) { const [x,y,z] = pts[p]; if ((a*x+b*y+c*z)%Q===0) m |= 1<<p; }
  lineMasks.push(m);
}
const linesThrough = Array.from({length:N},()=>[]);
for (let L=0;L<31;L++) for (let p=0;p<N;p++) if (lineMasks[L]&(1<<p)) linesThrough[p].push(L);
function lineThrough(p,q){ for (const L of linesThrough[p]) if (lineMasks[L]&(1<<q)) return L; throw new Error('x'); }
function popcount(m){ let c=0; while(m){m&=m-1;c++;} return c; }
function maskPts(m){ const r=[]; for(let p=0;p<N;p++) if (m&(1<<p)) r.push(p); return r; }
function matApplyPerm(M){ const perm=new Int8Array(N);
  for(let p=0;p<N;p++){ const [x,y,z]=pts[p]; const v=[0,1,2].map(r=>(M[r][0]*x+M[r][1]*y+M[r][2]*z)%Q);
    let lead=v[0]?v[0]:(v[1]?v[1]:v[2]); let inv=1; for(let f=1;f<Q;f++) if((lead*f)%Q===1){inv=f;break;}
    const w=v.map(t=>(t*inv)%Q); perm[p]=idx.get(w.join(',')); }
  return perm; }
const GENS1=[[[1,1,0],[0,1,0],[0,0,1]],[[1,0,0],[0,1,1],[0,0,1]],[[0,1,0],[0,0,1],[1,0,0]],[[2,0,0],[0,1,0],[0,0,1]]];
function permApplyMask(perm,mask){ let r=0; for(let p=0;p<N;p++) if(mask&(1<<p)) r|=1<<perm[p]; return r; }
const gens=GENS1.map(matApplyPerm);
function orbitMembers(m0, cap) { // first `cap` members via BFS
  const seen = new Set([m0]); const q = [m0]; const out = [];
  while (q.length && out.length < cap) {
    const s = q.shift(); out.push(s);
    for (const g of gens) { const t = permApplyMask(g, s); if (!seen.has(t)) { seen.add(t); q.push(t); } }
  }
  return out;
}
function isArcPts(Pt){ for(let i=0;i<Pt.length;i++) for(let j=i+1;j<Pt.length;j++) for(let k=j+1;k<Pt.length;k++) if (lineMasks[lineThrough(Pt[i],Pt[j])]&(1<<Pt[k])) return false; return true; }
function conicCount(S) {
  const P = maskPts(S); let n = 0;
  const rec = (st, i) => {
    if (st.length === 6) { if (isArcPts(st)) n++; return; }
    for (let j = i; j < P.length; j++) { st.push(P[j]); rec(st, j+1); st.pop(); }
  };
  rec([], 0);
  return n;
}
const c2 = orbitMembers(0x00673e5d, 300).map(conicCount);
const c3 = orbitMembers(0x00675cdd, 300).map(conicCount);
console.log('15-2 sample conic counts (300 members):', JSON.stringify([...new Set(c2)]), 'all 20?', c2.every(x=>x===20));
console.log('15-3 sample conic counts (300 members):', JSON.stringify([...new Set(c3)]), 'all 22?', c3.every(x=>x===22));
