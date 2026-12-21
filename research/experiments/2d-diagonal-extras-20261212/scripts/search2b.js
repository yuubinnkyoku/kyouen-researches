'use strict';
// search2b.js — 2-copy tiling search with x-flip option on copy2.
// copy2 point: (dx + (fx? 8-x : x), eps*z + c)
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
  for (let i=0;i<21;i++) for (let j=i+1;j<21;j++) {
    const p1=CORE[i], p2=CORE[j];
    for (let m=0;m<21;m++) for (let n=m+1;n<21;n++) {
      const p3=c2[m], p4=c2[n];
      if (collinear4(p1,p2,p3,p4)) return false;
      if (concyclicDet(p1,p2,p3,p4)) return false;
    }
  }
  return true;
}
const a = +process.argv[2];
let found = 0, tried = 0;
for (let dx = 9; dx <= a-9; dx++) for (const fx of [0,1]) for (const eps of [1,-1]) {
  const cLo = eps === 1 ? 0 : 15, cHi = eps === 1 ? a-16 : a-1;
  for (let c = cLo; c <= cHi; c++) {
    if (!disjoint(coreSums, sumSetOf(eps, c))) continue;
    tried++;
    const c2 = CORE.map(([x,z]) => [dx + (fx? 8-x : x), eps*z+c]);
    if (mixedOK(c2)) {
      found++;
      console.log(`VALID a=${a}: dx=${dx} fx=${fx} eps=${eps} c=${c} -> T=42 witness`);
      if (found >= 2) process.exit(0);
    }
  }
}
console.log(`a=${a}: tried(sumDisjoint)=${tried} valid=${found}`);
