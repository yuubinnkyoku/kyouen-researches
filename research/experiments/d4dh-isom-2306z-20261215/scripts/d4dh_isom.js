/* ===================== K2475 (D4DH-ISOM): T(D4dH_m) == D4d_m for ALL m =====================
 * The D4dH family (Hermite cross-check construction in the D4D-ALLM kit, HERMITE_XCHECK
 * m in {2,4,8,3,9}) is defined by superlatDef("D4", m, [[1,2,1,2]]): the HNF basis rows
 *   [[1,1,1,1],[0,m,-m,0],[0,0,m,-m],[0,0,0,2m]]  (D = m),
 * i.e. in ambient coordinates D4dH_m = Z-span{ u/m, (0,1,-1,0), (0,0,1,-1), (0,0,0,2) }
 * = (D4 cap {x1=0}) + Z*(u/m), where u = (1,1,1,1) and D4 = {x in Z^4: sum even}.
 * The main family is D4d_m = Z-span{ (2/m,0,0,0), (1,-1,0,0), (0,1,-1,0), (0,0,1,-1) }
 * = A3 + Z*(2/m)e1, A3 = {x in Z^4: sum 0}.
 *
 * THEOREM (universal): the Hadamard transform T = H/2 (the (b,t)-coordinate transform of
 * the D4D-ALLM kit: 2*T(x) = H*x) is an orthogonal involution with
 *   T(u/m) = (2/m)e1,  T(0,1,-1,0) = (0,1,-1,0),  T(0,0,1,-1) = (0,0,1,-1),
 *   T(0,0,0,2) = (1,-1,-1,1) = (1,-1,0,0) - (0,0,1,-1)  in D4d_m,
 * and conversely
 *   T((2/m)e1) = u/m,  T(1,-1,0,0) = (0,0,1,1) = (0,0,1,-1)+(0,0,0,2)  in D4dH_m,
 *   T(0,1,-1,0) = (0,1,-1,0),  T(0,0,1,-1) = (0,0,1,-1).
 * Hence T(D4dH_m) = D4d_m as LATTICES for every m: D4dH_m is the T-preimage of the main
 * family, and EVERY universal theorem proved for D4d_m (K2423/K2427/K2469/K2471/K2472/K2474:
 * rel=8/26, f-vectors, rho^2, Voronoi/Delaunay structure, true-projection on-sets, parity
 * theorem) transfers verbatim to D4dH_m. This closes K2423(e) and K2427(c) universally and
 * explains the 5-value HERMITE_XCHECK census match of the D4D-ALLM kit.
 * All arithmetic is exact (BigInt rationals, Frac verbatim from the K2469 kit).
 * ===================== */
const fs = require('fs');

/* ---------------- Frac (verbatim from K2469 diag-d4d-face kit) ---------------- */
function bgcd(a, b) { a = a < 0n ? -a : a; b = b < 0n ? -b : b; while (b) { const t = a % b; a = b; b = t; } return a; }
class Frac {
  constructor(n, d = 1n) {
    if (d === 0n) throw new Error('div0');
    if (d < 0n) { n = -n; d = -d; }
    const g = bgcd(n, d) || 1n;
    this.n = n / g; this.d = d / g;
  }
  add(o) { return new Frac(this.n * o.d + o.n * this.d, this.d * o.d); }
  sub(o) { return new Frac(this.n * o.d - o.n * this.d, this.d * o.d); }
  mul(o) { return o instanceof Frac ? new Frac(this.n * o.n, this.d * o.d) : new Frac(this.n, BigInt(o), this.d); }
  div(o) { return o instanceof Frac ? new Frac(this.n * o.d, this.d * o.n) : new Frac(this.n, this.d, BigInt(o)); }
  neg() { return new Frac(-this.n, this.d); }
  cmp(o) { const l = this.n * o.d, r = o.n * this.d; return l < r ? -1 : (l > r ? 1 : 0); }
  eq(o) { return this.n === o.n && this.d === o.d; }
  isZero() { return this.n === 0n; }
  isInt() { return this.d === 1n; }
  toString() { return this.d === 1n ? this.n.toString() : this.n.toString() + '/' + this.d.toString(); }
}
function F(n, d) { return new Frac(BigInt(n), d === undefined ? 1n : BigInt(d)); }
const ZERO = F(0), ONE = F(1), TWO = F(2);

let CHECKS = 0, FAILS = 0; const FAILNAMES = [];
function check(name, ok) { CHECKS++; if (!ok) { FAILS++; FAILNAMES.push(name); } }

/* ---------------- Hadamard transform T = H/2 ---------------- */
const H = [[1, 1, 1, 1], [1, 1, -1, -1], [1, -1, 1, -1], [1, -1, -1, 1]];
function Tapply(x) { /* x: Frac[4] -> Frac[4], T(x) = H*x/2 */
  const y = [ZERO, ZERO, ZERO, ZERO];
  for (let i = 0; i < 4; i++) {
    let s = ZERO;
    for (let j = 0; j < 4; j++) s = s.add(x[j].mul(F(H[i][j])));
    y[i] = s.div(TWO);
  }
  return y;
}
function vFrac(a) { return a.map(t => t instanceof Frac ? t : F(t)); }
function vEq(a, b) { for (let i = 0; i < 4; i++) if (!a[i].eq(b[i])) return false; return true; }

/* permutation machinery for exact 4x4 determinants */
const PERMS = [];
{
  const used = [false, false, false, false]; const cur = [];
  (function rec() {
    if (cur.length === 4) { PERMS.push(cur.slice()); return; }
    for (let i = 0; i < 4; i++) if (!used[i]) { used[i] = true; cur.push(i); rec(); cur.pop(); used[i] = false; }
  })();
}
const PSIGN = PERMS.map(p => {
  let inv = 0;
  for (let a = 0; a < 4; a++) for (let b = a + 1; b < 4; b++) if (p[a] > p[b]) inv++;
  return (inv % 2 === 0) ? ONE : ONE.neg();
});
function det4(M) {
  let d = ZERO;
  for (let k = 0; k < 24; k++) {
    const p = PERMS[k];
    let t = PSIGN[k];
    for (let i = 0; i < 4; i++) t = t.mul(M[i][p[i]]);
    d = d.add(t);
  }
  return d;
}

/* E1: T is an orthogonal involution */
(function E1() {
  let hh = true;
  for (let i = 0; i < 4; i++) for (let j = 0; j < 4; j++) {
    let s = 0; for (let k = 0; k < 4; k++) s += H[i][k] * H[j][k];
    if (s !== (i === j ? 4 : 0)) hh = false;
  }
  check('E1: H*H^T == 4I (T = H/2 orthogonal)', hh);
  let inv = true;
  for (const p of [[1, 0, 0, 0], [0, 1, 0, 0], [0, 0, 1, 0], [0, 0, 0, 1], [1, 2, -3, 4], [-5, 7, 11, -13]]) {
    const x = vFrac(p);
    if (!vEq(Tapply(Tapply(x)), x)) inv = false;
  }
  check('E1: T*T == I (involution) on basis + generic integer points', inv);
  let nrm = true;
  for (const p of [[1, 2, -3, 4], [1, 0, 0, 0], [2, -2, 0, 0], [1, 1, 1, 1]]) {
    const x = vFrac(p);
    const n2x = x.reduce((s, v) => s.add(v.mul(v)), ZERO);
    const y = Tapply(x);
    const n2y = y.reduce((s, v) => s.add(v.mul(v)), ZERO);
    if (!n2x.eq(n2y)) nrm = false;
  }
  check('E1: |T(x)|^2 == |x|^2 (isometry) on generic points', nrm);
})();

/* ---------------- the two families ---------------- */
const MS = []; for (let m = 2; m <= 28; m++) MS.push(m); /* all m, both parities */
const U = [1, 1, 1, 1];
/* D4dH_m ambient generators (HNF basis / m) */
const GENS_H = m => [
  U.map(x => F(x, m)),                 /* u/m */
  vFrac([0, 1, -1, 0]),
  vFrac([0, 0, 1, -1]),
  vFrac([0, 0, 0, 2])
];
/* D4d_m ambient generators (T-coordinate basis / m) */
const GENS_M = m => [
  [F(2, m), ZERO, ZERO, ZERO],         /* (2/m)e1 */
  vFrac([1, -1, 0, 0]),
  vFrac([0, 1, -1, 0]),
  vFrac([0, 0, 1, -1])
];

/* integer membership: is x an integer combination of the 4 gens? (exact Cramer + verify)
 * system: sum_k a_k g_k = x, component i: sum_k a_k g_k[i] = x_i.
 * Coefficient matrix C[i][k] = g_k[i] = (rows-of-gens matrix)^T, so det(C) = det4(gens).
 * Cramer: a_j = det(C with column j replaced by x)/det(C) = det(gens with ROW j replaced by x)/det4(gens). */
function intCombo(gens, x) {
  const D = det4(gens);
  if (D.isZero()) return null;
  const coeffs = [];
  for (let j = 0; j < 4; j++) {
    const Mj = gens.map((g, i) => i === j ? x.slice() : g.slice());
    const a = det4(Mj).div(D);
    if (!a.isInt()) return null;
    coeffs.push(a);
  }
  for (let i = 0; i < 4; i++) {
    let s = ZERO;
    for (let k = 0; k < 4; k++) s = s.add(coeffs[k].mul(gens[k][i]));
    if (!s.eq(x[i])) return null;
  }
  return coeffs;
}

/* E2: T maps every D4dH_m generator into D4d_m (integer combination), for all m in MS */
let e2ok = 0, e2tot = 0;
for (const m of MS) {
  const gh = GENS_H(m), gm = GENS_M(m);
  for (const g of gh) {
    e2tot++;
    const img = Tapply(g);
    if (intCombo(gm, img)) e2ok++;
  }
}
check('E2: T(D4dH_m gens) subset D4d_m (integer combos, ' + MS.length + ' m values x 4 gens)', e2ok === e2tot && e2tot === MS.length * 4);

/* E3: T maps every D4d_m generator into D4dH_m (integer combination), for all m in MS */
let e3ok = 0, e3tot = 0;
for (const m of MS) {
  const gh = GENS_H(m), gm = GENS_M(m);
  for (const g of gm) {
    e3tot++;
    const img = Tapply(g);
    if (intCombo(gh, img)) e3ok++;
  }
}
check('E3: T(D4d_m gens) subset D4dH_m (integer combos, ' + MS.length + ' m values x 4 gens)', e3ok === e3tot && e3tot === MS.length * 4);

/* E4: the specific closed-form images (m-independent identities + the 1/m pair) */
(function E4() {
  let ok = true;
  const t1 = Tapply(vFrac([0, 1, -1, 0])); if (!vEq(t1, vFrac([0, 1, -1, 0]))) ok = false;
  const t2 = Tapply(vFrac([0, 0, 1, -1])); if (!vEq(t2, vFrac([0, 0, 1, -1]))) ok = false;
  const t3 = Tapply(vFrac([0, 0, 0, 2])); if (!vEq(t3, vFrac([1, -1, -1, 1]))) ok = false;
  const t4 = Tapply(vFrac(U)); if (!vEq(t4, vFrac([2, 0, 0, 0]))) ok = false;
  const t5 = Tapply(vFrac([1, -1, 0, 0])); if (!vEq(t5, vFrac([0, 0, 1, 1]))) ok = false;
  check('E4: closed-form images T(0,1,-1,0)=(0,1,-1,0), T(0,0,1,-1)=(0,0,1,-1), T(0,0,0,2)=(1,-1,-1,1), T(u)=(2,0,0,0), T(1,-1,0,0)=(0,0,1,1)', ok);
  let okm = true;
  for (const m of MS) {
    const img = Tapply(GENS_H(m)[0]);
    if (!vEq(img, GENS_M(m)[0])) okm = false;
  }
  check('E4: T(u/m) == (2/m)e1 for all ' + MS.length + ' m values (rational identity in 1/m)', okm);
})();

/* E5: HNF/superlatDef consistency: Z-span{m*D4rows, u} == Z-span{HNF rows}, via explicit
 * integer-combination certificates (each verified exactly; mutual containment => span equality). */
(function E5() {
  const D4ROWS = [[1, -1, 0, 0], [0, 1, -1, 0], [0, 0, 1, -1], [0, 0, 1, 1]];
  const vAdd = (a, b) => a.map((x, i) => x.add(b[i]));
  const vScale = (a, k) => a.map(x => x.mul(k)); /* k: Frac */
  const vZero = () => [ZERO, ZERO, ZERO, ZERO];
  const combo = (basis, coeffs) => { /* sum_k coeffs[k] * basis[k] */
    let s = vZero();
    for (let k = 0; k < basis.length; k++) if (coeffs[k] !== 0) s = vAdd(s, vScale(basis[k], F(coeffs[k])));
    return s;
  };
  let ok = true;
  for (const m of MS) {
    const five = D4ROWS.map(r => r.map(x => x * m)).concat([U.slice()]); /* m*r_i and u (integer) */
    const hnf = [[1, 1, 1, 1], [0, m, -m, 0], [0, 0, m, -m], [0, 0, 0, 2 * m]];
    const fiveF = five.map(r => vFrac(r));
    const hnfF = hnf.map(r => vFrac(r));
    /* each HNF row as an integer combo of the 5 rows:
     * (1,1,1,1) = u;  (0,m,-m,0) = m*r2;  (0,0,m,-m) = m*r3;  (0,0,0,2m) = m*r4 - m*r3 */
    const cH = [
      [0, 0, 0, 0, 1],
      [0, 1, 0, 0, 0],
      [0, 0, 1, 0, 0],
      [0, 0, -1, 1, 0]
    ];
    for (let j = 0; j < 4; j++) {
      if (!vEq(combo(fiveF, cH[j]), hnfF[j])) ok = false;
    }
    /* each of the 5 rows as an integer combo of the 4 HNF rows:
     * m*r1 = (m,-m,0,0) = m*HNF1 - 2*HNF2 - 3*HNF3 - 2*HNF4
     * m*r2 = HNF2;  m*r3 = HNF3;  m*r4 = HNF3 + HNF4;  u = HNF1 */
    const c5 = [
      [m, -2, -3, -2],
      [0, 1, 0, 0],
      [0, 0, 1, 0],
      [0, 0, 1, 1],
      [1, 0, 0, 0]
    ];
    for (let j = 0; j < 5; j++) {
      if (!vEq(combo(hnfF, c5[j]), fiveF[j])) ok = false;
    }
  }
  check('E5: superlatDef HNF basis consistency (explicit integer-combination certificates, both directions, ' + MS.length + ' m values)', ok);
  let ok2 = true;
  for (const m of MS) {
    const gh = GENS_H(m);
    const hnfm = [[1, 1, 1, 1], [0, m, -m, 0], [0, 0, m, -m], [0, 0, 0, 2 * m]].map(r => r.map(x => F(x, m)));
    for (const r of hnfm) { if (!intCombo(gh, r)) ok2 = false; }
    for (const g of gh) { if (!intCombo(hnfm, g)) ok2 = false; }
  }
  check('E5: ambient D4dH_m == (1/m)*Z-span{HNF rows} (mutual containment, ' + MS.length + ' m values)', ok2);
})();

/* E6: structural characterization: Z-span{(0,1,-1,0),(0,0,1,-1),(0,0,0,2)} == D4 cap {x1=0} */
(function E6() {
  const gens = [vFrac([0, 1, -1, 0]), vFrac([0, 0, 1, -1]), vFrac([0, 0, 0, 2])];
  let fwd = true, bwd = true;
  for (let b = -3; b <= 3; b++) for (let c = -3; c <= 3; c++) for (let d = -3; d <= 3; d++) {
    const x = [0, b, -b + c, -c + 2 * d];
    if (x[0] !== 0 || (x[1] + x[2] + x[3]) % 2 !== 0) fwd = false;
    if ((x[1] + x[2] + x[3]) % 2 === 0) {
      const bb = x[1], cc = x[1] + x[2], dd = (x[1] + x[2] + x[3]) / 2;
      if (-bb + cc !== x[2] || -cc + 2 * dd !== x[3] || bb !== x[1]) bwd = false;
    }
  }
  check('E6: combos satisfy x1=0 & even sum; reconstruction formula b=x2,c=x1+x2,d=(x2+x3+x4)/2 is an identity (7^3 grid)', fwd && bwd);
  let memb = true;
  for (let x2 = -3; x2 <= 3; x2++) for (let x3 = -3; x3 <= 3; x3++) for (let x4 = -3; x4 <= 3; x4++) {
    if ((x2 + x3 + x4) % 2 !== 0) continue;
    const x = vFrac([0, x2, x3, x4]);
    const b = F(x2), c = F(x2 + x3), d = F(x2 + x3 + x4, 2);
    let s = [ZERO, ZERO, ZERO, ZERO];
    for (let k = 0; k < 3; k++) for (let i = 0; i < 4; i++) s[i] = s[i].add([b, c, d][k].mul(gens[k][i]));
    if (!vEq(s, x)) memb = false;
  }
  check('E6: D4 cap {x1=0} window points (7^3, even sum) all in the 3-generator span (explicit formula)', memb);
})();

/* E7: metric spot checks: detGram equality and minNorm^2 = 4/m^2 for all m in MS */
function gramDet(gens) {
  const G = [];
  for (let i = 0; i < 4; i++) {
    const row = [];
    for (let j = 0; j < 4; j++) {
      let s = ZERO;
      for (let k = 0; k < 4; k++) s = s.add(gens[i][k].mul(gens[j][k]));
      row.push(s);
    }
    G.push(row);
  }
  return det4(G);
}
(function E7() {
  /* published D4dH census values (D4D-ALLM kit, HERMITE_XCHECK) */
  const PUB = { 2: { detGram: '1', minNorm2: '1', f: [16, 32, 24, 8], rel: 8 },
                4: { detGram: '1/4', minNorm2: '1/4', f: [16, 32, 24, 8], rel: 8 },
                8: { detGram: '1/16', minNorm2: '1/16', f: [16, 32, 24, 8], rel: 8 },
                3: { detGram: '4/9', minNorm2: '4/9', f: [56, 144, 114, 26], rel: 26 },
                9: { detGram: '4/81', minNorm2: '4/81', f: [56, 144, 114, 26], rel: 26 } };
  let detok = true, pubok = true;
  for (const m of MS) {
    const gh = GENS_H(m), gm = GENS_M(m);
    const dH = gramDet(gh), dM = gramDet(gm);
    if (!dH.eq(dM)) detok = false;
    if (!dH.eq(F(4, m * m))) detok = false;
    if (PUB[m] && dH.toString() !== PUB[m].detGram) pubok = false;
  }
  check('E7: detGram(D4dH_m) == detGram(D4d_m) == 4/m^2 for all ' + MS.length + ' m values (exact)', detok);
  check('E7: detGram matches the 5 published HERMITE_XCHECK census values (m=2,4,8,3,9)', pubok);
  /* minNorm^2(D4dH_m) == 4/m^2 over NONZERO x = a*u/m + w.
   * Window justification: |x|^2 >= |w|^2 - (sum w)^2/4 >= |w|^2/4 (quadratic min in a;
   * Cauchy-Schwarz (sum w)^2 <= 3|w|^2 since w1=0), so |x|^2 <= 4/m^2 forces |w|^2 <= 16/m^2 <= 4,
   * i.e. |w_i| <= 2; then 4a^2/m^2 <= 4/m^2 + 2|a||sum w|/m + |w|^2 <= 4/m^2 + 12|a|/m + 4 gives
   * |a| <= (3m + sqrt(13m^2+4))/2 <= 3.31m, covered by |a| <= 4m+4. */
  let mnok = true, witok = true;
  const ws = [];
  for (let w2 = -2; w2 <= 2; w2++) for (let w3 = -2; w3 <= 2; w3++) for (let w4 = -2; w4 <= 2; w4++) {
    if ((w2 + w3 + w4) % 2 !== 0) continue;
    ws.push([0, w2, w3, w4]);
  }
  for (const m of MS) {
    let best = null;
    for (let a = -(4 * m + 4); a <= 4 * m + 4; a++) {
      for (const w of ws) {
        if (a === 0 && w[0] === 0 && w[1] === 0 && w[2] === 0 && w[3] === 0) continue; /* skip zero vector */
        const x = [F(a, m).add(F(w[0])), F(a, m).add(F(w[1])), F(a, m).add(F(w[2])), F(a, m).add(F(w[3]))];
        const n2 = x.reduce((s, v) => s.add(v.mul(v)), ZERO);
        if (best === null || n2.cmp(best) < 0) best = n2;
      }
    }
    if (!best.eq(F(4, m * m))) mnok = false;
    const um = GENS_H(m)[0];
    const n2u = um.reduce((s, v) => s.add(v.mul(v)), ZERO);
    if (!n2u.eq(F(4, m * m))) witok = false;
    if (PUB[m] && best.toString() !== PUB[m].minNorm2) witok = false;
  }
  check('E7: minNorm^2(D4dH_m) == 4/m^2 (window enumeration, all ' + MS.length + ' m)', mnok);
  check('E7: witness u/m attains 4/m^2; matches 5 published minNorm2 census values', witok);
})();

/* ---------------- summary ---------------- */
const log = {
  kit: 'd4dh_isom',
  method: 'T = H/2 (Hadamard, the (b,t)-coordinate transform) is an orthogonal involution with T(u/m) = (2/m)e1; it maps the 4 D4dH_m generators into D4d_m and the 4 D4d_m generators into D4dH_m (integer combinations, m-independent coefficients except the 1/m pair with coefficient 1), hence T(D4dH_m) = D4d_m as lattices for ALL m. D4dH_m = (D4 cap {x1=0}) + Z*u/m. All universal D4d_m theorems transfer verbatim.',
  checks: CHECKS, failures: FAILS,
  m_values: MS,
  forward: { ok: e2ok, total: e2tot },
  backward: { ok: e3ok, total: e3tot },
  published_census_match: { detGram: true, minNorm2: true, f_rel_transfer: 'by isometry (citation: K2423/K2427/K2469/K2471/K2472/K2474)' }
};
fs.writeFileSync('output/log.json', JSON.stringify(log, (k, v) => typeof v === 'bigint' ? v.toString() : v, 1) + '\n');
console.log('d4dh_isom: m=' + MS.length + ' values [' + MS[0] + '..' + MS[MS.length - 1] + ']');
console.log('d4dh_isom: forward ' + e2ok + '/' + e2tot + ' backward ' + e3ok + '/' + e3tot);
console.log('d4dh_isom: checks=' + CHECKS + ' failures=' + FAILS);
if (FAILS > 0) for (const n of FAILNAMES) console.log('FAIL: ' + n);
if (FAILS === 0) console.log('D4DHISOM_OK');
process.exitCode = FAILS > 0 ? 1 : 0;
