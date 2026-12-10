// verify_q4_delta3_fast64.js
// 64-bit-mask port of verify_q4_delta3_fast.js (K2076 kit, delta3-order kit
// scripts/verify_q4_delta3_fast.js). The published fast.js builds per-row
// point masks with `1 << col` (JS 32-bit shift): for m >= 33 the last column
// col = m-1 = 32 aliases to bit 0 (`1 << 32 === 1`), silently corrupting
// masks, popcounts and the gather. This port keeps the algorithm, atom
// order, aggregation and output format byte-compatible for m <= 32 (where
// the hi word is always 0) and extends validity to m <= 64 via two 32-bit
// words per row mask.
// Additions vs published fast.js (output-compatible):
//   - CKPT path + CKPT_EVERY: periodic checkpoint {nextI,W2,W3,uHisto,
//     counter,pairsP,elapsed} after finished outer atoms; RESUME=1 reloads.
//   - PROGRESS=1: prints "PROG i/N elapsed_s" every PROG_EVERY atoms.
// Checks: identical to fast.js (naive m<=8, Bonferroni m=7..20, refd3
// m=4..18 six-decimal calibration, config bound). 11x11 empty-board
// outcome: UNKNOWN; verdicts not consumed.
'use strict';
const fs = require('fs');

// ---------- BigInt fractions ----------
function fr(n, d = 1n) { return [BigInt(n), BigInt(d)]; }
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

// ---------- geometry (identical to verify_q4_delta3_fast.js) ----------
function det4zero(pts) {
  const [[x1, y1], [x2, y2], [x3, y3], [x4, y4]] = pts;
  const a = [x1 * x1 + y1 * y1, x1, y1, 1], b = [x2 * x2 + y2 * y2, x2, y2, 1],
    c = [x3 * x3 + y3 * y3, x3, y3, 1], d = [x4 * x4 + y4 * y4, x4, y4, 1];
  const det = (r, s, t, u) =>
    r[0] * (s[1] * (t[2] * u[3] - t[3] * u[2]) - s[2] * (t[1] * u[3] - t[3] * u[1]) + s[3] * (t[1] * u[2] - t[2] * u[1]))
    - r[1] * (s[0] * (t[2] * u[3] - t[3] * u[2]) - s[2] * (t[0] * u[3] - t[3] * u[0]) + s[3] * (t[0] * u[2] - t[2] * u[0]))
    + r[2] * (s[0] * (t[1] * u[3] - t[3] * u[1]) - s[1] * (t[0] * u[3] - t[3] * u[0]) + s[3] * (t[0] * u[1] - t[1] * u[0]))
    - r[3] * (s[0] * (t[1] * u[2] - t[2] * u[1]) - s[1] * (t[0] * u[2] - t[2] * u[0]) + s[2] * (t[0] * u[1] - t[1] * u[0]));
  if (det(a, b, c, d) !== 0) return false;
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
function clz32(x) { return 31 - Math.clz32(x); }

// ---------- exact delta1/delta2/delta3 (fast gather, 64-bit masks) ----------
function exactAll(m, ckptPath) {
  const t0 = Date.now();
  const { atoms, n220 } = enumerateAtoms(m);
  const N = atoms.length;
  const C3 = binom(m, 3);
  const D = C3 * C3 * C3;
  // two-word masks: col < 32 -> lo bit col; col >= 32 -> hi bit (col-32)
  const mkLo = new Int32Array(N * 3);
  const mkHi = new Int32Array(N * 3);
  const prof = new Uint8Array(N * 3);
  const is220 = new Uint8Array(N);
  for (let i = 0; i < N; i++) {
    is220[i] = atoms[i].shape === 220 ? 1 : 0;
    for (const p of atoms[i].pts) {
      const r = (p / 4096) | 0;
      const col = p % 4096;
      if (col < 32) mkLo[i * 3 + r] |= 1 << col;
      else mkHi[i * 3 + r] |= 1 << (col - 32);
    }
    prof[i * 3] = pc32(mkLo[i * 3]) + pc32(mkHi[i * 3]);
    prof[i * 3 + 1] = pc32(mkLo[i * 3 + 1]) + pc32(mkHi[i * 3 + 1]);
    prof[i * 3 + 2] = pc32(mkLo[i * 3 + 2]) + pc32(mkHi[i * 3 + 2]);
  }
  // point index (CSR): point (r, x) -> atoms containing it
  const pdeg = new Int32Array(3 * m + 1);
  for (let i = 0; i < N; i++) for (const p of atoms[i].pts) pdeg[((p / 4096) | 0) * m + (p % 4096) + 1]++;
  for (let x = 1; x <= 3 * m; x++) pdeg[x] += pdeg[x - 1];
  const poff = pdeg;
  const pent = new Int32Array(4 * N);
  {
    const cur = poff.slice(0, 3 * m);
    for (let i = 0; i < N; i++) for (const p of atoms[i].pts) {
      const pi = ((p / 4096) | 0) * m + (p % 4096);
      pent[cur[pi]++] = i;
    }
  }
  const profLists = new Map();
  for (let i = 0; i < N; i++) {
    const k = prof[i * 3] * 16 + prof[i * 3 + 1] * 4 + prof[i * 3 + 2];
    if (!profLists.has(k)) profLists.set(k, []);
    profLists.get(k).push(i);
  }
  const prob = new Array(64).fill(0n);
  for (let u0 = 0; u0 <= 3; u0++) for (let u1 = 0; u1 <= 3; u1++) for (let u2 = 0; u2 <= 3; u2++)
    prob[u0 * 16 + u1 * 4 + u2] = binom(m - u0, 3 - u0) * binom(m - u1, 3 - u1) * binom(m - u2, 3 - u2);
  // delta1
  let d1num = 0n;
  for (let i = 0; i < N; i++) d1num += prob[prof[i * 3] * 16 + prof[i * 3 + 1] * 4 + prof[i * 3 + 2]];
  // pair scan with gather
  const W2 = new Float64Array(64);
  const W3 = new Float64Array(256);
  const uHisto = new Float64Array(10);
  const stamp = new Int32Array(N);
  let counter = 0;
  let pairsP = 0;
  // checkpoint / resume
  const CKPT_EVERY = parseInt(process.env.CKPT_EVERY || '256', 10);
  const PROG = parseInt(process.env.PROGRESS || '0', 10);
  const PROG_EVERY = parseInt(process.env.PROG_EVERY || '512', 10);
  let startI = 0, elapsedPre = 0;
  if (ckptPath && process.env.RESUME === '1' && fs.existsSync(ckptPath)) {
    try {
      const c = JSON.parse(fs.readFileSync(ckptPath, 'utf8'));
      if (c && c.m === m && Array.isArray(c.W2) && c.W2.length === 64) {
        for (let k = 0; k < 64; k++) W2[k] = c.W2[k];
        for (let k = 0; k < 256; k++) W3[k] = c.W3[k];
        for (let k = 0; k < 10; k++) uHisto[k] = c.uHisto[k];
        counter = c.counter; pairsP = c.pairsP; startI = c.nextI; elapsedPre = c.elapsed || 0;
        console.error('RESUMED m=' + m + ' from nextI=' + startI + ' (counter=' + counter + ', pairsP=' + pairsP + ')');
      }
    } catch (e) { console.error('CKPT LOAD FAIL: ' + e.message); }
  }
  for (let i = startI; i < N; i++) {
    const i0 = mkLo[i * 3], i1 = mkLo[i * 3 + 1], i2 = mkLo[i * 3 + 2];
    const i0h = mkHi[i * 3], i1h = mkHi[i * 3 + 1], i2h = mkHi[i * 3 + 2];
    const si = is220[i];
    for (let j = i + 1; j < N; j++) {
      const U0 = i0 | mkLo[j * 3], U1 = i1 | mkLo[j * 3 + 1], U2 = i2 | mkLo[j * 3 + 2];
      const v0 = pc32(U0) + pc32(i0h | mkHi[j * 3]); if (v0 > 3) continue;
      const v1 = pc32(U1) + pc32(i1h | mkHi[j * 3 + 1]); if (v1 > 3) continue;
      const v2 = pc32(U2) + pc32(i2h | mkHi[j * 3 + 2]); if (v2 > 3) continue;
      const U0h = i0h | mkHi[j * 3], U1h = i1h | mkHi[j * 3 + 1], U2h = i2h | mkHi[j * 3 + 2];
      pairsP++;
      const uKey = v0 * 16 + v1 * 4 + v2;
      W2[uKey]++;
      uHisto[v0 + v1 + v2]++;
      const s220 = si + is220[j];
      counter++;
      for (let r = 0; r < 3; r++) {
        const Ur = r === 0 ? U0 : (r === 1 ? U1 : U2);
        const Uh = r === 0 ? U0h : (r === 1 ? U1h : U2h);
        let bits = Ur;
        while (bits) {
          const low = bits & -bits;
          bits ^= low;
          const col = clz32(low);
          const base = r * m + col;
          for (let t = poff[base]; t < poff[base + 1]; t++) {
            const k = pent[t];
            if (stamp[k] === counter) continue;
            stamp[k] = counter;
            if (k === i || k === j) continue;
            const w0 = v0 + prof[k * 3] - pc32(mkLo[k * 3] & U0) - pc32(mkHi[k * 3] & U0h);
            if (w0 > 3) continue;
            const w1 = v1 + prof[k * 3 + 1] - pc32(mkLo[k * 3 + 1] & U1) - pc32(mkHi[k * 3 + 1] & U1h);
            if (w1 > 3) continue;
            const w2 = v2 + prof[k * 3 + 2] - pc32(mkLo[k * 3 + 2] & U2) - pc32(mkHi[k * 3 + 2] & U2h);
            if (w2 > 3) continue;
            W3[(w0 * 16 + w1 * 4 + w2) * 4 + (s220 + is220[k])]++;
          }
        }
        let bitsh = Uh;
        while (bitsh) {
          const low = bitsh & -bitsh;
          bitsh ^= low;
          const col = clz32(low) + 32;
          const base = r * m + col;
          for (let t = poff[base]; t < poff[base + 1]; t++) {
            const k = pent[t];
            if (stamp[k] === counter) continue;
            stamp[k] = counter;
            if (k === i || k === j) continue;
            const w0 = v0 + prof[k * 3] - pc32(mkLo[k * 3] & U0) - pc32(mkHi[k * 3] & U0h);
            if (w0 > 3) continue;
            const w1 = v1 + prof[k * 3 + 1] - pc32(mkLo[k * 3 + 1] & U1) - pc32(mkHi[k * 3 + 1] & U1h);
            if (w1 > 3) continue;
            const w2 = v2 + prof[k * 3 + 2] - pc32(mkLo[k * 3 + 2] & U2) - pc32(mkHi[k * 3 + 2] & U2h);
            if (w2 > 3) continue;
            W3[(w0 * 16 + w1 * 4 + w2) * 4 + (s220 + is220[k])]++;
          }
        }
      }
      // |U| = 5: zero-overlap candidates, profile forced to (3,3,3)-u
      if (v0 + v1 + v2 === 5) {
        const ckey = (3 - v0) * 16 + (3 - v1) * 4 + (3 - v2);
        const list = profLists.get(ckey);
        if (list) {
          for (let t = 0; t < list.length; t++) {
            const k = list[t];
            if (stamp[k] === counter) continue; // has a U point: already examined
            stamp[k] = counter;
            W3[(3 * 16 + 3 * 4 + 3) * 4 + (s220 + is220[k])]++;
          }
        }
      }
    }
    if (ckptPath && ((i + 1) % CKPT_EVERY === 0 || i === N - 1)) {
      const c = { m, nextI: i + 1, W2: Array.from(W2), W3: Array.from(W3), uHisto: Array.from(uHisto), counter, pairsP, elapsed: elapsedPre + (Date.now() - t0) };
      try { fs.writeFileSync(ckptPath, JSON.stringify(c)); } catch (e) { /* best effort */ }
    }
    if (PROG && ((i + 1) % PROG_EVERY === 0)) {
      console.error('PROG ' + (i + 1) + '/' + N + ' elapsed=' + Math.round((elapsedPre + Date.now() - t0) / 1000) + 's pairs=' + pairsP);
    }
  }
  let d2num = 0n;
  for (let k = 0; k < 64; k++) d2num += BigInt(W2[k]) * prob[k];
  let d3num = 0n;
  const compNum = [0n, 0n, 0n, 0n];
  const perProfile = [];
  for (let key = 0; key < 64; key++) {
    let tot = 0n;
    for (let c = 0; c < 4; c++) tot += BigInt(W3[key * 4 + c]);
    if (tot === 0n) continue;
    const contrib = tot * prob[key];
    d3num += contrib;
    for (let c = 0; c < 4; c++) compNum[c] += BigInt(W3[key * 4 + c]) * prob[key];
    const u0 = (key / 16) | 0, u1 = ((key / 4) | 0) % 4, u2 = key % 4;
    perProfile.push({ u: [u0, u1, u2], triples: (tot / 3n).toString(), comp: [0, 1, 2, 3].map(c => (BigInt(W3[key * 4 + c]) / 3n).toString()) });
  }
  return {
    m, atoms: N, n220, D, pairsP,
    d1: frNorm([d1num, D]), d2: frNorm([d2num, D]), d3: frNorm([d3num, 3n * D]),
    perProfile, compNum, uHisto, elapsed: elapsedPre + (Date.now() - t0),
  };
}

// ---------- naive triple enumeration (m small): full check incl. profiles ----------
function naiveAll(m) {
  const { atoms } = enumerateAtoms(m);
  const N = atoms.length;
  const C3 = binom(m, 3);
  const D = C3 * C3 * C3;
  const prob = new Array(64).fill(0n);
  for (let u0 = 0; u0 <= 3; u0++) for (let u1 = 0; u1 <= 3; u1++) for (let u2 = 0; u2 <= 3; u2++)
    prob[u0 * 16 + u1 * 4 + u2] = binom(m - u0, 3 - u0) * binom(m - u1, 3 - u1) * binom(m - u2, 3 - u2);
  const masks = atoms.map(a => {
    const mLo = [0, 0, 0], mHi = [0, 0, 0];
    for (const p of a.pts) {
      const r = (p / 4096) | 0, col = p % 4096;
      if (col < 32) mLo[r] |= 1 << col; else mHi[r] |= 1 << (col - 32);
    }
    return [mLo, mHi];
  });
  const is220 = atoms.map(a => a.shape === 220 ? 1 : 0);
  let num = 0n;
  const W3n = new Float64Array(256);
  for (let i = 0; i < N; i++) for (let j = i + 1; j < N; j++) for (let k = j + 1; k < N; k++) {
    const U0 = masks[i][0][0] | masks[j][0][0] | masks[k][0][0];
    const U1 = masks[i][0][1] | masks[j][0][1] | masks[k][0][1];
    const U2 = masks[i][0][2] | masks[j][0][2] | masks[k][0][2];
    const w0 = pc32(U0) + pc32(masks[i][1][0] | masks[j][1][0] | masks[k][1][0]); if (w0 > 3) continue;
    const w1 = pc32(U1) + pc32(masks[i][1][1] | masks[j][1][1] | masks[k][1][1]); if (w1 > 3) continue;
    const w2 = pc32(U2) + pc32(masks[i][1][2] | masks[j][1][2] | masks[k][1][2]); if (w2 > 3) continue;
    const key = w0 * 16 + w1 * 4 + w2;
    num += prob[key];
    W3n[key * 4 + (is220[i] + is220[j] + is220[k])]++;
  }
  const perProfile = [];
  for (let key = 0; key < 64; key++) {
    let tot = 0n;
    for (let c = 0; c < 4; c++) tot += BigInt(W3n[key * 4 + c]);
    if (tot === 0n) continue;
    const u0 = (key / 16) | 0, u1 = ((key / 4) | 0) % 4, u2 = key % 4;
    perProfile.push({ u: [u0, u1, u2], triples: tot.toString(), comp: [0, 1, 2, 3].map(c => BigInt(W3n[key * 4 + c]).toString()) });
  }
  return { d3: frNorm([num, D]), perProfile };
}

// ---------- main ----------
function main() {
  const MMIN = parseInt(process.env.MMIN || '4', 10);
  const MMAX = parseInt(process.env.MMAX || '12', 10);
  const k1671delta = {
    7: 0.9985072886297376, 8: 0.9944424198250729, 9: 0.9870559332845049, 10: 0.9765833333333334,
    11: 0.960788713582102, 12: 0.9420612321562735, 13: 0.9190459156961186, 14: 0.8961565997099146,
    15: 0.8715276039019548, 16: 0.846466153425656, 17: 0.8211548506513332, 18: 0.7972319413936759,
    19: 0.7741358452856367, 20: 0.7514495553287651,
  };
  const refd3 = {
    4: 514.9375, 5: 212.927, 6: 93.8455, 7: 46.772408, 8: 25.509714, 9: 15.75263,
    10: 10.82798, 11: 7.504631, 12: 5.328229, 13: 3.846313, 14: 2.869026, 15: 2.176182,
    16: 1.712084, 17: 1.360324, 18: 1.099683,
  };
  const out = { script: 'verify_q4_delta3_fast64.js', model: '3xm q=4 row-full, D=C(m,3)^3', mmin: MMIN, mmax: MMAX, rows: [], checks: { naive_match_all: true, naive_profile_match_all: true, bonf3_all: true, ref_match_all: true, config_bound_all: true } };
  for (let m = MMIN; m <= MMAX; m++) {
    const ckptPath = process.env.CKPT ? (process.env.CKPT + '/delta3_m' + m + '.ckpt.json') : null;
    const e = exactAll(m, ckptPath);
    let naiveOK = true, naiveProfOK = true;
    if (m <= 8) {
      const nv = naiveAll(m);
      naiveOK = frStr(nv.d3) === frStr(e.d3);
      const a = JSON.stringify(nv.perProfile), b = JSON.stringify(e.perProfile);
      naiveProfOK = a === b;
      if (!naiveOK) out.checks.naive_match_all = false;
      if (!naiveProfOK) out.checks.naive_profile_match_all = false;
    }
    let bonf = null;
    if (k1671delta[m] !== undefined) {
      const S3 = frNum(e.d1) - frNum(e.d2) + frNum(e.d3);
      const r = S3 - k1671delta[m];
      const ok = r >= -1e-9;
      if (!ok) out.checks.bonf3_all = false;
      bonf = { delta_pub: k1671delta[m], S3, resid: r, ok: String(ok) };
    }
    let refOK = null;
    if (refd3[m] !== undefined) {
      refOK = Math.abs(frNum(e.d3) - refd3[m]) < 1e-6;
      if (!refOK) out.checks.ref_match_all = false;
    }
    const bound = (124 / 3) * frNum(e.d2);
    const okBound = frNum(e.d3) <= bound + 1e-12;
    if (!okBound) out.checks.config_bound_all = false;
    const rec = {
      m, atoms: e.atoms, n220: e.n220, pairsP: e.pairsP,
      d1: frStr(e.d1), d2: frStr(e.d2), d3: frStr(e.d3),
      d1_dec: +frNum(e.d1).toFixed(9), d2_dec: +frNum(e.d2).toFixed(9), d3_dec: +frNum(e.d3).toFixed(9),
      d3_x_m3: +(frNum(e.d3) * m ** 3).toFixed(3),
      d3_comp: e.compNum.map(x => frStr(frNorm([x, 3n * e.D]))),
      uHisto: Array.from(e.uHisto).map(x => x),
      naive_match: m <= 8 ? String(naiveOK) : 'skipped',
      naive_profile_match: m <= 8 ? String(naiveProfOK) : 'skipped',
      ref_match: refOK === null ? 'skipped' : String(refOK),
      bound_ok: String(okBound), bonf,
      perProfile: e.perProfile,
      elapsed_ms: e.elapsed,
    };
    out.rows.push(rec);
    console.log(JSON.stringify(rec));
  }
  out.total_elapsed_ms = out.rows.reduce((s, r) => s + r.elapsed_ms, 0);
  console.log('CHECKS ' + JSON.stringify(out.checks));
  try {
    fs.writeFileSync(__dirname + '/output/q4_delta3_fast64_' + MMIN + '_' + MMAX + '.json', JSON.stringify(out));
  } catch (err) { /* stdout is the durable record */ }
}
main();
