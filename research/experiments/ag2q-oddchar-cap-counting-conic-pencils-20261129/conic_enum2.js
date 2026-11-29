#!/usr/bin/env node
// K1428: independent enumeration of nonsingular conics of PG(2,q) by brute-force
// scan of normalized quadratic forms over the true field (q=5,7 prime; q=9
// GF(9)=GF(3)[t]/(t^2+1)), classified by the number of points at infinity
// (z=0): N_0 external / N_1 tangent / N_2 secant to the line at infinity.
'use strict';
const fs = require('fs');
const { primeField, gf9 } = require('./gf.js');

function conicEnum(F) {
  const q = F.q;
  // projective points (normalized); monomials [x^2, y^2, z^2, xy, xz, yz]
  const pts = [];
  for (const x of F.elems()) for (const y of F.elems()) pts.push([x, y, F.one]); // z=1 (q^2 points)
  for (const t of F.elems()) pts.push([t, F.one, 0]); // z=0, y=1 (q points)
  pts.push([F.one, 0, 0]);
  if (pts.length !== q * q + q + 1) throw new Error('pt count');
  const mono = p => [F.mul(p[0], p[0]), F.mul(p[1], p[1]), F.mul(p[2], p[2]), F.mul(p[0], p[1]), F.mul(p[0], p[2]), F.mul(p[1], p[2])];
  const monos = pts.map(mono);
  const infIdx = pts.map((p, i) => F.isZero(p[2]) ? i : -1).filter(i => i >= 0);
  const ev = (co, mi) => {
    let s = 0;
    for (let j = 0; j < 6; j++) s = F.add(s, F.mul(co[j], mi[j]));
    return s;
  };
  const TWO = F.add(F.one, F.one); const i2 = F.inv(TWO);
  // det of the symmetric matrix [[a,d/2,e/2],[d/2,b,f/2],[e/2,f/2,c]]
  const detOf = co => {
    const a = co[0], b = co[1], c = co[2], d = F.mul(co[3], i2), e = F.mul(co[4], i2), f = F.mul(co[5], i2);
    const t1 = F.mul(a, F.sub(F.mul(b, c), F.mul(f, f)));
    const t2 = F.mul(d, F.sub(F.mul(d, c), F.mul(f, e)));
    const t3 = F.mul(e, F.sub(F.mul(d, f), F.mul(b, e)));
    return F.add(F.sub(t1, t2), t3);
  };
  let total = 0, nConics = 0, sizeBad = 0, affBad = 0;
  const N = [0, 0, 0];
  const co = new Array(6).fill(0);
  (function rec(idx) {
    if (idx === 6) {
      const first = co.findIndex(v => !F.isZero(v));
      if (first === -1) return;
      if (!F.isZero(F.sub(co[first], F.one))) return; // only normalized representative
      total++;
      if (F.isZero(detOf(co))) return;
      nConics++;
      let z = 0, ninf = 0;
      for (let i = 0; i < monos.length; i++) if (F.isZero(ev(co, monos[i]))) { z++; if (pts[i][2] === 0) ninf++; }
      if (z !== q + 1) sizeBad++;
      if (ninf > 2) throw new Error('ninf>2');
      N[ninf]++;
      const aff = z - ninf;
      if (aff < q - 1 || aff > q + 1) affBad++;
      return;
    }
    for (const v of F.elems()) { co[idx] = v; rec(idx + 1); }
  })(0);
  return { q, normalized_forms: total, conics: nConics, N_external: N[0], N_tangent: N[1], N_secant: N[2], zero_set_size_violations: sizeBad, affine_count_violations: affBad };
}

function main() {
  const out = { generated_by: 'conic_enum2.js', kind: 'independent conic enumeration of PG(2,q) by normalized quadratic forms over the true field', results: {} };
  for (const F of [primeField(5), primeField(7), gf9()]) {
    const r = conicEnum(F);
    r.total_conics_equals_q5_minus_q2 = (r.conics === F.q ** 5 - F.q ** 2);
    out.results['q' + F.q] = r;
    console.error(JSON.stringify(r));
  }
  fs.writeFileSync(__dirname + '/out/conic_enum.json', JSON.stringify(out, null, 2) + '\n');
  console.error('WROTE out/conic_enum.json');
}
main();
