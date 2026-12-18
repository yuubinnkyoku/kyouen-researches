'use strict'; // Independent brute-force check: is the q0=1, M=25, w0=(0,0) class a failure?
// W(X) = min over 5-subsets of max(range_x, range_y); D(X) = same in (x-y, x+y).
// failure <=> W === D (equivalently ncut5 = W+1 === ndiagMin+1... ncut5=W+1, ndiagMin=D).
function bruteWD(pts) {
  const n = pts.length; let W = Infinity, D = Infinity;
  const idx = [];
  function rec(start, depth) {
    if (depth === 5) {
      let xmin=Infinity,xmax=-Infinity,ymin=Infinity,ymax=-Infinity,umin=Infinity,umax=-Infinity,vmin=Infinity,vmax=-Infinity;
      for (const i of idx) { const [x,y]=pts[i];
        if(x<xmin)xmin=x; if(x>xmax)xmax=x; if(y<ymin)ymin=y; if(y>ymax)ymax=y;
        const u=x-y,v=x+y; if(u<umin)umin=u; if(u>umax)umax=u; if(v<vmin)vmin=v; if(v>vmax)vmax=v; }
      const w = Math.max(xmax-xmin, ymax-ymin), d = Math.max(umax-umin, vmax-vmin);
      if (w<W) W=w; if (d<D) D=d;
      return;
    }
    for (let i = start; i < n; i++) { idx[depth]=i; rec(i+1, depth+1); }
  }
  rec(0,0);
  return {W, D};
}
// class: all lattice points on x^2+y^2=25 (q0=1, w0=(0,0))
const pts = [];
for (let x=-5;x<=5;x++) for (let y=-5;y<=5;y++) if (x*x+y*y===25) pts.push([x,y]);
console.log('class size', pts.length);
const {W,D} = bruteWD(pts);
console.log('W =', W, ' D =', D, ' ncut5 =', W+1, ' ndiagMin =', D, ' failure(n=d+1):', (W+1)===D+1);
// witness chord check (theorem): chord (±4,3), window |x|+|y-3|<=4
const win = pts.filter(([x,y]) => Math.abs(x)+Math.abs(y-3)<=4);
console.log('window around chord (±4,3):', JSON.stringify(win), 'count', win.length);
const win2 = pts.filter(([x,y]) => Math.abs(x)+Math.abs(y+3)<=4);
console.log('window around chord (±4,-3):', JSON.stringify(win2), 'count', win2.length);
// also m=13 for contrast
const pts13 = [];
for (let x=-13;x<=13;x++) for (let y=-13;y<=13;y++) if (x*x+y*y===169) pts13.push([x,y]);
const r13 = bruteWD(pts13);
console.log('m=13: size', pts13.length, 'W =', r13.W, 'D =', r13.D, 'failure:', (r13.W+1)===r13.D+1);
// m=5 (M=25) 2i-image m=10
const pts10 = [];
for (let x=-10;x<=10;x++) for (let y=-10;y<=10;y++) if (x*x+y*y===100) pts10.push([x,y]);
const r10 = bruteWD(pts10);
console.log('m=10: size', pts10.length, 'W =', r10.W, 'D =', r10.D, 'failure:', (r10.W+1)===r10.D+1);
