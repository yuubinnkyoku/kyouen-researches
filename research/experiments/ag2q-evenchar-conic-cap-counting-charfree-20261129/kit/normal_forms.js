// K1429 kit: machine check of the N_1 / N_2 normal-form nonsingularity criteria (char 2).
// N_1 family (tangent to l_inf at P=(0:1:0)): F = X^2 + dXZ + eYZ + fZ^2.
//   Claim: nonsingular <=> e != 0. (Singular iff e=0: at (0:1:0) when d!=0; double line when d=0 and f square.)
// N_2 family (secant through (1:0:0),(0:1:0)): F = XY + dXZ + eYZ + fZ^2.
//   Claim: nonsingular <=> f != d*e. (Singular point (e:d:1) exists exactly when f=de.)
// Verified exhaustively for every (d,e,f) in GF(q)^3 for q=4,8,16 against a full PG point scan.
'use strict';
const { GF } = require('./gf.js');
function check(h) {
  const F = GF(h), q = F.q, mul = F.mul, add = F.add;
  // all PG(2,q) points, normalized: affine (x,y,1), (1:0:0), (x:1:0)
  const pts = [];
  for (let y = 0; y < q; y++) for (let x = 0; x < q; x++) pts.push([x,y,1]);
  pts.push([1,0,0]);
  for (let x = 0; x < q; x++) pts.push([x,1,0]);
  const evalN1 = (co,x,y,z) => add(add(mul(x,x), mul(co[0],mul(x,z))),
                                    add(mul(co[1],mul(y,z)), mul(co[2],mul(z,z))));
  const gradN1 = (co,x,y,z) => [add(0, mul(co[0],z)),            // Fx = dZ (b=0, 2X=0)
                                add(0, mul(co[1],z)),            // Fy = eZ
                                add(mul(co[0],x), mul(co[1],y))];// Fz = dX + eY (2fZ=0)
  const evalN2 = (co,x,y,z) => add(add(mul(x,y), mul(co[0],mul(x,z))),
                                   add(mul(co[1],mul(y,z)), mul(co[2],mul(z,z))));
  const gradN2 = (co,x,y,z) => [add(y, mul(co[0],z)),            // Fx = Y + dZ
                                add(x, mul(co[1],z)),            // Fy = X + eZ
                                add(mul(co[0],x), mul(co[1],y))];// Fz = dX + eY
  function nonsing(evalF, gradF, co) {
    for (const [x,y,z] of pts) {
      const g = gradF(co,x,y,z);
      if (g[0]===0 && g[1]===0 && g[2]===0 && evalF(co,x,y,z)===0) return false;
    }
    return true;
  }
  let n1_non = 0, n1_criterion_ok = true, n2_non = 0, n2_criterion_ok = true;
  const sq = new Set(); for (let a=0;a<q;a++) sq.add(mul(a,a));
  for (let d = 0; d < q; d++) for (let e = 0; e < q; e++) for (let f = 0; f < q; f++) {
    const co = [d,e,f];
    const ns1 = nonsing(evalN1, gradN1, co);
    if (ns1) n1_non++;
    // criterion: e!=0 => nonsingular; e=0 => singular
    const crit1 = e !== 0;
    if (ns1 !== crit1) n1_criterion_ok = false;
    const ns2 = nonsing(evalN2, gradN2, co);
    if (ns2) n2_non++;
    const crit2 = f !== mul(d,e);
    if (ns2 !== crit2) n2_criterion_ok = false;
  }
  const perPoint = q*q*(q-1), perPair = q*q*(q-1);
  return {q, n1_nonsingular: n1_non, n1_expected: perPoint, n1_ok: n1_non===perPoint && n1_criterion_ok,
          n2_nonsingular: n2_non, n2_expected: perPair, n2_ok: n2_non===perPair && n2_criterion_ok,
          N1_total: (q+1)*perPoint, N2_total: (q+1)*q/2*perPair, // C(q+1,2) = q(q+1)/2
          N0_total: q*q*q*q*q - q*q - (q+1)*perPoint - (q+1)*q/2*perPair,
          N0_expected: q*q*q*(q-1)*(q-1)/2,
          N0_ok: q*q*q*q*q - q*q - (q+1)*perPoint - (q+1)*q/2*perPair === q*q*q*(q-1)*(q-1)/2};
}
module.exports = { check };
if (require.main === module) {
  const out = [];
  for (const h of process.argv.slice(2).map(Number)) out.push(check(h));
  process.stdout.write(JSON.stringify({normal_forms: out}) + '\n');
}
