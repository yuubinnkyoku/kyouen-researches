'use strict';
// dx34x.js â two-word (64-bit) mask port of the pinned dx34.js (md5 b02235a9)
// for 3 x m, q=4 deficient-maximal-safe enumeration at widths 33 <= m <= 63.
//
// Faithful port of direct / fastFull / fast222 with every row mask split into
// (lo, hi) int32 words. One deliberate structural change vs the pinned engine:
// fast222 computes the t7 tables on the fly per (A,B) pair (after the u[]
// safety checks) instead of precomputing n^2*m entries â the pinned
// precomputation needs ~600MB of Int32Array at m=40 which exceeds the sandbox
// memory budget. Values are identical (same circles, same rowRoots); the
// on-the-fly computation only runs for pairs that survive the u-checks, so it
// is also faster in practice. Calibration: dx34x fast == pinned dx34 fast at
// m=28..31 (13 profiles each), dx34x selftest == pinned selftest at m<=12.
//
// Usage mirrors dx34.js:
//   node dx34x.js direct <m> <r0,r1,r2> [--examples=N]
//   node dx34x.js fast   <m> <r0,r1,r2> [--examples=N]
//   node dx34x.js selftest <m>

function isqrt(n) { if (n < 0) return -1; let r = Math.floor(Math.sqrt(n)); while (r > 0 && r * r > n) r--; while ((r + 1) * (r + 1) <= n) r++; return r; }
function circle3(x1, y1, x2, y2, x3, y3) {
  const s1 = x1 * x1 + y1 * y1, s2 = x2 * x2 + y2 * y2, s3 = x3 * x3 + y3 * y3;
  const dx2 = x2 - x1, dy2 = y2 - y1, dx3 = x3 - x1, dy3 = y3 - y1;
  const det = dx2 * dy3 - dx3 * dy2; if (det === 0) return null;
  let A = det, Bu = -(s2 - s1) * dy3 + (s3 - s1) * dy2, Bv = -dx2 * (s3 - s1) + dx3 * (s2 - s1), D = -(A * s1 + Bu * x1 + Bv * y1);
  if (A < 0) { A = -A; Bu = -Bu; Bv = -Bv; D = -D; }
  return [A, Bu, Bv, D];
}
function onC(c, x, y) { return c[0] * (x * x + y * y) + c[1] * x + c[2] * y + c[3] === 0; }
const ROOTS = [0, 0, 0];
function rowRoots(c, y) {
  const A = c[0], Bu = c[1];
  const K = A * y * y + c[2] * y + c[3];
  const disc = Bu * Bu - 4 * A * K;
  if (disc < 0) return 0;
  const r = isqrt(disc);
  if (r * r !== disc) return 0;
  const d2 = 2 * A; const n1 = -Bu + r, n2 = -Bu - r; let cnt = 0;
  if (n1 % d2 === 0) ROOTS[cnt++] = n1 / d2;
  if (r !== 0 && n2 % d2 === 0) ROOTS[cnt++] = n2 / d2;
  return cnt;
}
function combos(m, k) {
  const res = []; const cur = [];
  (function rec(start, left) { if (left === 0) { res.push(cur.slice()); return; } for (let x = start; x <= m - left; x++) { cur.push(x); rec(x + 1, left - 1); cur.pop(); } })(0, k);
  return res;
}
// two-word mask helpers (cells 0..m-1, m <= 63)
function fullWords(m) { return [m >= 32 ? -1 : (1 << m) - 1, m > 32 ? (1 << (m - 32)) - 1 : 0]; }
function bitLo(x) { return x < 32 ? (1 << x) : 0; }
function bitHi(x) { return x >= 32 ? (1 << (x - 32)) : 0; }
function setBitW(lo, hi, x) { if (x < 32) lo[0] |= (1 << x); else hi[0] |= (1 << (x - 32)); }

function direct(m, prof, examples) {
  const [r0, r1, r2] = prof;
  const rows = [combos(m, r0), combos(m, r1), combos(m, r2)];
  const [FL, FH] = fullWords(m);
  let count = 0; const ex = [];
  const pts = []; const blockedLO = [0, 0, 0]; const blockedHI = [0, 0, 0];
  function check(A, B, C) {
    pts.length = 0;
    const sets = [A, B, C];
    for (let i = 0; i < 3; i++) for (const x of sets[i]) pts.push(x, i);
    const k = pts.length / 2;
    blockedLO[0] = r0 === 3 ? FL : 0; blockedLO[1] = r1 === 3 ? FL : 0; blockedLO[2] = r2 === 3 ? FL : 0;
    blockedHI[0] = r0 === 3 ? FH : 0; blockedHI[1] = r1 === 3 ? FH : 0; blockedHI[2] = r2 === 3 ? FH : 0;
    for (let i = 0; i < k; i++) for (let j = i + 1; j < k; j++) for (let l = j + 1; l < k; l++) {
      const c = circle3(pts[2*i], pts[2*i+1], pts[2*j], pts[2*j+1], pts[2*l], pts[2*l+1]);
      if (!c) continue;
      let cnt = 0;
      for (let t = 0; t < k; t++) if (onC(c, pts[2*t], pts[2*t+1])) cnt++;
      if (cnt >= 4) return;
      for (let y = 0; y < 3; y++) { const n = rowRoots(c, y); for (let t = 0; t < n; t++) { const x = ROOTS[t]; if (x >= 0 && x < m) { if (x < 32) blockedLO[y] |= (1 << x); else blockedHI[y] |= (1 << (x - 32)); } } }
    }
    for (let y = 0; y < 3; y++) {
      let sLO = 0, sHI = 0;
      for (const x of sets[y]) { if (x < 32) sLO |= (1 << x); else sHI |= (1 << (x - 32)); }
      const needLO = FL & ~sLO, needHI = FH & ~sHI;
      if ((blockedLO[y] & needLO) !== needLO || (blockedHI[y] & needHI) !== needHI) return;
    }
    count++;
    if (ex.length < examples) ex.push([...A.map(x => [x, 0]), ...B.map(x => [x, 1]), ...C.map(x => [x, 2])]);
  }
  for (const A of rows[0]) {
    if (r1 === 0) { if (r2 === 0) check(A, [], []); else for (const C of rows[2]) check(A, [], C); }
    else for (const B of rows[1]) { if (r2 === 0) check(A, B, []); else for (const C of rows[2]) check(A, B, C); }
  }
  return { count, examples: ex };
}

// ============ fast path: exactly one full row (two-word) ============
function fastFull(m, prof, examples, astart, acount) {
  const [r0, r1, r2] = prof;
  const F = r0 === 3 ? 0 : (r1 === 3 ? 1 : 2);
  const rows = [0, 1, 2].filter(y => y !== F);
  const B = rows[0], C = rows[1];
  const rb = prof[B], rc = prof[C];
  const yF = F, yB = B, yC = C;
  const [FL, FH] = fullWords(m);
  const singles = []; for (let x = 0; x < m; x++) singles.push([x]);
  const pairsB = rb === 2 ? combos(m, 2) : singles;
  const setsC = rc === 2 ? combos(m, 2) : singles;
  const nB = pairsB.length, nC = setsC.length;
  const Asets = combos(m, 3);
  let count = 0; const ex = [];
  const bIsPair = rb === 2, cIsPair = rc === 2;
  const gC2_LO = new Int32Array(nB * nC), gC2_HI = new Int32Array(nB * nC);
  const gB2_LO = new Int32Array(nB * nC), gB2_HI = new Int32Array(nB * nC);
  const uBC = new Uint8Array(nB * nC);
  const addRow = (loArr, hiArr, idx, cir, y) => {
    const n = rowRoots(cir, y);
    for (let t = 0; t < n; t++) { const x = ROOTS[t]; if (x >= 0 && x < m) { if (x < 32) loArr[idx] |= (1 << x); else hiArr[idx] |= (1 << (x - 32)); } }
  };
  if (bIsPair) {
    for (let bi = 0; bi < nB; bi++) { const b1 = pairsB[bi][0], b2 = pairsB[bi][1];
      for (let ci = 0; ci < nC; ci++) { const Cs = setsC[ci];
        for (const c of Cs) { const cir = circle3(b1, yB, b2, yB, c, yC); if (!cir) continue; addRow(gC2_LO, gC2_HI, bi * nC + ci, cir, yC); } } }
  }
  if (cIsPair) {
    for (let bi = 0; bi < nB; bi++) {
      for (let ci = 0; ci < nC; ci++) { const c1 = setsC[ci][0], c2 = setsC[ci][1];
        for (const b of pairsB[bi]) { const cir = circle3(c1, yC, c2, yC, b, yB); if (!cir) continue; addRow(gB2_LO, gB2_HI, bi * nC + ci, cir, yB); } } }
  }
  if (bIsPair && cIsPair) {
    for (let bi = 0; bi < nB; bi++) { const b1 = pairsB[bi][0], b2 = pairsB[bi][1];
      for (let ci = 0; ci < nC; ci++) { const Cs = setsC[ci];
        const cir = circle3(b1, yB, b2, yB, Cs[0], yC);
        if (cir && onC(cir, Cs[1], yC)) uBC[bi * nC + ci] = 1;
      } }
  }
  const aLo = astart || 0, aHi = Math.min(Asets.length, astart != null && acount != null ? astart + acount : Asets.length);
  const cacheBC_B_LO = new Int32Array(m * m), cacheBC_B_HI = new Int32Array(m * m);
  const cacheBC_C_LO = new Int32Array(m * m), cacheBC_C_HI = new Int32Array(m * m);
  for (let ai = aLo; ai < aHi; ai++) {
    const A = Asets[ai];
    const apairs = [[A[0], A[1]], [A[1], A[2]], [A[2], A[0]]];
    cacheBC_B_LO.fill(0); cacheBC_B_HI.fill(0); cacheBC_C_LO.fill(0); cacheBC_C_HI.fill(0);
    for (const a of A) for (let b = 0; b < m; b++) for (let c = 0; c < m; c++) {
      const cir = circle3(a, yF, b, yB, c, yC); if (!cir) continue;
      addRow(cacheBC_B_LO, cacheBC_B_HI, b * m + c, cir, yB);
      addRow(cacheBC_C_LO, cacheBC_C_HI, b * m + c, cir, yC);
    }
    const Q_LO = new Int32Array(m), Q_HI = new Int32Array(m);
    for (let b = 0; b < m; b++) for (const ap of apairs) { const cir = circle3(ap[0], yF, ap[1], yF, b, yB); if (!cir) continue; addRow(Q_LO, Q_HI, b, cir, yC); }
    const unsafeAB = new Uint8Array(nB);
    const covBAB_LO = new Int32Array(nB), covBAB_HI = new Int32Array(nB);
    const covCAB_LO = new Int32Array(nB), covCAB_HI = new Int32Array(nB);
    const covCBB_LO = new Int32Array(nB), covCBB_HI = new Int32Array(nB);
    const R2_LO = new Int32Array(nB), R2_HI = new Int32Array(nB);
    for (let bi = 0; bi < nB; bi++) {
      const Bs = pairsB[bi];
      for (const ap of apairs) {
        for (const b of Bs) {
          const cir = circle3(ap[0], yF, ap[1], yF, b, yB); if (!cir) continue;
          if (bIsPair && onC(cir, Bs[0] === b ? Bs[1] : Bs[0], yB)) unsafeAB[bi] = 1;
          addRow(covBAB_LO, covBAB_HI, bi, cir, yB);
          addRow(covCAB_LO, covCAB_HI, bi, cir, yC);
        }
      }
      if (bIsPair) {
        for (const a of A) { const cir = circle3(Bs[0], yB, Bs[1], yB, a, yF); if (!cir) continue; addRow(covCBB_LO, covCBB_HI, bi, cir, yC); }
        for (const a of A) { const cir = circle3(a, yF, Bs[0], yB, Bs[1], yB); if (!cir) continue; addRow(R2_LO, R2_HI, bi, cir, yC); }
      }
    }
    const unsafeAC = new Uint8Array(nC);
    const covBAC_LO = new Int32Array(nC), covBAC_HI = new Int32Array(nC);
    const covCAC_LO = new Int32Array(nC), covCAC_HI = new Int32Array(nC);
    const covBCC_LO = new Int32Array(nC), covBCC_HI = new Int32Array(nC);
    const S2_LO = new Int32Array(nC), S2_HI = new Int32Array(nC);
    for (let ci = 0; ci < nC; ci++) {
      const Cs = setsC[ci];
      for (const ap of apairs) {
        for (const c of Cs) {
          const cir = circle3(ap[0], yF, ap[1], yF, c, yC); if (!cir) continue;
          if (cIsPair && onC(cir, Cs[0] === c ? Cs[1] : Cs[0], yC)) unsafeAC[ci] = 1;
          addRow(covBAC_LO, covBAC_HI, ci, cir, yB);
          addRow(covCAC_LO, covCAC_HI, ci, cir, yC);
        }
      }
      if (cIsPair) {
        for (const a of A) { const cir = circle3(Cs[0], yC, Cs[1], yC, a, yF); if (!cir) continue; addRow(covBCC_LO, covBCC_HI, ci, cir, yB); }
        for (const a of A) { const cir = circle3(a, yF, Cs[0], yC, Cs[1], yC); if (!cir) continue; addRow(S2_LO, S2_HI, ci, cir, yB); }
      }
    }
    for (let bi = 0; bi < nB; bi++) {
      if (unsafeAB[bi]) continue;
      const Bs = pairsB[bi];
      let bbitsLO = 0, bbitsHI = 0;
      for (const b of Bs) { if (b < 32) bbitsLO |= (1 << b); else bbitsHI |= (1 << (b - 32)); }
      const needBLO = FL & ~bbitsLO, needBHI = FH & ~bbitsHI;
      const R2biLO = R2_LO[bi], R2biHI = R2_HI[bi];
      const b1 = Bs[0], b2 = Bs.length > 1 ? Bs[1] : -1;
      const qLO = Q_LO[b1] | (b2 >= 0 ? Q_LO[b2] : 0), qHI = Q_HI[b1] | (b2 >= 0 ? Q_HI[b2] : 0);
      const baseBRowB_LO = covBAB_LO[bi], baseBRowB_HI = covBAB_HI[bi];
      for (let ci = 0; ci < nC; ci++) {
        if (unsafeAC[ci]) continue;
        const Cs = setsC[ci];
        let cbitsLO = 0, cbitsHI = 0;
        for (const c of Cs) { if (c < 32) cbitsLO |= (1 << c); else cbitsHI |= (1 << (c - 32)); }
        if (bIsPair && cIsPair) {
          if (uBC[bi * nC + ci]) continue;
          if ((R2biLO & cbitsLO) | (R2biHI & cbitsHI)) continue;
          if ((S2_LO[ci] & bbitsLO) | (S2_HI[ci] & bbitsHI)) continue;
        } else if (bIsPair && !cIsPair) {
          if ((R2biLO & cbitsLO) | (R2biHI & cbitsHI)) continue;
        } else if (!bIsPair && cIsPair) {
          if ((S2_LO[ci] & bbitsLO) | (S2_HI[ci] & bbitsHI)) continue;
        }
        if ((qLO & cbitsLO) | (qHI & cbitsHI)) continue;
        const c1 = Cs[0], c2 = Cs.length > 1 ? Cs[1] : -1;
        const kbb11 = b1 * m + c1, kbb12 = b1 * m + (c2 >= 0 ? c2 : c1), kbb21 = (b2 >= 0 ? b2 : b1) * m + c1, kbb22 = (b2 >= 0 && c2 >= 0 ? b2 : b1) * m + (c2 >= 0 ? c2 : c1);
        const covB_LO = baseBRowB_LO | covBAC_LO[ci] | covBCC_LO[ci] | (cIsPair ? gB2_LO[bi * nC + ci] : 0)
          | cacheBC_B_LO[kbb11] | cacheBC_B_LO[kbb12] | cacheBC_B_LO[kbb21] | cacheBC_B_LO[kbb22];
        if ((covB_LO & needBLO) !== needBLO) continue;
        const covB_HI = baseBRowB_HI | covBAC_HI[ci] | covBCC_HI[ci] | (cIsPair ? gB2_HI[bi * nC + ci] : 0)
          | cacheBC_B_HI[kbb11] | cacheBC_B_HI[kbb12] | cacheBC_B_HI[kbb21] | cacheBC_B_HI[kbb22];
        if ((covB_HI & needBHI) !== needBHI) continue;
        const needCLO = FL & ~cbitsLO, needCHI = FH & ~cbitsHI;
        const covC_LO = covCAB_LO[bi] | covCAC_LO[ci] | covCBB_LO[bi] | (bIsPair ? gC2_LO[bi * nC + ci] : 0)
          | cacheBC_C_LO[kbb11] | cacheBC_C_LO[kbb12] | cacheBC_C_LO[kbb21] | cacheBC_C_LO[kbb22];
        if ((covC_LO & needCLO) !== needCLO) continue;
        const covC_HI = covCAB_HI[bi] | covCAC_HI[ci] | covCBB_HI[bi] | (bIsPair ? gC2_HI[bi * nC + ci] : 0)
          | cacheBC_C_HI[kbb11] | cacheBC_C_HI[kbb12] | cacheBC_C_HI[kbb21] | cacheBC_C_HI[kbb22];
        if ((covC_HI & needCHI) !== needCHI) continue;
        count++;
        if (ex.length < examples) ex.push([...A.map(x => [x, F]), ...Bs.map(x => [x, B]), ...Cs.map(x => [x, C])]);
      }
    }
  }
  return { count, examples: ex };
}
// ============ fast path: (2,2,2) (two-word, on-the-fly t7) ============
function fast222(m, examples) {
  const P = combos(m, 2); const n = P.length;
  const [FL, FH] = fullWords(m);
  // t[X][Y] / tr[X][Y]: bits for row Y / row R=3-X-Y of circles(P[xi]@X, sy@Y), sy in P[yi]
  const t = {}, tr = {};
  for (let X = 0; X < 3; X++) for (let Y = 0; Y < 3; Y++) { if (X === Y) continue; const R = 3 - X - Y;
    const tyLO = new Int32Array(n * n), tyHI = new Int32Array(n * n), tRLO = new Int32Array(n * n), tRHI = new Int32Array(n * n);
    for (let xi = 0; xi < n; xi++) { const p1 = P[xi];
      for (let yi = 0; yi < n; yi++) {
        const idx = xi * n + yi;
        for (const sy of P[yi]) {
          const cir = circle3(p1[0], X, p1[1], X, sy, Y); if (!cir) continue;
          let nr = rowRoots(cir, Y); for (let t2 = 0; t2 < nr; t2++) { const x = ROOTS[t2]; if (x >= 0 && x < m) { if (x < 32) tyLO[idx] |= (1 << x); else tyHI[idx] |= (1 << (x - 32)); } }
          nr = rowRoots(cir, R); for (let t2 = 0; t2 < nr; t2++) { const x = ROOTS[t2]; if (x >= 0 && x < m) { if (x < 32) tRLO[idx] |= (1 << x); else tRHI[idx] |= (1 << (x - 32)); } }
        }
      } }
    t[X + '' + Y] = [tyLO, tyHI]; tr[X + '' + Y] = [tRLO, tRHI];
  }
  const u = {};
  for (const [X, Y] of [[0, 1], [0, 2], [1, 2]]) { const arr = new Uint8Array(n * n);
    for (let xi = 0; xi < n; xi++) for (let yi = 0; yi < n; yi++) { const p = P[xi], q = P[yi];
      const cir = circle3(p[0], X, p[1], X, q[0], Y); if (cir && onC(cir, q[1], Y)) arr[xi * n + yi] = 1; }
    u[X + '' + Y] = arr; }
  // v[X][Y]: quads {2 of X, 1 of Y, 1 of Z}: per (X-pair xi, Y-pair yi): bits over Z stone x
  const v = {};
  for (let X = 0; X < 3; X++) for (let Y = 0; Y < 3; Y++) { if (X === Y) continue; const Z = 3 - X - Y;
    const arrLO = new Int32Array(n * n), arrHI = new Int32Array(n * n);
    for (let xi = 0; xi < n; xi++) { const p = P[xi];
      for (let yi = 0; yi < n; yi++) { const q = P[yi]; const idx = xi * n + yi;
        for (let z = 0; z < m; z++) { for (const py of q) { const cir = circle3(p[0], X, p[1], X, py, Y); if (cir && onC(cir, z, Z)) { if (z < 32) arrLO[idx] |= (1 << z); else arrHI[idx] |= (1 << (z - 32)); break; } } } } }
    v[X + '' + Y] = [arrLO, arrHI]; }
  // on-the-fly t7 per (ai, bi): t7{0,1,2}[c] = row masks of circles(a,0,b,1,c,2) for a in Ap, b in Bp
  const t7_0_LO = new Int32Array(m), t7_0_HI = new Int32Array(m);
  const t7_1_LO = new Int32Array(m), t7_1_HI = new Int32Array(m);
  const t7_2_LO = new Int32Array(m), t7_2_HI = new Int32Array(m);
  let count = 0; const ex = [];
  for (let ai = 0; ai < n; ai++) { const Ap = P[ai];
    const abitsLO = bitLo(Ap[0]) | bitLo(Ap[1]), abitsHI = bitHi(Ap[0]) | bitHi(Ap[1]);
    const needALO = FL & ~abitsLO, needAHI = FH & ~abitsHI;
    for (let bi = 0; bi < n; bi++) {
      if (u['01'][ai * n + bi]) continue;
      const Bp = P[bi];
      const bbitsLO = bitLo(Bp[0]) | bitLo(Bp[1]), bbitsHI = bitHi(Bp[0]) | bitHi(Bp[1]);
      const needBLO = FL & ~bbitsLO, needBHI = FH & ~bbitsHI;
      // on-the-fly t7 for this (ai, bi)
      t7_0_LO.fill(0); t7_0_HI.fill(0); t7_1_LO.fill(0); t7_1_HI.fill(0); t7_2_LO.fill(0); t7_2_HI.fill(0);
      for (let c = 0; c < m; c++) {
        for (const a of Ap) for (const b of Bp) {
          const cir = circle3(a, 0, b, 1, c, 2); if (!cir) continue;
          let nr = rowRoots(cir, 0); for (let t2 = 0; t2 < nr; t2++) { const x = ROOTS[t2]; if (x >= 0 && x < m) { if (x < 32) t7_0_LO[c] |= (1 << x); else t7_0_HI[c] |= (1 << (x - 32)); } }
          nr = rowRoots(cir, 1); for (let t2 = 0; t2 < nr; t2++) { const x = ROOTS[t2]; if (x >= 0 && x < m) { if (x < 32) t7_1_LO[c] |= (1 << x); else t7_1_HI[c] |= (1 << (x - 32)); } }
          nr = rowRoots(cir, 2); for (let t2 = 0; t2 < nr; t2++) { const x = ROOTS[t2]; if (x >= 0 && x < m) { if (x < 32) t7_2_LO[c] |= (1 << x); else t7_2_HI[c] |= (1 << (x - 32)); } }
        }
      }
      for (let ci = 0; ci < n; ci++) {
        if (u['02'][ai * n + ci] || u['12'][bi * n + ci]) continue;
        const Cp = P[ci]; const c1 = Cp[0], c2 = Cp[1];
        const cbitsLO = bitLo(c1) | bitLo(c2), cbitsHI = bitHi(c1) | bitHi(c2);
        const v01 = v['01'], v10 = v['10'], v02 = v['02'], v20 = v['20'], v12 = v['12'], v21 = v['21'];
        if ((v01[0][ai * n + ci] & cbitsLO) | (v01[1][ai * n + ci] & cbitsHI)) continue;
        if ((v10[0][bi * n + ai] & cbitsLO) | (v10[1][bi * n + ai] & cbitsHI)) continue;
        if ((v02[0][ai * n + ci] & bbitsLO) | (v02[1][ai * n + ci] & bbitsHI)) continue;
        if ((v20[0][ci * n + ai] & bbitsLO) | (v20[1][ci * n + ai] & bbitsHI)) continue;
        if ((v12[0][bi * n + ci] & abitsLO) | (v12[1][bi * n + ci] & abitsHI)) continue;
        if ((v21[0][ci * n + bi] & abitsLO) | (v21[1][ci * n + bi] & abitsHI)) continue;
        const t10 = t['10'], t20 = t['20'], t01 = t['01'], t21 = t['21'], t02 = t['02'], t12 = t['12'];
        const tr12 = tr['12'], tr21 = tr['21'], tr02 = tr['02'], tr20 = tr['20'], tr01 = tr['01'], tr10 = tr['10'];
        const covA_LO = t10[0][bi * n + ai] | t20[0][ci * n + ai] | tr12[0][bi * n + ci] | tr21[0][ci * n + bi] | t7_0_LO[c1] | t7_0_LO[c2];
        if ((covA_LO & needALO) !== needALO) continue;
        const covA_HI = t10[1][bi * n + ai] | t20[1][ci * n + ai] | tr12[1][bi * n + ci] | tr21[1][ci * n + bi] | t7_0_HI[c1] | t7_0_HI[c2];
        if ((covA_HI & needAHI) !== needAHI) continue;
        const covB_LO = t01[0][ai * n + bi] | t21[0][ci * n + bi] | tr02[0][ai * n + ci] | tr20[0][ci * n + ai] | t7_1_LO[c1] | t7_1_LO[c2];
        if ((covB_LO & needBLO) !== needBLO) continue;
        const covB_HI = t01[1][ai * n + bi] | t21[1][ci * n + bi] | tr02[1][ai * n + ci] | tr20[1][ci * n + ai] | t7_1_HI[c1] | t7_1_HI[c2];
        if ((covB_HI & needBHI) !== needBHI) continue;
        const needCLO = FL & ~cbitsLO, needCHI = FH & ~cbitsHI;
        const covC_LO = t02[0][ai * n + ci] | t12[0][bi * n + ci] | tr01[0][ai * n + bi] | tr10[0][bi * n + ai] | t7_2_LO[c1] | t7_2_LO[c2];
        if ((covC_LO & needCLO) !== needCLO) continue;
        const covC_HI = t02[1][ai * n + ci] | t12[1][bi * n + ci] | tr01[1][ai * n + bi] | tr10[1][bi * n + ai] | t7_2_HI[c1] | t7_2_HI[c2];
        if ((covC_HI & needCHI) !== needCHI) continue;
        count++;
        if (ex.length < examples) ex.push([[Ap[0], 0], [Ap[1], 0], [Bp[0], 1], [Bp[1], 1], [c1, 2], [c2, 2]]);
      } } }
  return { count, examples: ex };
}

function fast(m, prof, examples, astart, acount) {
  const [r0, r1, r2] = prof;
  const nFull = (r0 === 3) + (r1 === 3) + (r2 === 3);
  if (nFull === 1 && r0 !== 0 && r1 !== 0 && r2 !== 0) return fastFull(m, prof, examples, astart, acount);
  if (nFull === 0 && r0 === 2 && r1 === 2 && r2 === 2) return fast222(m, examples);
  throw new Error('fast supports (3,a,b) a,b in {1,2} and (2,2,2); got ' + prof);
}

function profilesDef() { const res = []; for (let a = 0; a <= 3; a++) for (let b = 0; b <= 3; b++) for (let c = 0; c <= 3; c++) if (Math.min(a, b, c) <= 2) res.push([a, b, c]); return res; }

const argv = process.argv.slice(2);
const cmd = argv[0];
const m = Number(argv[1]);
if (cmd === 'direct' || cmd === 'fast') {
  const prof = argv[2].split(',').map(Number);
  const exArg = argv.find(a => a.startsWith('--examples='));
  const stArg = argv.find(a => a.startsWith('--astart='));
  const ctArg = argv.find(a => a.startsWith('--acount='));
  const t0 = Date.now();
  const r = cmd === 'direct' ? direct(m, prof, exArg ? Number(exArg.slice(11)) : 0) : fast(m, prof, exArg ? Number(exArg.slice(11)) : 0, stArg ? Number(stArg.slice(9)) : null, ctArg ? Number(ctArg.slice(9)) : null);
  console.log(JSON.stringify({ mode: cmd, m, prof: prof.join(','), count: r.count, ms: Date.now() - t0, astart: stArg ? Number(stArg.slice(9)) : null, acount: ctArg ? Number(ctArg.slice(9)) : null }));
  for (const e of r.examples) console.log(JSON.stringify(e));
} else if (cmd === 'selftest') {
  const profiles = profilesDef();
  const out = { m, direct: {}, fastDiff: 0 };
  let mismatches = 0;
  for (const prof of profiles) {
    const d = direct(m, prof, 0).count;
    out.direct[prof.join(',')] = d;
    const [a, b, c] = prof;
    const nFull = (a === 3) + (b === 3) + (c === 3);
    if ((nFull === 1 && a !== 0 && b !== 0 && c !== 0) || (nFull === 0 && a === 2 && b === 2 && c === 2)) {
      const f = fast(m, prof, 0).count;
      if (f !== d) { mismatches++; console.log('MISMATCH prof=' + prof.join(',') + ' direct=' + d + ' fast=' + f); }
    }
  }
  out.fastMismatch = mismatches;
  out.defTotal = Object.values(out.direct).reduce((s, v) => s + v, 0);
  console.log(JSON.stringify(out));
} else { console.log('cmds: direct|fast|selftest'); }
