// verify_q4_deficiency.js
// 3xm q=4 row-full deficiency program (9 stones, 3 per row, D = C(m,3)^3).
//
// Part A: exact ordered-pair sums for 220x220 atom pairs (summed over all 3 row pairs):
//   Case I  : same row pair, share exactly 1 point in each doubled row (union (3,3,0))
//   Case II : row pairs share one row, share exactly 1 point there   (union (3,2,2))
//   Case IIb: row pairs share one row, share both points there        (union (2,2,2))
//   m = 4..300, quasipolynomial extraction, exact c2 = lim delta2[220x220]*m^2.
// Part B: brute-force atom enumeration + exact delta1/delta2 (all pair types), m = 4..32.
//   Verifies the Case classification exactly (BigInt) against Part A and K1671 published values.
// Part C: delta1[220] closed form + Laurent expansion; lim delta1*m = 18.

'use strict';
const fs = require('fs');

// ---------- BigInt fractions ----------
function fr(n, d = 1n) { return [BigInt(n), BigInt(d)]; }
function frAdd(a, b) { return [a[0] * b[1] + b[0] * a[1], a[1] * b[1]]; }
function frSub(a, b) { return [a[0] * b[1] - b[0] * a[1], a[1] * b[1]]; }
function frMul(a, b) { return [a[0] * b[0], a[1] * b[1]]; }
function frNorm(a) {
  if (a[0] === 0n) return [0n, 1n];
  let x = a[0] < 0n ? -a[0] : a[0], y = a[1];
  while (y) { const t = y; y = x % y; x = t; }
  return [a[0] / x, a[1] / x];
}
function frEq(a, b) { const n = frNorm(a), m = frNorm(b); return n[0] === m[0] && n[1] === m[1]; }
function frStr(a) { const n = frNorm(a); return n[1] === 1n ? `${n[0]}` : `${n[0]}/${n[1]}`; }
function frNum(a) { const n = frNorm(a); return Number(n[0]) / Number(n[1]); }

function binom(n, k) {
  if (k < 0 || k > n) return 0n;
  let r = 1n;
  for (let i = 0n; i < BigInt(k); i++) r = r * (BigInt(n) - i) / (i + 1n);
  return r;
}

// ---------- Part A ----------
function pTable(m) {
  const S = 2 * m - 2;
  const P = new Int32Array(S + 1);
  for (let x = 0; x < m; x++) for (let y = x + 1; y < m; y++) P[x + y]++;
  return P;
}

function computeOrd(m) {
  const P = pTable(m);
  const S = 2 * m - 2;
  const pref = new Float64Array(S + 2);
  for (let i = 0; i <= S; i++) pref[i + 1] = pref[i] + P[i];
  let sumP2 = 0, sumP3 = 0;
  for (let s = 0; s <= S; s++) { sumP2 += P[s] * P[s]; sumP3 += P[s] * P[s] * P[s]; }
  const T22 = 3 * sumP2;
  const OrdIIb = 6 * sumP3; // sum over atoms A of 2*P(sigma_A), all row pairs
  const windowSum = (x1) => pref[Math.min(S, x1 + m - 1) + 1] - pref[x1];

  // per-row-pair sums (multiply by 3 at the end)
  let OrdI1 = 0, OrdII1 = 0;
  for (let s = 0; s <= S; s++) {
    const ps = P[s];
    if (ps === 0) continue;
    for (let x = Math.max(0, s - (m - 1)); 2 * x < s; x++) {
      const xp = s - x;
      for (let y = Math.max(0, s - (m - 1)); 2 * y < s; y++) {
        const yp = s - y;
        for (let xi = 0; xi < 2; xi++) {
          const x1 = xi === 0 ? x : xp;
          const other = s - x1;
          // Case II attach via row r: shared x1, B on (r,t)  (once per x1)
          OrdII1 += windowSum(x1) - P[2 * x1] - ps;
          for (let yi = 0; yi < 2; yi++) {
            const y1 = yi === 0 ? y : yp;
            // ---- Case I ----
            const lo = y1 > x1 ? y1 - x1 : 0;
            const hi = m - 1 - x1 + y1 < m - 1 ? m - 1 - x1 + y1 : m - 1;
            let cnt = hi - lo + 1;
            const e3 = 2 * y1 - x1;
            if (x1 >= lo && x1 <= hi) cnt--;
            if (other !== x1 && other >= lo && other <= hi) cnt--;
            if (e3 !== x1 && e3 !== other && e3 >= lo && e3 <= hi) cnt--;
            OrdI1 += cnt;
          }
        }
        // Case II attach via row s: shared y1, B on (s,t)  (once per y1, NOT per x1)
        for (let yi = 0; yi < 2; yi++) {
          const y1 = yi === 0 ? y : yp;
          OrdII1 += windowSum(y1) - P[2 * y1] - ps;
        }
      }
    }
  }
  const OrdI = 3 * OrdI1, OrdII = 3 * OrdII1;
  if (OrdI >= 2 ** 53 || OrdII >= 2 ** 53 || OrdIIb >= 2 ** 53) {
    throw new Error(`m=${m}: exceeds 2^53`);
  }
  return { m, T22, OrdI, OrdII, OrdIIb };
}

// ---------- polynomial fitting (exact rationals) ----------
function fitPoly(points, d) {
  const n = d + 1;
  if (points.length < n) return null;
  const pts = points.slice(0, n);
  const A = pts.map(p => Array.from({ length: n }, (_, j) => fr(BigInt(p.m) ** BigInt(j))));
  const b = pts.map(p => fr(BigInt(p.v)));
  for (let col = 0; col < n; col++) {
    let piv = -1;
    for (let r = col; r < n; r++) if (A[r][col][0] !== 0n) { piv = r; break; }
    if (piv < 0) return null;
    if (piv !== col) { [A[col], A[piv]] = [A[piv], A[col]]; [b[col], b[piv]] = [b[piv], b[col]]; }
    for (let r = 0; r < n; r++) {
      if (r === col) continue;
      if (A[r][col][0] === 0n) continue;
      const f = [A[r][col][0] * A[col][col][1], A[r][col][1] * A[col][col][0]];
      for (let c = col; c < n; c++) A[r][c] = frSub(A[r][c], frMul(f, A[col][c]));
      b[r] = frSub(b[r], frMul(f, b[col]));
    }
  }
  return b.map((v, i) => frNorm([v[0] * A[i][i][1], v[1] * A[i][i][0]]));
}
function evalPolyInt(coeffs, m) {
  let acc = fr(0n);
  for (let j = 0; j < coeffs.length; j++) acc = frAdd(acc, frMul(coeffs[j], fr(BigInt(m) ** BigInt(j))));
  const n = frNorm(acc);
  if (n[1] !== 1n) return null;
  return n[0];
}

// ---------- Part B ----------
function det4zero(pts) {
  // det[[x^2+y^2, x, y, 1]] over the 4 rows == 0  (concyclic or collinear)
  const M = pts.map(([x, y]) => [x * x + y * y, x, y]);
  const cof3 = (rows) => {
    const [[a1, b1, c1], [a2, b2, c2], [a3, b3, c3]] = rows;
    return a1 * (b2 * c3 - c2 * b3) - b1 * (a2 * c3 - c2 * a3) + c1 * (a2 * b3 - b2 * a3);
  };
  let det = 0n;
  for (let i = 0; i < 4; i++) {
    const rows = [];
    for (let j = 0; j < 4; j++) if (j !== i) rows.push(M[j]);
    const sign = (i + 3) % 2 === 0 ? 1n : -1n;
    det += sign * BigInt(cof3(rows));
  }
  return det === 0n;
}

function enumerateAtoms(m) {
  const atoms = [];
  for (let r = 0; r < 3; r++) for (let s = r + 1; s < 3; s++) {
    const bySum = new Map();
    for (let a = 0; a < m; a++) for (let b = a + 1; b < m; b++) {
      const k = a + b;
      if (!bySum.has(k)) bySum.set(k, []);
      bySum.get(k).push([a, b]);
    }
    for (const ps of bySum.values()) {
      for (const [a, b] of ps) for (const [c, d] of ps) {
        atoms.push({
          shape: 220, rp: r * 4 + s, sum: a + b, rows: [r, s],
          pts: [r * 4096 + a, r * 4096 + b, s * 4096 + c, s * 4096 + d],
          u: [0, 0, 0],
        });
      }
    }
  }
  const n220 = atoms.length;
  for (let R = 0; R < 3; R++) {
    const others = [0, 1, 2].filter(x => x !== R);
    const [S, T] = others;
    for (let p = 0; p < m; p++) for (let q = p + 1; q < m; q++) {
      for (let x = 0; x < m; x++) for (let y = 0; y < m; y++) {
        if (det4zero([[p, R], [q, R], [x, S], [y, T]])) {
          atoms.push({
            shape: 211, rp: R, sum: p + q, rows: [R],
            pts: [R * 4096 + p, R * 4096 + q, S * 4096 + x, T * 4096 + y],
            u: [0, 0, 0],
          });
        }
      }
    }
  }
  for (const at of atoms) {
    at.pts.sort((a, b) => a - b);
    for (const p of at.pts) at.u[(p / 4096) | 0]++;
  }
  return { atoms, n220 };
}

function bruteForce(m) {
  const { atoms, n220 } = enumerateAtoms(m);
  const N = atoms.length;
  const C3 = binom(m, 3);
  const D = C3 * C3 * C3;
  const pRow = []; for (let u = 0; u <= 4; u++) pRow[u] = binom(m - u, 3 - u);
  const probArr = new Array(64).fill(0n);
  for (let u0 = 0; u0 <= 3; u0++) for (let u1 = 0; u1 <= 3; u1++) for (let u2 = 0; u2 <= 3; u2++) {
    probArr[u0 * 16 + u1 * 4 + u2] = pRow[u0] * pRow[u1] * pRow[u2];
  }
  let d1_220 = 0n, d1_211 = 0n;
  for (const at of atoms) {
    const pn = probArr[at.u[0] * 16 + at.u[1] * 4 + at.u[2]];
    if (at.shape === 220) d1_220 += pn; else d1_211 += pn;
  }
  // typeIdx: 0=I 1=II 2=IIb 3=220x220-other-P>0 (audit) 4=220x211 5=211x211
  //          6=220x220 t=0 (P must be 0) 7=220x220 t>=3 (must not exist)
  const typeU = new Map();
  const tU = new Map();
  const typeCnt = [0, 0, 0, 0, 0, 0, 0, 0];
  const sh = [0, 0, 0];
  for (let i = 0; i < N; i++) {
    const A = atoms[i];
    const pa = A.pts, ua = A.u;
    for (let j = i + 1; j < N; j++) {
      const B = atoms[j];
      const pb = B.pts, ub = B.u;
      let x = 0, y = 0, shared = 0;
      sh[0] = 0; sh[1] = 0; sh[2] = 0;
      while (x < 4 && y < 4) {
        if (pa[x] === pb[y]) { sh[(pa[x] / 4096) | 0]++; shared++; x++; y++; }
        else if (pa[x] < pb[y]) x++; else y++;
      }
      const u0 = ua[0] + ub[0] - sh[0], u1 = ua[1] + ub[1] - sh[1], u2 = ua[2] + ub[2] - sh[2];
      const uKey = u0 * 16 + u1 * 4 + u2;
      const pn = (u0 <= 3 && u1 <= 3 && u2 <= 3) ? probArr[uKey] : 0n;
      const both220 = A.shape === 220 && B.shape === 220;
      if (both220) {
        if (shared === 0) { typeCnt[6]++; if (pn !== 0n) typeCnt[3]++; continue; }
        if (shared >= 3) { typeCnt[7]++; if (pn !== 0n) typeCnt[3]++; continue; }
        if (pn === 0n) continue;
        let typeIdx;
        if (A.rp === B.rp) {
          const [r, s] = A.rows;
          typeIdx = (sh[r] === 1 && sh[s] === 1) ? 0 : 3;
        } else {
          const cr = A.rows.find(r => B.rows.includes(r));
          typeIdx = sh[cr] === 1 ? 1 : sh[cr] === 2 ? 2 : 3;
        }
        typeCnt[typeIdx]++;
        const k = typeIdx * 64 + uKey;
        typeU.set(k, (typeU.get(k) || 0) + 1);
        const tk = Math.min(shared, 4) * 64 + uKey;
        tU.set(tk, (tU.get(tk) || 0) + 1);
      } else if (pn !== 0n) {
        const typeIdx = (A.shape === 211 && B.shape === 211) ? 5 : 4;
        typeCnt[typeIdx]++;
        const k = typeIdx * 64 + uKey;
        typeU.set(k, (typeU.get(k) || 0) + 1);
        const tk = Math.min(shared, 4) * 64 + uKey;
        tU.set(tk, (tU.get(tk) || 0) + 1);
      }
    }
  }
  let d2num = 0n;
  const typeNum = [0n, 0n, 0n, 0n, 0n, 0n, 0n, 0n];
  for (const [k, c] of typeU) {
    const t = (k / 64) | 0, uk = k % 64;
    const pn = probArr[uk] * BigInt(c);
    d2num += pn;
    typeNum[t] += pn;
  }
  const tNum = [0n, 0n, 0n, 0n, 0n];
  for (const [k, c] of tU) {
    const t = (k / 64) | 0, uk = k % 64;
    tNum[t] += probArr[uk] * BigInt(c);
  }
  return {
    m, atoms: N, n220, n211: N - n220, D, C3,
    d1_220: frNorm([d1_220, D]), d1_211: frNorm([d1_211, D]),
    d1: frNorm([d1_220 + d1_211, D]), d2: frNorm([d2num, D]),
    typeCnt, typeNum, tNum,
  };
}

// ---------- main ----------
function main() {
  const t0 = Date.now();
  const outA = { script: 'verify_q4_deficiency.js', model: '3xm q=4 row-full (3 stones/row), D=C(m,3)^3' };

  // ===== Part A =====
  const ordTable = [];
  for (let m = 4; m <= 300; m++) ordTable.push(computeOrd(m));
  let t22ok = true;
  for (const e of ordTable) {
    const expect = e.m % 2 ? e.m ** 3 / 2 - 3 * e.m ** 2 / 4 + e.m - 0.75 : e.m ** 3 / 2 - 3 * e.m ** 2 / 4 + e.m;
    if (expect !== e.T22) t22ok = false;
  }
  outA.checks = { T22_quasipoly_matches_K2054: t22ok };

  // Quasipolynomial extraction: find (period, per-residue-class polynomial) verifying
  // on ALL computed m. Tries periods 2,4,6,8,12; degrees 1..10 per class.
  function fitQP(name, maxDeg) {
    for (const period of [2, 4, 6, 8, 12]) {
      const classes = [];
      let ok = true;
      for (let r = 0; r < period; r++) {
        const pts = ordTable.filter(e => e.m % period === r).map(e => ({ m: e.m, v: e[name] }));
        if (pts.length < maxDeg + 3) { ok = false; break; }
        let found = null;
        for (let d = 1; d <= maxDeg; d++) {
          const c = fitPoly(pts, d);
          if (!c) continue;
          let allOK = true;
          for (const p of pts) if (evalPolyInt(c, p.m) !== BigInt(p.v)) { allOK = false; break; }
          if (allOK) { found = { deg: d, coeffs: c }; break; }
        }
        if (!found) { ok = false; break; }
        classes.push(found);
      }
      if (ok) return { period, classes };
    }
    return null;
  }
  const fits = {
    OrdI: fitQP('OrdI', 10),
    OrdII: fitQP('OrdII', 10),
    OrdIIb: fitQP('OrdIIb', 10),
  };
  const leadOf = (f) => { const c = f.coeffs; return frNorm(c[c.length - 1]); };
  const qplead = (q) => {
    const leads = q.classes.map(leadOf);
    const agree = leads.every(l => frEq(l, leads[0]));
    return { agree, lead: leads[0] };
  };
  const qI = qplead(fits.OrdI), qII = qplead(fits.OrdII), qIIb = qplead(fits.OrdIIb);
  outA.checks.fits_found = !!(fits.OrdI && fits.OrdII && fits.OrdIIb);
  outA.checks.lead_parity_agree = qI.agree && qII.agree && qIIb.agree;
  const c2 = frNorm(frAdd(frAdd(frMul(fr(18n), qI.lead), frMul(fr(108n), qII.lead)), frMul(fr(108n), qIIb.lead)));
  outA.constants = {
    a_I: frStr(qI.lead), a_II: frStr(qII.lead), a_IIb: frStr(qIIb.lead),
    c2_220x220: frStr(c2), c2_decimal: frNum(c2),
    periods: { OrdI: fits.OrdI.period, OrdII: fits.OrdII.period, OrdIIb: fits.OrdIIb.period },
    degrees: { OrdI: fits.OrdI.classes[0].deg, OrdII: fits.OrdII.classes[0].deg, OrdIIb: fits.OrdIIb.classes[0].deg },
  };
  const qpOut = (q) => ({ period: q.period, classes: q.classes.map(cl => ({ deg: cl.deg, coeffs: cl.coeffs.map(frStr) })) });
  outA.fits = { OrdI: qpOut(fits.OrdI), OrdII: qpOut(fits.OrdII), OrdIIb: qpOut(fits.OrdIIb) };

  const spot = {};
  for (const m of [10, 20, 30, 50, 100, 200, 300]) {
    const e = ordTable[m - 4];
    const C = binom(m, 3);
    const num = BigInt(e.OrdI) * C + BigInt(e.OrdII) * BigInt((m - 2) * (m - 2)) + BigInt(e.OrdIIb) * BigInt((m - 2) ** 3);
    const d2v = frNorm([num, 2n * C * C * C]);
    spot[m] = { OrdI: e.OrdI, OrdII: e.OrdII, OrdIIb: e.OrdIIb, d2_220: frStr(d2v), d2_220_x_m2: frNum(frMul(d2v, fr(BigInt(m * m)))) };
  }
  outA.spot = spot;

  // ===== Part C =====
  function polyMul(p, q) {
    const r = Array(p.length + q.length - 1).fill(null).map(() => fr(0n));
    for (let i = 0; i < p.length; i++) for (let j = 0; j < q.length; j++) r[i + j] = frAdd(r[i + j], frMul(p[i], q[j]));
    return r;
  }
  const m2 = [fr(-2n), fr(1n)];
  const T22poly = { 0: [fr(0n), fr(1n), fr(-3n, 4n), fr(1n, 2n)], 1: [fr(-3n, 4n), fr(1n), fr(-3n, 4n), fr(1n, 2n)] };
  let t22v = true;
  for (const e of ordTable) {
    const c = T22poly[e.m % 2];
    let acc = fr(0n);
    for (let j = 0; j < c.length; j++) acc = frAdd(acc, frMul(c[j], fr(BigInt(e.m) ** BigInt(j))));
    const nacc = frNorm(acc);
    if (nacc[1] !== 1n || nacc[0] !== BigInt(e.T22)) t22v = false;
  }
  outA.checks.T22poly_verified = t22v;
  const N1 = polyMul(T22poly[0], polyMul(m2, m2));
  const L1 = {};
  for (let k = 0; k < N1.length; k++) {
    if (N1[k][0] === 0n) continue;
    for (let ja = 0; ja <= 10; ja++) for (let jb = 0; jb <= 10; jb++) {
      const t = 6 - k + ja + jb;
      if (t < 1 || t > 10) continue;
      const aa = BigInt(ja + 1);
      const bb = BigInt(jb + 1) * (2n ** BigInt(jb));
      L1[t] = frAdd(L1[t] || fr(0n), frMul(frMul(N1[k], fr(aa)), fr(bb)));
    }
  }
  outA.laurent_delta1_220 = {};
  for (const t of Object.keys(L1).map(Number).sort((a, b) => a - b)) outA.laurent_delta1_220[t] = frStr(frNorm(frMul(fr(36n), L1[t])));
  const trend = {};
  for (const m of [10, 20, 26, 50, 100, 200]) {
    const C = binom(m, 3);
    const T22 = ordTable[m - 4].T22;
    const d1_220 = frNorm([BigInt(T22) * BigInt((m - 2) * (m - 2)), C * C]);
    trend[m] = { d1_220_x_m: frNum(frMul(d1_220, fr(BigInt(m)))) };
  }
  outA.trend = trend;

  // ===== Part B =====
  // K1671 published values (research/experiments/three-row-q4-deficiency-asymptotics-20261204/output/deficiency3_m7_23.json)
  // [atoms, delta1, delta2, d2_ov[0..3], delta(null for m=21..23)]
  const k1671 = {
    7: [250, 5.737609329446064, 18.26192419825073, [0.49900874635568515, 5.3955685131195334, 8.169096209912537, 4.198250728862973], 0.9985072886297376],
    8: [358, 4.619100765306122, 11.869590470116618, [0.3070790816326531, 3.5542661260932946, 5.425337099125365, 2.582908163265306], 0.9944424198250729],
    9: [503, 3.935185185185185, 8.55048894557823, [0.21889172335600907, 2.603706065759637, 3.9223356009070294, 1.8055555555555556], 0.9870559332845049],
    10: [687, 3.445333333333333, 6.563666666666666, [0.1648148148148148, 2.0070925925925924, 3.0050925925925926, 1.3866666666666667], 0.9765833333333334],
    11: [898, 3.0103681443524417, 5.0374635612321566, [0.12151465063831758, 1.5515131480090159, 2.309589782118708, 1.0548459804658152], 0.960788713582102],
    12: [1146, 2.6606404958677685, 3.9391162659654397, [0.09127911344853494, 1.2274427122464313, 1.8146093163035313, 0.8057851239669421], 0.9420612321562735],
    13: [1427, 2.362994993172908, 3.111682628828944, [0.06892851634608299, 0.9812963394832265, 1.4401559978483056, 0.621301775147929], 0.9190459156961186],
    14: [1759, 2.1337485120844617, 2.529109566318237, [0.05435320622722631, 0.8073947245846775, 1.1736324447198738, 0.4937291907464592], 0.8961565997099146],
    15: [2134, 1.9382857142857144, 2.079715976331361, [0.04333596701571584, 0.6725394793589456, 0.968738489140373, 0.39510204081632655], 0.8715276039019548],
    16: [2562, 1.7764453125, 1.7462472895408163, [0.03524091198979592, 0.5692251275510204, 0.81365625, 0.328125], 0.846466153425656],
    17: [3039, 1.635635049867698, 1.4777326576175454, [0.028908030989212293, 0.48649079928251576, 0.6892700170466111, 0.2730638102992062], 0.8211548506513332],
    18: [3579, 1.5182622068435216, 1.2689333464787298, [0.024235823272799076, 0.42171035861961087, 0.5923066566592035, 0.2306805074971165], 0.7972319413936759],
    19: [4182, 1.4174077853914564, 1.1020490229429964, [0.02063708828442457, 0.36957776229593975, 0.5145264987464587, 0.1973076736161734], 0.7741358452470986],
    20: [4850, 1.328871191135734, 0.9673094838897799, [0.017727681391845263, 0.3264049545609175, 0.4511546872721971, 0.17202216066481996], 0.7514495553287651],
    21: [5575, 1.2475218658892129, 0.8514337320207069, [0.015214362436704005, 0.28936120914531227, 0.3970039330334429, 0.14985422740524781], null],
    22: [6383, 1.1785369294224075, 0.7593073228003233, [0.013312893043876346, 0.25927457598903036, 0.35332314421958544, 0.13339670954783114], null],
    23: [7254, 1.1144003526677975, 0.6782148170149799, [0.011634726242600193, 0.23293213335772375, 0.31517277016177647, 0.11847518725287952], null],
  };
  const outB = { brute: [], checks: { classification_exact_all: true, pair_counts_ok: true, k1671_atoms_all: true, k1671_d1_maxdiff: 0, k1671_d2_maxdiff: 0, k1671_tsplit_maxdiff: 0, bonf_all: true } };
  for (let m = 4; m <= 32; m++) {
    const bf = bruteForce(m);
    const e = ordTable[m - 4];
    const C = binom(m, 3);
    const numA = BigInt(e.OrdI) * C + BigInt(e.OrdII) * BigInt((m - 2) * (m - 2)) + BigInt(e.OrdIIb) * BigInt((m - 2) ** 3);
    const numB = bf.typeNum[0] + bf.typeNum[1] + bf.typeNum[2];
    const match = 2n * numB === numA;
    const cntOK = e.OrdI === 2 * bf.typeCnt[0] && e.OrdII === 2 * bf.typeCnt[1] && e.OrdIIb === 2 * bf.typeCnt[2];
    if (!match || !cntOK || bf.typeCnt[3] !== 0) outB.checks.classification_exact_all = false;
    if (!cntOK) outB.checks.pair_counts_ok = false;
    const rec = {
      m, atoms: bf.atoms, n220: bf.n220, n211: bf.n211,
      d1: frStr(bf.d1), d2: frStr(bf.d2),
      d1_dec: frNum(bf.d1), d2_dec: frNum(bf.d2),
      d1_220: frStr(bf.d1_220), d1_211: frStr(bf.d1_211),
      d1_211_x_m: frNum(frMul(bf.d1_211, fr(BigInt(m)))),
      d2_220: frStr(frNorm([numB, bf.D])),
      d2_220_x_m2: frNum(frMul(frNorm([numB, bf.D]), fr(BigInt(m * m)))),
      cross_220x211: frStr(frNorm([bf.typeNum[4], bf.D])),
      cross_211x211: frStr(frNorm([bf.typeNum[5], bf.D])),
      cross_x_m2: frNum(frMul(frNorm([bf.typeNum[4] + bf.typeNum[5], bf.D]), fr(BigInt(m * m)))),
      cross_x_m3: frNum(frMul(frNorm([bf.typeNum[4] + bf.typeNum[5], bf.D]), fr(BigInt(m * m * m)))),
      caseNum: [frStr(frNorm([bf.typeNum[0], bf.D])), frStr(frNorm([bf.typeNum[1], bf.D])), frStr(frNorm([bf.typeNum[2], bf.D]))],
      typeCnt: bf.typeCnt, tNum: bf.tNum.map(x => frStr(frNorm([x, bf.D]))),
      match_220: String(match), pair_counts_ok: String(cntOK),
    };
    if (k1671[m]) {
      const [at, d1p, d2p, ovp, del] = k1671[m];
      if (at !== bf.atoms) outB.checks.k1671_atoms_all = false;
      outB.checks.k1671_d1_maxdiff = Math.max(outB.checks.k1671_d1_maxdiff, Math.abs(d1p - frNum(bf.d1)));
      outB.checks.k1671_d2_maxdiff = Math.max(outB.checks.k1671_d2_maxdiff, Math.abs(d2p - frNum(bf.d2)));
      let tmax = 0;
      for (let t = 0; t < 4; t++) tmax = Math.max(tmax, Math.abs(ovp[t] - frNum(frNorm([bf.tNum[t], bf.D]))));
      outB.checks.k1671_tsplit_maxdiff = Math.max(outB.checks.k1671_tsplit_maxdiff, tmax);
      if (del !== null) {
        const d1n = frNum(bf.d1), d2n = frNum(bf.d2);
        const okBonf = (d1n - d2n <= del + 1e-9) && (del <= d1n + 1e-9);
        if (!okBonf) outB.checks.bonf_all = false;
        rec.bonf = { delta_pub: del, bonf_lower: d1n - d2n, ok: String(okBonf) };
      }
    }
    outB.brute.push(rec);
    console.log(`m=${m} atoms=${bf.atoms} (220=${bf.n220}/211=${bf.n211}) d1=${frNum(bf.d1).toFixed(6)} d2=${frNum(bf.d2).toFixed(6)} d2_220=${frNum(frNorm([numB, bf.D])).toFixed(6)} cross=${frNum(frNorm([bf.typeNum[4] + bf.typeNum[5], bf.D])).toFixed(3)} match=${match}/${cntOK} audit=[${bf.typeCnt}]`);
  }

  outA.elapsed_ms = Date.now() - t0;
  outB.elapsed_ms = outA.elapsed_ms;
  fs.writeFileSync(__dirname + '/../output/q4_deficiency_constants.json', JSON.stringify(outA));
  fs.writeFileSync(__dirname + '/../output/q4_deficiency_brute.json', JSON.stringify(outB));
  console.log('---- SUMMARY ----');
  console.log('checks:', JSON.stringify({ ...outA.checks, ...outB.checks }));
  console.log('constants:', JSON.stringify(outA.constants));
  console.log('spot:', JSON.stringify(outA.spot));
  console.log('laurent d1:', JSON.stringify(outA.laurent_delta1_220));
  console.log('elapsed', outA.elapsed_ms, 'ms');
}
main();
