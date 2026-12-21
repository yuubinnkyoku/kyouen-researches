/* conic (6-arc) count for all 13 published orbit reps */
'use strict';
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
function isArcPts(Pt){ for(let i=0;i<Pt.length;i++) for(let j=i+1;j<Pt.length;j++) for(let k=j+1;k<Pt.length;k++) if (lineMasks[lineThrough(Pt[i],Pt[j])]&(1<<Pt[k])) return false; return true; }
function conicCount(S) {
  const P = maskPts(S); let n = 0;
  const rec = (st, i) => { if (st.length === 6) { if (isArcPts(st)) n++; return; } for (let j = i; j < P.length; j++) { st.push(P[j]); rec(st, j+1); st.pop(); } };
  rec([], 0); return n;
}
const reps = [
  ['13', 0x000739e7], ['14', 0x00273db3],
  ['15-0', 0x0023dfbc], ['15-1', 0x00675d5d], ['15-2', 0x00673e5d], ['15-3', 0x00675cdd], ['15-4', 0x006b5f27],
  ['16-0', 0x0027df7c], ['16-1', 0x00277dfc], ['16-2', 0x00ebb1dd], ['16-3', 0x000f7bde], ['16-4', 0x000f7dde], ['16-5', 0x000f7bfc],
];
for (const [name, m] of reps) {
  console.log(name, 'conics:', conicCount(m));
}
