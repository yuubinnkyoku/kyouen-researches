#!/usr/bin/env node
// For ODD h in 5..31 (exact BigInt), compute six-transform closures of the classical
// seeds (Segre 6, Glynn sigma+gamma, Glynn 3sigma+4) and classify the merge pattern
// against each other and against the translation union.
// Known data points to explain: h=5 Glynn(24) in translation orbit(4);
// h=7 closure(3s+4)=Segre; h=9 the two Glynn orbits merge; h=11,13 all separate.
'use strict';
function gcd(a, b) { while (b) { const t = a % b; a = b; b = t; } return a; }
function gcdBig(a, b) { while (b) { const t = a % b; a = b; b = t; } return a; }
function bigInv(x, n) { let [oldr, r] = [x, n], [olds, s] = [1n, 0n];
  while (r !== 0n) { const q = (oldr - (oldr % r)) / r; [oldr, r] = [r, oldr - q * r]; [olds, s] = [s, olds - q * s]; }
  return ((olds % n) + n) % n; }
function closure(d0, n) { d0 = ((d0 % n) + n) % n; const set = new Set(); const stack = [d0];
  while (stack.length) { const x = stack.pop();
    if (set.has(x) || x === 0n || gcdBig(x, n) !== 1n) continue; set.add(x);
    const ix = bigInv(x, n); stack.push(ix);
    const omx = ((1n - x) % n + n) % n;
    if (gcdBig(omx, n) === 1n) { stack.push(omx); stack.push(bigInv(omx, n));
      const xm1 = ((x - 1n) % n + n) % n;
      if (gcdBig(xm1, n) === 1n) { stack.push((x * bigInv(xm1, n)) % n); stack.push((xm1 * ix) % n); } } }
  return [...set].sort((a, b) => (a < b ? -1 : a > b ? 1 : 0)); }
const overlap = (A, B) => { const s = new Set(A); return B.some(x => s.has(x)); };
for (let h = 5; h <= 31; h += 2) {
  const n = (1n << BigInt(h)) - 1n;
  const pow = k => (1n << BigInt(((k % h) + h) % h)) % n;
  const sigma = pow((h + 1) / 2);
  let gp = -1; for (let g = 0; g < h; g++) if ((2 * g) % h === (h + 1) / 2) { gp = g; break; }
  const gamma = pow(gp);
  const dSG = (sigma + gamma) % n, d34 = (3n * sigma + 4n) % n;
  const clSeg = closure(6n, n), clSG = closure(dSG, n), cl34 = closure(d34, n);
  const trans = new Set();
  for (let i = 1; i <= h - 1; i++) { if (gcd(i, h) !== 1) continue; closure(pow(i), n).forEach(x => trans.add(x)); }
  const inT = cl => [...cl].some(x => trans.has(x));
  const pattern =
    (inT(clSG) ? "SG<trans" : "") + (inT(cl34) ? " 34<trans" : "") + (inT(clSeg) ? " seg<trans" : "") +
    (overlap(clSeg, clSG) ? " SG~Seg" : "") + (overlap(clSeg, cl34) ? " 34~Seg" : "") +
    (overlap(clSG, cl34) ? " SG~34" : "");
  const disjointUnion = new Set([...clSeg, ...clSG, ...cl34]);
  console.log("h=" + h + " mod8=" + (h % 8) + " mod3=" + (h % 3) +
    " sizes seg=" + clSeg.length + " sg=" + clSG.length + " 34=" + cl34.length +
    " union=" + disjointUnion.size + " pattern=[" + (pattern || "all separate") + "]");
}
