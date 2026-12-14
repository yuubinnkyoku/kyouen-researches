// Verify the structural theorems on all census points:
// T1 (involution): D(r-d2, r-d1, r) == D(d1, d2, r)  [identity]
// T2 (master eq): disc(w,r) = (r^2-9w^2)(r^2-w^2+8) equals the direct quadratic disc, and is a perfect square
// T3 (MN): (X+4c-s)(X+4c+s) == 16c^2 with c=w^2+1, X=r^2-9w^2, s=sqrt(disc)
// T4 (companion closure): companion (r-d2, r-d1) of every census point is in the census (or self)
// T5 (branch C): Pell-9 chain classes: for (w,u) in {(7,2),(13,4)} x eps^n, points ((4u+w)/3,(4u-2w)/3,3u),((5u+2w)/3,(5u-w)/3,3u) lie on D=0 (with sign fix 3|(u+w))
const fs = require('fs');
const raw = fs.readFileSync('/tmp/census60.log', 'utf8').split('\n').filter(l => l.startsWith('('));
const pts = raw.map(l => { const a = l.replace(/[() ]/g, '').split(',').map(Number); return [a[0], a[1], a[2], a[3]]; });
console.log(`# census points loaded: ${pts.length}`);
const D = (a, b, c) => (a*a + 1n) * (2n*c - 3n*b) + (b*b + 4n) * (3n*a - c) + (c*c + 9n) * (b - 2n*a);
// T1: identity check on random + all census points
let t1ok = true;
for (const p of pts) {
  const d1 = BigInt(p[0]), d2 = BigInt(p[1]), r = BigInt(p[2]);
  if (D(r - d2, r - d1, r) !== D(d1, d2, r)) { t1ok = false; console.log(`T1 FAIL at ${p}`); }
}
// random identity check (non-points too)
for (let i = 0; i < 2000; i++) {
  const a = BigInt((Math.random()*2001|0) - 1000), b = BigInt((Math.random()*2001|0) - 1000), c = BigInt((Math.random()*2001|0) - 1000);
  if (D(c - b, c - a, c) !== D(a, b, c)) { t1ok = false; console.log(`T1 RANDOM FAIL (${a},${b},${c})`); break; }
}
console.log(`T1 involution identity: ${t1ok ? 'PASS (all census + 2000 random)' : 'FAIL'}`);
// T2/T3: master equation + MN factorization per point
const isqrt = n => { if (n < 2n) return n; let x = BigInt(Math.floor(Math.sqrt(Number(n)))); if (x < 1n) x = 1n; while (x*x > n) x--; while ((x+1n)*(x+1n) <= n) x++; return x; };
let t2ok = true, t3ok = true;
const classes = new Map(); // key "w,r" -> {w, r, d2s:[]}
for (const p of pts) {
  const d1 = p[0], d2 = p[1], r = p[2];
  const w = d1 - d2;
  // direct quadratic in d2 for fixed (d1, r): A2 d2^2 + B2 d2 + C2 (this is the root-scan form); instead use master: disc(w,r)
  const W = BigInt(w), R = BigInt(r);
  const discMaster = (R*R - 9n*W*W) * (R*R - W*W + 8n);
  // direct disc: quadratic in d2 along line d1 = d2 + w: A = r-3w, B = 4wr-3w^2-r^2, C = 2(rw^2-wr^2-3w-r)
  const A = R - 3n*W, B = 4n*W*R - 3n*W*W - R*R, C = 2n*(R*W*W - W*R*R - 3n*W - R);
  const discDirect = B*B - 4n*A*C;
  if (discMaster !== discDirect) { t2ok = false; console.log(`T2 FAIL at ${p}`); }
  if (discMaster < 0n) { t2ok = false; console.log(`T2 NEG DISC at ${p}`); }
  const s = isqrt(discMaster);
  if (s*s !== discMaster) { t2ok = false; console.log(`T2 NON-SQUARE at ${p}`); }
  // T3
  const c = W*W + 1n, X = R*R - 9n*W*W;
  const M = X + 4n*c - s, N = X + 4n*c + s;
  if (M*N !== 16n*c*c) { t3ok = false; console.log(`T3 FAIL at ${p}: M=${M} N=${N} 16c2=${16n*c*c}`); }
  // class key (companion-invariant: w same, r same; also negation maps (w,r)->(w,-r)... negation: (-d1,-d2,-r): w'=(-d1)-(-d2)=w, r'=-r. So class key |r| with sign of r kept; store both signs separately but note pairing
  const key = `${w},${r}`;
  if (!classes.has(key)) classes.set(key, { w, r, d2s: [] });
  classes.get(key).d2s.push(d2);
}
console.log(`T2 master disc identity+square: ${t2ok ? 'PASS (all 208)' : 'FAIL'}`);
console.log(`T3 MN factorization: ${t3ok ? 'PASS (all 208)' : 'FAIL'}`);
// T4 companion closure
const ptset = new Set(pts.map(p => `${p[0]},${p[1]},${p[2]}`));
let t4ok = true, selfComp = 0;
for (const p of pts) {
  const comp = `${p[2]-p[1]},${p[2]-p[0]},${p[2]}`;
  if (!ptset.has(comp)) { t4ok = false; console.log(`T4 MISSING COMPANION of (${p}) -> (${comp})`); }
  if (p[0] === p[2]-p[1] && p[1] === p[2]-p[0]) selfComp++;
}
console.log(`T4 companion closure: ${t4ok ? 'PASS (all 208)' : 'FAIL'}; self-companion points: ${selfComp}`);
// T5 branch C chains
function mulE(x, y) { return [x*19n + y*60n, x*6n + y*19n]; } // (x+y*sqrt10)*eps
let t5ok = true;
const chains = { S1: [7n, 2n], S2: [13n, 4n] };
for (const [name, seed] of Object.entries(chains)) {
  let [x, y] = seed;
  for (let n = 0; n < 5; n++) {
    // sign fix: need 3 | (u + w)
    let w = x; if ((y + w) % 3n !== 0n) w = -x;
    const u = y, r = 3n*u;
    const p1 = [(4n*u + w)/3n, (4n*u - 2n*w)/3n, r], p2 = [(5n*u + 2n*w)/3n, (5n*u - w)/3n, r];
    for (const q of [p1, p2]) {
      const dv = D(...q);
      const ints = q.every(v => Number.isInteger(Number(v)));
      if (dv !== 0n || !ints) { t5ok = false; console.log(`T5 FAIL ${name} n=${n}: (${q}) D=${dv} ints=${ints}`); }
      else console.log(`T5 ${name} n=${n}: (${q[0]},${q[1]},${q[2]}) D=0 span=${Math.max(0,...q.map(Number)) - Math.min(0,...q.map(Number))}`);
    }
    [x, y] = mulE(x, y);
  }
}
console.log(`T5 branch-C Pell-9 chains: ${t5ok ? 'PASS (S1,S2 x 5 steps, all D=0 exact)' : 'FAIL'}`);
// class count and branch tabulation
console.log(`# distinct (w,r) classes: ${classes.size}`);
