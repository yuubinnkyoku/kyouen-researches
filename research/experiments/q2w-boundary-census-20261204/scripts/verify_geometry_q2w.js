// Geometric verification, from scratch, independent of the chord-tuple theory.
// Brute force: enumerate all circles through >=3 grid points of a w x m board
// (integer lattice points (x,y), 0<=x<m, 0<=y<w), count those containing
// exactly 2w grid points. Exact BigInt rational arithmetic.
// Usage: node verify_geometry_q2w.js <w> <m>
const w = parseInt(process.argv[2]), m = parseInt(process.argv[3]);

// Fraction helpers (BigInt)
const bg = BigInt;
function gcd(a,b){a=a<0n?-a:a;b=b<0n?-b:b;while(b){[a,b]=[b,a%b];}return a;}
function frac(n,d){ if(d<0n){n=-n;d=-d;} const g=gcd(n,d)||1n; return [n/g,d/g]; }
function fsub(a,b){ return frac(a[0]*b[1]-b[0]*a[1], a[1]*b[1]); }
function fmul(a,b){ return frac(a[0]*b[0], a[1]*b[1]); }
function feq(a,b){ return a[0]*b[1]===b[0]*a[1]; }

const pts = [];
for(let y=0;y<w;y++) for(let x=0;x<m;x++) pts.push([x,y]);
const N = pts.length;

// circle through p1,p2,p3 -> {c:[fx,fy], r2:[fn,fd]} or null (collinear)
function circle(i,j,k){
  const [x1,y1]=pts[i],[x2,y2]=pts[j],[x3,y3]=pts[k];
  // 2(x2-x1)cx + 2(y2-y1)cy = x2^2-x1^2+y2^2-y1^2
  const a11=bg(2*(x2-x1)), b1=bg(x2*x2-x1*x1+y2*y2-y1*y1);
  const a12=bg(2*(y2-y1));
  const a21=bg(2*(x3-x1)), b2=bg(x3*x3-x1*x1+y3*y3-y1*y1);
  const a22=bg(2*(y3-y1));
  const det = a11*a22-a12*a21;
  if(det===0n) return null;
  const cx = frac(b1*a22-a12*b2, det);
  const cy = frac(a11*b2-b1*a21, det);
  const dx = fsub([bg(x1),1n],cx), dy = fsub([bg(y1),1n],cy);
  const r2 = fadd(fmul(dx,dx),fmul(dy,dy));
  return {c:[cx,cy], r2};
}
function fadd(a,b){ return frac(a[0]*b[1]+b[0]*a[1], a[1]*b[1]); }

const seen = new Map(); // key -> {c,r2}
const key = c => `${c.c[0][0]}/${c.c[0][1]},${c.c[1][0]}/${c.c[1][1]},${c.r2[0]}/${c.r2[1]}`;
let triples=0;
for(let i=0;i<N;i++)for(let j=i+1;j<N;j++)for(let k=j+1;k<N;k++){
  const c = circle(i,j,k);
  if(!c) continue;
  triples++;
  seen.set(key(c),c);
}
// count grid points on each unique circle
let cnt = 0; const found=[];
for(const c of seen.values()){
  let s=0;
  for(const [x,y] of pts){
    const dx=fsub([bg(x),1n],c.c[0]), dy=fsub([bg(y),1n],c.c[1]);
    if(feq(fadd(fmul(dx,dx),fmul(dy,dy)),c.r2)) s++;
  }
  if(s===2*w){ cnt++; found.push(c); }
}
console.log(JSON.stringify({w,m,grid_points:N,nondegenerate_triples:triples,unique_circles:seen.size,circles_with_2w_points:cnt}));
