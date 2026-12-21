'use strict'; // full C(n,5) brute force W/D for one class, independent of minWindow5
function isqrt(n){ let r=Math.floor(Math.sqrt(n)); while(r*r>n)r--; while((r+1)*(r+1)<=n)r++; return r; }
const M = parseInt(process.env.MX || '21390625', 10);
const pts = [];
for (let x = -isqrt(M); x <= isqrt(M); x++) { const s = M - x*x; if (s < 0) continue; const y = isqrt(s);
  if (y*y !== s) continue; if (y === 0) pts.push([x, 0]); else { pts.push([x, y]); pts.push([x, -y]); } }
const n = pts.length;
const tp = pts.map(p => [p[0]-p[1], p[0]+p[1]]);
let W = Infinity, D = Infinity;
const cur = [];
(function rec(start){
  if (cur.length === 5) {
    let x0=Infinity,x1=-Infinity,y0=Infinity,y1=-Infinity,u0=Infinity,u1=-Infinity,v0=Infinity,v1=-Infinity;
    for (const i of cur){ const p=pts[i], q=tp[i];
      if(p[0]<x0)x0=p[0]; if(p[0]>x1)x1=p[0]; if(p[1]<y0)y0=p[1]; if(p[1]>y1)y1=p[1];
      if(q[0]<u0)u0=q[0]; if(q[0]>u1)u1=q[0]; if(q[1]<v0)v0=q[1]; if(q[1]>v1)v1=q[1]; }
    const w = Math.max(x1-x0, y1-y0), d = Math.max(u1-u0, v1-v0);
    if (w < W) W = w; if (d < D) D = d;
    return;
  }
  for (let i = start; i < n; i++){ cur.push(i); rec(i+1); cur.pop(); }
})(0);
console.log(`M=${M} n=${n} full-brute W=${W} D=${D} fail=${W===D}`);
