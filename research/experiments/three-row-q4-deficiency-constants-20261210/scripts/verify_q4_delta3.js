// verify_q4_delta3.js
// 3xm q=4 row-full model (9 stones, D = C(m,3)^3): EXACT third-order IE term
//   delta3 = sum_{A<B<C} P(A u B u C) = sum_cfg C(n_cfg,3)/D.
// Method: enumerate atoms (chord-aligned 220 + det4=0 direct 211, same as
//   verify_q4_deficiency.js); for each unordered pair with P(A u B) > 0, scan all
//   third atoms C with per-row union count <= 3 (bitmask popcount), aggregate
//   counts by union profile u' = (u0,u1,u2) and by composition (#220 in triple).
//   Each valid triple is counted exactly 3 times (once per pair) because any
//   pair inside a valid triple has P > 0 (union monotone), so divide by 3.
//   delta3 = sum_u W[u] * prod_r C(m-u_r, 3-u_r) / (3D)  (BigInt exact).
// Checks:
//   - naive full triple enumeration (m <= 8) must match exactly.
//   - depth-3 Bonferroni vs K1671 published exact delta (m=7..20):
//     S3 = d1-d2+d3 >= delta (tolerance 1e-9), residual r = S3-delta in [0, d4].
//   - delta3 <= (124/3)*delta2 (config-level bound, n <= C(9,4)=126).
// Output: exact d3 per m, d3*m^3 trend, per-profile and per-composition splits.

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
function frStr(a) { const n = frNorm(a); return n[1] === 1n ? `${n[0]}` : `${n[0]}/${n[1]}`; }
function frNum(a) { const n = frNorm(a); return Number(n[0]) / Number(n[1]); }
function binom(n, k) {
  if (k < 0 || k > n) return 0n;
  let r = 1n;
  for (let i = 0n; i < BigInt(k); i++) r = r * (BigInt(n) - i) / (i + 1n);
  return r;
}

// ---------- geometry (same as verify_q4_deficiency.js) ----------
function det4zero(pts) {
  // pts: [[x,row],...]; cocircular or collinear test via 4x4 determinant == 0
  const [[x1, y1], [x2, y2], [x3, y3], [x4, y4]] = pts;
  const a = [x1 * x1 + y1 * y1, x1, y1, 1], b = [x2 * x2 + y2 * y2, x2, y2, 1],
    c = [x3 * x3 + y3 * y3, x3, y3, 1], d = [x4 * x4 + y4 * y4, x4, y4, 1];
  const det = (r, s, t, u) =>
    r[0] * (s[1] * (t[2] * u[3] - t[3] * u[2]) - s[2] * (t[1] * u[3] - t[3] * u[1]) + s[3] * (t[1] * u[2] - t[2] * u[1]))
    - r[1] * (s[0] * (t[2] * u[3] - t[3] * u[2]) - s[2] * (t[0] * u[3] - t[3] * u[0]) + s[3] * (t[0] * u[2] - t[2] * u[0]))
    + r[2] * (s[0] * (t[1] * u[3] - t[3] * u[1]) - s[1] * (t[0] * u[3] - t[3] * u[0]) + s[3] * (t[0] * u[1] - t[1] * u[0]))
    - r[3] * (s[0] * (t[1] * u[2] - t[2] * u[1]) - s[1] * (t[0] * u[2] - t[2] * u[0]) + s[2] * (t[0] * u[1] - t[1] * u[0]));
  if (det(a, b, c, d) !== 0) return false;
  // exclude collinear (3 points on a row line already excluded by row-full? no:
  // 2+1+1 shape has at most 2 per row, so collinear-4 impossible; but two points
  // in the same row plus the circle test: det==0 with 2 same-row points means
  // cocircular (degenerate circle through 2 row points = fine) — keep as atom.
  return true;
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
        atoms.push({ shape: 220, pts: [r * 4096 + a, r * 4096 + b, s * 4096 + c, s * 4096 + d] });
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
          atoms.push({ shape: 211, pts: [R * 4096 + p, R * 4096 + q, S * 4096 + x, T * 4096 + y] });
        }
      }
    }
  }
  for (const at of atoms) at.pts.sort((a, b) => a - b);
  return { atoms, n220 };
}

// ---------- popcount ----------
const PC8 = new Uint8Array(256);
for (let i = 1; i < 256; i++) PC8[i] = PC8[i >> 1] + (i & 1);
function pc32(x) { return PC8[x & 255] + PC8[(x >>> 8) & 255] + PC8[(x >>> 16) & 255] + PC8[(x >>> 24) & 255]; }

// ---------- exact delta1/delta2/delta3 ----------
function exactAll(m) {
  const { atoms, n220 } = enumerateAtoms(m);
  const N = atoms.length;
  const C3 = binom(m, 3);
  const D = C3 * C3 * C3;
  // per-atom row masks and profiles
  const mk = new Int32Array(N * 3);
  const prof = new Uint8Array(N * 3); // c0,c1,c2
  for (let i = 0; i < N; i++) {
    for (const p of atoms[i].pts) {
      const r = (p / 4096) | 0;
      mk[i * 3 + r] |= 1 << (p % 4096);
    }
    prof[i * 3] = pc32(mk[i * 3]); prof[i * 3 + 1] = pc32(mk[i * 3 + 1]); prof[i * 3 + 2] = pc32(mk[i * 3 + 2]);
  }
  const prob = new Array(64).fill(0n);
  for (let u0 = 0; u0 <= 3; u0++) for (let u1 = 0; u1 <= 3; u1++) for (let u2 = 0; u2 <= 3; u2++)
    prob[u0 * 16 + u1 * 4 + u2] = binom(m - u0, 3 - u0) * binom(m - u1, 3 - u1) * binom(m - u2, 3 - u2);
  // delta1
  let d1num = 0n, d1_220 = 0n;
  for (let i = 0; i < N; i++) {
    const pn = prob[prof[i * 3] * 16 + prof[i * 3 + 1] * 4 + prof[i * 3 + 2]];
    d1num += pn;
    if (atoms[i].shape === 220) d1_220 += pn;
  }
  // delta2 (by union profile) + collect P>0 pairs
  const W2 = new Array(64).fill(0n);
  const pairs = []; // [i, j, U0, U1, U2, uU key, s220]
  for (let i = 0; i < N; i++) {
    for (let j = i + 1; j < N; j++) {
      const U0 = mk[i * 3] | mk[j * 3], U1 = mk[i * 3 + 1] | mk[j * 3 + 1], U2 = mk[i * 3 + 2] | mk[j * 3 + 2];
      const v0 = pc32(U0), v1 = pc32(U1), v2 = pc32(U2);
      if (v0 > 3 || v1 > 3 || v2 > 3) continue;
      W2[v0 * 16 + v1 * 4 + v2] += 1n;
      pairs.push([i, j, U0, U1, U2, v0 * 16 + v1 * 4 + v2, (atoms[i].shape === 220 ? 1 : 0) + (atoms[j].shape === 220 ? 1 : 0)]);
    }
  }
  let d2num = 0n;
  for (let k = 0; k < 64; k++) d2num += W2[k] * prob[k];
  // delta3: for each P>0 pair, scan C
  const W3 = new Array(256).fill(0n); // uKey*4 + comp(#220 in triple)
  for (const [i, j, U0, U1, U2, , s220] of pairs) {
    const u0 = pc32(U0), u1 = pc32(U1), u2 = pc32(U2);
    for (let k = 0; k < N; k++) {
      if (k === i || k === j) continue;
      const c0 = prof[k * 3], c1 = prof[k * 3 + 1], c2 = prof[k * 3 + 2];
      const w0 = u0 + c0 - pc32(mk[k * 3] & U0);
      if (w0 > 3) continue;
      const w1 = u1 + c1 - pc32(mk[k * 3 + 1] & U1);
      if (w1 > 3) continue;
      const w2 = u2 + c2 - pc32(mk[k * 3 + 2] & U2);
      if (w2 > 3) continue;
      W3[(w0 * 16 + w1 * 4 + w2) * 4 + (s220 + (atoms[k].shape === 220 ? 1 : 0))]++;
    }
  }
  let d3num = 0n;
  const compNum = [0n, 0n, 0n, 0n]; // d3 numerator by #220 atoms in the triple
  const perProfile = [];
  for (let key = 0; key < 64; key++) {
    let tot = 0n;
    for (let c = 0; c < 4; c++) tot += W3[key * 4 + c];
    if (tot === 0n) continue;
    const contrib = tot * prob[key];
    d3num += contrib;
    for (let c = 0; c < 4; c++) compNum[c] += W3[key * 4 + c] * prob[key];
    const u0 = (key / 16) | 0, u1 = ((key / 4) | 0) % 4, u2 = key % 4;
    perProfile.push({ u: [u0, u1, u2], triples: (tot / 3n).toString(), d3_num: contrib.toString() });
  }
  return {
    m, atoms: N, n220, D,
    d1: frNorm([d1num, D]), d1_220: frNorm([d1_220, D]),
    d2: frNorm([d2num, D]), d3: frNorm([d3num, 3n * D]),
    pairsP: pairs.length, perProfile, compNum,
  };
}

// ---------- naive triple check (m small) ----------
function naiveDelta3(m) {
  const { atoms } = enumerateAtoms(m);
  const N = atoms.length;
  const C3 = binom(m, 3);
  const D = C3 * C3 * C3;
  const prob = new Array(64).fill(0n);
  for (let u0 = 0; u0 <= 3; u0++) for (let u1 = 0; u1 <= 3; u1++) for (let u2 = 0; u2 <= 3; u2++)
    prob[u0 * 16 + u1 * 4 + u2] = binom(m - u0, 3 - u0) * binom(m - u1, 3 - u1) * binom(m - u2, 3 - u2);
  const masks = atoms.map(a => {
    const msk = [0, 0, 0];
    for (const p of a.pts) msk[(p / 4096) | 0] |= 1 << (p % 4096);
    return msk;
  });
  let num = 0n;
  for (let i = 0; i < N; i++) for (let j = i + 1; j < N; j++) for (let k = j + 1; k < N; k++) {
    const U0 = masks[i][0] | masks[j][0] | masks[k][0];
    const U1 = masks[i][1] | masks[j][1] | masks[k][1];
    const U2 = masks[i][2] | masks[j][2] | masks[k][2];
    if (pc32(U0) > 3 || pc32(U1) > 3 || pc32(U2) > 3) continue;
    num += prob[pc32(U0) * 16 + pc32(U1) * 4 + pc32(U2)];
  }
  return frNorm([num, D]);
}

// ---------- main ----------
function main() {
  const t0 = Date.now();
  const MMAX = parseInt(process.env.MMAX || '12', 10);
  // K1671 published exact delta (deficiency) for m=7..20
  const k1671delta = {
    7: 0.9985072886297376, 8: 0.9944424198250729, 9: 0.9870559332845049, 10: 0.9765833333333334,
    11: 0.960788713582102, 12: 0.9420612321562735, 13: 0.9190459156961186, 14: 0.8961565997099146,
    15: 0.8715276039019548, 16: 0.846466153425656, 17: 0.8211548506513332, 18: 0.7972319413936759,
    19: 0.7741358452856367, 20: 0.7514495553287651,
  };
  const out = { script: 'verify_q4_delta3.js', model: '3xm q=4 row-full, D=C(m,3)^3', mmax: MMAX, rows: [], checks: { naive_match_all: true, bonf3_all: true, config_bound_all: true } };
  for (let m = 4; m <= MMAX; m++) {
    const e = exactAll(m);
    // naive check for m <= 8
    let naiveOK = true;
    if (m <= 8) {
      const nv = naiveDelta3(m);
      naiveOK = frStr(nv) === frStr(e.d3);
      if (!naiveOK) out.checks.naive_match_all = false;
    }
    // depth-3 Bonferroni vs K1671
    let bonf = null;
    if (k1671delta[m] !== undefined) {
      const d1n = frNum(e.d1), d2n = frNum(e.d2), d3n = frNum(e.d3);
      const S3 = d1n - d2n + d3n;
      const r = S3 - k1671delta[m];
      const ok = r >= -1e-9;
      if (!ok) out.checks.bonf3_all = false;
      bonf = { delta_pub: k1671delta[m], S3, resid: r, ok: String(ok) };
    }
    // config-level bound d3 <= (124/3) d2
    const bound = frNum(frMul(fr(124n, 3n), e.d2));
    const okBound = frNum(e.d3) <= bound + 1e-12;
    if (!okBound) out.checks.config_bound_all = false;
    const rec = {
      m, atoms: e.atoms, n220: e.n220,
      d1: frStr(e.d1), d2: frStr(e.d2), d3: frStr(e.d3),
      d1_dec: +frNum(e.d1).toFixed(9), d2_dec: +frNum(e.d2).toFixed(9), d3_dec: +frNum(e.d3).toFixed(9),
      d3_x_m3: +(frNum(e.d3) * m ** 3).toFixed(3),
      d3_comp: e.compNum.map(x => frStr(frNorm([x, 3n * e.D]))),
      pairsP: e.pairsP, naive_match: m <= 8 ? String(naiveOK) : 'skipped',
      bound_ok: String(okBound), bonf,
    };
    out.rows.push(rec);
    if (m === 8 || m === 12 || m === 18) out['perProfile_m' + m] = e.perProfile;
    console.log(`m=${m} atoms=${e.atoms} d1=${frNum(e.d1).toFixed(6)} d2=${frNum(e.d2).toFixed(6)} d3=${frNum(e.d3).toFixed(6)} d3*m^3=${(frNum(e.d3) * m ** 3).toFixed(1)} pairsP=${e.pairsP} naive=${rec.naive_match} bonf3=${bonf ? bonf.resid.toFixed(6) : 'n/a'}`);
  }
  out.elapsed_ms = Date.now() - t0;
  fs.writeFileSync(__dirname + '/../output/q4_delta3_exact.json', JSON.stringify(out));
  console.log('checks:', JSON.stringify(out.checks));
  console.log('elapsed', out.elapsed_ms, 'ms');
}
main();
