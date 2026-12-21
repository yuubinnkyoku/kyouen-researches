// density_analysis2.js: f' family (Type M + Type O) class densities + analytic constants
// Model (K2071): f'(m) = sum_M n_M(s)(m-s) + sum_O 2 n_O(s)(m-s)
//   Type M classes <-> signed sets {K,W}: K^2+W^2=2u^2-8, K!=W, K+W!=0, u>=1
//     bijective to (x,y,u): x=(K+W)/2, y=|K-W|/2, y>=1, x!=0; x-sign pairing:
//     N_M(X) = 2 * #{(x,y,u): x>=1, y>=1, x^2+y^2+4=u^2, s_M=(x+y+u)/2 <= X}
//       (s_M = (max(K,W,u)+max(-K,-W,u))/2 = (x+y+u)/2 EXACTLY:
//        max(K,W)=x+y always (y>=1); u<=x+y iff xy>=2; u>|y-x| always;
//        xy<=2 solutions ((1,2),(2,1),u=3) also satisfy s=(x+y+u)/2)
//     y odd : de=y^2+4 (d<e odd), x=(e-d)/2, u=(e+d)/2, s_M=(e+y)/2
//       window: y > sqrt(d^2-4), 2y <= -d+sqrt(8dX+d^2-16), y odd, y^2=-4 (mod d)
//     y=2z  : d'e'=z^2+1 (d'<e'), x=e'-d', u=e'+d', s_M=e'+z
//       window: z > sqrt(d'^2-1), 2z <= -d'+sqrt(4d'X+d'^2-4), z^2=-1 (mod d')
//   Type O solutions (D,u,q): D^2-u^2-8q^2=8, 2 classes/solution (+-D),
//     span = max(4q, 2q+b) where (a,b): ab=2(q^2+1), a<b  [derived: g=2q-b,
//     span = max(4q,g+u)-min(0,g) = max(4q,2q+b); verified vs published table]
//     N_O(X) = 2 * #{(q,a,b): q>=1, 1<=a<b, ab=2(q^2+1), max(4q,2q+b)<=X}
//     branch A (a=m odd): q^2=-1 (mod m), q > sqrt((m^2-2)/2),
//                         2q <= -m+sqrt(2mX+m^2-4), q <= floor(X/4)
//     branch B (a=2m)   : q^2=-1 (mod m), q > sqrt(2m^2-1),
//                         q <= -m+sqrt(mX+m^2-1), q <= floor(X/4)
// Analytic constants (same Euler products as K2073):
//   C_odd = 1/pi (odd moduli), C_all = 3/(2pi) (all moduli, t^2=-1)
//   window integrals (exact, by hand): J_Modd = J_Meven = ln 2
//     J_A = J_B = (5/8) ln 2
//   alpha_M = 2*(C_odd*J_Modd + C_all*J_Meven) = 5 ln2/pi      ~= 1.103186
//   alpha_O = 2*(C_odd*J_A    + C_all*J_B)    = 25 ln2/(8 pi)  ~= 0.689475
//   f'/m^2 -> alpha_M/2 + alpha_O = 45 ln2/(8 pi)              ~= 1.241147
// Modes:
//   node density_analysis2.js              -> ladder XS list
//   XS=1000000,... node density_analysis2.js
//   TABLE=300 node density_analysis2.js    -> span tables <= 300, concordance
//                                             vs published K2071 tables (<=99),
//                                             f'(m) series + convergence
'use strict';

function spfSieve(n) {
  const spf = new Int32Array(n + 1);
  for (let i = 2; i <= n; i++) {
    if (!spf[i]) { for (let j = i; j <= n; j += i) if (!spf[j]) spf[j] = i; }
  }
  return spf;
}
function powMod(b, e, m) { let r = 1; b %= m; while (e > 0) { if (e & 1) r = r * b % m; b = b * b % m; e >>= 1; } return r; }
function invMod(a, m) { let [old_r, r] = [a, m], [old_s, s] = [1, 0]; while (r) { const q = Math.floor(old_r / r); [old_r, r] = [r, old_r - q * r]; [old_s, s] = [s, old_s - q * s]; } return ((old_s % m) + m) % m; }
function sqrtModP(a, p) {
  a = ((a % p) + p) % p;
  if (a === 0) return [0];
  if (powMod(a, (p - 1) / 2, p) !== 1) return [];
  let q = p - 1, s = 0;
  while (q % 2 === 0) { q /= 2; s++; }
  let z = 2;
  while (powMod(z, (p - 1) / 2, p) !== p - 1) z++;
  let m = s, c = powMod(z, q, p), t = powMod(a, q, p), r = powMod(a, (q + 1) / 2, p);
  while (t !== 1) {
    let i = 0, t2 = t;
    while (t2 !== 1) { t2 = t2 * t2 % p; i++; }
    const b = powMod(c, 1 << (m - i - 1), p);
    m = i; c = b * b % p; t = t * c % p; r = r * b % p;
  }
  return r * r % p === a ? [r] : [];
}
function hensel(r, a, pk, p) {
  const fr = ((r * r - a) % (pk * p) + pk * p) % (pk * p);
  const inv2r = invMod((2 * r) % p, p);
  const j = ((p - ((fr / pk) * inv2r) % p) % p + p) % p;
  return (r + pk * j) % (pk * p);
}
function rootsModN(a, n, spf) { // ALL roots of t^2 = a mod n (n ODD); a = -1 or -4
  if (n === 1) return [0];
  const fac = [];
  let m = n;
  while (m > 1) { const p = spf[m]; let pk = 1; while (m % p === 0) { m /= p; pk *= p; } fac.push([p, pk]); }
  const per = [];
  for (const [p, pk] of fac) {
    if (p % 4 !== 1) return [];
    const r0 = sqrtModP(a, p);
    if (r0.length === 0) return [];
    let r = r0[0];
    let cur = p;
    while (cur < pk) { r = hensel(r, a, cur, p); cur *= p; }
    r %= pk;
    per.push(r === 0 ? [[0], pk] : [[r, pk - r], pk]);
  }
  let roots = [0];
  let mod = 1;
  for (const [rlist, pk] of per) {
    const nr = [];
    for (const c of roots) {
      for (const r of rlist) {
        const t = ((r - c) % pk + pk) % pk * invMod(mod % pk, pk) % pk;
        nr.push(c + t * mod);
      }
    }
    roots = nr;
    mod *= pk;
  }
  return roots;
}
function rootsNeg1(m, spf) { // ALL roots of t^2 = -1 mod m, ANY m >= 1
  if (m === 1) return [0];
  if (m % 4 === 0) return [];
  if (m % 2 === 0) {
    const m1 = m / 2; // m = 2*m1, m1 odd
    const r1 = rootsModN(-1, m1, spf);
    if (r1.length === 0) return [];
    return r1.map(r => (r % 2 === 1) ? r : r + m1); // odd lifts mod 2*m1
  }
  return rootsModN(-1, m, spf);
}
function isqrt(n) { // exact floor sqrt for n >= 0, n < 2^53
  if (n < 0) return -1;
  let r = Math.floor(Math.sqrt(n));
  while (r > 0 && r * r > n) r--;
  while ((r + 1) * (r + 1) <= n) r++;
  return r;
}

// ---- exact counters; also fill span histograms (up to SMAX) and heuristic sums ----
function countTypeM(X, spf, histM, wantHeuristic) {
  // returns {count (x>=1 half), H (heuristic for the x>=1 half)}
  let count = 0, H = 0;
  // odd y: modulus d odd, d < ~X
  for (let d = 1; d <= X; d += 2) {
    const rad = 8 * d * X + d * d - 16;
    if (rad < 0) break; // increasing in d
    const yMax = Math.floor((-d + isqrt(rad)) / 2);
    const yMin = d * d > 4 ? isqrt(d * d - 4) + 1 : 1;
    if (yMax < yMin) continue;
    if (d === 1) {
      let c = 0;
      for (let y = (yMin % 2 === 1 ? yMin : yMin + 1); y <= yMax; y += 2) {
        c++;
        const e = y * y + 4; // /1
        const sp = (e + y) / 2;
        if (histM && sp < histM.length) histM[sp]++;
      }
      count += c; H += (yMax - yMin + 1) / 2;
      continue;
    }
    const roots = rootsModN(-4, d, spf);
    if (roots.length === 0) continue;
    if (wantHeuristic) H += roots.length * (yMax - yMin + 1) / (2 * d);
    for (const r of roots) {
      let y = ((r % d) + d) % d; if (y === 0) y = d;
      if (y % 2 === 0) y += d;
      while (y < yMin) y += 2 * d;
      for (; y <= yMax; y += 2 * d) {
        count++;
        const e = (y * y + 4) / d;
        const sp = (e + y) / 2;
        if (histM && sp < histM.length) histM[sp]++;
      }
    }
  }
  const cOdd = count, Hodd = H;
  // even y = 2z: modulus dp (all), dp < ~X/2
  for (let dp = 1; dp <= Math.floor(X / 2) + 1; dp++) {
    const rad = 4 * dp * X + dp * dp - 4;
    if (rad < 0) break;
    const zMax = Math.floor((-dp + isqrt(rad)) / 2);
    const zMin = dp * dp > 1 ? isqrt(dp * dp - 1) + 1 : 1;
    if (zMax < zMin) continue;
    if (dp === 1) {
      for (let z = zMin; z <= zMax; z++) {
        count++;
        const ep = z * z + 1;
        const sp = ep + z;
        if (histM && sp < histM.length) histM[sp]++;
      }
      H += (zMax - zMin + 1);
      continue;
    }
    const roots = rootsNeg1(dp, spf);
    if (roots.length === 0) continue;
    if (wantHeuristic) H += roots.length * (zMax - zMin + 1) / dp;
    for (const r of roots) {
      let z = ((r % dp) + dp) % dp; if (z === 0) z = dp;
      while (z < zMin) z += dp;
      for (; z <= zMax; z += dp) {
        count++;
        const ep = (z * z + 1) / dp;
        const sp = ep + z;
        if (histM && sp < histM.length) histM[sp]++;
      }
    }
  }
  return { count, H, cOdd, Hodd, cEven: count - cOdd, Heven: H - Hodd };
}

function countTypeO(X, spf, histO, wantHeuristic) {
  // returns {pairs (a<b pairs count), H (heuristic for pairs)}
  let pairs = 0, H = 0;
  const Q4 = Math.floor(X / 4);
  // branch A: m odd, a = m
  let pairsA = 0, HA = 0;
  for (let m = 1; m <= X; m += 2) {
    const rad = 2 * m * X + m * m - 4;
    if (rad < 0) break;
    const qMax2 = Math.min(Q4, Math.floor((-m + isqrt(rad)) / 2));
    const qMin = m * m > 2 ? isqrt(Math.floor((m * m - 2) / 2)) + 1 : 1;
    // careful: q > sqrt((m^2-2)/2) <=> 2q^2 > m^2-2
    let qm = qMin;
    while (2 * qm * qm <= m * m - 2) qm++;
    if (qMax2 < qm) continue;
    if (m === 1) {
      for (let q = qm; q <= qMax2; q++) {
        pairsA++;
        const b = 2 * (q * q + 1);
        const sp = Math.max(4 * q, 2 * q + b);
        if (histO && sp < histO.length) histO[sp]++;
      }
      HA += (qMax2 - qm + 1);
      continue;
    }
    const roots = rootsNeg1(m, spf);
    if (roots.length === 0) continue;
    if (wantHeuristic) HA += roots.length * (qMax2 - qm + 1) / m;
    for (const r of roots) {
      let q = ((r % m) + m) % m; if (q === 0) q = m;
      while (q < qm) q += m;
      for (; q <= qMax2; q += m) {
        pairsA++;
        const b = 2 * (q * q + 1) / m;
        const sp = Math.max(4 * q, 2 * q + b);
        if (histO && sp < histO.length) histO[sp]++;
      }
    }
  }
  // branch B: a = 2m, m >= 1
  let pairsB = 0, HB = 0;
  for (let m = 1; m <= X; m++) {
    const rad = m * X + m * m - 1;
    if (rad < 0) break;
    const qMax = Math.min(Q4, -m + isqrt(rad));
    let qm = isqrt(2 * m * m - 1) + 1;
    while (qm * qm <= 2 * m * m - 1) qm++;
    if (qMax < qm) continue;
    if (m === 1) {
      for (let q = qm; q <= qMax; q++) {
        pairsB++;
        const b = q * q + 1;
        const sp = Math.max(4 * q, 2 * q + b);
        if (histO && sp < histO.length) histO[sp]++;
      }
      HB += (qMax - qm + 1);
      continue;
    }
    const roots = rootsNeg1(m, spf);
    if (roots.length === 0) continue;
    if (wantHeuristic) HB += roots.length * (qMax - qm + 1) / m;
    for (const r of roots) {
      let q = ((r % m) + m) % m; if (q === 0) q = m;
      while (q < qm) q += m;
      for (; q <= qMax; q += m) {
        pairsB++;
        const b = (q * q + 1) / m;
        const sp = Math.max(4 * q, 2 * q + b);
        if (histO && sp < histO.length) histO[sp]++;
      }
    }
  }
  pairs = pairsA + pairsB; H = HA + HB;
  return { pairs, H, pairsA, HA, pairsB, HB };
}

// analytic constants
const LN2 = Math.log(2);
const C_ODD = 1 / Math.PI;
const C_ALL = 3 / (2 * Math.PI);
const ALPHA_M = 2 * (C_ODD + C_ALL) * LN2;          // 5 ln2 / pi
const ALPHA_O = 2 * (C_ODD + C_ALL) * (5 / 8) * LN2; // 25 ln2 / (8 pi)
const FPRIME_CONST = ALPHA_M / 2 + ALPHA_O;          // 45 ln2 / (8 pi)

const mode = process.env.TABLE ? 'table' : 'ladder';

if (mode === 'ladder') {
  const xs = (process.env.XS || '1000,20000,100000,1000000').split(',').map(Number);
  console.log('# density_analysis2.js: f\' family (Type M + Type O) exact densities');
  console.log(`# alpha_M = 5 ln2/pi = ${ALPHA_M.toFixed(7)}  alpha_O = 25 ln2/(8 pi) = ${ALPHA_O.toFixed(7)}`);
  console.log(`# f'/m^2 -> alpha_M/2 + alpha_O = 45 ln2/(8 pi) = ${FPRIME_CONST.toFixed(7)}`);
  for (const X of xs) {
    const t0 = Date.now();
    const spf = spfSieve(X + 2);
    const rM = countTypeM(X, spf, null, true);
    const rO = countTypeO(X, spf, null, true);
    const NM = 2 * rM.count, NO = 2 * rO.pairs;
    console.log(`X=${X}: N_M=${NM} N_M/X=${(NM / X).toFixed(6)} H_M/X=${(2 * rM.H / X).toFixed(6)} (odd ${rM.cOdd}/even ${rM.cEven}) | N_O=${NO} N_O/X=${(NO / X).toFixed(6)} H_O/X=${(2 * rO.H / X).toFixed(6)} (A ${rO.pairsA}/B ${rO.pairsB}) | f'c=${FPRIME_CONST.toFixed(6)} [${((Date.now() - t0) / 1000).toFixed(1)}s]`);
  }
} else {
  // TABLE mode: span tables + concordance + f' series
  const SMAX = parseInt(process.env.TABLE, 10);
  const t0 = Date.now();
  const spf = spfSieve(SMAX + 2);
  const histM = new Int32Array(SMAX + 2), histO = new Int32Array(SMAX + 2);
  const rM = countTypeM(SMAX, spf, histM, false);
  const rO = countTypeO(SMAX, spf, histO, false);
  console.log(`# TABLE mode SMAX=${SMAX}: N_M=${2 * rM.count} N_O=${2 * rO.pairs} [${((Date.now() - t0) / 1000).toFixed(1)}s]`);
  // concordance vs published K2071 tables (<=99)
  const pubM = { 3:4, 7:2, 8:4, 13:4, 17:4, 18:4, 21:4, 30:4, 31:4, 32:4, 41:2, 43:4, 46:4, 47:8, 50:4, 55:4, 57:4, 68:4, 72:4, 73:4, 75:4, 76:4, 83:4, 91:4, 93:4, 98:4, 99:4 };
  const pubO2 = { 6:4, 9:4, 12:4, 14:4, 16:4, 23:4, 25:4, 26:4, 32:4, 34:4, 36:4, 39:4, 42:8, 49:4, 52:4, 53:4, 59:4, 60:4, 62:4, 64:4, 68:4, 72:4, 81:4, 82:4, 83:4, 84:4, 86:8, 92:4, 94:8, 99:4 };
  let badM = 0, badO = 0;
  for (let s = 1; s <= 99; s++) {
    // histM = x>=1 half; classes = 2*histM (x-sign pairing, same span)
    if ((2 * (histM[s] || 0)) !== (pubM[s] || 0)) { badM++; console.log(`MISMATCH M span ${s}: mine=2x${histM[s]} pub=${pubM[s] || 0}`); }
    // histO = (a,b) pairs; solutions = 2*pairs (+-D); classes = 2*solutions = 4*pairs
    if ((4 * (histO[s] || 0)) !== (pubO2[s] || 0)) { badO++; console.log(`MISMATCH O span ${s}: mine=4x${histO[s]} pub=${pubO2[s] || 0}`); }
  }
  console.log(`concordance <=99: Type M ${badM === 0 ? 'PASS' : 'FAIL(' + badM + ')'} Type O(x2) ${badO === 0 ? 'PASS' : 'FAIL(' + badO + ')'}`);
  // f'(m) series and convergence
  const pubF = { 77:6656, 78:6836, 79:7016, 80:7196, 81:7376, 82:7560, 83:7748, 84:7944, 85:8144, 86:8344, 87:8552, 88:8760, 89:8968, 90:9176, 91:9384, 92:9596, 93:9812, 94:10032, 95:10260, 96:10488, 97:10716, 98:10944, 99:11176, 100:11416 };
  let badF = 0;
  const cM = new Float64Array(SMAX + 2), cO = new Float64Array(SMAX + 2);
  for (let s = 1; s <= SMAX; s++) { cM[s] = 2 * histM[s]; cO[s] = 4 * histO[s]; }
  function fprime(m) {
    let t = 0;
    for (let s = 1; s <= m - 1; s++) t += (cM[s] + cO[s]) * (m - s);
    return t;
  }
  for (let m = 77; m <= 100; m++) {
    const f = fprime(m);
    if (f !== pubF[m]) { badF++; console.log(`MISMATCH f'(${m}): mine=${f} pub=${pubF[m]}`); }
  }
  console.log(`f'(77..100) vs published K2071 table: ${badF === 0 ? 'ALL PASS' : 'FAIL(' + badF + ')'}`);
  // convergence series
  console.log('f\'/m^2 convergence (analytic limit 45 ln2/(8 pi) = ' + FPRIME_CONST.toFixed(7) + '):');
  const steps = [];
  for (const st of [100, 200, 500, 1000, 2000, 5000, 10000, 20000, 50000, 100000, 200000, 500000, 1000000]) {
    if (st <= SMAX - 1) steps.push(st);
  }
  if (steps[steps.length - 1] !== SMAX - 1) steps.push(SMAX - 1);
  for (const m of steps) {
    console.log(`  m=${m}: f'=${fprime(m)} f'/m^2=${(fprime(m) / (m * m)).toFixed(6)}`);
  }
  // span table dump <= 200
  const tM = [], tO = [];
  for (let s = 1; s <= Math.min(200, SMAX); s++) { if (histM[s]) tM.push(s + ':' + (2 * histM[s])); if (histO[s]) tO.push(s + ':' + (4 * histO[s])); }
  console.log('Type M span table (<=200): ' + tM.join(' '));
  console.log('Type O span table x2 (<=200): ' + tO.join(' '));
}
