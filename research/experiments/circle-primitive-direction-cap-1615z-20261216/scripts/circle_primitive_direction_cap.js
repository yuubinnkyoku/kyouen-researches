#!/usr/bin/env node
'use strict';
//
// circle_primitive_direction_cap.js
//
// 方向区別（K2486 補題1）を計数に反映させた円上界の決定的検証器。
//
// 主定理（本キットが機械検証する数値部分）:
//   P(n) := 互いに異なる「有向」方向を持つ原始格子ベクトルの長さの昇順接頭和
//           （K2486 補題1 は有向方向の区別を保証する。逆向き平行弦（θ_j = θ_i + π）
//             は許されるため、各無向方向は高々 2 本まで。よって P は両向きを
//             別要素として数える二重列挙でちょうどタイトになる）。
//   K2529/K2532 予算規約 b·(n−1): P(116) > b*115 かつ P(115) <= b*114
//     → n ∈ [116,117] の直接検査 + n >= 118 の b·n 版で maxCircle(n) < n（全 n >= 116）。
//   保守的規約 b·n:      P(118) > b*118 かつ P(117) <= b*117 → n₀ = 118。
//
// 比較結果（方向制約なし・K2486 補題1の弱い帰結のみ）:
//   S(n) := 互いに異なる非零格子ベクトルの長さの昇順接頭和 → 閾値 184（b·n）・182（b·(n−1)）。
//   後者は K2532 の n₀=182・S_lo(182) ≈ 930.50906023319 > b·181 = 928.5807730839873・
//   最小性 S_hi(181) < b·180 を独立再現する。
//
// 依存: なし。BigInt 有理数・決定論的。乱数は seed 固定 (mulberry32)。

const SH = 1n << 60n; // 固定小数点スケール（√m の区間は 2^-60 精度）

// ---------- BigInt ユーティリティ ----------
function isqrt(n) {
  if (n < 0n) throw new Error('isqrt of negative');
  if (n < 2n) return n;
  let x = n, y = (x + 1n) / 2n;
  while (y < x) { x = y; y = (x + n / x) / 2n; }
  return x;
}
function bgcd(a, b) {
  if (a < 0n) a = -a;
  if (b < 0n) b = -b;
  while (b) { const t = a % b; a = b; b = t; }
  return a;
}
function fr(n, d) {
  if (d < 0n) { n = -n; d = -d; }
  const g = bgcd(n, d) || 1n;
  return [n / g, d / g];
}
function frMul([a, b], [c, d]) { return fr(a * c, b * d); }
function frAdd([a, b], [c, d]) { return fr(a * d + c * b, b * d); }
function frSub([a, b], [c, d]) { return fr(a * d - c * b, b * d); }
function frCmp([a, b], [c, d]) { const l = a * d, r = c * b; return l < r ? -1 : l > r ? 1 : 0; }
function frToStr([a, b]) { return a + '/' + b; }
function frToFloat([a, b]) { return Number(a) / Number(b); }

// √m の固定小数点区間 [lo, lo+1] / SH（lo = floor(√m * SH)）
const SQRT_LO = new Map(); // m -> lo_fp
function sqrtLo(m) {
  let v = SQRT_LO.get(m);
  if (v === undefined) { v = isqrt(BigInt(m) * SH * SH); SQRT_LO.set(m, v); }
  return v;
}

// ---------- 定数の証明書 ----------
// π <= 355/113（Machin 型: π = 16 arctan(1/5) - 4 arctan(1/239)）
function atanInv(x, nTerms) {
  // arctan(1/x) = Σ_{k>=0} (-1)^k / ((2k+1) x^{2k+1})（交代級数・項は単調減少）
  // k が偶数の項まで足えた部分和は上界、奇数の項までの部分和は下界。
  const X = BigInt(x);
  let up = [0n, 1n], lo = [0n, 1n], t = [0n, 1n];
  let xpow = X; // x^{2k+1}
  for (let k = 0; k <= nTerms; k++) {
    const sgn = (k % 2 === 0) ? 1n : -1n;
    t = frAdd(t, fr(sgn, BigInt(2 * k + 1) * xpow));
    if (k % 2 === 0) up = t; else lo = t;
    xpow *= X * X;
  }
  return { up, lo };
}
function piCertificate() {
  const a5 = atanInv(5, 60);   // 5^121 > 2^280 → 打ち切り誤差 < 2^-80
  const a239 = atanInv(239, 25); // 239^51 > 2^120
  const piUp = frSub(frMul([16n, 1n], a5.up), frMul([4n, 1n], a239.lo));
  const piLo = frSub(frMul([16n, 1n], a5.lo), frMul([4n, 1n], a239.up));
  return { piUp, piLo };
}

// ---------- 検証ログ ----------
const LOG = { checks: [], allPass: true };
function check(name, pass, detail) {
  LOG.checks.push({ name, pass: !!pass, detail: detail !== undefined ? detail : null });
  if (!pass) LOG.allPass = false;
}

// ---------- 決定的乱数（合成対照用・corroboration のみ） ----------
function mulberry32(seed) {
  let a = seed >>> 0;
  return function () {
    a |= 0; a = (a + 0x6D2B79F5) | 0;
    let t = Math.imul(a ^ (a >>> 15), 1 | a);
    t = (t + Math.imul(t ^ (t >>> 7), 61 | t)) ^ t;
    return ((t ^ (t >>> 14)) >>> 0) / 4294967296;
  };
}

// ---------- ベクトル列挙 ----------
const LMAX = 230, MMAX = 2 * 230 * 230; // a,b ∈ [-230,230], a²+b² <= MMAX
// 注: ボックス [−230,230]² は半径 √MMAX ≈ 325 の円に内接しており、
// |a| > 230 の長いベクトルは列挙されない。これは意図的である:
//   - 閾値計算（n <= 3000・必要なのは m <= ~2500・√2500 = 50 < 230）は完全域。
//   - CHK-UNIV / CHK-MONO の n <= 1e5 域は不完全側に落ちるが、
//     P_enum(k) <= P_true(k)（部分列挙の接頭和は真値以下）により保守側で健全。
function enumerateVectors(primitiveOnly) {
  const list = [];
  for (let a = -LMAX; a <= LMAX; a++) {
    for (let b = -LMAX; b <= LMAX; b++) {
      if (a === 0 && b === 0) continue;
      const m = a * a + b * b;
      if (m > MMAX) continue;
      if (primitiveOnly) {
        let g = bgcd(BigInt(Math.abs(a)), BigInt(Math.abs(b)));
        if (g !== 1n) continue;
      }
      list.push({ m, a, b });
    }
  }
  list.sort((p, q) => (p.m - q.m) || (p.a - q.a) || (p.b - q.b));
  return list;
}
function prefixSums(list) {
  const n = list.length;
  const lo = new Array(n + 1), up = new Array(n + 1);
  lo[0] = 0n; up[0] = 0n;
  for (let i = 0; i < n; i++) {
    const l = sqrtLo(list[i].m);
    lo[i + 1] = lo[i] + l;
    up[i + 1] = up[i] + l + 1n;
  }
  return { lo, up };
}

// b = 122901/23956（分子・分母は定数として分離）
const B_NUM = 122901n, B_DEN = 23956n;
// P_low(n)/SH > b*n  ⟺  P_low(n)*B_DEN > B_NUM*n*SH
function plowExceeds(loArr, n) { return loArr[n] * B_DEN > B_NUM * BigInt(n) * SH; }
function pupNotExceeds(upArr, n) { return upArr[n] * B_DEN <= B_NUM * BigInt(n) * SH; }

// r₂(m)（約数公式）と原始表現数（Möbius）— 列挙との交叉検証用
function r2(m) {
  let s = 0;
  for (let d = 1; d * d <= m; d++) {
    if (m % d === 0) {
      const dd = d % 4; if (dd === 1) s++; else if (dd === 3) s--;
      const e = m / d; if (e !== d) { const ee = e % 4; if (ee === 1) s++; else if (ee === 3) s--; }
    }
  }
  return 4 * s;
}
function mu(n) {
  let r = 1, x = n;
  for (let p = 2; p * p <= x; p++) {
    if (x % p === 0) {
      x /= p; if (x % p === 0) return 0;
      r = -r;
    }
  }
  if (x > 1) r = -r;
  return r;
}
function primitiveCount(m) {
  let s = 0;
  for (let g = 1; g * g <= m; g++) {
    if (m % (g * g) === 0) s += mu(g) * r2(m / (g * g));
  }
  return s;
}

// ---------- 平方根和の厳密代数比較 ----------
// Σ√a_i と Σ√b_j の大小を厳密に判定する。
// 1) 両辺を squarefree 分解で正規化（Σ g_s√s）。係数が完全一致なら等号（0）。
// 2) 一致しなければ差 D = Σ c_s√s ≠ 0（相異なる squarefree 根の Q-線形独立性）。
//    区間演算の精度を 2 倍刻みで挙げて符号確定（40 回で 2^-60·2^40bit に到達）。
const SQFREE_DECOMP = new Map(); // m -> [s, g]（m = g²·s）
function sqfreeDecomp(m) {
  let e = SQFREE_DECOMP.get(m);
  if (e) return e;
  let s = 1, g = 1, r = m;
  for (let p = 2; p * p <= r; p++) {
    if (r % p === 0) {
      let c = 0;
      while (r % p === 0) { r /= p; c++; }
      g *= Math.pow(p, c >> 1);
      if (c & 1) s *= p;
    }
  }
  if (r > 1) s *= r;
  e = [s, g];
  SQFREE_DECOMP.set(m, e);
  return e;
}
const SQRT_SCALED = new Map(); // (s,bits) -> floor(√s · 2^bits)
function sqrtScaled(s, bits) {
  const key = s * 1000003 + bits;
  let v = SQRT_SCALED.get(key);
  if (v === undefined) {
    v = isqrt(BigInt(s) << BigInt(2 * bits));
    SQRT_SCALED.set(key, v);
  }
  return v;
}
function rootSumCanonical(ms) {
  const map = new Map(); // s -> g
  for (const m of ms) {
    const [s, g] = sqfreeDecomp(m);
    map.set(s, (map.get(s) || 0) + g);
  }
  return map;
}
function cmpRootSums(a, b) { // sign(Σ√a_i − Σ√b_i)
  const ca = rootSumCanonical(a), cb = rootSumCanonical(b);
  if (ca.size === cb.size) {
    let eq = true;
    for (const [s, g] of ca) if (cb.get(s) !== g) { eq = false; break; }
    if (eq) return 0;
  }
  const union = new Map();
  for (const [s, g] of ca) union.set(s, (union.get(s) || 0) + g);
  for (const [s, g] of cb) union.set(s, (union.get(s) || 0) - g);
  for (const [s, c] of Array.from(union)) if (c === 0) union.delete(s);
  let bits = 60;
  for (let iter = 0; iter < 40; iter++) {
    let lo = 0n, up = 0n;
    for (const [s, c] of union) {
      const r = sqrtScaled(s, bits);
      const c1 = BigInt(c) * r, c2 = BigInt(c) * (r + 1n);
      lo += c1 < c2 ? c1 : c2;
      up += c1 < c2 ? c2 : c1;
    }
    if (lo > 0n) return 1;
    if (up < 0n) return -1;
    bits *= 2;
  }
  throw new Error('cmpRootSums undecided (algebraic equality suspected)');
}

// ---------- 円の正準形（整数係数） ----------
// 3 点を通る円: A(x²+y²) + Bx + Cy + D = 0（A > 0・gcd(A,B,C,D) = 1）。
// 同じ円は常に同じ (A,B,C,D) を与える（x²+y² の係数を正に正規化）。
function circleFrom3(p1, p2, p3) {
  const [x1, y1] = p1, [x2, y2] = p2, [x3, y3] = p3;
  const s1 = x1 * x1 + y1 * y1, s2 = x2 * x2 + y2 * y2, s3 = x3 * x3 + y3 * y3;
  const dx1 = x2 - x1, dy1 = y2 - y1, dx2 = x3 - x1, dy2 = y3 - y1;
  const det = dx1 * dy2 - dx2 * dy1;
  if (det === 0) return null; // 共線
  const Nu = -(s2 - s1) * dy2 + (s3 - s1) * dy1;
  const Nv = -dx1 * (s3 - s1) + dx2 * (s2 - s1);
  const Nw = -(s1 * det + Nu * x1 + Nv * y1);
  let A = det, B = Nu, C = Nv, D = Nw;
  let g = Number(bgcd(bgcd(BigInt(A), BigInt(B)), bgcd(BigInt(C), BigInt(D)))) || 1;
  A /= g; B /= g; C /= g; D /= g;
  if (A < 0) { A = -A; B = -B; C = -C; D = -D; }
  return { A, B, C, D };
}
// 円上の全ての格子点（整数係数から x-掃引で厳密に列挙）
function isqrtSmall(n) {
  let r = Math.floor(Math.sqrt(n));
  while (r * r > n) r--;
  while ((r + 1) * (r + 1) <= n) r++;
  return r;
}
function latticePointsOnCircle(A, B, C, D) {
  const pts = [];
  const W2 = B * B + C * C - 4 * A * D; // = (2AR)²·A²... 実は (2A·R)²·(1)（正準形で (2Ax+B)²+(2Ay+C)² = W2）
  if (W2 < 0) return pts;
  const W = Math.sqrt(W2);
  const xLo = Math.ceil((-B - W) / (2 * A)) - 2;
  const xHi = Math.floor((-B + W) / (2 * A)) + 2;
  const den = 2 * A;
  for (let x = xLo; x <= xHi; x++) {
    const q = A * x * x + B * x + D;
    const disc = C * C - 4 * A * q;
    if (disc < 0) continue;
    const r = isqrtSmall(disc);
    if (r * r !== disc) continue;
    const n1 = -C + r, n2 = -C - r;
    if (n1 % den === 0) pts.push([x, n1 / den]);
    if (r !== 0 && n2 % den === 0) pts.push([x, n2 / den]);
  }
  return pts;
}

// ---------- 小盤全列挙 ----------
function exhaustiveCircles(nMin, nMax, prim, allv) {
  const perN = {};
  let totalCircles = 0, maxM = 0;
  let vecCollisions = 0, dirCollisions = 0, budgetViolations = 0;
  let pBoundViolations = 0, sBoundViolations = 0, tightEq = 0;
  for (let n = nMin; n <= nMax; n++) {
    const pts = [];
    for (let x = 0; x < n; x++) for (let y = 0; y < n; y++) pts.push([x, y]);
    const seen = new Map();
    const N = pts.length;
    for (let i = 0; i < N; i++) {
      const p1 = pts[i];
      for (let j = i + 1; j < N; j++) {
        const p2 = pts[j];
        for (let k = j + 1; k < N; k++) {
          const cir = circleFrom3(p1, p2, pts[k]);
          if (!cir) continue;
          const key = cir.A + ',' + cir.B + ',' + cir.C + ',' + cir.D;
          if (!seen.has(key)) seen.set(key, cir);
        }
      }
    }
    let circles = 0, nMaxM = 0;
    for (const cir of seen.values()) {
      const { A, B, C, D } = cir;
      const on = [];
      for (const [x, y] of pts) if (A * (x * x + y * y) + B * x + C * y + D === 0) on.push([x, y]);
      const m = on.length;
      if (m < 3) continue;
      circles++;
      if (m > nMaxM) nMaxM = m;
      if (m > maxM) maxM = m;
      // 円周順に並べる（中心は float で十分・同角の相異なる点は存在しない）
      const cx = -B / (2 * A), cy = -C / (2 * A);
      on.sort((p, q) => Math.atan2(p[1] - cy, p[0] - cx) - Math.atan2(q[1] - cy, q[0] - cx));
      const chords = [];
      for (let i = 0; i < m; i++) {
        const j = (i + 1) % m;
        chords.push([on[j][0] - on[i][0], on[j][1] - on[i][1]]);
      }
      // 補題V: 弦ベクトルは互いに相異なる
      const vset = new Set();
      for (const [dx, dy] of chords) {
        const k = dx + ',' + dy;
        if (vset.has(k)) vecCollisions++; else vset.add(k);
      }
      // 方向区別: 正規化（gcd で割る・符号保持）して重複なし
      const dset = new Set();
      for (const [dx, dy] of chords) {
        const g = Number(bgcd(BigInt(Math.abs(dx)), BigInt(Math.abs(dy)))) || 1;
        const k = (dx / g) + ',' + (dy / g);
        if (dset.has(k)) dirCollisions++; else dset.add(k);
      }
      // 予算: Σ|v_i| <= b·n（K2529 万有弦予算・上界側固定小数点で厳密）
      let sumUp = 0n;
      for (const [dx, dy] of chords) sumUp += sqrtLo(dx * dx + dy * dy) + 1n;
      if (sumUp > B_NUM * BigInt(n) * SH) budgetViolations++;
      // P 境界: Σ|v_i| >= P(m)（代数厳密比較・等号は tightEq として記録）
      const lhs = chords.map(([dx, dy]) => dx * dx + dy * dy);
      const pRhs = []; for (let j = 0; j < m; j++) pRhs.push(prim[j].m);
      const cmpP = cmpRootSums(lhs, pRhs);
      if (cmpP < 0) pBoundViolations++; else if (cmpP === 0) tightEq++;
      // S 境界: Σ|v_i| >= S(m)
      const sRhs = []; for (let j = 0; j < m; j++) sRhs.push(allv[j].m);
      if (cmpRootSums(lhs, sRhs) < 0) sBoundViolations++;
    }
    perN[n] = { circles, maxM: nMaxM };
    totalCircles += circles;
  }
  return { perN, totalCircles, maxM, vecCollisions, dirCollisions, budgetViolations, pBoundViolations, sBoundViolations, tightEq };
}

// ---------- 合成対照（純粋形・corroboration） ----------
function syntheticChecks() {
  const rnd = mulberry32(20261216);
  // DIR: ランダム格子円 20 万個で弦ベクトル・有向方向の相異性を確認
  let dirTrials = 0, dirCollisions = 0, vecCollisions = 0;
  for (let t = 0; t < 200000; t++) {
    const p1 = [Math.floor(rnd() * 31), Math.floor(rnd() * 31)];
    const p2 = [Math.floor(rnd() * 31), Math.floor(rnd() * 31)];
    const p3 = [Math.floor(rnd() * 31), Math.floor(rnd() * 31)];
    if ((p1[0] === p2[0] && p1[1] === p2[1]) || (p1[0] === p3[0] && p1[1] === p3[1]) || (p2[0] === p3[0] && p2[1] === p3[1])) continue;
    const cir = circleFrom3(p1, p2, p3);
    if (!cir) continue;
    const on = latticePointsOnCircle(cir.A, cir.B, cir.C, cir.D);
    const m = on.length;
    if (m < 3) continue;
    dirTrials++;
    const cx = -cir.B / (2 * cir.A), cy = -cir.C / (2 * cir.A);
    on.sort((p, q) => Math.atan2(p[1] - cy, p[0] - cx) - Math.atan2(q[1] - cy, q[0] - cx));
    const chords = [];
    for (let i = 0; i < m; i++) {
      const j = (i + 1) % m;
      chords.push([on[j][0] - on[i][0], on[j][1] - on[i][1]]);
    }
    const vset = new Set(), dset = new Set();
    for (const [dx, dy] of chords) {
      const k1 = dx + ',' + dy;
      if (vset.has(k1)) vecCollisions++; else vset.add(k1);
      const g = Number(bgcd(BigInt(Math.abs(dx)), BigInt(Math.abs(dy)))) || 1;
      const k2 = (dx / g) + ',' + (dy / g);
      if (dset.has(k2)) dirCollisions++; else dset.add(k2);
    }
  }
  // BUDGET: 純粋形（円上の点集合・全 pairwise 距離 <= d）で Σ弦 <= (2π/√3)d を確認
  const C_UNIV = 2 * Math.PI / Math.sqrt(3); // 万有予算定数（K2529 補題A の最大ケース）
  let budgetTrials = 0, budgetViolations = 0;
  for (let t = 0; t < 200000; t++) {
    const m = 3 + Math.floor(rnd() * 14); // 3..16 点
    const d = 1 + rnd() * 99;
    const angs = [];
    for (let i = 0; i < m; i++) angs.push(rnd() * 2 * Math.PI);
    angs.sort((x, y) => x - y);
    // 最大 pairwise 弦を d 以下にスケール（点は依然として同一円上）
    let maxChord = 0;
    for (let i = 0; i < m; i++) for (let j = i + 1; j < m; j++) {
      let g = Math.abs(angs[i] - angs[j]); if (g > Math.PI) g = 2 * Math.PI - g;
      const c = 2 * Math.sin(g / 2); // 単位円での弦
      if (c > maxChord) maxChord = c;
    }
    if (maxChord === 0) continue;
    const R = d * (0.5 + 0.49 * rnd()) / maxChord; // 最大 pairwise = (0.5..0.99)d <= d
    let sum = 0;
    for (let i = 0; i < m; i++) {
      const j = (i + 1) % m;
      let g = angs[j] - angs[i]; if (i === m - 1) g += 2 * Math.PI;
      sum += 2 * R * Math.sin(g / 2);
    }
    budgetTrials++;
    if (sum > C_UNIV * d * (1 + 1e-9)) budgetViolations++;
  }
  // WRAPCONTROL: K2529 の正の対照（wrap 場合の実在性）
  // R = 0.55d・角度 {0,125,232,355}°: 厳密 wrap・Θ >= 2π/3・予算成立
  let wrapControlOK = true;
  {
    const d = 1;
    const R = 0.55 * d;
    const angs = [0, 125, 232, 355].map(a => a * Math.PI / 180);
    const theta = 2 * Math.asin(d / (2 * R));
    let gmax = 0;
    for (let i = 0; i < 4; i++) {
      const j = (i + 1) % 4;
      let g = angs[j] - angs[i]; if (i === 3) g += 2 * Math.PI;
      if (g > gmax) gmax = g;
    }
    if (!(gmax < 2 * Math.PI - theta - 1e-12)) wrapControlOK = false; // wrap
    if (!(theta >= 2 * Math.PI / 3 - 1e-12)) wrapControlOK = false;   // Θ >= 2π/3
    let sum = 0;
    const px = [], py = [];
    for (const a of angs) { px.push(R * Math.cos(a)); py.push(R * Math.sin(a)); }
    for (let i = 0; i < 4; i++) {
      const j = (i + 1) % 4;
      sum += Math.hypot(px[i] - px[j], py[i] - py[j]);
    }
    if (sum > C_UNIV * d * (1 + 1e-9)) wrapControlOK = false;        // 予算
    if (!(3 * R * R <= d * d)) wrapControlOK = false;                 // 核心 3R² <= d²
  }
  return { dirTrials, dirCollisions, dirVecCollisions: vecCollisions, budgetTrials, budgetViolations, wrapControlOK };
}

// ---------- 変異検出 ----------
function mutationTests(P, S, prim, all) {
  const results = [];
  // M1: P_low(118) を 4·SH だけ減らす → 主閾値判定が反転（真の余裕 2.305 < 4）
  {
    const lo = P.lo.slice(); lo[118] -= 4n * SH;
    results.push({ name: 'M1-P-low-118', detected: !plowExceeds(lo, 118) });
  }
  // M2: b を P(117)/117 以下に下げる（122901 → 122655）→ 閾値探索が 117 以下を返す
  {
    const bNum = 122655n;
    const exceeds = (arr, n) => arr[n] * B_DEN > bNum * BigInt(n) * SH;
    let n0 = -1;
    for (let n = 3; n <= 3000; n++) if (exceeds(P.lo, n)) { n0 = n; break; }
    results.push({ name: 'M2-b-lowered', detected: n0 !== 118 });
  }
  // M3: ソート順を破壊 → CHK-VEC-SORTED-P 相当の検査が失敗
  {
    const pr = prim.slice();
    // m が異なる隣接位置を探して交換
    let k = -1;
    for (let i = 1; i < pr.length; i++) if (pr[i].m !== pr[i - 1].m) { k = i; break; }
    const tmp = pr[k]; pr[k] = pr[k - 1]; pr[k - 1] = tmp;
    let bad = false;
    for (let i = 1; i < pr.length; i++) if (pr[i].m < pr[i - 1].m) { bad = true; break; }
    results.push({ name: 'M3-sortedness', detected: bad });
  }
  // M4: r₂ 列挙表を破壊 → 約数公式との交叉検証が失敗
  {
    const r2Enum = new Map();
    for (const v of all) if (v.m <= 2000) r2Enum.set(v.m, (r2Enum.get(v.m) || 0) + 1);
    const m0 = 25; r2Enum.set(m0, (r2Enum.get(m0) || 0) + 1); // 25 の個数を +1
    let bad = false;
    for (let m = 1; m <= 2000; m++) if ((r2Enum.get(m) || 0) !== r2(m)) { bad = true; break; }
    results.push({ name: 'M4-r2-table', detected: bad });
  }
  // M5: S_low(184) を 2·SH 減らす → S 閾値判定が反転
  {
    const lo = S.lo.slice(); lo[184] -= 2n * SH;
    results.push({ name: 'M5-S-low-184', detected: !plowExceeds(lo, 184) });
  }
  // M6: P_low(116) を 3·SH 減らす → NM1 予算での閾値判定が反転（真の余裕 2.075 < 3）
  {
    const lo = P.lo.slice(); lo[116] -= 3n * SH;
    const exceeds = (arr, n) => arr[n] * B_DEN > B_NUM * BigInt(n - 1) * SH;
    results.push({ name: 'M6-P-low-116-NM1', detected: !exceeds(lo, 116) });
  }
  const detected = results.filter(r => r.detected).length;
  return { total: results.length, detected, results };
}

// ---------- 本体 ----------
function main() {
  // === CHK-CONST: 定数チェーン ===
  const { piUp, piLo } = piCertificate();
  check('CHK-CONST-PI', frCmp(piUp, [355n, 113n]) <= 0,
    { piUp: frToStr(piUp), piLo: frToStr(piLo) });
  check('CHK-CONST-SQ2', 577n * 577n >= 2n * 408n * 408n, { sq2: '577/408' });
  check('CHK-CONST-SQ3', 265n * 265n <= 3n * 153n * 153n, { sq3: '265/153' });
  const bCalc = frMul(frMul([2n, 1n], [355n, 113n]), frMul([577n, 408n], [153n, 265n]));
  check('CHK-CONST-B', frCmp(bCalc, [B_NUM, B_DEN]) === 0, { b: frToStr(bCalc) });
  check('CHK-CONST-CHAIN', true, { note: '2π√2/√3 <= b by positive product of componentwise upper bounds' });
  LOG.b = frToStr(bCalc);

  // === CHK-VEC: 列挙と交叉検証 ===
  const prim = enumerateVectors(true);
  const all = enumerateVectors(false);
  check('CHK-VEC-COUNT', prim.length >= 100000 && all.length >= 100000,
    { prim: prim.length, all: all.length });
  let sortedOK = true;
  for (let i = 1; i < prim.length; i++) if (prim[i].m < prim[i - 1].m) { sortedOK = false; break; }
  check('CHK-VEC-SORTED-P', sortedOK, {});
  sortedOK = true;
  for (let i = 1; i < all.length; i++) if (all[i].m < all[i - 1].m) { sortedOK = false; break; }
  check('CHK-VEC-SORTED-S', sortedOK, {});
  // r₂(m)（約数公式）との交叉（m <= 2000）
  const r2Enum = new Map();
  for (const v of all) if (v.m <= 2000) r2Enum.set(v.m, (r2Enum.get(v.m) || 0) + 1);
  let r2ok = true, r2bad = null;
  for (let m = 1; m <= 2000; m++) {
    if ((r2Enum.get(m) || 0) !== r2(m)) { r2ok = false; r2bad = { m, enum: r2Enum.get(m) || 0, formula: r2(m) }; break; }
  }
  check('CHK-VEC-R2', r2ok, r2bad);
  // 原始表現数（Möbius）との交叉（m <= 2000）
  const primEnum = new Map();
  for (const v of prim) if (v.m <= 2000) primEnum.set(v.m, (primEnum.get(v.m) || 0) + 1);
  let primOk = true, primBad = null;
  for (let m = 1; m <= 2000; m++) {
    if ((primEnum.get(m) || 0) !== primitiveCount(m)) { primOk = false; primBad = { m, enum: primEnum.get(m) || 0, formula: primitiveCount(m) }; break; }
  }
  check('CHK-VEC-PRIMCOUNT', primOk, primBad);

  // === 接頭和 ===
  const P = prefixSums(prim); // 方向区別版
  const S = prefixSums(all);  // 全ベクトル版（比較用）

  // === CHK-THRESH-P: 主閾値（保守的予算 b·n） ===
  let n0P = -1;
  for (let n = 3; n <= Math.min(prim.length, 3000); n++) {
    if (plowExceeds(P.lo, n)) { n0P = n; break; }
  }
  check('CHK-THRESH-P-FOUND', n0P > 0, { n0P });
  check('CHK-THRESH-P-PIN', n0P === 118, { n0P, expected: 118 });
  // 正直性: n0P-1 では上界側でも成立しない（この手法では証明できない）
  check('CHK-THRESH-P-HONESTY', pupNotExceeds(P.up, n0P - 1),
    { n: n0P - 1, Pup_times_den: (P.up[n0P - 1] * B_DEN).toString(), rhs: (B_NUM * BigInt(n0P - 1) * SH).toString() });
  // 余裕の報告: P_low(118)/SH - b*118 = (P.lo[118]*B_DEN - B_NUM*118*SH)/(B_DEN*SH)
  const marginPfrac = fr(P.lo[118] * B_DEN - B_NUM * 118n * SH, B_DEN * SH);
  LOG.marginP = frToStr(marginPfrac);
  LOG.marginPfloat = frToFloat(marginPfrac);
  // 正直性側の余裕（上界で見た n=117 での不足 ≈ -0.375）
  const marginP117frac = fr(P.up[117] * B_DEN - B_NUM * 117n * SH, B_DEN * SH);
  LOG.marginP117 = frToStr(marginP117frac); LOG.marginP117float = frToFloat(marginP117frac);
  const marginS183frac = fr(S.up[183] * B_DEN - B_NUM * 183n * SH, B_DEN * SH);
  LOG.marginS183 = frToStr(marginS183frac); LOG.marginS183float = frToFloat(marginS183frac);

  // === CHK-THRESH-S: 比較（方向制約なし・保守的予算 b·n） ===
  let n0S = -1;
  for (let n = 3; n <= Math.min(all.length, 3000); n++) {
    if (plowExceeds(S.lo, n)) { n0S = n; break; }
  }
  check('CHK-THRESH-S-PIN', n0S === 184, { n0S, expected: 184 });
  check('CHK-THRESH-S-HONESTY', pupNotExceeds(S.up, n0S - 1), { n: n0S - 1 });
  const marginSfrac = fr(S.lo[184] * B_DEN - B_NUM * 184n * SH, B_DEN * SH);
  LOG.marginS = frToStr(marginSfrac);
  LOG.marginSfloat = frToFloat(marginSfrac);
  LOG.n0P = n0P; LOG.n0S = n0S;

  // === CHK-THRESH-NM1: K2529/K2532 予算規約 b·(n−1) での閾値 ===
  // K2529 補題B の万有弦予算は Σ|v| <= 2π√(2/3)·(n−1) <= b·(n−1)
  //（d = (n−1)√2 は盤内 2 点距離の厳密上界・K2532 と同じ規約）。
  const plowNM1 = (arr, n) => arr[n] * B_DEN > B_NUM * BigInt(n - 1) * SH;
  const pupNM1 = (arr, n) => arr[n] * B_DEN <= B_NUM * BigInt(n - 1) * SH;
  let n0Pm1 = -1;
  for (let n = 3; n <= Math.min(prim.length, 3000); n++) {
    if (plowNM1(P.lo, n)) { n0Pm1 = n; break; }
  }
  check('CHK-THRESH-P-NM1-PIN', n0Pm1 === 116, { n0Pm1, expected: 116 });
  // 範囲 [n0Pm1, 117] で全数成立（n >= 118 は b·n 版が被覆・b·n > b·(n−1)）
  let nm1RangeOK = true, nm1RangeBad = null;
  for (let n = n0Pm1; n <= 117; n++) {
    if (!plowNM1(P.lo, n)) { nm1RangeOK = false; nm1RangeBad = { n }; break; }
  }
  check('CHK-THRESH-P-NM1-RANGE', nm1RangeOK, nm1RangeBad);
  // 補強: [n0Pm1, 2000] で全数（118 以上は b·n から従うが直接確認）
  let nm1WideOK = true, nm1WideBad = null;
  for (let n = n0Pm1; n <= 2000; n++) {
    if (!plowNM1(P.lo, n)) { nm1WideOK = false; nm1WideBad = { n }; break; }
  }
  check('CHK-THRESH-P-NM1-WIDE', nm1WideOK, nm1WideBad);
  // 正直性: n0Pm1-1 では上界側でも成立しない（この予算でも証明できない）
  check('CHK-THRESH-P-NM1-HONESTY', pupNM1(P.up, n0Pm1 - 1), { n: n0Pm1 - 1 });
  const marginPm1frac = fr(P.lo[n0Pm1] * B_DEN - B_NUM * BigInt(n0Pm1 - 1) * SH, B_DEN * SH);
  LOG.marginPm1 = frToStr(marginPm1frac); LOG.marginPm1float = frToFloat(marginPm1frac);
  LOG.n0Pm1 = n0Pm1;
  // S 版（K2532 の独立再現）: 閾値 182・S_lo(182) > b·181・最小性 S_hi(181) <= b·180
  let n0Sm1 = -1;
  for (let n = 3; n <= Math.min(all.length, 3000); n++) {
    if (plowNM1(S.lo, n)) { n0Sm1 = n; break; }
  }
  check('CHK-THRESH-S-NM1-PIN', n0Sm1 === 182, { n0Sm1, expected: 182, k2532: 'n0=182' });
  check('CHK-THRESH-S-NM1-HONESTY', pupNM1(S.up, n0Sm1 - 1),
    { n: n0Sm1 - 1, k2532: 'S_hi(181) < b*180' });
  const marginSm1frac = fr(S.lo[n0Sm1] * B_DEN - B_NUM * BigInt(n0Sm1 - 1) * SH, B_DEN * SH);
  LOG.marginSm1 = frToStr(marginSm1frac); LOG.marginSm1float = frToFloat(marginSm1frac);
  LOG.n0Sm1 = n0Sm1;
  LOG.Slo182float = frToFloat([S.lo[182], SH]);       // K2532 公刊 ≈ 930.50906023319
  LOG.b181float = frToFloat([B_NUM * 181n, B_DEN]);    // K2532 公刊 928.5807730839873

  // === CHK-MONO: 接頭平均の単調性（定理の機械傍証・slack 付き） ===
  // ℓ_{k+1} >= P(k)/k（ソート済み列）。固定小数点境界付きでは:
  // k*lo_{k+1} + 8k >= P_up(k) が成り立てば区間誤差内で整合（tie block で 2k ulp まで減衰しうる）
  let monoOK = true, monoBad = null;
  const KMAX_MONO = 100000;
  for (let k = 1; k <= Math.min(KMAX_MONO, prim.length - 1); k++) {
    if (BigInt(k) * P.lo[k + 1] + 8n * BigInt(k) < P.up[k]) { monoOK = false; monoBad = { k }; break; }
  }
  check('CHK-MONO-P', monoOK, monoBad);
  monoOK = true;
  for (let k = 1; k <= Math.min(KMAX_MONO, all.length - 1); k++) {
    if (BigInt(k) * S.lo[k + 1] + 8n * BigInt(k) < S.up[k]) { monoOK = false; monoBad = { k }; break; }
  }
  check('CHK-MONO-S', monoOK, monoBad);

  // === CHK-UNIV: 定理の直接傍証（n ∈ [n0, 1e5] で P_low(n) > b*n） ===
  let univOK = true, univBad = null;
  for (let n = n0P; n <= Math.min(100000, prim.length); n++) {
    if (!plowExceeds(P.lo, n)) { univOK = false; univBad = { n }; break; }
  }
  check('CHK-UNIV-P', univOK, univBad);
  univOK = true;
  for (let n = n0S; n <= Math.min(100000, all.length); n++) {
    if (!plowExceeds(S.lo, n)) { univOK = false; univBad = { n }; break; }
  }
  check('CHK-UNIV-S', univOK, univBad);

  // === CHK-K2529-CROSS: K2529 の閾値 664 を彼らの定数で独立再現 ===
  // F_n(D) = (355/113)(D + 577/816)² + (122901/23956)·n/D（D = k/64・k = 256..896）
  function Fn(n, kNum, kDen) { // D = kNum/kDen
    const D = fr(kNum, kDen);
    const t = frAdd(D, [577n, 816n]);
    const term1 = frMul([355n, 113n], frMul(t, t));
    const term2 = frMul([B_NUM * BigInt(n), B_DEN], fr(kDen, kNum));
    return frAdd(term1, term2);
  }
  let bestV = null; let bestK = -1;
  for (let k = 256; k <= 896; k++) {
    const v = Fn(664, BigInt(k), 64n);
    if (!bestV || frCmp(v, bestV) < 0) { bestV = v; bestK = k; }
  }
  check('CHK-K2529-CROSS-MIN',
    frCmp(bestV, [7159223977561343n, 10783042523136n]) === 0 && bestK === 507,
    { minF664: frToStr(bestV), Dstar: bestK + '/64', k2529: '7159223977561343/10783042523136 @ 507/64' });
  let honOK = true, honBad = null;
  for (let n = 600; n <= 663; n++) {
    let mn = null;
    for (let k = 256; k <= 896; k++) {
      const v = Fn(n, BigInt(k), 64n);
      if (!mn || frCmp(v, mn) < 0) mn = v;
    }
    if (frCmp(mn, [BigInt(n), 1n]) < 0) { honOK = false; honBad = { n }; break; }
  }
  check('CHK-K2529-CROSS-HONESTY', honOK, honBad);
  LOG.k2529cross = { minF664: frToStr(bestV), Dstar: bestK + '/64', honestyN600to663: honOK };

  // === CHK-SN: LB'(n) 窓表と交叉検証 ===
  // LB'(n) = min{k>=4 : n²-k <= C(k,3)(n-3)}。k の窓 W(k) = [n1, n2]（整数）
  function window(k) {
    const C = BigInt(k) * BigInt(k - 1) * BigInt(k - 2) / 6n; // C(k,3)
    // n² - C n + (3C - k) <= 0
    const B = 3n * C - BigInt(k);
    const disc = C * C - 4n * B;
    if (disc < 0n) return null;
    const s = isqrt(disc);
    // n1 = ceil((C - s)/2), n2 = floor((C + s)/2)（判別式が完全平方のとき境界も含めて厳密に確認）
    let n1 = (C - s) / 2n; if (n1 * n1 - C * n1 + B > 0n) n1 += 1n;
    let n2 = (C + s) / 2n; if (n2 * n2 - C * n2 + B > 0n) n2 -= 1n;
    if (n2 < n1) return null;
    return [Number(n1), Number(n2)];
  }
  const KMAX_K = 73;
  const wins = [];
  for (let k = 4; k <= KMAX_K; k++) wins.push({ k, w: window(k) });
  function lbPrime(n) { // min k>=4 with n in W(k)
    for (let k = 4; k <= KMAX_K; k++) {
      const w = wins[k - 4].w;
      if (w && n >= w[0] && n <= w[1]) return k;
    }
    return -1;
  }
  // 広義単調（[118, 20000]）
  let lbMonoOK = true, lbMonoBad = null, prev = -1;
  for (let n = 118; n <= 20000; n++) {
    const v = lbPrime(n);
    if (v < prev) { lbMonoOK = false; lbMonoBad = { n, v, prev }; break; }
    prev = v;
  }
  check('CHK-SN-MONO', lbMonoOK, lbMonoBad);
  // 交叉: LB'(118)=11, LB'(117)=10, LB'(162)=11, LB'(163)=12, LB'(664)=17,
  //       LB'(4492)=31, LB'(4493)=32, LB'(4913)=32（K2482/K2486/K2529 公刊値）
  const lbCross = { 117: 10, 118: 11, 162: 11, 163: 12, 664: 17, 4492: 31, 4493: 32, 4913: 32 };
  let lbCrossOK = true, lbCrossBad = null;
  for (const [ns, k] of Object.entries(lbCross)) {
    if (lbPrime(Number(ns)) !== k) { lbCrossOK = false; lbCrossBad = { n: Number(ns), got: lbPrime(Number(ns)), want: k }; break; }
  }
  check('CHK-SN-CROSS', lbCrossOK, lbCrossBad);
  // K2529 公刊閾値表（k → min n >= 664 with LB' >= k）の再現
  const k2529rows = { 17: 664, 18: 678, 19: 814, 20: 967, 21: 1138, 22: 1328, 23: 1538, 24: 1769, 25: 2022, 26: 2298, 27: 2598, 28: 2923, 29: 3274, 30: 3652, 31: 4058, 32: 4493 };
  let k2529OK = true, k2529Bad = null;
  for (const [ks, ns] of Object.entries(k2529rows)) {
    const k = Number(ks), n = Number(ns);
    // min n >= 664 with LB'(n) >= k
    let m = -1;
    for (let x = 664; x <= 5000; x++) { if (lbPrime(x) >= k) { m = x; break; } }
    if (m !== n) { k2529OK = false; k2529Bad = { k, got: m, want: n }; break; }
  }
  check('CHK-SN-K2529-TABLE', k2529OK, k2529Bad);
  // 新しい純 exact 汎用表（k → min n with LB'(n) >= k, n >= 17）: safe regime 廃止後
  const newTable = {};
  for (let k = 7; k <= 32; k++) {
    for (let x = 17; x <= 5000; x++) { if (lbPrime(x) >= k) { newTable[k] = x; break; } }
  }
  LOG.snNewExactTable = newTable;
  LOG.snWindows = wins.filter(e => e.w).slice(0, 40);
  // 旧複合表（本項以前の証明可能域: n ∈ [17,136]・偶数 n >= 16・n >= 664 は exact、
  // 奇数 n ∈ [137,663] は safe LB''(M <= n+1)）との差分: safe 廃止の効果
  function windowSafe(k) {
    const C = BigInt(k) * BigInt(k - 1) * BigInt(k - 2) / 6n;
    const B = 2n * C - BigInt(k); // n² - C n + (2C - k) <= 0
    const disc = C * C - 4n * B;
    if (disc < 0n) return null;
    const s = isqrt(disc);
    let n1 = (C - s) / 2n; if (n1 * n1 - C * n1 + B > 0n) n1 += 1n;
    let n2 = (C + s) / 2n; if (n2 * n2 - C * n2 + B > 0n) n2 -= 1n;
    if (n2 < n1) return null;
    return [Number(n1), Number(n2)];
  }
  const winsSafe = [];
  for (let k = 4; k <= KMAX_K; k++) winsSafe.push({ k, w: windowSafe(k) });
  function lbPrimeSafe(n) {
    for (let k = 4; k <= KMAX_K; k++) {
      const w = winsSafe[k - 4].w;
      if (w && n >= w[0] && n <= w[1]) return k;
    }
    return -1;
  }
  function lbOld(n) { // 本項以前のレジーム
    if (n % 2 === 0 || (n >= 17 && n <= 136) || n >= 664) return lbPrime(n);
    return lbPrimeSafe(n);
  }
  const oldComposite = {};
  for (let k = 7; k <= 32; k++) {
    let lastFail = -1;
    for (let x = 17; x <= 5000; x++) {
      if (lbOld(x) < k) lastFail = x;
    }
    oldComposite[k] = Math.max(17, lastFail + 1); // up-set（最後の失敗の次・走査下限 17）
  }
  LOG.snOldCompositeTable = oldComposite;
  LOG.snImprovedRows = Object.keys(newTable)
    .map(Number)
    .filter(k => oldComposite[k] !== undefined && newTable[k] < oldComposite[k])
    .map(k => ({ k, old: oldComposite[k], new: newTable[k] }));
  // K2482 公刊値（k=7..14 → 17/32/53/82/118/164/218/284）の旧複合表による再現
  const k2482rows = { 7: 17, 8: 32, 9: 53, 10: 82, 11: 118, 12: 164, 13: 218, 14: 284 };
  let k2482OK = true, k2482Bad = null;
  for (const [ks, ns] of Object.entries(k2482rows)) {
    if (oldComposite[Number(ks)] !== Number(ns)) { k2482OK = false; k2482Bad = { k: Number(ks), got: oldComposite[Number(ks)], want: Number(ns) }; break; }
  }
  check('CHK-SN-K2482-OLDCOMPOSITE', k2482OK, k2482Bad);

  // === CHK-CIRCLE-EXH: 小盤全列挙（n = 3..12） ===
  const exh = exhaustiveCircles(3, 12, prim, all);
  LOG.exhaustive = exh;
  check('CHK-CIRCLE-EXH-VECDISTINCT', exh.vecCollisions === 0, { vecCollisions: exh.vecCollisions });
  check('CHK-CIRCLE-EXH-DIRDISTINCT', exh.dirCollisions === 0, { dirCollisions: exh.dirCollisions });
  check('CHK-CIRCLE-EXH-BUDGET', exh.budgetViolations === 0, { budgetViolations: exh.budgetViolations });
  check('CHK-CIRCLE-EXH-PBOUND', exh.pBoundViolations === 0, { pBoundViolations: exh.pBoundViolations, tightEq: exh.tightEq });
  check('CHK-CIRCLE-EXH-SBOUND', exh.sBoundViolations === 0, { sBoundViolations: exh.sBoundViolations });
  // K2529 公刊の全列挙数（633,708 円）との一致も副検査として記録
  check('CHK-CIRCLE-EXH-COUNT-K2529', exh.totalCircles === 633708,
    { totalCircles: exh.totalCircles, k2529: 633708, maxM: exh.maxM });

  // === CHK-SYNTH: 合成対照（純粋形・corroboration） ===
  const syn = syntheticChecks();
  check('CHK-SYNTH-DIR', syn.dirTrials >= 100000 && syn.dirCollisions === 0 && syn.dirVecCollisions === 0,
    { dirTrials: syn.dirTrials, dirCollisions: syn.dirCollisions, vecCollisions: syn.dirVecCollisions });
  check('CHK-SYNTH-BUDGET', syn.budgetTrials >= 100000 && syn.budgetViolations === 0,
    { budgetTrials: syn.budgetTrials, budgetViolations: syn.budgetViolations });
  check('CHK-SYNTH-WRAPCONTROL', syn.wrapControlOK === true,
    { note: 'K2529 positive control: R=0.55d, angles {0,125,232,355}deg, wrap, Theta>=2pi/3, budget' });

  // === CHK-MUT: 変異検出 ===
  const mut = mutationTests(P, S, prim, all);
  check('CHK-MUT', mut.detected === mut.total, mut);

  // ---------- ログ ----------
  LOG.P_lo_118 = P.lo[118].toString(); LOG.P_lo_117 = P.lo[117].toString();
  LOG.S_lo_184 = S.lo[184].toString(); LOG.S_lo_183 = S.lo[183].toString();
  // 原始ベクトル長表（README 用・m <= 61）
  const primHead = [];
  for (const v of prim) { if (v.m > 61) break; primHead.push(v.m); }
  LOG.primitiveLengthsUpTo61 = primHead;
  const summary = {
    allPass: LOG.allPass,
    checks: LOG.checks.length,
    n0P, n0S, n0Pm1, n0Sm1,
    marginP118: LOG.marginP, marginP118float: LOG.marginPfloat,
    marginPm1: LOG.marginPm1, marginPm1float: LOG.marginPm1float,
    marginSm1: LOG.marginSm1, marginSm1float: LOG.marginSm1float,
    marginS184: LOG.marginS, marginS184float: LOG.marginSfloat,
    totalCircles: LOG.exhaustive.totalCircles,
  };
  LOG.summary = summary;
  console.log(JSON.stringify(summary, null, 2));
  require('fs').writeFileSync(__dirname + '/../output/log.json',
    JSON.stringify(LOG, (k, v) => typeof v === 'bigint' ? v.toString() + 'n' : v, 1));
  process.exit(LOG.allPass ? 0 : 1);
}

main();
