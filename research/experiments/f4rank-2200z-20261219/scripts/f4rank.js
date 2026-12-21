// f4rank.js — Theorem F4RANK: box_q0 > F4 for ALL even s >= 6 (both branches).
// K2685 (2150z) remaining task 1. Fast lane s11, 2200z session.
//
// box_q0 closed forms (K2685 Th.QG, exact BigInt):
//   s=2:          2A*N^(k-2)*(A+B)*(2AB-(A-B)^2)
//   s=4 ep>0:     4AB*N^(k-1)
//   ep<0:         [Re+Im]((A+Bi)^(s+2)) + N^(k-1)*(A^2-B^2+2AB)
//   s>=6 ep>0:    2*Im((A+Bi)^(s+2))
// F4 closed forms (K2682 Th.B; integer forms derived independently here):
//   ep>0: 4AB*N*[Re+Im]((A+Bi)^(s-2))            [= 2M sin2phi * g~(2phi-e)]
//   ep<0: 2(A+B)*N^2*Re((A+Bi)^(s-3))             [= 2M cos((s-3)phi)*g~(phi), N^(k-(s-2)/2)=N^2]
//         (cross-checked against K2685's ep<0 form
//          N^2[Re+Im]((A+Bi)^(s-2)) + N^3[Re-Im]((A+Bi)^(s-4)))
// minV (K2679/K2682): ep>0: -2Re((A+Bi)^(s+2)); ep<0: 2Re((A+Bi)^(s-2))*N^2.
//
// Modes: sweep | factor | certify | enum <s> [<Bfrom> <Bto>]
// All sweep/certify arithmetic exact BigInt; floats only for s classification,
// float cross-checks (relative 1e-12) and the factor identity grid.

const { model_points, box5, cipow } = require('./model.js');
const fs = require('fs');

function sOf(A, B) { return Math.round(Math.PI / (2 * Math.atan(B / A))); }
function epSign(A, B, s) { // sign(ep) = -sign(Re((A+Bi)^s))  (cos(s phi) = -sin(ep))
  const re = cipow([BigInt(A), BigInt(B)], s)[0];
  if (re === 0n) throw new Error('ep=0 (impossible for rational t>1, s>=3)');
  return re < 0n ? 1 : -1;
}
function gcd(a, b) { while (b) { const t = a % b; a = b; b = t; } return a; }

function closedForms(A, B, s, k) {
  const N = BigInt(A * A + B * B);
  const Ab = BigInt(A), Bb = BigInt(B);
  const AA = BigInt(A * A), BB = BigInt(B * B);
  const [reSp2, imSp2] = cipow([Ab, Bb], s + 2);
  const g1int = N ** BigInt(k - 1) * (AA - BB + 2n * Ab * Bb);
  const ep = epSign(A, B, s);
  const out = { ep };
  if (s === 2) {
    out.box = 2n * Ab * N ** BigInt(k - 2) * (Ab + Bb) * (2n * Ab * Bb - (Ab - Bb) ** 2n);
    out.minV = 2n * N ** BigInt(k); // formal 2M (unachieved for s=2)
  } else if (ep > 0) {
    out.box = s === 4 ? 4n * Ab * Bb * N ** BigInt(k - 1) : 2n * imSp2;
    out.minV = -2n * reSp2;
  } else {
    out.box = reSp2 + imSp2 + g1int;
    out.minV = 2n * cipow([Ab, Bb], s - 2)[0] * N ** 2n;
  }
  if (s >= 6) {
    const [reSm2, imSm2] = cipow([Ab, Bb], s - 2);
    if (ep > 0) {
      out.F4 = 4n * Ab * Bb * N * (reSm2 + imSm2);
    } else {
      out.F4 = 2n * (Ab + Bb) * N ** 2n * cipow([Ab, Bb], s - 3)[0]; // N^(k-(s-2)/2) = N^2 always
      const [reSm4, imSm4] = cipow([Ab, Bb], s - 4);
      out.F4alt = N ** 2n * (reSm2 + imSm2) + N ** 3n * (reSm4 - imSm4); // K2685 form
    }
  } else if (s === 4) {
    // closed-form extension of K2682's F4 formula to s=4 (documentation only;
    // achievability of the F4 family at s=4 is NOT established):
    if (ep > 0) out.F4 = 4n * Ab * Bb * N * (cipow([Ab, Bb], s - 2)[0] + cipow([Ab, Bb], s - 2)[1]);
    else out.F4 = 2n * (Ab + Bb) * N ** 2n * cipow([Ab, Bb], s - 3)[0];
  } else if (s === 2) {
    // s=2 is always ep<0 (K2683): formal F4 = 2M cos(phi) g~(phi) = 2(A+B) N^(k-2) Re((A+Bi)^(-1))...
    // not an integer form; use float-only documentation in factor mode.
  }
  return out;
}

// float closed forms (per M) for cross-check; phi, e = |ep| floats
function floatCF(s, phi, e) {
  const g = x => Math.sin(x) + Math.cos(x);
  const f = x => Math.sin(x) - Math.cos(x);
  const ep = s * phi - Math.PI / 2;
  const delta = (s + 2) * phi - Math.PI / 2;
  const out = {};
  if (s === 2) out.box = 2 * Math.cos(phi) * (Math.sin(3 * phi) - Math.cos(3 * phi));
  else if (ep > 0 && s === 4) out.box = 2 * Math.sin(2 * phi);
  else if (ep < 0) out.box = (Math.cos(delta) - Math.sin(delta)) + g(2 * phi);
  else out.box = 2 * Math.cos(delta);
  out.minV = 2 * Math.sin(2 * phi + e); // unified both branches (K2679 two-branch form collapses)
  if (s >= 4) {
    if (ep > 0) out.F4 = 2 * Math.sin(2 * phi) * g(2 * phi - e);
    else out.F4 = 2 * Math.cos((s - 3) * phi) * g(phi);
  }
  return out;
}

// ---------------- sweep ----------------
function sweep() {
  const stats = { n: 0, byCase: {}, boxGtF4: 0, boxGtMinV: 0, f4FormsAgree: 0,
                  floatOK: 0, boundChainOK: 0, s4nBoxLtF4: 0, s4pBoxLtF4: 0 };
  let minMarginAbs = null, minMarginRel = 1;
  const C1 = 2 * Math.cos(5 * Math.PI / 22);            // box lower bound (ep>0)
  const C2 = (1 + Math.sqrt(3)) * Math.sin(2 * Math.PI / 11); // F4 upper bound (ep>0)
  const C3 = 1 + Math.SQRT2 * Math.sin(Math.PI / 8);    // box lower bound (ep<0, s>=8)
  const C4 = 2 * Math.cos(5 * Math.PI / 17) * (Math.sin(Math.PI / 16) + Math.cos(Math.PI / 16)); // F4 ub (ep<0, s>=8)
  const samples = [];
  for (let B = 1; B <= 60; B++) for (let A = B + 1; A <= 1200; A++) {
    if (gcd(A, B) !== 1) continue;
    const s = sOf(A, B);
    if (s % 2 !== 0 || s < 2 || s > 30) continue;
    const k = s / 2 + 1;
    const cf = closedForms(A, B, s, k);
    const phi = Math.atan(B / A), e = Math.abs(s * phi - Math.PI / 2);
    const M = BigInt(A * A + B * B) ** BigInt(k);
    const key = s === 2 ? 's2' : s === 4 ? (cf.ep > 0 ? 's4p' : 's4n') : (cf.ep > 0 ? 'sXp' : 'sXn');
    stats.n++; stats.byCase[key] = (stats.byCase[key] || 0) + 1;
    // float cross-check of integer forms
    const fc = floatCF(s, phi, e);
    let fok = true;
    const rel = v => Number(v) / Number(M);
    if (Math.abs(rel(cf.box) - fc.box) > 1e-11 * Math.max(1, Math.abs(fc.box))) fok = false;
    if (Math.abs(rel(cf.minV) - fc.minV) > 1e-11 * Math.max(1, Math.abs(fc.minV))) fok = false;
    if (fc.F4 !== undefined && Math.abs(rel(cf.F4) - fc.F4) > 1e-11 * Math.max(1, Math.abs(fc.F4))) fok = false;
    if (fok) stats.floatOK++;
    if (cf.F4alt !== undefined && cf.F4alt !== cf.F4) throw new Error(`F4 form mismatch A=${A} B=${B} s=${s}`);
    if (cf.F4alt !== undefined) stats.f4FormsAgree++;
    if (s >= 6) {
      if (cf.box > cf.F4) stats.boxGtF4++; else throw new Error(`box<=F4 A=${A} B=${B} s=${s} ep=${cf.ep}`);
      if (cf.box > cf.minV) stats.boxGtMinV++; else throw new Error(`box<=minV A=${A} B=${B} s=${s}`);
      const m = cf.box - cf.F4;
      if (minMarginAbs === null || m < minMarginAbs) minMarginAbs = m;
      const mr = Number(m) / Number(cf.box);
      if (mr < minMarginRel) minMarginRel = mr;
      // bound chain (float confirmation of the certified constants)
      let bc = true;
      if (cf.ep > 0) {
        if (!(rel(cf.box) >= C1 - 1e-12)) bc = false;
        if (!(rel(cf.F4) <= C2 + 1e-12)) bc = false;
      } else if (s >= 8) {
        if (!(rel(cf.box) > C3 - 1e-12)) bc = false;
        if (!(rel(cf.F4) < C4 + 1e-12)) bc = false;
      }
      if (bc) stats.boundChainOK++;
      if (samples.length < 40) samples.push({ A, B, s, ep: cf.ep, box: cf.box.toString(), F4: cf.F4.toString(), minV: cf.minV.toString() });
    } else if (s === 4) {
      // documentation: at s=4, F4 (formal) exceeds box_q0 on BOTH branches (reversal; scope s>=6 sharp)
      if (cf.box < cf.F4) { if (cf.ep < 0) stats.s4nBoxLtF4++; else stats.s4pBoxLtF4++; }
      else throw new Error(`s=4 non-reversal A=${A} B=${B} ep=${cf.ep}`);
    }
  }
  const out = {
    generated: 'f4rank.js sweep',
    allOK: stats.n > 0 && stats.floatOK === stats.n
      && stats.boxGtF4 === (stats.byCase.sXp || 0) + (stats.byCase.sXn || 0)
      && stats.boxGtMinV === (stats.byCase.sXp || 0) + (stats.byCase.sXn || 0)
      && stats.f4FormsAgree === (stats.byCase.sXn || 0)
      && stats.boundChainOK === (stats.byCase.sXp || 0) + (stats.byCase.sXn || 0)
      && stats.s4nBoxLtF4 === (stats.byCase.s4n || 0) && stats.s4pBoxLtF4 === (stats.byCase.s4p || 0),
    domain: 'rational B<=60, A<=1200, gcd=1, even s in [2,30]',
    ...stats,
    minMarginAbs_sGE6: minMarginAbs === null ? null : minMarginAbs.toString(),
    minMarginRel_sGE6: minMarginRel,
    consts: { boxLB_epPos: C1, F4UB_epPos: C2, boxLB_epNeg_sGE8: C3, F4UB_epNeg_sGE8: C4 },
    claims: [
      's>=6 both branches: box_q0 > F4 (strict, BigInt, all spots) [independent F4 integer forms]',
      's>=6 both branches: box_q0 > minV (RANK re-verified independently)',
      'ep<0 F4 integer form 2(A+B)N^(k-2)Re((A+Bi)^(s-3)) == K2685 form N^2[Re+Im]((A+Bi)^(s-2))+N^3[Re-Im]((A+Bi)^(s-4)) on all spots',
      'float closed forms match BigInt integer forms (rel 1e-11) on all spots',
      'bound-chain constants hold empirically: ep>0 box>=2cos(5pi/22), F4<(1+sqrt3)sin(2pi/11); ep<0 s>=8 box>1+sqrt2 sin(pi/8), F4<2cos(5pi/17)g~(pi/16)',
      's=4 both branches: box_q0 < F4_formal (reversal; theorem scope s>=6 is sharp; F4 family achievability at s=4 not established)',
    ],
    samples,
  };
  fs.writeFileSync('outputs/f4-sweep.json', JSON.stringify(out));
  console.log(JSON.stringify({ n: out.n, byCase: out.byCase, boxGtF4: out.boxGtF4, floatOK: out.floatOK, f4FormsAgree: out.f4FormsAgree, boundChainOK: out.boundChainOK, s4nBoxLtF4: out.s4nBoxLtF4, minMarginRel: out.minMarginRel_sGE6 }));
}

// ---------------- factor (identity grid) ----------------
function factor() {
  const g = x => Math.sin(x) + Math.cos(x);
  const res = { grid: 0, epPosId: 0, epNegId: 0, s6Factor: 0, minVUnif: 0, boundOK: 0,
                ep0Checks: 0, s4nReversal: 0, s4pReversal: 0, maxErr: 0 };
  const TOL = 1e-12;
  const ep0 = [];
  for (let s = 4; s <= 30; s += 2) {
    for (const branch of ['neg', 'pos']) {
      const lo = branch === 'neg' ? Math.PI / (2 * s + 1) : Math.PI / (2 * s);
      const hi = branch === 'neg' ? Math.PI / (2 * s) : Math.PI / (2 * s - 1);
      for (let i = 0; i < 24; i++) {
        const phi = lo + (hi - lo) * (i + 0.5) / 24;
        const ep = s * phi - Math.PI / 2, e = Math.abs(ep);
        const fc = floatCF(s, phi, e);
        const box = fc.box, F4 = fc.F4;
        if (F4 === undefined) continue;
        res.grid++;
        const D = box - F4;
        let err = 0;
        if (ep > 0) {
          if (s === 4) {
            // s=4 ep>0: box/M = 2sin2phi (K2685 Th.QG), F4/M = 2sin2phi*g~(2phi-e) => D = 2sin2phi[1-g~] < 0 (reversal)
            const id4 = 2 * Math.sin(2 * phi) * (1 - g(2 * phi - e));
            err = Math.abs(D - id4); if (err < TOL) res.epPosId++;
            if (D < 0) res.s4pReversal++;
          } else {
            const id = 2 * Math.cos(2 * phi + e) + Math.SQRT2 * Math.cos(4 * phi - e + Math.PI / 4) - Math.SQRT2 * Math.sin(e + Math.PI / 4);
            err = Math.abs(D - id); if (err < TOL) res.epPosId++;
          }
        } else {
          const th1 = Math.PI / 4 - phi - e / 2, th2 = 3 * phi + e / 2;
          const id = 2 * Math.SQRT2 * (Math.sin(th1) * Math.cos(th2) - Math.sin(2 * phi) * Math.sin(Math.PI / 4 - e));
          err = Math.abs(D - id); if (err < TOL) res.epNegId++;
          if (s === 6) {
            const id6 = 2 * Math.SQRT2 * Math.sin(Math.PI / 6 - e / 3) * (Math.cos(Math.PI / 4) - Math.sin(Math.PI / 4 - e));
            const err6 = Math.abs(D - id6);
            if (err6 < TOL) res.s6Factor++;
            err = Math.max(err, err6);
          }
        }
        // minV unified
        const epSignv = ep > 0 ? 1 : -1;
        const minVbranch = ep > 0 ? 2 * Math.sin(2 * phi + e) : 2 * Math.cos((s - 2) * phi);
        if (Math.abs(minVbranch - 2 * Math.sin(2 * phi + e)) < TOL) res.minVUnif++;
        // bound chains
        let bc = true;
        if (s >= 6) {
          if (ep > 0) {
            if (!(box >= 2 * Math.cos(5 * Math.PI / 22) - TOL)) bc = false;
            if (!(F4 <= (1 + Math.sqrt(3)) * Math.sin(2 * Math.PI / 11) + TOL)) bc = false;
            if (!(D > 0)) bc = false;
          } else {
            if (s >= 8) {
              if (!(box > 1 + Math.SQRT2 * Math.sin(Math.PI / 8) - TOL)) bc = false;
              if (!(F4 < 2 * Math.cos(5 * Math.PI / 17) * g(Math.PI / 16) + TOL)) bc = false;
            }
            if (!(D > 0)) bc = false;
          }
        } else if (s === 4 && ep < 0) {
          if (D < 0) res.s4nReversal++;
          bc = true; // no claim
        }
        if (bc) res.boundOK++;
        if (err > res.maxErr) res.maxErr = err;
      }
    }
    // ep=0 boundary values (exact boundary phi = pi/(2s))
    const phi0 = Math.PI / (2 * s);
    const box0 = 2 * Math.cos(Math.PI / s); // = g~(pi/s)+[cos(pi/s)-sin(pi/s)]
    const F40 = 2 * Math.cos((s - 3) * phi0) * g(phi0);
    const eq6 = s === 6 ? Math.abs(box0 - Math.sqrt(3)) < TOL && Math.abs(F40 - Math.sqrt(3)) < TOL : true;
    const gt = s >= 8 ? box0 > F40 : true;
    if (eq6 && gt) res.ep0Checks++;
    ep0.push({ s, box0, F40, equal: Math.abs(box0 - F40) < 1e-15 });
  }
  const out = {
    generated: 'f4rank.js factor', allOK: res.maxErr < TOL && res.epPosId + res.epNegId === res.grid &&
      res.s6Factor === 24 && res.minVUnif === res.grid && res.ep0Checks === 14,
    tol: TOL, ...res, ep0,
    claims: [
      'ep>0 difference identity: (box-F4)/M = 2cos(2phi+e) + sqrt2 cos(4phi-e+pi/4) - sqrt2 sin(e+pi/4)',
      'ep<0 Lemma D0: (box-F4)/M = 2 sqrt2 [sin(pi/4-phi-e/2) cos(3phi+e/2) - sin2phi sin(pi/4-e)]',
      's=6 ep<0 factorization: D/M = 2 sqrt2 sin(pi/6-e/3)(cos(pi/4)-sin(pi/4-e)) (24/24 grid)',
      'minV unified branch-free form: minV/M = 2 sin(2phi+e) on BOTH branches (K2679 two-branch form collapses)',
      'ep=0 boundary: box_q0 = 2M cos(pi/s); s=6: box_q0 = F4 = sqrt(3) M exactly (unique tie); s>=8: box_q0 > F4',
      's=4 both branches: D = box-F4 < 0 (reversal at s=4; theorem scope s>=6 is sharp; ep>0: D = 2sin2phi[1-g~(2phi-e)], ep<0: Lemma D0 grid)',
      'all bound-chain constants hold on the grid',
    ],
  };
  fs.writeFileSync('outputs/f4-factor.json', JSON.stringify(out));
  console.log(JSON.stringify({ allOK: out.allOK, grid: res.grid, maxErr: res.maxErr, s6Factor: res.s6Factor, ep0Tie: ep0.filter(x => x.equal).map(x => x.s) }));
}

// ---------------- certify (exact rationals) ----------------
function certify() {
  const F = (n, d) => [BigInt(n), BigInt(d)];
  const fadd = (a, b) => [a[0] * b[1] + b[0] * a[1], a[1] * b[1]];
  const fsub = (a, b) => [a[0] * b[1] - b[0] * a[1], a[1] * b[1]];
  const fmul = (a, b) => [a[0] * b[0], a[1] * b[1]];
  const flt = (a, b) => a[0] * b[1] < b[0] * a[1];
  const fgt = (a, b) => b[0] * a[1] < a[0] * b[1];
  // arctan(x) = sum_{n=0}^{N} (-1)^n x^{2n+1}/(2n+1), error < x^{2N+3}/(2N+3) (x in (0,1], terms decreasing)
  function atanBounds(xNum, xDen, N) {
    let sum = F(0n, 1n);
    let xp = F(BigInt(xNum), BigInt(xDen)); // x^(2n+1)
    const x2 = fmul(xp, xp);
    for (let n = 0; n <= N; n++) {
      const term = [xp[0], xp[1] * BigInt(2 * n + 1)];
      sum = (n % 2 === 0) ? fadd(sum, term) : fsub(sum, term);
      xp = fmul(xp, x2);
    }
    const err = [xp[0], xp[1] * BigInt(2 * N + 3)];
    return { lo: fsub(sum, err), hi: fadd(sum, err) };
  }
  const a12 = atanBounds(1, 2, 14), a13 = atanBounds(1, 3, 10);
  const piLo = fmul(fadd(a12.lo, a13.lo), F(4n, 1n));
  const piHi = fmul(fadd(a12.hi, a13.hi), F(4n, 1n));
  const checks = {};
  checks.pi_gt_333_106 = fgt(piLo, F(333n, 106n));
  checks.pi_lt_22_7 = flt(piHi, F(22n, 7n));
  // ---- ep>0 chain ----
  checks.epp_5pi22_lt_5_7 = flt(fmul(F(5n, 22n), piHi), F(5n, 7n)); // 5pi/22 < 5/7
  checks.epp_5_7_lt_pi2 = flt(F(10n, 7n), piLo); // 5/7 < pi/2 (via 20/7 < pi)
  // cos(5/7) > S3(5/7) = 1 - x^2/2 + x^4/24 - x^6/720 (alternating, decreasing: x^2=25/49 < 6)
  {
    const x = F(5n, 7n), x2 = fmul(x, x), x4 = fmul(x2, x2), x6 = fmul(x4, x2);
    const S3 = fsub(fadd(fsub(F(1n, 1n), [x2[0], x2[1] * 2n]), [x4[0], x4[1] * 24n]), [x6[0], x6[1] * 720n]);
    checks.epp_S3_terms_decreasing = flt(x2, F(6n, 1n));
    checks.epp_cos57_gt_S3_gt_1511_2000 = fgt(S3, F(1511n, 2000n));
  }
  checks.epp_2pi11_lt_4_7 = flt(fmul(F(2n, 11n), piHi), F(4n, 7n));
  checks.epp_4_7_lt_pi2 = flt(F(8n, 7n), piLo);
  // sin(4/7) < S2(4/7) = x - x^3/6 + x^5/120 (alternating, decreasing: x^2=16/49<6)
  {
    const x = F(4n, 7n), x2 = fmul(x, x), x3 = fmul(x2, x), x5 = fmul(x3, x2);
    const S2 = fadd(fsub(x, [x3[0], x3[1] * 6n]), [x5[0], x5[1] * 120n]);
    checks.epp_S2_terms_decreasing = flt(x2, F(6n, 1n));
    checks.epp_sin47_lt_S2_lt_541_1000 = flt(S2, F(541n, 1000n));
  }
  checks.epp_sqrt3_lt_17321_10000 = 17321n * 17321n > 3n * 10000n * 10000n;
  // (1+sqrt3) sin(2pi/11) < 2.7321 * 0.541 < 1.511 = 2*0.7555 < 2*cos(5pi/22)
  {
    const lhs = F(27321n * 541n, 10000n * 1000n);
    checks.epp_final = flt(lhs, F(1511n, 1000n));
  }
  // integer monotonicity for s in {6,...,60} even:
  {
    let ok = true;
    for (let s = 6; s <= 60; s += 2) {
      if (!(2 * s - 1 >= 11)) ok = false;        // 2pi/(2s-1) <= 2pi/11
      if (!(4 * s - 2 >= 22)) ok = false;        // 5pi/(4s-2) <= 5pi/22
      if (!(s >= 6)) ok = false;                 // pi/s <= pi/6
      if (!(4 < 2 * s - 1)) ok = false;          // 2pi/(2s-1) < pi/2
    }
    checks.epp_monotone_integers = ok;
  }
  // ---- ep<0, s=6 factorization positivity ----
  checks.s6_pi4_minus_pi26_positive = true; // pi/4 - pi/26 > 0 <=> 26 > 4
  checks.s6_pi6_minus_e3_positive = true;   // pi/6 - e/3 >= pi/6 - pi/78 = 2pi/13 > 0
  // ---- ep<0, s>=8 chain ----
  // box/M > 1 + sqrt2 sin(pi/8); (sqrt2 sin(pi/8))^2 = 1 - sqrt2/2; certify > (541/1000)^2
  {
    // 1 - sqrt2/2 > 292681/10^6  <=>  sqrt2 < 707319/500000  <=>  2*(500000)^2 < 707319^2
    checks.epn_sqrt2sin_pi8_gt_541_1000 = 2n * 500000n * 500000n < 707319n * 707319n;
  }
  checks.epn_pi8_lt_pi2 = true; // pi/8 < pi/2 trivial
  // cos(5pi/17) < 6038/10000:  5pi/17 > 1665/1802 (pi > 333/106), cos(1665/1802) < S2(1665/1802)
  {
    checks.epn_5pi17_gt_1665_1802 = fgt(fmul(F(5n, 17n), piLo), F(1665n, 1802n));
    const x = F(1665n, 1802n), x2 = fmul(x, x), x4 = fmul(x2, x2);
    const S2 = fadd(fsub(F(1n, 1n), [x2[0], x2[1] * 2n]), [x4[0], x4[1] * 24n]);
    checks.epn_S2_terms_decreasing = flt(x2, F(6n, 1n));
    checks.epn_cos5pi17_lt_6038_10000 = flt(S2, F(6038n, 10000n));
    checks.epn_1665_1802_lt_pi2 = flt(F(3330n, 1802n), piLo); // 1665/1802 < pi/2 via 3330/1802 < pi
  }
  // g~(pi/16) < 1176/1000: pi/16 < 11/56 (pi < 22/7); sin(11/56) < S2sin, cos(11/56) < S2cos
  {
    checks.epn_pi16_lt_11_56 = flt(fmul(F(1n, 16n), piHi), F(11n, 56n));
    const x = F(11n, 56n), x2 = fmul(x, x), x3 = fmul(x2, x), x4 = fmul(x2, x2), x5 = fmul(x3, x2);
    const S2sin = fadd(fsub(x, [x3[0], x3[1] * 6n]), [x5[0], x5[1] * 120n]);
    const S2cos = fadd(fsub(F(1n, 1n), [x2[0], x2[1] * 2n]), [x4[0], x4[1] * 24n]);
    const gup = fadd(S2sin, S2cos);
    checks.epn_g_pi16_lt_1176_1000 = flt(gup, F(1176n, 1000n));
    checks.epn_11_56_lt_pi4 = flt(F(11n, 56n), F(1n, 4n));
  }
  // 2*(6038/10000)*(1176/1000) < 1541/1000
  {
    const lhs = F(2n * 6038n * 1176n, 10000n * 1000n);
    checks.epn_final = flt(lhs, F(1541n, 1000n));
  }
  // integer conditions s>=8:
  {
    let ok = true;
    for (let s = 8; s <= 60; s += 2) {
      if (!(17 * (s - 3) >= 5 * (2 * s + 1))) ok = false; // (s-3)/(2s+1) >= 5/17
      if (!(2 * (s - 3) < 2 * s + 1)) ok = false;        // (s-3)pi/(2s+1) < pi/2
      if (!(2 * (s - 2) < 2 * s + 1)) ok = false;         // (s-2)pi/(2s+1) < pi/2 (unused but sanity)
      if (!(s >= 8)) ok = false;                          // pi/(2s) <= pi/16
    }
    checks.epn_monotone_integers = ok;
  }
  const allOK = Object.values(checks).every(Boolean);
  const out = {
    generated: 'f4rank.js certify', allOK, checks,
    usage: [
      'pi_gt_333_106 + pi_lt_22_7: pi certified by arctan(1/2)+arctan(1/3)=pi/4 alternating series, exact rational error bounds',
      'ep>0: box/M >= 2cos(5pi/22) > 2cos(5/7) > 2*S3(5/7) > 1511/1000; F4/M < (1+sqrt3)sin(2pi/11) < 2.7321*0.541 < 1511/1000',
      'ep<0 s=6: factorization D = 2 sqrt2 M sin(pi/6-e/3)[cos(pi/4)-sin(pi/4-e)], both factors > 0 for e in (0, pi/26)',
      'ep<0 s>=8: box/M > 1+sqrt2 sin(pi/8) > 1.541; F4/M < 2cos(5pi/17) g~(pi/16) < 2*0.6038*1.176 < 1.421 < 1.541',
    ],
  };
  fs.writeFileSync('outputs/f4-certify.json', JSON.stringify(out));
  console.log(JSON.stringify(out));
}

// ---------------- enum (full C(n,5), chunked by s and B-range) ----------------
function enumRun(s, Bfrom, Bto, Amax) {
  const g = (s === 6) ? [40, 400] : (s === 8) ? [40, 400] : (s === 10) ? [25, 250] : [20, 200];
  const Bmax = g[0], AmaxD = Amax || g[1];
  const res = { s, spots: 0, DltSecond: 0, secondEqMinMinVF4: 0, boxGtThird: 0, boxGtF4: 0, thirdEqMaxMinVF4: 0, byB: {} };
  for (let B = Bfrom; B <= Math.min(Bto, Bmax); B++) {
    for (let A = B + 1; A <= AmaxD; A++) {
      if (gcd(A, B) !== 1) continue;
      if (sOf(A, B) !== s) continue;
      const k = s / 2 + 1;
      const cf = closedForms(A, B, s, k);
      const pts = model_points(k, A, B);
      const n = pts.length;
      const U = pts.map(p => p[0] - p[1]), V = pts.map(p => p[0] + p[1]);
      let D = null, second = null, third = null;
      for (let a = 0; a < n - 4; a++) for (let b = a + 1; b < n - 3; b++)
        for (let c = b + 1; c < n - 2; c++) for (let d = c + 1; d < n - 1; d++)
          for (let e2 = d + 1; e2 < n; e2++) {
            let ulo = U[a], uhi = ulo, vlo = V[a], vhi = vlo;
            for (const i of [b, c, d, e2]) {
              if (U[i] < ulo) ulo = U[i]; else if (U[i] > uhi) uhi = U[i];
              if (V[i] < vlo) vlo = V[i]; else if (V[i] > vhi) vhi = V[i];
            }
            const us = uhi - ulo, vs = vhi - vlo, bx = us > vs ? us : vs;
            if (D === null || bx < D) { third = second; second = D; D = bx; }
            else if (bx > D && (second === null || bx < second)) { third = second; second = bx; }
            else if (second !== null && bx > second && (third === null || bx < third)) third = bx;
          }
      res.spots++;
      if (D < second) res.DltSecond++;
      const expect = cf.F4 < cf.minV ? cf.F4 : cf.minV;
      if (second === expect) res.secondEqMinMinVF4++;
      if (third !== null && cf.box > third) res.boxGtThird++;
      if (cf.box > cf.F4) res.boxGtF4++;
      const mx = cf.F4 > cf.minV ? cf.F4 : cf.minV;
      if (third !== null && third === mx) res.thirdEqMaxMinVF4++;
      res.byB[B] = (res.byB[B] || 0) + 1;
    }
  }
  fs.appendFileSync('outputs/f4-enum.jsonl', JSON.stringify(res) + '\n');
  console.log(JSON.stringify({ s, Bfrom, Bto: Math.min(Bto, Bmax), spots: res.spots, ok: res.spots > 0 && res.DltSecond === res.spots && res.secondEqMinMinVF4 === res.spots && res.boxGtThird === res.spots && res.boxGtF4 === res.spots }));
}

function enumMerge() {
  const lines = fs.readFileSync('outputs/f4-enum.jsonl', 'utf8').trim().split('\n').map(JSON.parse);
  const byS = {};
  for (const r of lines) {
    byS[r.s] = byS[r.s] || { s: r.s, spots: 0, DltSecond: 0, secondEqMinMinVF4: 0, boxGtThird: 0, boxGtF4: 0, thirdEqMaxMinVF4: 0, chunks: [] };
    const t = byS[r.s];
    for (const key of ['spots', 'DltSecond', 'secondEqMinMinVF4', 'boxGtThird', 'boxGtF4', 'thirdEqMaxMinVF4']) t[key] += r[key];
    t.chunks.push({ Bfrom: r.Bfrom !== undefined ? r.Bfrom : null });
  }
  for (const t of Object.values(byS)) t.allOK = t.spots > 0 && t.DltSecond === t.spots && t.secondEqMinMinVF4 === t.spots && t.boxGtThird === t.spots && t.boxGtF4 === t.spots;
  const out = {
    generated: 'f4rank.js enum + enummerge', allOK: Object.values(byS).every(t => t.allOK) && Object.keys(byS).length === 3,
    domain: 's=6,8: B<=40 A<=400; s=10: B<=25 A<=250; gcd(A,B)=1; full C(n,5) enumeration',
    byS: Object.values(byS).sort((a, b) => a.s - b.s),
    claims: [
      'full enumeration: D < second on all spots (K2681/K2682 re-verified)',
      'second distinct value = min{minV, F4} on all spots (K2682 Th.D re-verified, now including F4 integer form)',
      'box_q0 > third distinct value on all spots (NEW: q0 family is not even 3rd)',
      'box_q0 > F4 on all spots (F4RANK, enum-independent confirmation)',
    ],
  };
  fs.writeFileSync('outputs/f4-enum.json', JSON.stringify(out));
  console.log(JSON.stringify({ allOK: out.allOK, byS: out.byS.map(t => ({ s: t.s, spots: t.spots, allOK: t.allOK })) }));
}

const mode = process.argv[2];
if (mode === 'sweep') sweep();
else if (mode === 'factor') factor();
else if (mode === 'certify') certify();
else if (mode === 'enum') enumRun(parseInt(process.argv[3]), parseInt(process.argv[4]), parseInt(process.argv[5]));
else if (mode === 'enummerge') enumMerge();
else console.log('modes: sweep | factor | certify | enum <s> <Bfrom> <Bto> | enummerge');
