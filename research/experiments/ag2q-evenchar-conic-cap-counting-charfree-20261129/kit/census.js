// K1429 kit: AG(2,q) cap census (even q). q=4: verified by independent brute in Python;
// here DFS with pair-line forbidden masks (BigInt), counting caps per size up to maxDepth.
'use strict';
const { GF } = require('./gf.js');
function pairLines(h) {
  const F = GF(h), q = F.q, mul = F.mul, add = F.add;
  const N = q*q;
  const lineThrough = new Map();
  for (let a = 0; a < N; a++) for (let b = a+1; b < N; b++) {
    const ax = a%q, ay = (a-ax)/q, bx = b%q, by = (b-bx)/q;
    const dx = add(bx,ax), dy = add(by,ay);
    let m = 0n;
    for (let t = 0; t < q; t++) {
      const x = add(ax, mul(t,dx)), y = add(ay, mul(t,dy));
      m |= 1n << BigInt(y*q+x);
    }
    lineThrough.set(a*N+b, m);
  }
  return {lineThrough, N, q};
}
function capCensus(h, maxDepth) {
  const {lineThrough, N} = pairLines(h);
  const counts = new Array(maxDepth+1).fill(0);
  const S = [];
  function dfs(last, size, forbidden) {
    counts[size]++;
    if (size === maxDepth) return;
    for (let p = last+1; p < N; p++) {
      if ((forbidden >> BigInt(p)) & 1n) continue;
      let nf = forbidden;
      for (const a of S) nf |= lineThrough.get((a<p?a*N+p:p*N+a));
      S.push(p);
      dfs(p, size+1, nf);
      S.pop();
    }
  }
  dfs(-1, 0, 0n);
  return counts;
}
const C = (n,k) => { if (k<0||k>n) return 0; let r=1; for (let i=0;i<k;i++) r = r*(n-i)/(i+1); return Math.round(r); };
function formulas(q) {
  const N0 = q*q*q*(q-1)*(q-1)/2, N1 = q*q*(q*q-1), N2 = q*q*q*(q*q-1)/2;
  const conic = t => N0*C(q+1,t)+N1*C(q,t)+N2*C(q-1,t);
  return {N0, N1, N2, conic};
}
module.exports = { pairLines, capCensus, formulas, C };
if (require.main === module) {
  const out = {census: []};
  // q=4 full (max cap size 6)
  {
    const f4 = formulas(4);
    const counts4 = capCensus(2, 6);
    out.census.push({q:4, counts: counts4, pred3: C(16,3)-4*5*C(4,3), pred4: f4.conic(4)/2, pred5: f4.conic(5), pred6_total: null});
  }
  // q=8 full (max cap size 10)
  {
    const f8 = formulas(8);
    const counts8 = capCensus(3, 10);
    out.census.push({q:8, counts: counts8, pred3: C(64,3)-8*9*C(8,3), pred4: f8.conic(4)/6, pred5: f8.conic(5), conic6: f8.conic(6)});
  }
  process.stdout.write(JSON.stringify(out) + '\n');
}
