'use strict';
// search2.js — search for a valid 2-copy tiling of the 21-point core on a x a.
// Copy1 = identity. Copy2 = (dx + x, eps*z + c). Mixed quads (2+2 splits)
// checked exactly: collinear via cross products (Number, exact), concyclic
// via 4x4 determinant (BigInt). Within-copy validity is isometry-invariant.
const CORE = [[0,0],[0,1],[0,5],[1,1],[1,2],[2,11],[2,12],[2,15],[3,3],[3,5],
              [4,0],[5,3],[5,4],[5,8],[6,0],[6,9],[6,13],[7,4],[7,6],[7,10],[8,3]];
function collinear4(p1,p2,p3,p4){
  const ux=p2[0]-p1[0], uy=p2[1]-p1[1];
  const c=(q)=>ux*(q[1]-p1[1])-uy*(q[0]-p1[0]);
  return c(p3)===0 && c(p4)===0;
}
function concyclicDet(p1,p2,p3,p4){
  const rows=[p1,p2,p3,p4].map(p=>[BigInt(p[0]*p[0]+p[1]*p[1]),BigInt(p[0]),BigInt(p[1]),1n]);
  const minor=(r,c)=>{const m=[];for(let i=0;i<4;i++){if(i===r)continue;const row=[];for(let j=0;j<4;j++){if(j===c)continue;row.push(rows[i][j]);}m.push(row);}return m[0][0]*(m[1][1]*m[2][2]-m[1][2]*m[2][1])-m[0][1]*(m[1][0]*m[2][2]-m[1][2]*m[2][0])+m[0][2]*(m[1][0]*m[2][1]-m[1][1]*m[2][0]);};
  return (minor(0,3)-minor(1,3)+minor(2,3)-minor(3,3))===0n;
}
// pair sums of the core per column (for sum prefilter)
const coreSums = (() => {
  const cols = new Map();
  for (const [x,z] of CORE){ if(!cols.has(x)) cols.set(x,[]); cols.get(x).push(z); }
  const s = new Set();
  for (const zs of cols.values()) for (let i=0;i<zs.length;i++) for (let j=i+1;j<zs.length;j++) s.add(zs[i]+zs[j]);
  return s;
})();
function sumSetOf(eps,c){ const s=new Set(); for (const v of coreSums) s.add(eps*v+2*c); return s; }
function disjoint(a,b){ for (const v of a) if (b.has(v)) return false; return true; }

function mixedOK(c2){
  // c2: array of 21 transformed points; check all 2(core)+2(copy2) quads
  for (let i=0;i<21;i++) for (let j=i+1;j<21;j++) {
    const p1=CORE[i], p2=CORE[j];
    for (let m=0;m<21;m++) for (let n=m+1;n<21;n++) {
      const p3=c2[m], p4=c2[n];
      if (collinear4(p1,p2,p3,p4)) return [p1,p2,p3,p4];
      if (concyclicDet(p1,p2,p3,p4)) return [p1,p2,p3,p4];
    }
  }
  return null;
}
const a = +process.argv[2];
let found = 0, tried = 0;
for (let dx = 9; dx <= a-9; dx++) {
  for (const eps of [1,-1]) {
    const cLo = eps === 1 ? 0 : 15, cHi = eps === 1 ? a-16 : a-1;
    for (let c = cLo; c <= cHi; c++) {
      const s2 = sumSetOf(eps, c);
      if (!disjoint(coreSums, s2)) continue;
      tried++;
      const c2 = CORE.map(([x,z]) => [dx+x, eps*z+c]);
      const bad = mixedOK(c2);
      if (!bad) {
        found++;
        console.log(`VALID a=${a}: dx=${dx} eps=${eps} c=${c} -> T=42 witness`);
        if (found >= 3) process.exit(0);
      }
    }
  }
}
console.log(`a=${a}: tried(sumDisjoint)=${tried} valid=${found}`);
