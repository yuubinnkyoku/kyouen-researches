// K1429 kit: conic census over GF(2^h), char-2 gradient singular test.
// Conic F = aX^2+bXY+cY^2+dXZ+eYZ+fZ^2, projective classes enumerated with first nonzero = 1.
// Singular point = common zero of Fx=bY+dZ, Fy=bX+eZ, Fz=dX+eY (2a,2c,2f vanish in char 2) and F.
// Type: #zeros of F(x,y,0) on l_inf (0 -> N0, 1 -> N1 tangent, 2 -> N2 secant).
'use strict';
const { GF } = require('./gf.js');
function conics(h) {
  const Fld = GF(h), q = Fld.q, mul = Fld.mul, add = Fld.add, inv = Fld.inv;
  const pgPts = [];
  for (let y = 0; y < q; y++) for (let x = 0; x < q; x++) pgPts.push([x,y,1]);
  const infPts = [[1,0]];
  for (let x = 0; x < q; x++) infPts.push([x,1]);
  for (const [x,y] of infPts) pgPts.push([x,y,0]);
  const evalF = (co,x,y,z) => {
    const [a,b,c,d,e,f] = co;
    return add(add(add(mul(a,mul(x,x)), mul(b,mul(x,y))), mul(c,mul(y,y))),
               add(add(mul(d,mul(x,z)), mul(e,mul(y,z))), mul(f,mul(z,z))));
  };
  const list = [];
  // enumerate normalized tuples: first nonzero = 1
  const coef = new Array(6).fill(0);
  function rec(idx, seenNonzero) {
    if (idx === 6) { if (seenNonzero) classify(coef.slice()); return; }
    if (!seenNonzero) {
      coef[idx] = 0; rec(idx+1, false);
      coef[idx] = 1; rec(idx+1, true);
      coef[idx] = 0;
    } else {
      for (let v = 0; v < q; v++) { coef[idx] = v; rec(idx+1, true); }
      coef[idx] = 0;
    }
  }
  function classify(norm) {
    const [a,b,c,d,e,f] = norm;
    let singular = false, zeroCount = 0; const affIds = [];
    for (const [x,y,z] of pgPts) {
      const gx = add(mul(b,y), mul(d,z));
      const gy = add(mul(b,x), mul(e,z));
      const gz = add(mul(d,x), mul(e,y));
      const fv = evalF(norm,x,y,z);
      if (fv === 0) { zeroCount++; if (z===1) affIds.push(y*q+x); }
      if (!singular && gx===0 && gy===0 && gz===0 && fv===0) singular = true;
    }
    if (singular) return;
    if (zeroCount !== q+1) throw new Error('nonsingular conic with ' + zeroCount + ' PG zeros');
    let infZeros = 0;
    for (const [x,y] of infPts) {
      const v = add(add(mul(a,mul(x,x)), mul(mul(b,x),y)), mul(c,mul(y,y)));
      if (v === 0) infZeros++;
    }
    list.push({type: infZeros, aff: affIds});
  }
  rec(0, false);
  const counts = [0,0,0];
  for (const c of list) counts[c.type]++;
  return {q, list, counts, enumeratedClasses: list.length};
}
function census(hs) {
  const out = [];
  for (const h of hs) {
    const t0 = Date.now();
    const r = conics(h);
    const q = r.q;
    const total = q*q*q*q*q - q*q;
    const N0e = q*q*q*(q-1)*(q-1)/2, N1e = q*q*(q*q-1), N2e = q*q*q*(q*q-1)/2;
    out.push({h, q, nonsing: r.counts[0]+r.counts[1]+r.counts[2], N0: r.counts[0], N1: r.counts[1], N2: r.counts[2],
      expect: {total, N0: N0e, N1: N1e, N2: N2e},
      ok: r.counts[0]===N0e && r.counts[1]===N1e && r.counts[2]===N2e && (r.counts[0]+r.counts[1]+r.counts[2])===total,
      singularClasses: null});
    if (process.env.KEEP_SETS) {
      require('fs').writeFileSync(process.env.KEEP_SETS, JSON.stringify(r.list));
    }
  }
  return out;
}
module.exports = { conics, census };
if (require.main === module) {
  const hs = process.argv.slice(2).map(Number);
  const res = census(hs);
  process.stdout.write(JSON.stringify({conic_census: res}) + '\n');
}
