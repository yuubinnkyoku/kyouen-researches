// k0351_mathcore_audit.js — 独立監査ツール（K0351 数学的核心: 3×m・q=4）
// 対象: research/experiments/fixed-width/reports/q34-exact-threshold.md の
//   §2 (m>=69 一般上界の計数), §3 (外部二行の安全な補完), §4 (一行被覆問題への縮約)
// を、原典アルゴリズム（q34_support_exclusion.cpp）を読まず、報告書の数学記述のみから
// 新規実装して検証する。幾何は lifted 4x4 整数行列式（det==0 ⟺ 共円または共線）で
// 直接判定する基準実装 (det) と、報告書 §4 の根積漸化式・3種の辺公式による高速実装
// (formula) の二系統を持ち、交叉検証する。
//
// モード:
//   selftest                          — 行列式・公式の自己較正
//   witnesses  <witnesses.txt>        — 出版 witness 21件の安全性/極大性/欠損 + 補完 + 被覆恒等
//   completion <m1> <m2>              — 補完補題の全数検査（m=m1..m2 の全二行安全配置）
//   sweep      <m1> <m2>              — 一行被覆問題の全掃引（cover_exists per L-case）
//   cross      <m1> <m2> <trials>     — det 実装と formula 実装の Z/G 交叉一致（固定シード）
//
// 決定論的（乱数は固定シード）。m <= 31 を想定（32bit ビットマスク）。

'use strict';

// ---------------- 整数幾何: lifted 4x4 determinant ----------------
// 4点 (xi,yi) が共円または共線 ⟺ det[[xi^2+yi^2, xi, yi, 1]] == 0
function det4(x1, y1, x2, y2, x3, y3, x4, y4) {
  const a1 = x1 * x1 + y1 * y1, a2 = x2 * x2 + y2 * y2;
  const a3 = x3 * x3 + y3 * y3, a4 = x4 * x4 + y4 * y4;
  const m3 = (b1, c1, d1, b2, c2, d2, b3, c3, d3) =>
    b1 * (c2 * d3 - c3 * d2) - c1 * (b2 * d3 - b3 * d2) + d1 * (b2 * c3 - b3 * c2);
  const M1 = m3(a2, x2, y2, a3, x3, y3, a4, x4, y4);
  const M2 = m3(a1, x1, y1, a3, x3, y3, a4, x4, y4);
  const M3 = m3(a1, x1, y1, a2, x2, y2, a4, x4, y4);
  const M4 = m3(a1, x1, y1, a2, x2, y2, a3, x3, y3);
  return -M1 + M2 - M3 + M4;
}

// ---------------- 基本意味論 ----------------
function checkSafety(stones) {
  const n = stones.length;
  for (let i = 0; i < n; i++) for (let j = i + 1; j < n; j++)
    for (let k = j + 1; k < n; k++) for (let l = k + 1; l < n; l++) {
      const s = stones[i], t = stones[j], u = stones[k], v = stones[l];
      if (det4(s.x, s.y, t.x, t.y, u.x, u.y, v.x, v.y) === 0) return false;
    }
  return true;
}
function checkMaximality(stones, m) {
  const occ = new Set(stones.map(s => s.y * m + s.x));
  for (let y = 0; y < 3; y++) for (let x = 0; x < m; x++) {
    if (occ.has(y * m + x)) continue;
    let blocked = false;
    const n = stones.length;
    for (let i = 0; i < n && !blocked; i++)
      for (let j = i + 1; j < n && !blocked; j++)
        for (let k = j + 1; k < n && !blocked; k++) {
          const s = stones[i], t = stones[j], u = stones[k];
          if (det4(x, y, s.x, s.y, t.x, t.y, u.x, u.y) === 0) blocked = true;
        }
    if (!blocked) return { ok: false, free: { x, y } };
  }
  return { ok: true };
}
function rowCounts(stones) { const r = [0, 0, 0]; for (const s of stones) r[s.y]++; return r; }

// ---------------- 被覆問題: 基準実装 (det) ----------------
// L: 対象行 (0=外側, 1=中央), ext: 外部石 [{x,y}]（2行・各<=3点）, m: 幅
// Z = { x : 3外部石(2+1行分布) と x が共円 }
// adj[a][x] = 1 ⟺ a != x かつ ある外部2点と a,x が共円
function coveringDet(m, L, ext) {
  const Z = new Array(m).fill(false);
  const adj = Array.from({ length: m }, () => new Array(m).fill(false));
  const n = ext.length;
  for (let x = 0; x < m; x++) {
    for (let i = 0; i < n; i++) for (let j = i + 1; j < n; j++) for (let k = j + 1; k < n; k++) {
      const p = ext[i], q = ext[j], r = ext[k];
      if (p.y === q.y && q.y === r.y) continue; // 同一行3点は円上に載れない
      if (det4(x, L, p.x, p.y, q.x, q.y, r.x, r.y) === 0) Z[x] = true;
    }
  }
  for (let a = 0; a < m; a++) for (let x = a + 1; x < m; x++) {
    for (let i = 0; i < n; i++) for (let j = i + 1; j < n; j++) {
      const p = ext[i], q = ext[j];
      if (det4(a, L, x, L, p.x, p.y, q.x, q.y) === 0) { adj[a][x] = adj[x][a] = true; }
    }
  }
  return { Z, adj };
}
function coversDet(m, L, ext, A) {
  const { Z, adj } = coveringDet(m, L, ext);
  const cov = Z.slice();
  for (const a of A) cov[a] = true;
  for (const a of A) for (let x = 0; x < m; x++) if (adj[a][x]) cov[x] = true;
  for (let x = 0; x < m; x++) if (!cov[x]) return false;
  return true;
}

// ---------------- 被覆問題: 高速実装 (formula, 報告書 §4) ----------------
// 行は y=0,1,2。L∈{0,1}。外部行: L=0 → (rB=1, rC=2), L=1 → (rB=0, rC=2)。
// 根積漸化式: P_0 - 2P_1 + P_2 = 2 （行 y の根積 P_y = y^2+Ey+F）
// 同一行外部対の辺: a + x = b + c
// 外側対象 (L=0), b∈行1, c∈行2:  x(a-2b+c) = a(2b-c) - 2b^2 + c^2 + 2
// 中央対象 (L=1), b∈行0, c∈行2:  x(b+c-2a) = 2 - a(b+c) + b^2 + c^2
function rootsOf(s, PL) {
  const D = s * s - 4 * PL;
  if (D < 0) return [];
  let r = Math.floor(Math.sqrt(D));
  while (r * r > D) r--;
  while ((r + 1) * (r + 1) <= D) r++;
  if (r * r !== D) return [];
  if ((s + r) % 2 !== 0) return [];
  const x1 = (s + r) / 2, x2 = (s - r) / 2;
  return x1 === x2 ? [x1] : [x1, x2];
}
function coveringFormula(m, L, B, C) {
  const Z = new Array(m).fill(false);
  const adj = Array.from({ length: m }, () => new Array(m).fill(false));
  const addRoots = (s, pRow1, pRow2, fromB) => {
    // 2点が行 rB（積 pRow1）、1点が行 rC（積 pRow2）のときの対象行の根積
    let PL;
    if (L === 0) PL = 2 + 2 * pRow1 - pRow2; // P_0 = 2 + 2P_1 - P_2
    else PL = (pRow1 + pRow2 - 2) / 2;       // P_1 = (P_0 + P_2 - 2)/2
    if (!Number.isInteger(PL)) return;
    for (const x of rootsOf(s, PL)) if (x >= 0 && x < m) Z[x] = true;
  };
  for (let i = 0; i < B.length; i++) for (let j = i + 1; j < B.length; j++) {
    const s = B[i] + B[j], pB = B[i] * B[j];
    for (const c of C) addRoots(s, pB, c * (s - c), true);
  }
  for (let i = 0; i < C.length; i++) for (let j = i + 1; j < C.length; j++) {
    const s = C[i] + C[j], pC = C[i] * C[j];
    for (const b of B) addRoots(s, b * (s - b), pC, false);
  }
  const samePairs = [];
  for (let i = 0; i < B.length; i++) for (let j = i + 1; j < B.length; j++) samePairs.push(B[i] + B[j]);
  for (let i = 0; i < C.length; i++) for (let j = i + 1; j < C.length; j++) samePairs.push(C[i] + C[j]);
  for (const s of samePairs)
    for (let a = 0; a < m; a++) {
      const x = s - a;
      if (x !== a && x >= 0 && x < m) adj[a][x] = adj[x][a] = true;
    }
  for (const b of B) for (const c of C) {
    for (let a = 0; a < m; a++) {
      let d, num;
      if (L === 0) { d = a - 2 * b + c; num = a * (2 * b - c) - 2 * b * b + c * c + 2; }
      else { d = b + c - 2 * a; num = 2 - a * (b + c) + b * b + c * c; }
      if (d === 0) continue;
      if (num % d !== 0) continue;
      const x = num / d;
      if (x !== a && x >= 0 && x < m) adj[a][x] = adj[x][a] = true;
    }
  }
  return { Z, adj };
}
function coversFormula(m, L, B, C, A) {
  const f = coveringFormula(m, L, B, C);
  const cov = f.Z.slice();
  for (const a of A) cov[a] = true;
  for (const a of A) for (let x = 0; x < m; x++) if (f.adj[a][x]) cov[x] = true;
  for (let x = 0; x < m; x++) if (!cov[x]) return false;
  return true;
}

// ---------------- sweep 用テーブル ----------------
function buildTables(m, L) {
  const subs = [];
  for (let i = 0; i < m; i++) for (let j = i + 1; j < m; j++) for (let k = j + 1; k < m; k++)
    subs.push([i, j, k, i + j, i + k, j + k]);
  const zBB = Array.from({ length: m }, () => Array.from({ length: m }, () => new Array(m).fill(0)));
  for (let b1 = 0; b1 < m; b1++) for (let b2 = b1 + 1; b2 < m; b2++) {
    const s = b1 + b2, pB = b1 * b2;
    for (let c = 0; c < m; c++) {
      const pC = c * (s - c);
      const PL = L === 0 ? 2 + 2 * pB - pC : (pB + pC - 2) / 2;
      let mask = 0;
      if (Number.isInteger(PL)) for (const x of rootsOf(s, PL)) if (x >= 0 && x < m) mask |= (1 << x);
      zBB[b1][b2][c] = mask;
    }
  }
  const zCC = Array.from({ length: m }, () => Array.from({ length: m }, () => new Array(m).fill(0)));
  for (let c1 = 0; c1 < m; c1++) for (let c2 = c1 + 1; c2 < m; c2++) {
    const s = c1 + c2, pC = c1 * c2;
    for (let b = 0; b < m; b++) {
      const pB = b * (s - b);
      const PL = L === 0 ? 2 + 2 * pB - pC : (pB + pC - 2) / 2;
      let mask = 0;
      if (Number.isInteger(PL)) for (const x of rootsOf(s, PL)) if (x >= 0 && x < m) mask |= (1 << x);
      zCC[c1][c2][b] = mask;
    }
  }
  const sameEdgeMask = Array.from({ length: m * m }, () => new Array(m).fill(0));
  for (let u = 0; u < m; u++) for (let v = u + 1; v < m; v++) {
    const s = u + v;
    for (let a = 0; a < m; a++) {
      const x = s - a;
      if (x !== a && x >= 0 && x < m) sameEdgeMask[u * m + v][a] = (1 << x);
    }
  }
  const crossN = Array.from({ length: m }, () => Array.from({ length: m }, () => new Array(m).fill(0)));
  const crossEnd = Array.from({ length: m }, () => Array.from({ length: m }, () => 0));
  for (let b = 0; b < m; b++) for (let c = 0; c < m; c++) {
    let endMask = 0;
    for (let a = 0; a < m; a++) {
      let d, num;
      if (L === 0) { d = a - 2 * b + c; num = a * (2 * b - c) - 2 * b * b + c * c + 2; }
      else { d = b + c - 2 * a; num = 2 - a * (b + c) + b * b + c * c; }
      if (d === 0 || num % d !== 0) continue;
      const x = num / d;
      if (x !== a && x >= 0 && x < m) {
        crossN[b][c][a] = (1 << x);
        endMask |= (1 << a) | (1 << x);
      }
    }
    crossEnd[b][c] = endMask;
  }
  return { subs, zBB, zCC, sameEdgeMask, crossN, crossEnd };
}
function popcount(v) { v = v - ((v >> 1) & 0x55555555); v = (v & 0x33333333) + ((v >> 2) & 0x33333333); v = (v + (v >> 4)) & 0x0f0f0f0f; return (v * 0x01010101) >> 24; }

// ---------------- sweep: 一行被覆問題の全掃引 ----------------
// cover_exists(L-case) = ∃ 安全な外部3点対 (B,C)（pairsums 互いに素）, ∃ |A|<=2:
//   Z ∪ A ∪ N(A) = [0,m)
// 枝刈り（報告書 §4 の2つ; 健全性は補題G で紙証明し本キット README に記す）:
//   P1: |Z| < m - 32  → 不能 (|A ∪ N(A)| <= 32)
//   P2: |Z ∪ U| < m - 14 → 不能 (Z∪U の外側の閉近傍は各点高々7点)
function sweepWidth(m, L) {
  const { subs, zBB, zCC, sameEdgeMask, crossN, crossEnd } = buildTables(m, L);
  const FULL = (1 << m) - 1;
  let total = 0, safeCnt = 0, pass1 = 0, pass2 = 0, fullChecked = 0;
  let cover = false, witness = null;
  const nSub = subs.length;
  const rem = new Array(m);
  outer:
  for (let bi = 0; bi < nSub; bi++) {
    const Bs = subs[bi];
    const b0 = Bs[0], b1 = Bs[1], b2 = Bs[2];
    const bs0 = Bs[3], bs1 = Bs[4], bs2 = Bs[5];
    for (let ci = 0; ci < nSub; ci++) {
      const Cs = subs[ci];
      total++;
      const c0 = Cs[0], c1 = Cs[1], c2 = Cs[2];
      const cs0 = Cs[3], cs1 = Cs[4], cs2 = Cs[5];
      if (bs0 === cs0 || bs0 === cs1 || bs0 === cs2 ||
          bs1 === cs0 || bs1 === cs1 || bs1 === cs2 ||
          bs2 === cs0 || bs2 === cs1 || bs2 === cs2) continue;
      safeCnt++;
      let Z = 0;
      Z |= zBB[b0][b1][c0]; Z |= zBB[b0][b1][c1]; Z |= zBB[b0][b1][c2];
      Z |= zBB[b0][b2][c0]; Z |= zBB[b0][b2][c1]; Z |= zBB[b0][b2][c2];
      Z |= zBB[b1][b2][c0]; Z |= zBB[b1][b2][c1]; Z |= zBB[b1][b2][c2];
      Z |= zCC[c0][c1][b0]; Z |= zCC[c0][c1][b1]; Z |= zCC[c0][c1][b2];
      Z |= zCC[c0][c2][b0]; Z |= zCC[c0][c2][b1]; Z |= zCC[c0][c2][b2];
      Z |= zCC[c1][c2][b0]; Z |= zCC[c1][c2][b1]; Z |= zCC[c1][c2][b2];
      if (popcount(Z) < m - 32) continue;
      pass1++;
      let U = 0;
      U |= crossEnd[b0][c0]; U |= crossEnd[b0][c1]; U |= crossEnd[b0][c2];
      U |= crossEnd[b1][c0]; U |= crossEnd[b1][c1]; U |= crossEnd[b1][c2];
      U |= crossEnd[b2][c0]; U |= crossEnd[b2][c1]; U |= crossEnd[b2][c2];
      if (popcount(Z | U) < m - 14) continue;
      pass2++;
      fullChecked++;
      const f01 = b0 * m + b1, f02 = b0 * m + b2, f12 = b1 * m + b2;
      const g01 = c0 * m + c1, g02 = c0 * m + c2, g12 = c1 * m + c2;
      for (let a = 0; a < m; a++) {
        let N = 0;
        N |= sameEdgeMask[f01][a]; N |= sameEdgeMask[f02][a]; N |= sameEdgeMask[f12][a];
        N |= sameEdgeMask[g01][a]; N |= sameEdgeMask[g02][a]; N |= sameEdgeMask[g12][a];
        N |= crossN[b0][c0][a]; N |= crossN[b0][c1][a]; N |= crossN[b0][c2][a];
        N |= crossN[b1][c0][a]; N |= crossN[b1][c1][a]; N |= crossN[b1][c2][a];
        N |= crossN[b2][c0][a]; N |= crossN[b2][c1][a]; N |= crossN[b2][c2][a];
        rem[a] = FULL & ~(Z | N | (1 << a));
        if (rem[a] === 0) {
          cover = true; witness = { B: [b0, b1, b2], C: [c0, c1, c2], A: [a] };
          break outer;
        }
      }
      for (let a1 = 0; a1 < m; a1++) {
        const r1 = rem[a1];
        for (let a2 = a1 + 1; a2 < m; a2++) {
          if ((r1 & rem[a2]) === 0) {
            cover = true; witness = { B: [b0, b1, b2], C: [c0, c1, c2], A: [a1, a2] };
            break outer;
          }
        }
      }
    }
  }
  return { m, L, total, safeCnt, pass1, pass2, fullChecked, cover, witness };
}


// ---------------- quotient (follow-up): L=1 survivor orbit structure ----------------
// Counts pass2 survivors for the middle-row case with the (B,C)<->(C,B) involution
// (reflection y->2-y). Fixed points would need B==C as index sets, which the
// cross-safety pairsum-disjointness test excludes (rectangle = forbidden circle),
// so the involution is free. Invariance is verified by counting bi<ci and bi>ci
// survivors separately: invariance ⟺ the two counts are equal, and freeness +
// invariance ⟺ pass2_ordered == pass2_below + pass2_above.
function quotientCount(m) {
  const L = 1;
  const { subs, zBB, zCC, crossEnd } = buildTables(m, L);
  let total = 0, safeCnt = 0, pass1 = 0, pass2 = 0, below = 0, above = 0, fixed = 0;
  const nSub = subs.length;
  // bitset of surviving ordered index pairs for pointwise involution-invariance check
  const words = (nSub * nSub + 31) >> 5;
  const surv = new Int32Array(words);
  for (let bi = 0; bi < nSub; bi++) {
    const Bs = subs[bi];
    const b0 = Bs[0], b1 = Bs[1], b2 = Bs[2];
    const bs0 = Bs[3], bs1 = Bs[4], bs2 = Bs[5];
    for (let ci = 0; ci < nSub; ci++) {
      const Cs = subs[ci];
      total++;
      const c0 = Cs[0], c1 = Cs[1], c2 = Cs[2];
      const cs0 = Cs[3], cs1 = Cs[4], cs2 = Cs[5];
      if (bs0 === cs0 || bs0 === cs1 || bs0 === cs2 ||
          bs1 === cs0 || bs1 === cs1 || bs1 === cs2 ||
          bs2 === cs0 || bs2 === cs1 || bs2 === cs2) {
        if (bi === ci) fixed++;
        continue;
      }
      safeCnt++;
      let Z = 0;
      Z |= zBB[b0][b1][c0]; Z |= zBB[b0][b1][c1]; Z |= zBB[b0][b1][c2];
      Z |= zBB[b0][b2][c0]; Z |= zBB[b0][b2][c1]; Z |= zBB[b0][b2][c2];
      Z |= zBB[b1][b2][c0]; Z |= zBB[b1][b2][c1]; Z |= zBB[b1][b2][c2];
      Z |= zCC[c0][c1][b0]; Z |= zCC[c0][c1][b1]; Z |= zCC[c0][c1][b2];
      Z |= zCC[c0][c2][b0]; Z |= zCC[c0][c2][b1]; Z |= zCC[c0][c2][b2];
      Z |= zCC[c1][c2][b0]; Z |= zCC[c1][c2][b1]; Z |= zCC[c1][c2][b2];
      if (popcount(Z) < m - 32) continue;
      pass1++;
      let U = 0;
      U |= crossEnd[b0][c0]; U |= crossEnd[b0][c1]; U |= crossEnd[b0][c2];
      U |= crossEnd[b1][c0]; U |= crossEnd[b1][c1]; U |= crossEnd[b1][c2];
      U |= crossEnd[b2][c0]; U |= crossEnd[b2][c1]; U |= crossEnd[b2][c2];
      if (popcount(Z | U) < m - 14) continue;
      pass2++;
      surv[(bi * nSub + ci) >> 5] |= 1 << ((bi * nSub + ci) & 31);
      if (bi < ci) below++; else if (bi > ci) above++;
    }
  }
  // pointwise invariance: (bi,ci) survivor ⟹ (ci,bi) survivor; and no fixed points
  let nonInvariant = 0;
  for (let bi = 0; bi < nSub; bi++) for (let ci = 0; ci < nSub; ci++) {
    const f = (bi * nSub + ci) >> 5, b = (bi * nSub + ci) & 31;
    if (surv[f] & (1 << b)) {
      const g = (ci * nSub + bi) >> 5, b2 = (ci * nSub + bi) & 31;
      if (!(surv[g] & (1 << b2))) nonInvariant++;
    }
  }
  return { m, L, total, safeCnt, pass1, pass2, below, above, fixedRejectedEqualIdx: fixed,
           pointwiseInvariant: nonInvariant === 0, nonInvariant,
           halved: pass2 === below + above && 2 * below === pass2 };
}

// ---------------- 補完補題 (§3) ----------------
function twoRowSafe(B, C) {
  const ps = new Set();
  for (let i = 0; i < B.length; i++) for (let j = i + 1; j < B.length; j++) ps.add(B[i] + B[j]);
  for (let i = 0; i < C.length; i++) for (let j = i + 1; j < C.length; j++) if (ps.has(C[i] + C[j])) return false;
  return true;
}
function greedyComplete(m, B, C) {
  B = B.slice(); C = C.slice();
  let guard = 0;
  while (B.length < 3 || C.length < 3) {
    if (++guard > 100) return null;
    const doB = (B.length < 3 && (C.length === 3 || B.length <= C.length));
    const target = doB ? B : C, other = doB ? C : B;
    let found = -1;
    for (let x = 0; x < m; x++) {
      if (target.includes(x)) continue;
      let ok = true;
      for (const b of target) for (let i = 0; i < other.length; i++)
        for (let j = i + 1; j < other.length; j++)
          if (x + b === other[i] + other[j]) ok = false;
      if (ok) { found = x; break; }
    }
    if (found < 0) return null;
    target.push(found); target.sort((p, q) => p - q);
  }
  return { B, C };
}

// ---------------- 種付き乱数 ----------------
function mulberry32(seed) {
  return function () {
    seed |= 0; seed = (seed + 0x6D2B79F5) | 0;
    let t = Math.imul(seed ^ (seed >>> 15), 1 | seed);
    t = (t + Math.imul(t ^ (t >>> 7), 61 | t)) ^ t;
    return ((t ^ (t >>> 14)) >>> 0) / 4294967296;
  };
}

// ---------------- selftest ----------------
function selftest() {
  const log = [];
  const ok = (name, cond) => { log.push(`${cond ? 'PASS' : 'FAIL'} ${name}`); if (!cond) process.exitCode = 1; };
  ok('det4 unit square concyclic', det4(0, 0, 1, 0, 0, 1, 1, 1) === 0);
  ok('det4 horizontal collinear', det4(0, 0, 1, 0, 2, 0, 3, 0) === 0);
  ok('det4 vertical collinear', det4(1, 0, 1, 1, 1, 2, 1, 3) === 0);
  ok('det4 generic nonzero', det4(0, 0, 1, 0, 0, 1, 2, 2) !== 0);
  ok('det4 circle r=5', det4(0, 5, 3, 4, 4, 3, 5, 0) === 0);
  ok('rootsOf x^2-5x+6', JSON.stringify(rootsOf(5, 6)) === JSON.stringify([3, 2]));
  ok('rootsOf no real', rootsOf(0, 1).length === 0);
  ok('rootsOf double', JSON.stringify(rootsOf(4, 4)) === JSON.stringify([2]));
  // 円 (x-1)^2+(y-1)^2=1: D=-2,E=-2,F=1 → P_0=1, P_1=0, P_2=1 → P_0-2P_1+P_2=2 ✓
  // 行0 との交点: x^2-2x+1=0 → x=1（接点・重根）
  ok('recurrence tangent circle', JSON.stringify(rootsOf(2, 1)) === JSON.stringify([1]));
  // 外側対象の異行公式の較正: 円 (x-3)^2+(y-1)^2=1 は行0の x=3 で接する
  // b=3 (行1), c=3 (行2) は円上: b=(3,1)✓, c=(3,2)✓ → a=3 (行0) と x=3 (重根)
  // 公式: x(a-2b+c) = a(2b-c)-2b^2+c^2+2 → a=3,b=3,c=3: x*0 = 3*(3)-18+9+2 = 2 ≠ 0 → 解なし（共線）
  {
    let d = 3 - 2 * 3 + 3, num = 3 * (2 * 3 - 3) - 2 * 9 + 9 + 2;
    ok('cross formula collinear vertical', d === 0 && num === 2);
  }
  // 非共線の較正: 円 x^2+y^2=25, 点 a=(0,5)?? — 行0 の点は (x,0). 円 x^2+y^2=25 と行0: x=±5.
  // b=(3,1)? 3^2+1=10 ≠ 25. 代わりに円 x^2+y^2-2x-2y-23=0 (中心(1,1), r=5):
  // 行0: x^2-2x-23=0 → 非整数. 円 x^2+y^2=10: 行0: x^2=10 非整数.
  // 決定的較正: b=(1,1), c=(2,2), a=(0,0): 共円となる第4点 x(行0)を両系統で計算
  {
    // det 基準: x を全走査して det4(0,0, x,0, 1,1, 2,2)==0 を探す
    const hits = [];
    for (let x = 0; x < 12; x++) if (det4(0, 0, x, 0, 1, 1, 2, 2) === 0 && x !== 0) hits.push(x);
    // 公式: x(a-2b+c) = a(2b-c)-2b^2+c^2+2, a=0,b=1,c=2 → x(0-2+2)=0*(2-2)-2+4+2 → 0=4 → 解なし
    const d = 0 - 2 * 1 + 2, num = 0 * (2 - 2) - 2 * 1 + 4 + 2;
    const fx = [];
    if (d !== 0 && num % d === 0) fx.push(num / d);
    ok('cross formula matches det (a=0,b=1,c=2)', JSON.stringify(hits) === JSON.stringify(fx));
  }
  return log.join('\n');
}

// ---------------- witnesses モード ----------------
function parseCoord(str) {
  return str.split(',').map(p => { const [x, y] = p.split(':').map(Number); return { x, y }; });
}
// 欠損行 L（元の盤面座標）を処理系の L-case に写像: L=2 は鏡映 y→2-y で L=0 と同一視。
// LL=0: rB=行1, rC=行2（L=2 のときは元の行0が鏡映で行2 になる）
// LL=1: rB=行0, rC=行2
function extSides(L, stones) {
  const LL = L === 2 ? 0 : L;
  const rowOf = (y) => stones.filter(s => s.y === y).map(s => s.x);
  let Bx, Cx;
  if (LL === 0) {
    Bx = rowOf(1);
    Cx = L === 2 ? rowOf(0) : rowOf(2);
  } else {
    Bx = rowOf(0);
    Cx = rowOf(2);
  }
  return { LL, B: Bx, C: Cx };
}
function witnessesMode(path) {
  const fs = require('fs');
  const lines = fs.readFileSync(path, 'utf8').trim().split('\n');
  const records = [];
  let pass = 0, bad = 0;
  for (const line of lines) {
    const [mStr, fname, coord] = line.split('|');
    const m = Number(mStr);
    const stones = parseCoord(coord);
    const rows = rowCounts(stones);
    const safe = checkSafety(stones);
    const max = checkMaximality(stones, m);
    const deficient = Math.min(...rows) <= 2;
    const rec = { m, fname, stones: stones.length, rows, safe, maximal: max.ok, deficient };
    if (!(safe && max.ok && deficient)) {
      rec.verdict = 'BAD'; bad++; records.push(rec); continue;
    }
    let allOk = true;
    if (m >= 9) {
      rec.cases = [];
      for (let L = 0; L < 3; L++) {
        if (rows[L] > 2) continue;
        const A = stones.filter(s => s.y === L).map(s => s.x);
        const { LL, B, C } = extSides(L, stones);
        const origSafe = twoRowSafe(B, C);
        const comp = greedyComplete(m, B, C);
        const compSafe = comp ? twoRowSafe(comp.B, comp.C) : false;
        // det 基準: 外部点を盤面座標で構築
        const ext = [];
        const rB = LL === 0 ? 1 : 0;
        for (const x of (comp ? comp.B : B)) ext.push({ x, y: rB });
        for (const x of (comp ? comp.C : C)) ext.push({ x, y: 2 });
        const coveredDet = comp ? coversDet(m, LL, ext, A) : false;
        const coveredFormula = comp ? coversFormula(m, LL, comp.B, comp.C, A) : false;
        const c = { L, LL, A, origSafe, completed: !!comp, compSafe, coveredDet, coveredFormula };
        rec.cases.push(c);
        if (!(c.origSafe && c.completed && c.compSafe && c.coveredDet && c.coveredFormula)) allOk = false;
      }
    }
    rec.verdict = allOk ? 'PASS' : 'BAD';
    allOk ? pass++ : bad++;
    records.push(rec);
  }
  return { pass, bad, records };
}

// ---------------- completion モード ----------------
function completionMode(m1, m2) {
  const results = [];
  for (let m = m1; m <= m2; m++) {
    const small = [[]];
    for (let sz = 1; sz <= 3; sz++) {
      const rec = (start, acc) => {
        if (acc.length === sz) { small.push(acc.slice()); return; }
        for (let x = start; x < m; x++) { acc.push(x); rec(x + 1, acc); acc.pop(); }
      };
      rec(0, []);
    }
    let total = 0, safeCnt = 0, extended = 0, failed = 0;
    for (const B of small) for (const C of small) {
      total++;
      if (!twoRowSafe(B, C)) continue;
      safeCnt++;
      const comp = greedyComplete(m, B, C);
      if (comp && twoRowSafe(comp.B, comp.C) && comp.B.length === 3 && comp.C.length === 3) extended++;
      else failed++;
    }
    results.push({ m, total, safeCnt, extended, failed });
  }
  return results;
}

// ---------------- cross モード ----------------
function crossMode(m1, m2, trials) {
  const log = [];
  let checked = 0, mismatches = 0;
  const rand = mulberry32(20261216);
  for (let m = m1; m <= m2; m++) {
    for (let t = 0; t < trials; t++) {
      const pick = () => {
        const s = new Set();
        while (s.size < 3) s.add(Math.floor(rand() * m));
        return [...s].sort((a, b) => a - b);
      };
      const B = pick(), C = pick();
      for (const L of [0, 1]) {
        const ext = [];
        for (const x of B) ext.push({ x, y: L === 0 ? 1 : 0 });
        for (const x of C) ext.push({ x, y: 2 });
        const d = coveringDet(m, L, ext);
        const f = coveringFormula(m, L, B, C);
        let ok = true;
        for (let x = 0; x < m; x++) if (d.Z[x] !== f.Z[x]) ok = false;
        for (let a = 0; a < m; a++) for (let x = 0; x < m; x++) if (d.adj[a][x] !== f.adj[a][x]) ok = false;
        checked++;
        if (!ok) { mismatches++; log.push(`MISMATCH m=${m} L=${L} B=[${B}] C=[${C}]`); }
      }
    }
    log.push(`m=${m}: ${trials * 2} instances checked`);
  }
  return { checked, mismatches, log: log.join('\n') };
}

// ---------------- main ----------------
const mode = process.argv[2];
function emit(obj) { console.log(JSON.stringify(obj)); }
if (mode === 'selftest') {
  console.log(selftest());
} else if (mode === 'witnesses') {
  const r = witnessesMode(process.argv[3]);
  for (const rec of r.records) emit(rec);
  emit({ summary: { pass: r.pass, bad: r.bad } });
} else if (mode === 'completion') {
  for (const r of completionMode(Number(process.argv[3]), Number(process.argv[4]))) emit(r);
} else if (mode === 'sweep') {
  const m1 = Number(process.argv[3]), m2 = Number(process.argv[4]);
  for (let m = m1; m <= m2; m++) {
    for (const L of [0, 1]) {
      const t0 = Date.now();
      const r = sweepWidth(m, L);
      r.ms = Date.now() - t0;
      // cover=true の場合は det 基準実装で witness を独立確認
      if (r.cover && r.witness) {
        const ext = [];
        const rB = L === 0 ? 1 : 0;
        for (const x of r.witness.B) ext.push({ x, y: rB });
        for (const x of r.witness.C) ext.push({ x, y: 2 });
        r.witnessVerifiedDet = coversDet(m, L, ext, r.witness.A);
        if (!r.witnessVerifiedDet) r.badFlag = 'WITNESS_NOT_VERIFIED_BY_DET';
      }
      emit(r);
    }
  }
} else if (mode === 'cross') {
  const r = crossMode(Number(process.argv[3]), Number(process.argv[4]), Number(process.argv[5]));
  console.log(r.log);
  emit({ checked: r.checked, mismatches: r.mismatches });
} else if (mode === 'quotient') {
  const m1 = Number(process.argv[3]), m2 = Number(process.argv[4]);
  for (let m = m1; m <= m2; m++) {
    const t0 = Date.now();
    const r = quotientCount(m);
    r.ms = Date.now() - t0;
    emit(r);
  }
} else {
  console.error('usage: node k0351_mathcore_audit.js selftest|witnesses <file>|completion <m1> <m2>|sweep <m1> <m2>|cross <m1> <m2> <trials>');
  process.exit(1);
}
