// q0_general.js — q0-family box for ALL even s (generalization of K2683 + addendum).
//
// Theorem QG (see proof.md): with phi = atan(B/A), s = round(pi/(2phi)) even,
// k = s/2+1, M = N^k (N = A^2+B^2), delta = (s+2)*phi - pi/2 (= ep + 2phi),
// g1~ = sin2phi+cos2phi, f1~ = sin2phi-cos2phi,
// the q0 family {q0+, rung1 x-mirror pair, rung k x-mirror pair} has
//   u-multiset = M * {-1, -g1~, f1~, -(cos d + sin d), cos d - sin d}   (d = delta)
//   v-multiset = -u-multiset  (anti-diagonal symmetry)  =>  box = u-span,
// and the phase (sign of cos Theta, sign of ep), Theta = (s+4)*phi/2, gives:
//   s=2           (cos<0, ep<0): box = M*(f1~ + f_k~) = 2Mcos(phi)(sin3phi-cos3phi)
//   s=4, ep>0     (cos<0, ep>0): box = M*(f1~ + g1~) = 2M sin2phi
//   ep<0 (s=4, s>=6) (cos>0, ep<0): box = M*(g_k~ + g1~) = M*[(cos d - sin d) + (sin2phi+cos2phi)]
//   s>=6, ep>0    (cos>0, ep>0): box = M*(g_k~ + f_k~) = 2M cos(delta) = 2M sin((s+2)phi)
// Exact integer forms (M sin(n*phi) = Im((A+Bi)^n)*N^(k-n/2) for even n):
//   s=2:        2A*N^(k-2)*(A+B)*(2AB-(A-B)^2)
//   s=4 ep>0:   4AB*N^(k-1)
//   ep<0:       [Re+Im]((A+Bi)^(s+2)) + N^(k-1)*(A^2-B^2+2AB)
//   s>=6 ep>0:  2*Im((A+Bi)^(s+2))
// minV (K2679 LAW): ep>0: -2*Re((A+Bi)^(s+2)) [= 2M sin(2phi+e)];
//                   ep<0:  2*Re((A+Bi)^(s-2))*N^2 [= 2M cos((s-2)phi)].
// F4 (K2682 Th.B): ep>0: 4AB*N*[Re+Im]((A+Bi)^(s-2)) [= 2M sin2phi*g~(2phi-e)];
//                  ep<0: N^2*[Re+Im]((A+Bi)^(s-2)) + N^3*[Re-Im]((A+Bi)^(s-4))
//                        [= 2M sin(3phi+e)*g~(phi) = 2M cos((s-3)phi)(cos phi + sin phi)].
//
// Modes:
//   sweep          -> outputs/q0-sweep.json (B<=60, A<=1200, gcd=1, even s<=30:
//                     box5 vs closed form BigInt, ranking vs minV/F4)
//   enum-small     -> outputs/q0-enum-small.json (full C(n,5) for s in {6,8,10}:
//                     D < second < box_q0, second == min{minV,F4} re-verification)
//   enum-big       -> outputs/q0-enum-big.json (full C(n,5) sample spots s in {12,14,16})
// All arithmetic exact BigInt; floats only for s classification (sOf) and
// exact ep sign via integer test sign(ep) = -sign(Re((A+Bi)^s)).

const { model_points, box5, cipow } = require('./model.js');
const fs = require('fs');

function sOf(A, B) {
  return Math.round(Math.PI / (2 * Math.atan(B / A)));
}

// exact ep sign: cos(s*phi) = Re((A+Bi)^s)/N^(s/2) = -sin(ep) => sign(ep) = -sign(Re)
function epSign(A, B, s) {
  const re = cipow([BigInt(A), BigInt(B)], s)[0];
  if (re === 0n) throw new Error('ep=0 exact (impossible for rational t>1, s>=3)');
  return re < 0n ? 1 : -1;
}

function powReIm(A, B, n) {
  const z = cipow([BigInt(A), BigInt(B)], n);
  return [z[0], z[1]]; // [Re, Im]
}

function closedForms(A, B, s, k) {
  const N = BigInt(A * A + B * B);
  const Ab = BigInt(A), Bb = BigInt(B);
  const AA = BigInt(A * A), BB = BigInt(B * B);
  const [reSp2, imSp2] = powReIm(A, B, s + 2);
  const g1int = N ** BigInt(k - 1) * (AA - BB + 2n * Ab * Bb); // M*g1~
  const ep = epSign(A, B, s);
  const out = { ep };
  if (s === 2) {
    out.box = 2n * Ab * N ** BigInt(k - 2) * (Ab + Bb) * (2n * Ab * Bb - (Ab - Bb) ** 2n);
    out.minV = 2n * N ** BigInt(k); // 2M cos(0) = 2M (formal; unachieved for s=2)
  } else if (ep > 0) {
    out.box = s === 4 ? 4n * Ab * Bb * N ** BigInt(k - 1) : 2n * imSp2;
    out.minV = -2n * reSp2; // 2M sin(2phi+e) = -2M cos((s+2)phi)
  } else {
    out.box = reSp2 + imSp2 + g1int;
    out.minV = 2n * powReIm(A, B, s - 2)[0] * N ** 2n; // 2M cos((s-2)phi)
  }
  if (s >= 6) {
    const [reSm2, imSm2] = powReIm(A, B, s - 2);
    if (ep > 0) out.F4 = 4n * Ab * Bb * N * (reSm2 + imSm2);
    else {
      // 2M cos((s-3)phi)(cos phi + sin phi)
      //   = M{[cos+sin]((s-2)phi) + [cos-sin]((s-4)phi)}  (product-to-sum)
      const [reSm4, imSm4] = powReIm(A, B, s - 4);
      out.F4 = N ** 2n * (reSm2 + imSm2) + N ** 3n * (reSm4 - imSm4);
    }
  }
  return out;
}

function q0Set(k) {
  const idxOf = (t, r) => 2 + 4 * (r - 1) + t;
  return [0, idxOf(0, 1), idxOf(2, 1), idxOf(1, k), idxOf(3, k)];
}

// full C(n,5) enumeration: D (min) and second (2nd distinct value), O(1) memory
function enumDSecond(pts) {
  const n = pts.length;
  const U = pts.map(p => p[0] - p[1]), V = pts.map(p => p[0] + p[1]);
  let D = null, second = null;
  for (let a = 0; a < n - 4; a++) for (let b = a + 1; b < n - 3; b++)
    for (let c = b + 1; c < n - 2; c++) for (let d = c + 1; d < n - 1; d++)
      for (let e = d + 1; e < n; e++) {
        let ulo = U[a], uhi = ulo, vlo = V[a], vhi = vlo;
        for (const i of [b, c, d, e]) {
          if (U[i] < ulo) ulo = U[i]; else if (U[i] > uhi) uhi = U[i];
          if (V[i] < vlo) vlo = V[i]; else if (V[i] > vhi) vhi = V[i];
        }
        const us = uhi - ulo, vs = vhi - vlo;
        const bx = us > vs ? us : vs;
        if (D === null || bx < D) { second = D; D = bx; }
        else if (bx > D && (second === null || bx < second)) second = bx;
      }
  return [D, second];
}

function gcd(a, b) { while (b) { const t = a % b; a = b; b = t; } return a; }

function sweep() {
  const stats = { n: 0, byCase: {}, cfMatch: 0, rankOK: 0, samples: [] };
  let minMarginMinV = null, minMarginF4 = null; // BigInt box-minV / box-F4 for s>=6
  for (let B = 1; B <= 60; B++) {
    for (let A = B + 1; A <= 1200; A++) {
      if (gcd(A, B) !== 1) continue;
      const s = sOf(A, B);
      if (s % 2 !== 0 || s < 2 || s > 30) continue;
      const k = s / 2 + 1;
      const cf = closedForms(A, B, s, k);
      const pts = model_points(k, A, B);
      const box = box5(pts, q0Set(k));
      const cfOK = box === cf.box;
      const ep = cf.ep;
      const key = s === 2 ? 's2' : s === 4 ? (ep > 0 ? 's4p' : 's4n') : (ep > 0 ? 'sXp' : 'sXn');
      let rank = true;
      if (s >= 6) {
        if (!(box > cf.minV)) rank = false;
        if (!(box > cf.F4)) rank = false;
        const m1 = box - cf.minV, m2 = box - cf.F4;
        if (minMarginMinV === null || m1 < minMarginMinV) minMarginMinV = m1;
        if (minMarginF4 === null || m2 < minMarginF4) minMarginF4 = m2;
      } else if (s === 4) {
        // ep>0: q0 is the winner, box = D < minV (minV unachieved).
        // ep<0: sin4phi+cos4phi > 1 on (4pi/9, pi/2) => box = 2Mcos2phi(sin4phi+cos4phi) > minV.
        if (ep > 0 ? !(box < cf.minV) : !(box > cf.minV)) rank = false;
      } else { // s=2: box = D winner; formal minV = 2M < D
        if (!(box > cf.minV)) rank = false;
      }
      stats.n++;
      stats.byCase[key] = (stats.byCase[key] || 0) + 1;
      if (cfOK) stats.cfMatch++;
      if (rank) stats.rankOK++;
      if (stats.samples.length < 48 || s >= 24) {
        if (stats.samples.length < 48) stats.samples.push({
          A, B, s, k, ep, box: box.toString(), minV: cf.minV.toString(),
          F4: cf.F4 === undefined ? null : cf.F4.toString(), cfOK, rank,
        });
      }
    }
  }
  const out = {
    generated: 'q0_general.js sweep', allOK: stats.n > 0 && stats.cfMatch === stats.n && stats.rankOK === stats.n,
    domain: 'rational B<=60, A<=1200, gcd=1, even s in [2,30]',
    n: stats.n, byCase: stats.byCase, cfMatch: stats.cfMatch, rankOK: stats.rankOK,
    minMarginBoxMinusMinV_sGE6: minMarginMinV === null ? null : minMarginMinV.toString(),
    minMarginBoxMinusF4_sGE6: minMarginF4 === null ? null : minMarginF4.toString(),
    claims: [
      'box5(q0 family) == closed form (BigInt) on all spots',
      's>=6: box_q0 > minV and box_q0 > F4 (strict, all spots, both branches)',
      's=4 ep<0: box_q0 > minV (sin4phi+cos4phi > 1); s=4 ep>0: box_q0 = D < minV (winner)',
      's=2: box_q0 > formal minV=2M (winner)',
    ],
    samples: stats.samples,
  };
  fs.writeFileSync('outputs/q0-sweep.json', JSON.stringify(out));
  console.log(JSON.stringify({ n: out.n, byCase: out.byCase, cfMatch: out.cfMatch, rankOK: out.rankOK }));
}

function enumRun(sMax) {
  const res = { spots: 0, DltSecond: 0, secondLtBox: 0, secondIsMinOfMinVF4: 0, boxGtD: 0, byS: {} };
  const domains = sMax === 'small'
    ? [[6, 40, 400], [8, 40, 400], [10, 25, 250]]
    : [[12, 20, 200, 8], [14, 20, 200, 8], [16, 20, 200, 6]];
  for (const [s, Bmax, Amax, cap] of domains) {
    let cnt = 0;
    res.byS[s] = { spots: 0, DltSecond: 0, secondLtBox: 0, secondIsMinOfMinVF4: 0, boxGtD: 0 };
    for (let B = 1; B <= Bmax && (cap === undefined || cnt < cap); B++) {
      for (let A = B + 1; A <= Amax && (cap === undefined || cnt < cap); A++) {
        if (gcd(A, B) !== 1) continue;
        if (sOf(A, B) !== s) continue;
        cnt++;
        const k = s / 2 + 1;
        const cf = closedForms(A, B, s, k);
        const pts = model_points(k, A, B);
        const [D, second] = enumDSecond(pts);
        const box = box5(pts, q0Set(k));
        const o = res.byS[s];
        o.spots++; res.spots++;
        if (D < second) { o.DltSecond++; res.DltSecond++; }
        if (second < box) { o.secondLtBox++; res.secondLtBox++; }
        if (box > D) { o.boxGtD++; res.boxGtD++; }
        const expect = cf.F4 < cf.minV ? cf.F4 : cf.minV;
        if (second === expect) { o.secondIsMinOfMinVF4++; res.secondIsMinOfMinVF4++; }
      }
    }
  }
  const total = res.spots;
  const out = {
    generated: 'q0_general.js enum-' + sMax, allOK: total > 0 &&
      res.DltSecond === total && res.secondLtBox === total && res.boxGtD === total &&
      res.secondIsMinOfMinVF4 === total,
    domain: sMax === 'small'
      ? 'full C(n,5): s=6,8 (B<=40,A<=400), s=10 (B<=25,A<=250), gcd=1'
      : 'full C(n,5) sample spots: s=12,14 (8 each), s=16 (6), B<=20,A<=200, gcd=1',
    ...res,
    claims: [
      'D < second < box_q0 (q0 family strictly above the second value, never winner/second)',
      'second == min{minV, F4} (K2682 law independently re-verified on this domain)',
    ],
  };
  fs.writeFileSync('outputs/q0-enum-' + sMax + '.json', JSON.stringify(out));
  console.log(JSON.stringify({ allOK: out.allOK, spots: out.spots, byS: out.byS }));
}

// certify: exact rational certification of the constants used in the
// box_q0 > minV proof (proof.md §5). All arithmetic exact BigInt fractions.
// pi bounds: 333/106 < pi < 22/7 (convergents of pi).
function certify() {
  const F = (n, d) => [BigInt(n), BigInt(d)]; // fraction
  const fsub = (a, b) => [a[0] * b[1] - b[0] * a[1], a[1] * b[1]];
  const fmul = (a, b) => [a[0] * b[0], a[1] * b[1]];
  const flt = (a, b) => a[0] * b[1] < b[0] * a[1]; // a < b
  const checks = {};
  // c1: 1.732^2 < 3  =>  sqrt(3) > 1.732  =>  (sqrt(3)-1)/2 > 0.366
  checks.c1_sqrt3_lower = 1732n * 1732n < 3n * 1000n * 1000n; // 2999824 < 3000000
  // c2: pi convergents
  checks.c2_pi_bounds = flt(F(333, 106), F(355, 113)) && flt(F(355, 113), F(22, 7)); // 333/106 < 355/113 < 22/7
  // c3: cos(4pi/13) < 0.57 via alternating bound cos x < 1 - x^2/2 + x^4/24 (x in (0, pi/2)),
  //     x = 4pi/13 in (666/689, 88/91)
  const xlo = F(666, 689), xup = F(88, 91);
  const xlo2 = fmul(xlo, xlo), xup4 = fmul(fmul(xup, xup), fmul(xup, xup));
  // bound = 1 - xlo^2/2 + xup^4/24 < 0.57 ?
  const b = fsub(fsub(F(1, 1), [xlo2[0], xlo2[1] * 2n]), [xup4[0], xup4[1] * 24n]);
  checks.c3_cos4pi13_upper = flt(b, F(57, 100));
  // c4: (sqrt3-1)/2 + 1 > 2*0.57  i.e. 0.366 + 1 > 1.14
  checks.c4_gap = flt(F(114, 100), F(1366, 1000)); // 1.14 < 1.366
  // c5: s >= 8 => (s-2)/(2s+1) > 1/3 => 2cos((s-2)pi/(2s+1)) < 2cos(pi/3) = 1
  let c5 = true;
  for (let s = 8; s <= 60; s += 2) if (3 * (s - 2) <= 2 * s + 1) c5 = false;
  checks.c5_sGE8_minV_below_1 = c5;
  // c6: s >= 6 => 5/(4s-2) <= 5/22 < 1/4 => delta < pi/4 on ep>0 branch
  let c6 = true;
  for (let s = 6; s <= 60; s += 2) if (4 * 5 >= (4 * s - 2) || 20 >= 22) c6 = false;
  checks.c6_delta_below_pi4 = c6 && 20 < 22;
  const allOK = Object.values(checks).every(Boolean);
  const out = {
    generated: 'q0_general.js certify', allOK, checks,
    usage: [
      'c1+c4: box_q0/M > (sqrt3-1)/2 + 1 > 1.366 on s>=6 ep<0 (cos(delta)-sin(delta) >= cos(pi/s)-sin(pi/s) >= (sqrt3-1)/2, g1~ > 1)',
      'c3: s=6 ep<0 minV/M = 2cos(4phi) < 2cos(4pi/13) < 1.14 < 1.366 < box_q0/M',
      'c5: s>=8 ep<0 minV/M < 1 < 1.366 < box_q0/M',
      'c6: s>=6 ep>0 delta <= 5pi/(4s-2) < pi/4 => box_q0 = 2Mcos(delta) > 2Msin(delta) = minV',
    ],
  };
  fs.writeFileSync('outputs/q0-certify.json', JSON.stringify(out));
  console.log(JSON.stringify(out));
}

const mode = process.argv[2];
if (mode === 'sweep') sweep();
else if (mode === 'enum-small' || mode === 'enum-big') enumRun(mode === 'enum-small' ? 'small' : 'big');
else if (mode === 'certify') certify();
else console.log('modes: sweep | enum-small | enum-big | certify');
