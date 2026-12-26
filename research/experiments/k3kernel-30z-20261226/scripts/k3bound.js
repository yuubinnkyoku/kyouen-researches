'use strict';
// k3bound.js — symbolic degree analysis of every grind sub-case.
// For each sub-case (T, gapPair, sigma, abs, grhs, pp, qq, zt) and each family
// alpha = beta + d (d in {1,3,9}), express the 2x2 system coefficients as
// polynomials in beta, compute det, num_a, num_b, and classify:
//   - det == 0 (identically): DEPENDENT — solution is a line, needs care
//   - deg(det) > deg(num): a,b -> 0, bounded
//   - deg(det) == deg(num): a,b -> const, bounded
//   - deg(det) < deg(num): DANGEROUS — a or b unbounded
// Boundedness + integrality => finitely many beta candidates per sub-case
// => exhaustive check closes the sub-case universally.
// Polynomials in beta: array of coefficients [c0, c1, ...].

function padd(p, q) { const r = new Array(Math.max(p.length, q.length)).fill(0); for (let i = 0; i < p.length; i++) r[i] += p[i]; for (let i = 0; i < q.length; i++) r[i] += q[i]; return r; }
function pmul(p, q) { const r = new Array(p.length + q.length - 1).fill(0); for (let i = 0; i < p.length; i++) for (let j = 0; j < q.length; j++) r[i + j] += p[i] * q[j]; return r; }
function pscale(p, c) { return p.map(x => x * c); }
function psub(p, q) { return padd(p, pscale(q, -1)); }
function pdeg(p) { for (let i = p.length - 1; i >= 0; i--) if (p[i] !== 0) return i; return -1; }
function pstr(p) { const d = pdeg(p); if (d < 0) return '0'; const parts = []; for (let i = d; i >= 0; i--) { if (p[i] === 0) continue; parts.push(p[i] + (i === 0 ? '' : i === 1 ? '*be' : '*be^' + i)); } return parts.join(' + '); }

// with alpha = be + d:
//   tw    = 2*al*be   = 2*be^2 + 2d*be          -> [0, 2d, 2]
//   a2b2  = al^2-be^2 = 2d*be + d^2             -> [d^2, 2d]
//   p     = al^2+be^2 = 2*be^2 + 2d*be + d^2    -> [d^2, 2d, 2]
function coeffs(d) { return { tw: [0, 2 * d, 2], a2b2: [d * d, 2 * d], p: [d * d, 2 * d, 2] }; }

// component coefficient pairs [ca, cb] (R = ca*a + cb*b), per T, sigma, abs.
// T1: R1=[s1*tw, s1*a2b2], S1=[a1*a2b2, -a1*tw], R2=[s2*p,0], S2=[0,p], R3=[s3*a3*tw, -s3*a3*a2b2], S3=[a2b2, tw]
// T2: R1=[s1*a1*a2b2, -s1*a1*tw], S1=[tw, a2b2], R2=[0,s2*p], S2=[p,0], R3=[s3*a2b2, s3*tw], S3=[a3*tw, -a3*a2b2]
function build(T, d, s1, s2, s3, a1, a3) {
  const c = coeffs(d);
  const R = {}, S = {};
  if (T === 1) {
    R[1] = [pscale(c.tw, s1), pscale(c.a2b2, s1)];
    S[1] = [pscale(c.a2b2, a1), pscale(c.tw, -a1)];
    R[2] = [pscale(c.p, s2), [0]];
    S[2] = [[0], pscale(c.p, 1)];
    R[3] = [pscale(c.tw, s3 * a3), pscale(c.a2b2, -s3 * a3)];
    S[3] = [c.a2b2, c.tw];
  } else {
    R[1] = [pscale(c.a2b2, s1 * a1), pscale(c.tw, -s1 * a1)];
    S[1] = [c.tw, c.a2b2];
    R[2] = [[0], pscale(c.p, s2)];
    S[2] = [pscale(c.p, 1), [0]];
    R[3] = [pscale(c.a2b2, s3), pscale(c.tw, s3)];
    S[3] = [pscale(c.tw, a3), pscale(c.a2b2, -a3)];
  }
  return { R, S };
}

const report = { dependent: [], dangerous: [], bounded: 0, total: 0 };
for (const d of [1, 3, 9]) {
  for (const T of [1, 2]) {
    for (const gi of [1, 2]) {
      const gj = gi === 1 ? 2 : 3;
      for (const s1 of [1, -1]) for (const s2 of [1, -1]) for (const s3 of [1, -1]) {
        for (const a1 of [1, -1]) for (const a3 of [1, -1]) {
          const { R, S } = build(T, d, s1, s2, s3, a1, a3);
          for (const grhs of [9, -9]) {
            const ga = psub(R[gi][0], R[gj][0]), gb = psub(R[gi][1], R[gj][1]);
            for (const pp of [1, 2, 3]) for (const qq of [1, 2, 3]) {
              if (pp === qq) continue;
              const za = psub(psub(psub(R[pp][0], S[pp][0]), R[qq][0]), S[qq][0]);
              const zb = psub(psub(psub(R[pp][1], S[pp][1]), R[qq][1]), S[qq][1]);
              for (const zt of [-6, -12]) {
                report.total++;
                const det = psub(pmul(ga, zb), pmul(gb, za));
                const num_a = psub(pscale(zb, grhs), pscale(gb, zt));
                const num_b = psub(pscale(ga, zt), pscale(za, grhs));
                const dd = pdeg(det), da = pdeg(num_a), db = pdeg(num_b);
                const tag = `d${d} T${T} gap(${gi},${gj}) s[${s1},${s2},${s3}] a[${a1},${a3}] g${grhs} pq(${pp},${qq}) z${zt / 3}`;
                if (dd < 0) { report.dependent.push({ tag, ga: pstr(ga), gb: pstr(gb), za: pstr(za), zb: pstr(zb) }); continue; }
                // a = num_a/det: unbounded iff da > dd; also b
                if (da > dd || db > dd) {
                  report.dangerous.push({ tag, det: pstr(det), num_a: pstr(num_a), num_b: pstr(num_b), da, db, dd });
                } else {
                  report.bounded++;
                }
              }
            }
          }
        }
      }
    }
  }
}
console.log('total sub-cases:', report.total);
console.log('bounded (finite candidates):', report.bounded);
console.log('dependent (det == 0):', report.dependent.length);
console.log('dangerous (unbounded a or b):', report.dangerous.length);
for (const dep of report.dependent.slice(0, 30)) console.log('DEP', dep.tag, '| gap:', dep.ga, 'a +', dep.gb, 'b ; z:', dep.za, 'a +', dep.zb, 'b');
for (const dg of report.dangerous.slice(0, 30)) console.log('DANG', dg.tag, '| det:', dg.det, '| num_a:', dg.num_a, '| num_b:', dg.num_b);
