// Set-level verification: circles reconstructed from chord tuples must equal
// the brute-force set of 2w-point circles. Exact BigInt rationals.
const bg=BigInt;
function gcd(a,b){a=a<0n?-a:a;b=b<0n?-b:b;while(b){[a,b]=[b,a%b];}return a;}
function frac(n,d){if(d<0n){n=-n;d=-d;}const g=gcd(n,d)||1n;return[n/g,d/g];}
function fadd(a,b){return frac(a[0]*b[1]+b[0]*a[1],a[1]*b[1]);}
function fsub(a,b){return frac(a[0]*b[1]-b[0]*a[1],a[1]*b[1]);}
function fmul(a,b){return frac(a[0]*b[0],a[1]*b[1]);}
function feq(a,b){return a[0]*b[1]===b[0]*a[1];}
const key=c=>`${c[0][0]}/${c[0][1]},${c[1][0]}/${c[1][1]},${c[2][0]}/${c[2][1]}`;

function bruteForceSet(w,m){
  const pts=[];for(let y=0;y<w;y++)for(let x=0;x<m;x++)pts.push([x,y]);
  const N=pts.length, seen=new Map();
  for(let i=0;i<N;i++)for(let j=i+1;j<N;j++)for(let k=j+1;k<N;k++){
    const[x1,y1]=pts[i],[x2,y2]=pts[j],[x3,y3]=pts[k];
    const a11=bg(2*(x2-x1)),b1=bg(x2*x2-x1*x1+y2*y2-y1*y1),a12=bg(2*(y2-y1));
    const a21=bg(2*(x3-x1)),b2=bg(x3*x3-x1*x1+y3*y3-y1*y1),a22=bg(2*(y3-y1));
    const det=a11*a22-a12*a21; if(det===0n)continue;
    const cx=frac(b1*a22-a12*b2,det), cy=frac(a11*b2-b1*a21,det);
    const dx=fsub([bg(x1),1n],cx),dy=fsub([bg(y1),1n],cy);
    const r2=fadd(fmul(dx,dx),fmul(dy,dy));
    const c=[cx,cy,r2];
    let s=0;
    for(const[x,y]of pts){const ux=fsub([bg(x),1n],cx),uy=fsub([bg(y),1n],cy);
      if(feq(fadd(fmul(ux,ux),fmul(uy,uy)),r2))s++;}
    if(s===2*w) seen.set(key(c),c);
  }
  return seen;
}
// reconstruct circles from a chord type: center (h,k), k=(4-c0^2+c1^2)/8, R2=c0^2/4+k^2
function typeCircles(w,m,type){
  const out=new Map();
  const c=type.map(bg);
  const k=frac(bg(4)-c[0]*c[0]+c[1]*c[1],8n);
  const R2=fadd(frac(c[0]*c[0],4n),fmul(k,k));
  const C=type.reduce((a,b)=>Math.max(a,b),0);
  // center x: h with h±c_y/2 in [0,m) for all y -> h in [C/2, m-1-C/2]
  // h half-integer iff chords odd; step 1 in units of 1/2? chords same parity p:
  // x-coords h±c_y/2 must be integers -> 2h ≡ c_y (mod 2). So 2h = s, s ≡ p (mod 2),
  // s from C to 2(m-1)-C inclusive.
  const p = type[0]%2; // all same parity (census guarantee)
  for(let s=C; s<=2*(m-1)-C; s++){
    if((s-p)%2!==0) continue;
    const h=frac(bg(s),2n);
    // verify all 2w points are grid points on the circle
    let ok=true;
    for(let y=0;y<w&&ok;y++){
      const dy=fsub([bg(y),1n],k);
      const t=fsub(R2,fmul(dy,dy)); // must equal (c_y/2)^2
      if(!feq(t,frac(c[y]*c[y],4n))) ok=false;
      const x1=fadd(h,frac(c[y],2n)), x2=fsub(h,frac(c[y],2n));
      if(x1[1]!==1n||x2[1]!==1n) ok=false;
      if(x1[0]<0n||x1[0]>=bg(m)||x2[0]<0n||x2[0]>=bg(m)) ok=false;
    }
    if(ok) out.set(key([h,k,R2]),[h,k,R2]);
  }
  return out;
}
const [w,m]=process.argv.slice(2).map(Number);
const types = w===3
  ? [[3,3,1],[1,3,3],[9,7,3],[3,7,9],[15,11,3],[3,11,15]]
  : [[1,3,3,1]];
const brute=bruteForceSet(w,m);
let recon=new Map();
for(const t of types){ for(const [k,v] of typeCircles(w,m,t)) recon.set(k,v); }
let match=true;
for(const k of brute.keys()) if(!recon.has(k)){match=false;console.log('brute-only:',k);}
for(const k of recon.keys()) if(!brute.has(k)){match=false;console.log('recon-only:',k);}
console.log(JSON.stringify({w,m,brute_count:brute.size,recon_count:recon.size,set_equal:match}));
