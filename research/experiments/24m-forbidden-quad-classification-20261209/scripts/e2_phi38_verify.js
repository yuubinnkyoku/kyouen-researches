// Verify the conjectured 38x map Phi on the e2 cubic surface D=0.
// Phi(d1,d2,d3) = (38d1+e1, 38d2+e2, 38d3+e3) where
//   e1 = +1 if d1 odd, -2 if d1 even
//   e2 = +1 if d2 odd, -2 if d2 even
//   e3 = unique e in {-1,0,1} with e ≡ -d3 (mod 3)
// Predicted generation-3 points from generation-2 census points (span ~27400-98114,
// far beyond the span-3000 census). If these lie on D=0, the off-line set is infinite.
const Dc = (d1, d2, d3) => (d1 * d1 + 1) * (2 * d3 - 3 * d2) + (d2 * d2 + 4) * (3 * d1 - d3) + (d3 * d3 + 9) * (d2 - 2 * d1);
const e12 = (d) => (Math.abs(d) % 2 === 1) ? 1 : -2;
const e3f = (d) => { const r = ((d % 3) + 3) % 3; return r === 0 ? 0 : (r === 1 ? -1 : 1); };
const Phi = (p) => [38 * p[0] + e12(p[0]), 38 * p[1] + e12(p[1]), 38 * p[2] + e3f(p[2])];

// generation-2 census points (span <= 3000), the 36 double-root fibers' points
const gen2 = [
  [191,419,721],[191,419,2052],[2582,2354,721],[2582,2354,2052],
  [191,2354,721],[191,2354,2052],[2582,419,721],[2582,419,2052],
  [-1633,-1861,-2052],[-1633,-1861,721],[302,530,-2052],[302,530,721],
  [-1633,530,-2052],[-1633,530,721],[302,-1861,-2052],[302,-1861,721],
  [1633,1861,-721],[1633,1861,2052],[-302,-530,-721],[-302,-530,2052],
  [1633,-530,-721],[1633,-530,2052],[-302,1861,-721],[-302,1861,2052],
  // small gen points (span<=111): also map them
  [5,11,19],[5,11,54],[68,62,19],[68,62,54],[5,62,19],[5,62,54],[68,11,19],[68,11,54],
  [-43,-49,-54],[-43,-49,19],[8,14,-54],[8,14,19],[-43,14,-54],[-43,14,19],[8,-49,-54],[8,-49,19],
  [43,49,-19],[43,49,54],[-8,-14,-19],[-8,-14,54],[43,-14,-19],[43,-14,54],[-8,49,-19],[-8,49,54],
  [-5,-11,-19],[-5,-11,-54],[-68,-62,-19],[-68,-62,-54],
];
let ok = 0, bad = 0;
for (const p of gen2) {
  if (Dc(p[0], p[1], p[2]) !== 0) { console.log(`INPUT NOT ON SURFACE: (${p})`); bad++; continue; }
  const q = Phi(p);
  const Dq = Dc(q[0], q[1], q[2]);
  if (Dq === 0) ok++; else { bad++; console.log(`FAIL (${p}) -> (${q}): D=${Dq}`); }
}
console.log(`# Phi verification: ${ok} ok, ${bad} bad (of ${gen2.length})`);

// Also: does Phi map the two excluded lines to themselves or elsewhere?
// trapezoid line (d,d,0): Phi -> (38d+e, 38d+e, 0): stays on line.
// collinear line (t,2t,3t): Phi -> (38t+e1, 76t+e2, 114t+e3): check if on line (t',2t',3t').
for (const t of [1, 2, 3, 5, -1, -2]) {
  const q = Phi([t, 2 * t, 3 * t]);
  console.log(`  collinear t=${t}: Phi=(${q}) D=${Dc(q[0],q[1],q[2])} onLine=${q[1] === 2*q[0] && q[2] === 3*q[0]}`);
}

// Symbolic check: is D(Phi(x)) = c * D(x) identically, per residue class mod 6?
// Work with exact integer polynomial arithmetic via evaluation at random points
// and interpolation-free approach: check D(Phi(p)) = c*D(p) for many p per class.
function checkProportionality(r1, r2, r3) {
  // class: d1≡r1, d2≡r2, d3≡r3 (mod 6); sample p = base + 6*(random)
  let c = null;
  for (let trial = 0; trial < 30; trial++) {
    const p = [r1 + 6 * (Math.floor(Math.random() * 20) - 10), r2 + 6 * (Math.floor(Math.random() * 20) - 10), r3 + 6 * (Math.floor(Math.random() * 20) - 10)];
    const Dp = Dc(p[0], p[1], p[2]);
    const q = Phi(p);
    const Dq = Dc(q[0], q[1], q[2]);
    if (Dp === 0) continue;
    const ratio = Dq / Dp;
    if (c === null) c = ratio; else if (ratio !== c) return null;
  }
  return c;
}
// full check over all 216 classes: report classes where proportionality holds with integer c
let propCnt = 0;
for (let r1 = 0; r1 < 6; r1++) for (let r2 = 0; r2 < 6; r2++) for (let r3 = 0; r3 < 6; r3++) {
  const c = checkProportionality(r1, r2, r3);
  if (c !== null && Number.isInteger(c)) { propCnt++; if (propCnt <= 5) console.log(`  class (${r1},${r2},${r3}) mod 6: D∘Phi = ${c}·D`); }
}
console.log(`# proportionality D∘Phi = c·D holds on ${propCnt}/216 residue classes mod 6`);
