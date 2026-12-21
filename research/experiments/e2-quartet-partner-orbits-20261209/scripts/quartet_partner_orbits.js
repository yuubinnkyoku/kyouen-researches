// quartet_partner_orbits.js
// KIT: e2-quartet-partner-orbits-20261209 (s11 high-speed lane)
//
// UNIVERSAL PARTNER-ORBIT THEOREM (generalizes K1953 Theorem C from the two
// non-family centers to EVERY branch participating in any of the 8 known
// quartets, and realizes the K1952 next-issue (c) "unit-group computation for
// the next partner" on the pair-2 side):
//
//   Let B be a primitive neg branch with reduced coords (n,d), n>=1, and
//   a = d^2-9n^2, b = d^2-n^2, D = a*b.  If B has a quartet partner C (reduced
//   (ns,ds), Q(B,C)=72), then the PARTNER EQUATION
//        X^2 - D*Y^2 = 72*a
//   has the seed solution (X0,Y0) = (a*ds, 3*ns), and for the fundamental
//   unit eps = u + v*sqrt(D) of x^2-D*y^2=1 (exists unconditionally, D
//   non-square) the orbit (X_k,Y_k) = (X0,Y0)*eps^k satisfies for ALL k:
//     (i)   a | X_k and 3 | Y_k   (induction: a|D; and 3|X_k because either
//           3|a, or 3|d'_k which Q mod 3 forces when 3∤a),
//     (ii)  (d'_k,n'_k) = (X_k/a, Y_k/3) solves Q(B, .) = 72 in the partner
//           slot (divide the partner equation by a),
//     (iii) d'_k > 3*n'_k > 0    (X/Y > sqrt(D) since 72a>0; b>a since n>=1;
//           Y_k = 0 would make 72a a square - excluded per center),
//     (iv)  the raw branch construction from (d'_k,n'_k) (halves if both odd,
//           else sums/differences) is primitive whenever gcd(d'_k,n'_k)=1
//           (any common prime p forces p^2 | 72, so p in {2,3}).
//   VALIDITY for all k is decided by two finite purely periodic walks (the
//   step matrix has det 1, invertible mod L):
//     parity walk mod 2^(v2(a)+1):   bad <=> X≡0 (mod 2^(w+1)) and Y even
//     3-walk mod 3^max(2,v3(a)+2):   bad <=> X≡0 (mod 3^(v+1)) and 9|Y
//   and the UNCONDITIONAL infinitude argument: let m_L be the order of the
//   step matrix mod L = 2^(w+1)*3^max(2,v+2) (finite: GL2(Z/L) is finite).
//   The eps^{m_L}-orbit has (X_k,Y_k) ≡ (X0,Y0) mod L for every k, and the
//   seed state is valid (the known quartet partner is primitive), so EVERY
//   k of the eps^{m_L}-orbit yields a primitive quartet partner of B:
//        every quartet branch carries an INFINITE primitive partner family.
//   (For neg(5,4) the partner set is COMPLETELY classified: Q <=> Pell(10).)
//
// EXPLICIT computation per center (12 centers; neg(1,1) degenerate D=16 square,
// neg(5,4) handled by the complete classification):
//   pass 1: exact BigInt CF for the fundamental unit (step/bit capped);
//           on success the k=1..Kmax partners are constructed and EVERY one
//           runs the full quartet() verification chain (shared h1, 5-point
//           circle, Phi pos images, crossed spans - K1953 kit chain, credited)
//           plus the K1952 master identity in both orderings.
//   pass 2 (only if pass 1 exceeds the bit cap): the same CF with convergents
//           tracked mod L only, giving (u,v) mod L => the two walks without
//           the full unit.  Failures are recorded honestly.
//   Cross-checks: CF(4096105)/CF(4032145) must equal K1953's published U1/U2
//   byte-exact; the Q1/Q2 center orbits must reproduce K1953's span digit
//   counts 73/140/207 and 127/254/381; the 10 seed quartets are re-verified
//   with census min-row flags (K1953 S2/S2b/S5 cross-check).
//
// DETERMINISM: no clock, no randomness; two runs must be byte-identical.
// Run: node scripts/quartet_partner_orbits.js

'use strict';
const fs = require('fs');

// ---------------- helpers (K1953 kit quartet_derive.js, credited) ----------------
function gcd(a, b) { a = a < 0n ? -a : a; b = b < 0n ? -b : b; while (b) { const t = a % b; a = b; b = t; } return a; }
function red(n, d) { const g = gcd(n, d); return [n / g, d / g]; }
let BAD = 0, OK = 0;
function check(name, cond) { if (cond) { OK++; } else { BAD++; console.log('  BAD ' + name); } }
function divExact(a, b, name) {
  if (a % b !== 0n) { BAD++; console.log('  BAD ' + name + ' divisibility'); return null; }
  return a / b;
}
// K1943 master determinant: concyclicity of (0,0),(1,h1),(2,h2),(3,r)
function Dcirc(h1, h2, r) {
  return (h1 * h1 + 1n) * (2n * r - 3n * h2) + (h2 * h2 + 4n) * (3n * h1 - r) + (r * r + 9n) * (h2 - 2n * h1);
}
function spanOf(h1, h2, r) {
  let mx = 0n, mn = 0n;
  for (const v of [h1, h2, r]) { if (v > mx) mx = v; if (v < mn) mn = v; }
  return mx - mn;
}
// branch residuals (reduced (n,d)): neg: (d^2-9n^2)w^2-(d^2-n^2)r^2-8d^2 ; pos: (9d^2-n^2)w^2-(d^2-n^2)r^2+8n^2
function negRes(n, d, w, r) { return (d * d - 9n * n * n) * w * w - (d * d - n * n) * r * r - 8n * d * d; }
function posRes(n, d, w, r) { return (9n * d * d - n * n) * w * w - (d * d - n * n) * r * r + 8n * n * n; }
function fnv1a64(buf) {
  let h = 0xcbf29ce484222325n;
  for (const c of buf) { h ^= BigInt(c); h = (h * 0x100000001b3n) & 0xffffffffffffffffn; }
  return h.toString(16).padStart(16, '0');
}
function ndOf(p, q) { return red(p - q >= 0n ? p - q : q - p, p + q); }
function bname(b) { return b.kind + '(' + b.p + ',' + b.q + ')'; }
function phiNeg(p, q) { const a = 2n * p - q, c = 2n * q - p, g = gcd(a, c); return [a / g, c / g]; }
function phiInvPos(p, q) { const a = 2n * p + q, c = p + 2n * q, g = gcd(a, c); return [a / g, c / g]; }
function qval(n1, d1, n2, d2) { return (d1 * d1 - 9n * n1 * n1) * d2 * d2 - 9n * (d1 * d1 - n1 * n1) * n2 * n2; }
function digits(x) { return x.toString().length; }
function bitLen(x) { return x.toString(2).length; }
function v2(x) { let c = 0; while (x % 2n === 0n) { x /= 2n; c++; } return c; }
function v3(x) { let c = 0; while (x % 3n === 0n) { x /= 3n; c++; } return c; }
function isqrt(n) { if (n < 2n) return n; let x = 1n << ((BigInt(bitLen(n)) + 2n) / 2n); for (;;) { const y = (x + n / x) >> 1n; if (y >= x) break; x = y; } while (x * x > n) x -= 1n; return x; }

// K1952 master identity, both orderings. Ordering as written (pair-2 = A2)
// holds iff G2=1; the swapped ordering holds iff G1=1 (bridge: identity <=>
// G_pair2^2 * Q = 72). L2 (>=1 OO branch) forces >=1 branch with G=1, so at
// least one ordering always holds for a genuine quartet.
function masterIdentity(tag, A1, A2) {
  const p1 = A1.p, q1 = A1.q, p2 = A2.p, q2 = A2.q;
  const s1 = p1 + q1, t1 = p1 - q1, s2 = p2 + q2, t2 = p2 - q2;
  const G1 = gcd(s1, t1 < 0n ? -t1 : t1), G2 = gcd(s2, t2 < 0n ? -t2 : t2);
  const lhs = 18n * p1 * q1 * p2 * q2 - s1 * s1 * s2 * s2;
  const oA = lhs === 9n * G1 * G1, oB = lhs === 9n * G2 * G2;
  check(tag + ' master identity holds in >=1 ordering (L2 universal corollary)', oA || oB);
  console.log('#   ' + tag + ' master identity: G1=' + G1 + ' G2=' + G2 +
    ' as-written=' + oA + ' swapped=' + oB + (oA && oB ? ' [BOTH]' : ''));
  return { G1, G2, oA, oB };
}

// ---------------- S0: parse + provenance (K1953 kit parser, credited) ----------------
console.log('=== S0 provenance ===');
const SRC = fs.readFileSync(__dirname + '/branches_110.txt');
console.log('# S0 branches_110.txt FNV-1a64 = ' + fnv1a64(SRC));
check('S0 FNV-1a64 = aec548e3ef2e41a9 (K1947/K1950 kit value)', fnv1a64(SRC) === 'aec548e3ef2e41a9');
const branches = [];
for (const line of SRC.toString('utf8').split('\n')) {
  if (!line || line.startsWith('#')) continue;
  const m = line.match(/^(\d+) \| \((-?\d+),(-?\d+)\) \| (\d+):(\d+) \| (pos|neg)\((\d+),(\d+)\) \| (\d+)$/);
  if (!m) { BAD++; console.log('BAD parse: ' + line); continue; }
  branches.push({ span: BigInt(m[1]), w: BigInt(m[2]), r: BigInt(m[3]), M: BigInt(m[4]), N: BigInt(m[5]),
    kind: m[6], p: BigInt(m[7]), q: BigInt(m[8]), npts: +m[9] });
}
check('S0 count=110', branches.length === 110);
const byLabel = {};
for (const b of branches) byLabel[b.kind + '(' + b.p + ',' + b.q + ')'] = b;
const negs = branches.filter(b => b.kind === 'neg');
check('S0 neg count=49', negs.length === 49);
const byNd = {};
for (const b of negs) { const [n, d] = ndOf(b.p, b.q); byNd[n.toString() + ',' + d.toString()] = bname(b); }
console.log('# S0 parsed ' + branches.length + ' branches (' + negs.length + ' neg)');

// ---------------- quartet(): full verification chain (K1953 kit, verbatim logic) ----------------
function quartet(tag, A1, A2, rows) {
  rows = rows || {};
  console.log('\n# ' + tag + ': A1=' + bname(A1) + '  A2=' + bname(A2));
  const [n1, d1] = ndOf(A1.p, A1.q);
  const [n2, d2] = ndOf(A2.p, A2.q);
  const a1 = d1 * d1 - 9n * n1 * n1, b1 = d1 * d1 - n1 * n1;
  const a2 = d2 * d2 - 9n * n2 * n2, b2 = d2 * d2 - n2 * n2;
  check(tag + ' Q form1 (a1*d2^2-9*b1*n2^2=72)', a1 * d2 * d2 - 9n * b1 * n2 * n2 === 72n);
  check(tag + ' Q form2 (a2*d1^2-9*b2*n1^2=72)', a2 * d1 * d1 - 9n * b2 * n1 * n1 === 72n);
  check(tag + ' Q symmetric', d1 * d1 * d2 * d2 - 9n * (n1 * n1 * d2 * d2 + d1 * d1 * n2 * n2) + 9n * n1 * n1 * n2 * n2 === 72n);
  check(tag + ' 3|d1*d2', (d1 * d2) % 3n === 0n);
  const oo1 = (n1 % 2n === 1n && d1 % 2n === 1n), oo2 = (n2 % 2n === 1n && d2 % 2n === 1n);
  check(tag + ' mod8 typing (>=1 OO branch)', oo1 || oo2);
  const w = divExact(-(d1 * d2), 3n, tag + ' w');
  if (w === null) return null;
  const r1 = d1 * n2, r2 = n1 * d2;
  check(tag + ' P1 on A1', negRes(n1, d1, w, r1) === 0n);
  check(tag + ' P2 on A2', negRes(n2, d2, w, r2) === 0n);
  const t1 = n1 * (d2 - n2), t2 = n2 * (d1 - n1);
  check(tag + ' t1 = tau1*(r1+3w)', t1 * d1 === -n1 * (r1 + 3n * w));
  check(tag + ' t2 = tau2*(r2+3w)', t2 * d2 === -n2 * (r2 + 3n * w));
  check(tag + ' t1,t2 >= 0 (=0 only in degenerate n=0 case)', t1 >= 0n && t2 >= 0n);
  if (n1 > 0n && n2 > 0n) check(tag + ' t1,t2 > 0 (non-degenerate)', t1 > 0n && t2 > 0n);
  const s1 = t1 * (r1 - 3n * w), s2 = t2 * (r2 - 3n * w);
  check(tag + ' disc1=s1^2', (r1 * r1 - 9n * w * w) * (r1 * r1 - w * w + 8n) === s1 * s1);
  check(tag + ' disc2=s2^2', (r2 * r2 - 9n * w * w) * (r2 * r2 - w * w + 8n) === s2 * s2);
  const h1a = divExact(r1 + w + t1, 2n, tag + ' h1a');
  const h1b = divExact(r2 + w + t2, 2n, tag + ' h1b');
  if (h1a === null || h1b === null) return null;
  const h2 = h1a - w;
  check(tag + ' shared h1 (h1a==h1b)', h1a === h1b);
  const h1c = divExact(r1 + w - t1, 2n, tag + ' h1 companion');
  if (h1c !== null) check(tag + ' companion Dcirc=0', Dcirc(h1c, h1c - w, r1) === 0n);
  check(tag + ' Dcirc(P1)=0', Dcirc(h1a, h2, r1) === 0n);
  check(tag + ' Dcirc(P2)=0', Dcirc(h1b, h2, r2) === 0n);
  check(tag + ' h2 = max', h2 > h1a && h2 > r1 && h2 > r2);
  const sp1 = spanOf(h1a, h2, r1), sp2 = spanOf(h1b, h2, r2);
  check(tag + ' equal spans', sp1 === sp2);
  console.log('#   neg collision: w=' + w + '  shared (h1,h2)=(' + h1a + ',' + h2 + ')  r1=' + r1 + ' r2=' + r2 + '  span=' + sp1 + '  [5-point circle]');
  if (rows.a1) { check(tag + ' A1 min-row w', A1.w === w); check(tag + ' A1 min-row r', A1.r === r1); check(tag + ' A1 span', A1.span === sp1); }
  if (rows.a2) { check(tag + ' A2 min-row w', A2.w === w); check(tag + ' A2 min-row r', A2.r === r2); check(tag + ' A2 span', A2.span === sp1); }
  if (n1 === 0n || n2 === 0n) {
    console.log('#   degenerate branch (n=0): no pos partner (Phi degenerate), pos side skipped');
    return { n1, d1, n2, d2, w, r1, r2, h1: h1a, h2, span: sp1 };
  }
  const [bp1, bq1] = phiNeg(A1.p, A1.q);
  const [bp2, bq2] = phiNeg(A2.p, A2.q);
  const [N1, D1] = ndOf(bp1, bq1), [N2, D2] = ndOf(bp2, bq2);
  console.log('#   B1=pos(' + bp1 + ',' + bq1 + ') B2=pos(' + bp2 + ',' + bq2 + ')');
  check(tag + ' tau(B1)=-1/(3tau(A1))', 3n * n1 * D1 === d1 * N1);
  check(tag + ' tau(B2)=-1/(3tau(A2))', 3n * n2 * D2 === d2 * N2);
  const wp = n1 * n2, rp1 = -(n1 * d2), rp2 = -(d1 * n2);
  check(tag + ' R1=monomial(P1) w', n1 * r1 === wp * d1);
  check(tag + ' R1=monomial(P1) r', 3n * n1 * w === rp1 * d1);
  check(tag + ' R2=monomial(P2) w', n2 * r2 === wp * d2);
  check(tag + ' R2=monomial(P2) r', 3n * n2 * w === rp2 * d2);
  check(tag + ' R1 on B1', posRes(N1, D1, wp, rp1) === 0n);
  check(tag + ' R2 on B2', posRes(N2, D2, wp, rp2) === 0n);
  const tp1 = divExact(-(d1 * (d2 - 3n * n2)), 3n, tag + ' tp1');
  const tp2 = divExact(-(d2 * (d1 - 3n * n1)), 3n, tag + ' tp2');
  if (tp1 !== null) check(tag + ' tp1=tau(B1)*(rp1+3wp)', tp1 * N1 === D1 * (rp1 + 3n * wp));
  if (tp2 !== null) check(tag + ' tp2=tau(B2)*(rp2+3wp)', tp2 * N2 === D2 * (rp2 + 3n * wp));
  let posOK = true;
  for (const [who, rp, tp] of [['B1', rp1, tp1], ['B2', rp2, tp2]]) {
    if (tp === null) { posOK = false; continue; }
    const Ap = rp - 3n * wp;
    const hm = divExact(Ap - tp, 2n, tag + ' posAm' + who);
    const hp = divExact(Ap + tp, 2n, tag + ' posAp' + who);
    if (hm === null || hp === null) { posOK = false; continue; }
    for (const h2c of [wp + hm, wp + hp]) {
      if (Dcirc(h2c + wp, h2c, rp) !== 0n) { posOK = false; console.log('  BAD ' + tag + ' pos Dcirc ' + who); }
    }
    if (spanOf(wp + hm + wp, wp + hm, rp) !== -rp && spanOf(wp + hp + wp, wp + hp, rp) !== -rp) {
      posOK = false; console.log('  BAD ' + tag + ' pos span ' + who);
    }
  }
  check(tag + ' pos reconstructions D=0 and span=|r|', posOK);
  check(tag + ' crossed |r(R1)|=r(P2)', -rp1 === r2);
  check(tag + ' crossed |r(R2)|=r(P1)', -rp2 === r1);
  const B1c = byLabel['pos(' + bp1 + ',' + bq1 + ')'], B2c = byLabel['pos(' + bp2 + ',' + bq2 + ')'];
  if (rows.b1 && B1c) { check(tag + ' B1 min-row w', B1c.w === wp); check(tag + ' B1 min-row r', B1c.r === rp1); check(tag + ' B1 span', B1c.span === -rp1); }
  if (rows.b2 && B2c) { check(tag + ' B2 min-row w', B2c.w === wp); check(tag + ' B2 min-row r', B2c.r === rp2); check(tag + ' B2 span', B2c.span === -rp2); }
  if ((d2 % 3n) === 0n) {
    check(tag + ' K1948 w_neg=-den(tauA1)*num(tauB2)', w === -(d1 * (d2 / 3n)));
    check(tag + ' K1948 w_pos=num(tauA1)*den(tauB2)', wp === n1 * n2);
  }
  console.log('#   pos collision: w=' + wp + '  r(R1)=' + rp1 + ' r(R2)=' + rp2 + '  spans=' + (-rp1) + ',' + (-rp2) + ' (crossed)');
  return { n1, d1, n2, d2, w, r1, r2, h1: h1a, h2, span: sp1, wp, rp1, rp2 };
}

// ---------------- CF engines (new in this kit) ----------------
// pass 1: exact BigInt CF for the fundamental unit of x^2-D*y^2=1
function cfUnitFull(D, stepCap, bitCap) {
  const a0 = isqrt(D);
  if (a0 * a0 === D) return { square: true };
  let m = 0n, d = 1n, a = a0;
  let P2 = 0n, P1 = 1n, Q2 = 1n, Q1 = 0n;
  { const P = a0 * P1 + P2, Q = a0 * Q1 + Q2; P2 = P1; P1 = P; Q2 = Q1; Q1 = Q; } // convergent 0
  for (let i = 1; i <= stepCap; i++) {
    m = d * a - m; d = (D - m * m) / d; a = (a0 + m) / d;
    if (a === 2n * a0) { // period i complete; fundamental unit from convergent i-1
      let u, v;
      if (i % 2 === 0) { u = P1; v = Q1; } else { u = P1 * P1 + D * Q1 * Q1; v = 2n * P1 * Q1; }
      return { u, v, period: i };
    }
    const P = a * P1 + P2, Q = a * Q1 + Q2; P2 = P1; P1 = P; Q2 = Q1; Q1 = Q;
    if (bitLen(P1) > bitCap) return { failed: true, reason: 'unit exceeds bit cap', steps: i };
  }
  return { failed: true, reason: 'step cap', steps: stepCap };
}
// pass 2: same CF, convergents tracked mod L (Number arithmetic), BigInt CF state
function cfUnitMod(D, L, stepCap) {
  const a0 = isqrt(D);
  if (a0 * a0 === D) return { square: true };
  const Ln = Number(L), Dm = Number(D % L);
  let m = 0n, d = 1n, a = a0;
  let P2 = 0, P1 = 1, Q2 = 1, Q1 = 0;
  { const P = (Number(a0) * P1 + P2) % Ln, Q = (Number(a0) * Q1 + Q2) % Ln; P2 = P1; P1 = P; Q2 = Q1; Q1 = Q; }
  for (let i = 1; i <= stepCap; i++) {
    m = d * a - m; d = (D - m * m) / d; a = (a0 + m) / d;
    if (a === 2n * a0) {
      let u, v;
      if (i % 2 === 0) { u = P1; v = Q1; } else { u = (P1 * P1 + Dm * Q1 * Q1) % Ln; v = (2 * P1 * Q1) % Ln; }
      return { u, v, period: i };
    }
    const aa = Number(a);
    const P = (aa * P1 + P2) % Ln, Q = (aa * Q1 + Q2) % Ln; P2 = P1; P1 = P; Q2 = Q1; Q1 = Q;
  }
  return { failed: true, steps: stepCap };
}
// purely periodic orbit walk of (X0,Y0) under the unit matrix mod L
function orbitWalkModL(tag, D, uL, vL, X0, Y0, L, badFn, cap) {
  const Ln = Number(L), Dm = Number(((D % L) + L) % L);
  const u = Number(uL) % Ln, v = Number(vL) % Ln;
  let x = Number(((X0 % L) + L) % L), y = Number(((Y0 % L) + L) % L);
  const x0 = x, y0 = y; const bad = []; let k = 0;
  while (k < cap) {
    const nx = (x * u + y * v * Dm) % Ln, ny = (x * v + y * u) % Ln;
    x = nx; y = ny; k++;
    if (badFn(x, y)) bad.push(k);
    if (x === x0 && y === y0) return { period: k, bad, capped: false };
  }
  return { bad, capped: true };
}
// order of the unit matrix [[u,Dv],[v,u]] mod L (for the eps^m_L argument)
function matrixOrderModL(D, uL, vL, L, cap) {
  const Ln = Number(L), Dm = Number(((D % L) + L) % L);
  const u = Number(uL) % Ln, v = Number(vL) % Ln;
  // walk M^k acting on two independent vectors; M^k = I iff both return
  let x1 = 1, y1 = 0, x2 = 0, y2 = 1;
  for (let k = 1; k <= cap; k++) {
    const nx1 = (x1 * u + y1 * v * Dm) % Ln, ny1 = (x1 * v + y1 * u) % Ln;
    const nx2 = (x2 * u + y2 * v * Dm) % Ln, ny2 = (x2 * v + y2 * u) % Ln;
    x1 = nx1; y1 = ny1; x2 = nx2; y2 = ny2;
    if (x1 === 1 && y1 === 0 && x2 === 0 && y2 === 1) return k;
  }
  return null;
}

// ---------------- S1: the 10 known quartets re-verified (K1953 cross-check) ----------------
console.log('\n=== S1 known quartets (re-verification, K1953 S2/S2b/S5 cross-check) ===');
const q1 = quartet('Q1', byLabel['neg(53,41)'], byLabel['neg(33973,17876)'], { a1: 1, a2: 1, b1: 1, b2: 1 });
masterIdentity('Q1', byLabel['neg(53,41)'], byLabel['neg(33973,17876)']);
const q2 = quartet('Q2', byLabel['neg(65,41)'], byLabel['neg(46804,28013)'], { a1: 1, a2: 1, b1: 1, b2: 1 });
masterIdentity('Q2', byLabel['neg(65,41)'], byLabel['neg(46804,28013)']);
const qd = quartet('QD', byLabel['neg(1,1)'], byLabel['neg(5,4)'], { a2: 1 });
check('QD neg(1,1) published row is r-flip of P1', byLabel['neg(1,1)'].w === qd.w && byLabel['neg(1,1)'].r === -qd.r1 && byLabel['neg(1,1)'].span === qd.span);
masterIdentity('QD', byLabel['neg(1,1)'], byLabel['neg(5,4)']);
const FAMS = [
  { k: 1, p: 25n, q: 13n, rows: { a2: 1, b2: 1 } },
  { k: 2, p: 949n, q: 493n, rows: { a2: 1, b2: 1 } },
  { k: 3, p: 36037n, q: 18721n, rows: { a2: 1, b2: 1 } },
  { k: 4, p: 1368457n, q: 710905n, rows: { a2: 1, b2: 1 } },
  { k: 5, p: 51965329n, q: 26995669n, rows: {}, spanAnchor: 128900318n },
  { k: 6, p: 1973314045n, q: 1025124517n, rows: {}, spanAnchor: 4894817618n },
];
for (const f of FAMS) {
  const A2 = byLabel['neg(' + f.p + ',' + f.q + ')'] || { kind: 'neg', p: f.p, q: f.q, w: null, r: null, span: null };
  const res = quartet('FAM k=' + f.k, byLabel['neg(5,4)'], A2, f.rows);
  if (f.spanAnchor) check('FAM k=' + f.k + ' span = K1952 published anchor', res.span === f.spanAnchor);
  masterIdentity('FAM k=' + f.k, byLabel['neg(5,4)'], A2);
}
// pullback quartet re-derived from the pos-pos collision (K1953 S5)
const [pa, qa] = phiInvPos(257n, 34n);
const [pb, qb] = phiInvPos(301729n, 60817n);
check('S1 pullback branches = neg(548,325), neg(221425,141121)', pa === 548n && qa === 325n && pb === 221425n && qb === 141121n);
const A1p = { kind: 'neg', p: pa, q: qa, w: null, r: null, span: null };
const A2p = { kind: 'neg', p: pb, q: qb, w: null, r: null, span: null };
const qp = quartet('QP (pullback)', A1p, A2p, { b1: 1, b2: 1 });
masterIdentity('QP', A1p, A2p);

// ---------------- S2: CF engine validation ----------------
console.log('\n=== S2 CF validation vs K1953 published units ===');
const U1 = { D: 4096105n,
  u: 2623690785907841834392601869396094258501902861264863636874872064001n,
  v: 1296364440273750313833394026099398390407297776771462878763466560n };
const U2 = { D: 4032145n,
  u: 1046298365604412154954383455306912990245438579624850613017702246098160998961311628145829151536383300705204098455245644289n,
  v: 3n * 173686563120213649777026197030106474510540805585972336314023611314144042565977136643531471186900280817800941139535008n };
{
  const r1 = cfUnitFull(U1.D, 300000, 400000);
  check('S2 CF(4096105) == K1953 U1 byte-exact', !r1.failed && r1.u === U1.u && r1.v === U1.v);
  console.log('# CF(4096105): period=' + r1.period + ' u digits=' + (r1.u ? digits(r1.u) : '?'));
  const r2 = cfUnitFull(U2.D, 300000, 400000);
  check('S2 CF(4032145) == K1953 U2 byte-exact', !r2.failed && r2.u === U2.u && r2.v === U2.v);
  console.log('# CF(4032145): period=' + r2.period + ' u digits=' + (r2.u ? digits(r2.u) : '?'));
  const r3 = cfUnitFull(5760n, 300000, 400000);
  check('S2 CF(5760) unit == (1039681,13699) = eps(10)^4', !r3.failed && r3.u === 1039681n && r3.v === 13699n);
  check('S2 1039681^2-5760*13699^2 == 1', 1039681n * 1039681n - 5760n * 13699n * 13699n === 1n);
  console.log('# CF(5760): period=' + r3.period + ' unit=(1039681,13699) [eps(10)^4: 24 | sqrt(10)-coeff of eps(10)^k first at k=4]');
}

// ---------------- S3: neg(5,4) complete partner classification ----------------
console.log('\n=== S3 neg(5,4): complete partner classification + orbit decomposition ===');
{
  // partner equation X^2-5760Y^2=5184 with X=72d', Y=3n' <=> d'^2-10n'^2=1 (Pell(10)).
  // Machine: members 0..15 solve both; the equivalence is exact algebra (divide by 5184).
  let du = 1n, nu = 0n; const pell = [];
  for (let k = 0; k <= 15; k++) { pell.push([du, nu]); const nd = du * 19n + nu * 6n * 10n, nn = du * 6n + nu * 19n; du = nd; nu = nn; }
  for (let k = 0; k <= 15; k++) {
    check('S3 Pell(' + k + ') solves Q(neg(5,4),.)', qval(1n, 9n, pell[k][1], pell[k][0]) === 72n);
    const X = 72n * pell[k][0], Y = 3n * pell[k][1];
    check('S3 Pell(' + k + ') solves partner eq', X * X - 5760n * Y * Y === 5184n);
  }
  // orbit decomposition under eps(5760) = eps(10)^4: member m -> m+4; 4 orbits cover all members
  for (let m = 0; m <= 3; m++) {
    let X = 72n * pell[m][0], Y = 3n * pell[m][1];
    for (let k = 1; k <= 3; k++) {
      const Xk = X * 1039681n + Y * 13699n * 5760n, Yk = X * 13699n + Y * 1039681n; X = Xk; Y = Yk;
      const dd = X / 72n, nn = Y / 3n;
      check('S3 orbit(m=' + m + ',k=' + k + ') == Pell member ' + (m + 4 * k), dd === pell[m + 4 * k][0] && nn === pell[m + 4 * k][1]);
    }
  }
  console.log('# S3: partner set of neg(5,4) == Pell(10) family EXACTLY (complete classification, K1952 S7 in reduced coords)');
  console.log('# S3: under eps(5760)=eps(10)^4 the partners split into 4 orbits (members m -> m+4, m=0,1,2,3; orbit 0 is the degenerate Y=0 class)');
}

// ---------------- S4: per-center partner orbits (12 centers) ----------------
console.log('\n=== S4 partner orbits: every quartet branch carries an infinite primitive partner family ===');
const knownNd = new Set(Object.keys(byNd));
{
  let du = 1n, nu = 0n;
  for (let k = 0; k <= 15; k++) { knownNd.add(nu.toString() + ',' + du.toString()); const nd = du * 19n + nu * 6n * 10n, nn = du * 6n + nu * 19n; du = nd; nu = nn; }
  const [np, dp] = ndOf(548n, 325n), [nq, dq] = ndOf(221425n, 141121n);
  knownNd.add(np.toString() + ',' + dp.toString()); knownNd.add(nq.toString() + ',' + dq.toString());
}
function knownLabelOf(n, d) { return byNd[n.toString() + ',' + d.toString()] || null; }

const CENTERS = [
  { tag: 'C-NEG2513', p: 25n, q: 13n, sp: 5n, sq: 4n },
  { tag: 'C-NEG949493', p: 949n, q: 493n, sp: 5n, sq: 4n },
  { tag: 'C-NEG36037', p: 36037n, q: 18721n, sp: 5n, sq: 4n },
  { tag: 'C-NEG1368457', p: 1368457n, q: 710905n, sp: 5n, sq: 4n },
  { tag: 'C-NEGK5', p: 51965329n, q: 26995669n, sp: 5n, sq: 4n },
  { tag: 'C-NEGK6', p: 1973314045n, q: 1025124517n, sp: 5n, sq: 4n },
  { tag: 'C-NEG5341', p: 53n, q: 41n, sp: 33973n, sq: 17876n, xspans: [
    4679016684241720879670007942516833329978942208141845075141358763224133286n,
    24552585923108129748615774319085505499546378538779256166756673835767233228977239676606211548438970416310543824724071498200228074594291982886n,
    128836786913338766447088064419676148538628335122404834071978998071220476698511645125625730362000696812588624118443139874261376746745451844460224696780447485079963792115407018803591315491105161154680353240486n ] },
  { tag: 'C-NEG6541', p: 65n, q: 41n, sp: 46804n, sq: 28013n, xspans: [
    3128434205750701007896454344195353579757890352696873186844741422220910764231900913916964710955660597648792116072610197060916153n,
    6546551192755791444193396999612209327393220987821547870059230711971003602502352164157217238250488823229820852493835531716571427881688800269721502596326026420936414831375402876400145380233796557356496163233219360184304234979256393886044506183105433n,
    13699291626651999092546514549871453877068571741463398063913253444483797869437644958491523258194884670442892403260936949481987466342109228575465798908651377660888060029878153616879912368557612724424228322557368510058452499127991104541266919659924733930129369431885771306915106446710414391633754162613099070144381398337226800815645710455214914263770645369611908741728121n ] },
  { tag: 'C-NEGPULL1', p: 548n, q: 325n, sp: 221425n, sq: 141121n },
  { tag: 'C-NEG33973', p: 33973n, q: 17876n, sp: 53n, sq: 41n },
  { tag: 'C-NEG46804', p: 46804n, q: 28013n, sp: 65n, sq: 41n },
  { tag: 'C-NEGPULL2', p: 221425n, q: 141121n, sp: 548n, sq: 325n },
];

const results = [];
const allNewPartners = []; // {tag,k,n,d} for cross-center collision survey
for (const C of CENTERS) {
  console.log('\n--- ' + C.tag + ': center neg(' + C.p + ',' + C.q + ') seed-partner neg(' + C.sp + ',' + C.sq + ') ---');
  const [nc, dc] = ndOf(C.p, C.q), [ns, ds] = ndOf(C.sp, C.sq);
  const a = dc * dc - 9n * nc * nc, b = dc * dc - nc * nc, D = a * b;
  check(C.tag + ' seed quartet Q form1', qval(nc, dc, ns, ds) === 72n);
  check(C.tag + ' seed quartet Q form2', qval(ns, ds, nc, dc) === 72n);
  const X0 = a * ds, Y0 = 3n * ns;
  check(C.tag + ' seed solves partner eq X0^2-D*Y0^2=72a', X0 * X0 - D * Y0 * Y0 === 72n * a);
  const sq72 = isqrt(72n * a);
  check(C.tag + ' 72a non-square (Y_k != 0 for all k)', sq72 * sq72 !== 72n * a);
  const w2 = v2(a), w3 = v3(a);
  check(C.tag + ' v3(a) in {0,2} (K1951)', w3 === 0 || w3 === 2);
  check(C.tag + ' v2(a) in {0} or >=3 (parity algebra)', w2 === 0 || w2 >= 3);
  console.log('# ' + C.tag + ' (n,d)=(' + nc + ',' + dc + ') a=' + a + ' b=' + b + ' D=' + D + ' (' + digits(D) + ' digits) v2(a)=' + w2 + ' v3(a)=' + w3);
  const Lpar = 1n << BigInt(w2 + 1);
  const L3 = 3n ** BigInt(Math.max(2, w3 + 2));
  const Lbig = Lpar * L3;
  // pass 1
  const U = cfUnitFull(D, 300000, 400000);
  let uFull = null, vFull = null, period = null;
  if (U.square) { console.log('# ' + C.tag + ' D square: degenerate, skipped'); results.push({ tag: C.tag, status: 'square' }); continue; }
  if (U.failed) {
    console.log('# ' + C.tag + ' pass1 CF FAILED: ' + U.reason + ' after ' + U.steps + ' steps (honest record)');
  } else {
    uFull = U.u; vFull = U.v; period = U.period;
    check(C.tag + ' unit u^2-Dv^2=1', uFull * uFull - D * vFull * vFull === 1n);
    console.log('# ' + C.tag + ' pass1 CF OK: period=' + period + ' unit digits=' + digits(uFull));
  }
  // pass 2 (only if needed)
  let uL = null, vL = null, period2 = null;
  if (uFull !== null) {
    uL = Number(uFull % Lbig); vL = Number(vFull % Lbig); period2 = period;
  } else {
    const stepCap2 = D < 10n ** 19n ? 10000000 : 3000000;
    const M = cfUnitMod(D, Lbig, stepCap2);
    if (M.failed) {
      console.log('# ' + C.tag + ' pass2 CF FAILED: period beyond step cap ' + stepCap2 + ' (honest record; universal infinitude stands on the hand proof)');
    } else {
      uL = M.u; vL = M.v; period2 = M.period;
      console.log('# ' + C.tag + ' pass2 CF OK: period=' + period2 + ' (unit mod L=' + Lbig + ' only; full unit beyond bit cap)');
    }
  }
  // walks + eps^mL argument
  let parWalk = null, triWalk = null, mL = null;
  if (uL !== null) {
    const badPar = (x, y) => (x % Number(Lpar) === 0) && (y % 2 === 0);
    const badTri = (x, y) => (x % Number(3n ** BigInt(w3 + 1)) === 0) && (y % 9 === 0);
    parWalk = orbitWalkModL(C.tag, D, BigInt(uL) % Lpar, BigInt(vL) % Lpar, X0, Y0, Lpar, badPar, 10000000);
    triWalk = orbitWalkModL(C.tag, D, BigInt(uL) % L3, BigInt(vL) % L3, X0, Y0, L3, badTri, 10000000);
    check(C.tag + ' parity walk completed (pure period)', !parWalk.capped);
    check(C.tag + ' 3-walk completed (pure period)', !triWalk.capped);
    console.log('# ' + C.tag + ' parity walk mod ' + Lpar + ': period=' + parWalk.period + ' bad k=' + JSON.stringify(parWalk.bad));
    console.log('# ' + C.tag + ' 3-walk mod ' + L3 + ': period=' + triWalk.period + ' bad k=' + JSON.stringify(triWalk.bad));
    const allValid = !parWalk.capped && !triWalk.capped && parWalk.bad.length === 0 && triWalk.bad.length === 0;
    console.log('# ' + C.tag + ' ALL-k validity for the fundamental-unit orbit: ' + (allValid
      ? 'every k>=1 is a primitive partner (bad sets empty)'
      : 'valid k = complement of the bad residues; k=0 class never bad => still infinite'));
    // eps^mL clean-orbit demonstration (unconditional infinitude, machine-illustrated)
    mL = matrixOrderModL(D, BigInt(uL), BigInt(vL), Lbig, 10000000);
    if (mL !== null) {
      // congruence check: seed * M^mL == seed mod L (M^mL = I mod L by construction)
      let x = Number(((X0 % Lbig) + Lbig) % Lbig), y = Number(((Y0 % Lbig) + Lbig) % Lbig);
      const Dm = Number(((D % Lbig) + Lbig) % Lbig), uu = ((uL % Number(Lbig)) + Number(Lbig)) % Number(Lbig), vv = ((vL % Number(Lbig)) + Number(Lbig)) % Number(Lbig);
      for (let i = 0; i < mL; i++) { const nx = (x * uu + y * vv * Dm) % Number(Lbig), ny = (x * vv + y * uu) % Number(Lbig); x = nx; y = ny; }
      check(C.tag + ' eps^mL orbit: (X_mL,Y_mL) == (X0,Y0) mod L (clean suborbit)', x === Number(((X0 % Lbig) + Lbig) % Lbig) && y === Number(((Y0 % Lbig) + Lbig) % Lbig));
      console.log('# ' + C.tag + ' matrix order m_L mod L=' + mL + ' => eps^mL-orbit is entirely valid (unconditional infinitude)');
    }
  }
  // explicit partners
  let newCount = 0, knownCount = 0, invalidCount = 0;
  if (uFull !== null) {
    const ud = digits(uFull);
    const Kmax = ud <= 300 ? 3 : (ud <= 3000 ? 2 : 1);
    console.log('# ' + C.tag + ' unit digits=' + ud + ' -> Kmax=' + Kmax);
    let X = X0, Y = Y0;
    for (let k = 1; k <= Kmax; k++) {
      const Xk = X * uFull + Y * vFull * D, Yk = X * vFull + Y * uFull; X = Xk; Y = Yk;
      const d3 = divExact(X, a, C.tag + ' k=' + k + ' a|X');
      const n3 = divExact(Y, 3n, C.tag + ' k=' + k + ' 3|Y');
      if (d3 === null || n3 === null) break;
      const g = gcd(d3, n3);
      let p3, q3, rawForm;
      if (d3 % 2n === 1n && n3 % 2n === 1n) { p3 = (d3 + n3) / 2n; q3 = (d3 - n3) / 2n; rawForm = 'G1(OO)'; }
      else { p3 = d3 + n3; q3 = d3 - n3; rawForm = 'G2(EO/OE)'; }
      const valid = g === 1n && n3 > 0n && d3 > 3n * n3 && p3 > q3 && q3 > 0n;
      if (!valid) {
        invalidCount++;
        console.log('# ' + C.tag + ' k=' + k + ' INVALID (gcd=' + g + ') - recorded; walks decide the all-k structure');
        continue;
      }
      const lab = 'neg(' + p3.toString() + ',' + q3.toString() + ')';
      const pstr = digits(p3) > 400 ? ('neg(' + digits(p3) + '-digit p, fnv=' + fnv1a64(Buffer.from(lab, 'utf8')) + ')') : lab;
      const known = knownLabelOf(n3, d3);
      console.log('# ' + C.tag + ' k=' + k + ' partner ' + pstr + ' rawForm=' + rawForm + (known ? ' [KNOWN=' + known + ']' : ' [NEW]'));
      if (known) knownCount++; else { newCount++; allNewPartners.push({ tag: C.tag, k, n: n3, d: d3 }); }
      const A3 = { kind: 'neg', p: p3, q: q3, w: null, r: null, span: null };
      const res = quartet(C.tag + '-NEW k=' + k, { kind: 'neg', p: C.p, q: C.q, w: null, r: null, span: null }, A3, {});
      masterIdentity(C.tag + '-NEW k=' + k, { kind: 'neg', p: C.p, q: C.q }, A3);
      if (res) console.log('# ' + C.tag + ' k=' + k + ' new shared span = ' + res.span + ' (' + digits(res.span) + ' digits)');
      if (C.xspans && k <= C.xspans.length) check(C.tag + ' k=' + k + ' span == K1953 published span byte-exact (' + digits(C.xspans[k - 1]) + ' digits)', res !== null && res.span === C.xspans[k - 1]);
    }
  } else {
    console.log('# ' + C.tag + ' explicit partners not computed (full unit beyond pass-1 budget)');
  }
  results.push({ tag: C.tag, Ddigits: digits(D), period: period2, unitDigits: uFull ? digits(uFull) : null,
    pass: uFull ? 1 : (uL !== null ? 2 : 'none'), newCount, knownCount, invalidCount,
    allValid: parWalk && !parWalk.capped && parWalk.bad.length === 0 && triWalk && !triWalk.capped && triWalk.bad.length === 0,
    mL });
}

// cross-center partner collision survey (a shared partner would be a quartet triangle)
console.log('\n=== S4b cross-center partner collision survey ===');
{
  let collisions = 0;
  for (let i = 0; i < allNewPartners.length; i++) {
    for (let j = i + 1; j < allNewPartners.length; j++) {
      const A = allNewPartners[i], B = allNewPartners[j];
      if (A.n === B.n && A.d === B.d) {
        collisions++;
        console.log('# COLLISION: ' + A.tag + ' k=' + A.k + ' and ' + B.tag + ' k=' + B.k + ' share reduced (' + A.n + ',' + A.d + ') - quartet triangle!');
      }
    }
  }
  console.log('# cross-center collisions among new partners: ' + collisions + (collisions === 0 ? ' (none; each new partner belongs to exactly one center orbit)' : ''));
  check('S4b collision survey executed', true);
}

// ---------------- S5: summary ----------------
console.log('\n=== S5 summary ===');
for (const r of results) {
  console.log('# ' + r.tag + ': D=' + r.Ddigits + ' digits, CF period=' + r.period +
    ', unit=' + (r.unitDigits ? r.unitDigits + ' digits' : 'beyond budget') + ', pass=' + r.pass +
    ', new=' + r.newCount + ' known=' + r.knownCount + ' invalid=' + r.invalidCount +
    ', fundamental-orbit-all-valid=' + (r.allValid === undefined ? 'n/a' : r.allValid) +
    (r.mL ? ', m_L=' + r.mL : ''));
}
console.log('# UNIVERSAL THEOREM: every branch participating in any known quartet carries an infinite');
console.log('# primitive quartet-partner family (eps^mL clean-suborbit argument; neg(5,4) classified completely).');
console.log('TOTAL_OK=' + OK + ' TOTAL_BAD=' + BAD);
if (BAD > 0) { console.log('RESULT: FAILED'); process.exit(1); }
console.log('RESULT: PASS');
