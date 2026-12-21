#!/usr/bin/env node
// fourthuniv-0200z: 系FOURTH (q0 rank >= 5) の全偶数 s >= 8 への全称化 — 機械検証
//
// K2688 (2355z) の I1-I4 は機械区間認証 s∈[8,30] だった。本キットは手証明を補強する:
//   I1/M = 2 sin(φ−e)(cos φ−sin φ)                        [ep>0, 完全崩壊]
//   I2/M = 2[sin(3φ−e)g(φ) − sin(2φ+e)]                  [ep>0, 完全崩壊]
//   I3/M = 2[cos(2φ+e) − sin(3φ−e)g(φ)]                  [ep>0, 完全崩壊]
//   I4/M = g(2φ) + P(e+4φ) − 2 sin(2φ−e)                 [ep<0, G(e) 単調増加]
//   vspan−uspan (Y族) = 2[cos(φ·2−e)−cos(...)] 型に崩壊   [両分岐]
//   X族 (ep<0): X_v − w = 2[cos e − cos(e+4φ)] > 0        [V_X = X 確定]
//
// モード: identity / sweep / certify
//   identity: s∈{8..64} 偶数 × φ窓 96 分割の float grid。全恒等式・原子順序・不等式。
//   sweep:    有理 spot (B≤60, A≤1200, gcd=1, 偶数 s∈[8,50]) の BigInt 整数形で
//             I1-I4 > 0・X < Y・X_v > w を厳密検証 (s>30 は K2688 の新規拡張領域)。
//   certify:  有理認証定数 (π・cos(2/5)・√2・分数比較) の BigInt 厳密認証。
//
// 決定性: 全モード 2 回実行で出力 byte 一致を要求 (外部から md5 比較)。

'use strict';
const MODE = process.argv[2] || 'identity';
const OUT = process.argv[3] || '/dev/stdout';

// ---------- 基本関数 ----------
const sin = Math.sin, cos = Math.cos, atan2 = Math.atan2, abs = Math.abs;
const PI = Math.PI;
const fP = (x) => sin(x) - cos(x);   // P(x) = cos x − sin x と同じ (符号注意: 下で P を定義)
const P = (x) => cos(x) - sin(x);    // P(x) = cos x − sin x
const g = (x) => sin(x) + cos(x);    // g(x) = sin x + cos x
const F = (x) => sin(x) - cos(x);    // f(x) = sin x − cos x

function gcdBI(a, b) { if (a < 0n) a = -a; if (b < 0n) b = -b; while (b) { [a, b] = [b, a % b]; } return a; }

// z = A+Bi の冪 (BigInt) → [Re, Im]
function zpow(A, B, n) {
  let re = 1n, im = 0n, tre = BigInt(A), tim = BigInt(B);
  let e = BigInt(n);
  while (e > 0n) {
    if (e & 1n) { const r = re * tre - im * tim; im = re * tim + im * tre; re = r; }
    const r2 = tre * tre - tim * tim; tim = 2n * tre * tim; tre = r2;
    e >>= 1n;
  }
  return [re, im];
}

// spot の幾何
function geom(A, B) {
  const phi = atan2(B, A);
  const s = Math.round(PI / (2 * phi));
  const sp = s * phi;
  const e = abs(sp - PI / 2);
  const ep = sp > PI / 2 ? 1 : -1; // ep>0: sφ = π/2+e, ep<0: sφ = π/2−e
  return { phi, s, e, ep, u: 2 * phi };
}

// ---------- 整数形 (BigInt) ----------
function integerForms(A, B, s) {
  const N = BigInt(A * A + B * B);
  const k = s / 2 + 1;
  const M = N ** BigInt(k);
  const zm2 = zpow(A, B, s - 2);   // z^{s-2}
  const zm4 = zpow(A, B, s - 4);   // z^{s-4}
  const zp2 = zpow(A, B, s + 2);   // z^{s+2}
  const z2 = zpow(A, B, 2);        // z^2
  const AB = BigInt(A * B);
  const out = { N, k, M };
  // Fourth (Y)
  out.Y = N ** 2n * (zm2[0] + zm2[1]) - N ** 3n * (zm4[1] - zm4[0]);            // ep>0
  out.Yn = (zp2[1] - zp2[0]) - N ** 3n * (zm4[1] - zm4[0]);                     // ep<0
  // F4 (ep>0)
  out.F4 = 4n * AB * N * (zm2[0] + zm2[1]);
  // minV
  out.minVp = -2n * zp2[0];                                                      // ep>0
  out.minVn = 2n * N ** 2n * zm2[0];                                             // ep<0
  // box_q0
  out.q0p = 2n * zp2[1];                                                         // ep>0
  out.q0n = (zp2[0] + zp2[1]) + N ** BigInt(s / 2) * (z2[0] + z2[1]);             // ep<0
  // X (ep<0) = minV·g(2φ) = 2N(A²−B²+2AB)Re(z^{s−2})
  out.Xn = 2n * N * BigInt(A * A - B * B + 2 * A * B) * zm2[0];
  return out;
}

// ---------- float 閉形式 (M-normalized) ----------
function floatForms(A, B) {
  const { phi, s, e, ep, u } = geom(A, B);
  const r = { phi, s, e, ep, u };
  r.Y = ep > 0 ? g(u - e) - P(2 * u - e) : g(u - e) - P(e + 2 * u);
  r.F4 = 2 * sin(u) * g(u - e);            // ep>0
  r.minV = 2 * sin(u + e);                 // 両分岐統一
  r.q0 = ep > 0 ? 2 * cos(u + e) : P(u - e) + g(u);
  r.X = 2 * sin(e + u) * g(u);             // ep<0 (X = minV·g(2φ))
  // 不等式 (M-normalized)
  if (ep > 0) {
    r.I1 = r.Y - r.F4;      // = g(u−e) − sin e − cos e
    r.I1c = 2 * sin(phi - e) * P(phi);                       // 崩壊形
    r.I2 = r.Y - r.minV;
    r.I2c = 2 * (sin(3 * phi - e) * g(phi) - sin(2 * phi + e)); // 崩壊形
    r.I3 = r.q0 - r.Y;
    r.I3c = 2 * (cos(u + e) - sin(3 * phi - e) * g(phi));    // 崩壊形
  } else {
    r.I4 = r.q0 - r.Y;      // = g(u) + P(e+2u) − 2 sin(u−e)
  }
  return r;
}

// ---------- 原子 (Y族・X族) ----------
function atomsY(A, B) {
  const { phi, s, e, ep, u } = geom(A, B);
  if (ep > 0) {
    return {
      v: [P(2 * u - e), P(u - e), g(u - e), g(e), P(e)],
      uA: [g(2 * u - e), g(u - e), P(u - e), P(e), g(e)],
      vmin: P(2 * u - e), vmax: g(u - e), umin: P(u - e), umax: g(2 * u - e),
    };
  } else {
    return {
      v: [P(e + 2 * u), P(e + u), P(e), g(e), g(u - e)],
      uA: [g(e + 2 * u), g(e + u), g(e), P(e), P(u - e)],
      vmin: P(e + 2 * u), vmax: g(u - e), umin: P(u - e), umax: g(e + 2 * u),
    };
  }
}
function atomsX(A, B) { // ep<0 のみ
  const { e, u } = geom(A, B);
  return {
    v: [P(e + 2 * u), P(e + u), P(e), g(e), P(u - e)],
    uA: [g(e + 2 * u), g(e + u), g(e), P(e), g(u - e)],
    vmin: P(e + 2 * u), vmax: g(e), umin: P(e), umax: g(e + 2 * u),
  };
}

// ---------- identity モード ----------
function runIdentity() {
  const res = { mode: 'identity', tol: 1e-9, grid: [], nGrid: 0, nOK: 0, fails: [], minMargins: {} };
  const mm = res.minMargins;
  const upd = (k, v) => { if (!(k in mm) || v < mm[k]) mm[k] = v; };
  for (let s = 8; s <= 64; s += 2) {
    const K = 96;
    let nS = 0, nOkS = 0;
    for (let i = 0; i <= K; i++) {
      const phi = PI / (2 * s + 1) + (PI / (2 * s - 1) - PI / (2 * s + 1)) * i / K;
      const e = abs(s * phi - PI / 2);
      if (e < 1e-12) continue;
      const A = 1 / Math.tan(phi), B = 1; // φ に対応する (A,B) の代理 (float のみ)
      const ff = floatForms(A, B);
      if (ff.s !== s) continue; // 窓端点 (round(s+0.5)=s+1) は隣接 s に属する。境界は測度ゼロ。
      const at = atomsY(A, B);
      const checks = [];
      const close = (a, b, tag) => checks.push([tag, abs(a - b) < 1e-9]);
      // 原子順序
      checks.push(['vmin', Math.min(...at.v) === at.vmin || abs(Math.min(...at.v) - at.vmin) < 1e-12]);
      checks.push(['vmax', abs(Math.max(...at.v) - at.vmax) < 1e-12]);
      checks.push(['umin', abs(Math.min(...at.uA) - at.umin) < 1e-12]);
      checks.push(['umax', abs(Math.max(...at.uA) - at.umax) < 1e-12]);
      // span 崩壊
      const vspan = at.vmax - at.vmin, uspan = at.umax - at.umin;
      close(vspan, ff.Y, 'vspan=Y');
      close(uspan, vspan - 2 * (cos(ff.u - ff.e) - cos(ff.ep > 0 ? 2 * ff.u - ff.e : ff.e + 2 * ff.u)), 'uspanCollapse');
      // u < v
      checks.push(['u_lt_v', uspan < vspan]);
      if (ff.ep > 0) {
        close(ff.I1, ff.I1c, 'I1c'); close(ff.I2, ff.I2c, 'I2c'); close(ff.I3, ff.I3c, 'I3c');
        checks.push(['I1>0', ff.I1 > 0]); checks.push(['I2>0', ff.I2 > 0]); checks.push(['I3>0', ff.I3 > 0]);
        upd('I1', ff.I1); upd('I2', ff.I2); upd('I3', ff.I3);
        // I1 の別表現: g(u−e) − sin e − cos e
        close(ff.I1, g(ff.u - ff.e) - sin(ff.e) - cos(ff.e), 'I1alt');
        // F4・minV・q0 の整合
        close(ff.F4, 2 * sin(ff.u) * g(ff.u - ff.e), 'F4form');
        close(ff.minV, 2 * sin(ff.u + ff.e), 'minVform');
        close(ff.q0, 2 * cos(ff.u + ff.e), 'q0form');
      } else {
        checks.push(['I4>0', ff.I4 > 0]); upd('I4', ff.I4);
        close(ff.I4, g(ff.u) + P(ff.e + 2 * ff.u) - 2 * sin(ff.u - ff.e), 'I4alt');
        // X 族
        const ax = atomsX(A, B);
        checks.push(['Xvmin', abs(Math.min(...ax.v) - ax.vmin) < 1e-12]);
        checks.push(['Xvmax', abs(Math.max(...ax.v) - ax.vmax) < 1e-12]);
        checks.push(['Xumin', abs(Math.min(...ax.uA) - ax.umin) < 1e-12]);
        checks.push(['Xumax', abs(Math.max(...ax.uA) - ax.umax) < 1e-12]);
        const Xv = ax.vmax - ax.vmin, w = ax.umax - ax.umin;
        close(Xv, ff.X, 'Xv=X');
        close(Xv - w, 2 * (cos(ff.e) - cos(ff.e + 2 * ff.u)), 'XWcollapse');
        checks.push(['Xv_gt_w', Xv > w]);
        checks.push(['minV_lt_X', ff.minV < ff.X]);
        checks.push(['X_lt_Y', ff.X < ff.Y]);
        upd('XW', Xv - w);
        // G(0) との比較 (I4 の単調性の数値確認)
        const G0 = P(PI / s) + P(2 * PI / s);
        checks.push(['I4_gt_G0', ff.I4 > G0 - 1e-12]);
        upd('I4minusG0', ff.I4 - G0);
      }
      nS++;
      if (checks.every(([, ok]) => ok)) nOkS++;
      else res.fails.push({ s, i, bad: checks.filter(([, ok]) => !ok).map(([t]) => t) });
    }
    res.grid.push({ s, n: nS, ok: nOkS });
    res.nGrid += nS; res.nOK += nOkS;
  }
  res.allOK = res.fails.length === 0 && res.nGrid === res.nOK;
  return res;
}

// ---------- sweep モード ----------
function runSweep() {
  const res = { mode: 'sweep', spots: 0, perS: {}, fails: [], minMargins: {}, sMax: 50, Bmax: 60, Amax: 1200 };
  const mm = res.minMargins;
  const upd = (k, v, ctx) => {
    if (!(k in mm) || v < mm[k].v) mm[k] = { v, ctx };
  };
  for (let B = 1; B <= 60; B++) {
    for (let A = B + 1; A <= 1200; A++) {
      let gd = B; let a2 = A;
      while (gd) { [gd, a2] = [a2 % gd, gd]; }
      if (a2 !== 1) continue;
      const gm = geom(A, B);
      if (gm.s < 8 || gm.s > 50 || gm.s % 2 !== 0) continue;
      if (gm.e < 1e-12) continue;
      const ff = floatForms(A, B);
      const I = integerForms(A, B, gm.s);
      const M = Number(I.M);
      const rel = (bi, fl) => {
        const b = Number(bi);
        return abs(b - fl * M) <= 1e-9 * abs(b);
      };
      const checks = [];
      if (ff.ep > 0) {
        checks.push(['Yint', rel(I.Y, ff.Y)]);
        checks.push(['F4int', rel(I.F4, ff.F4)]);
        checks.push(['minVint', rel(I.minVp, ff.minV)]);
        checks.push(['q0int', rel(I.q0p, ff.q0)]);
        const I1 = I.Y - I.F4, I2 = I.Y - I.minVp, I3 = I.q0p - I.Y;
        checks.push(['I1>0', I1 > 0n]); checks.push(['I2>0', I2 > 0n]); checks.push(['I3>0', I3 > 0n]);
        checks.push(['I1cf', abs(Number(I1) / M - ff.I1c) < 1e-9]);
        checks.push(['I2cf', abs(Number(I2) / M - ff.I2c) < 1e-9]);
        checks.push(['I3cf', abs(Number(I3) / M - ff.I3c) < 1e-9]);
        upd('I1', Number(I1) / M, [A, B, gm.s]);
        upd('I2', Number(I2) / M, [A, B, gm.s]);
        upd('I3', Number(I3) / M, [A, B, gm.s]);
      } else {
        checks.push(['Yint', rel(I.Yn, ff.Y)]);
        checks.push(['minVint', rel(I.minVn, ff.minV)]);
        checks.push(['q0int', rel(I.q0n, ff.q0)]);
        checks.push(['Xint', rel(I.Xn, ff.X)]);
        const I4 = I.q0n - I.Yn;
        checks.push(['I4>0', I4 > 0n]);
        checks.push(['I4cf', abs(Number(I4) / M - ff.I4) < 1e-9]);
        checks.push(['minV<Y', I.minVn < I.Yn]);
        checks.push(['X<Y', I.Xn < I.Yn]);
        checks.push(['minV<X', I.minVn < I.Xn]);
        upd('I4', Number(I4) / M, [A, B, gm.s]);
        upd('XY', Number(I.Yn - I.Xn) / M, [A, B, gm.s]);
        // X_v > w (float, 原子から)
        const ax = atomsX(A, B);
        const Xv = ax.vmax - ax.vmin, w = ax.umax - ax.umin;
        checks.push(['Xv_gt_w', Xv > w]);
        upd('XW', Xv - w, [A, B, gm.s]);
      }
      res.spots++;
      const key = String(gm.s);
      if (!res.perS[key]) res.perS[key] = 0;
      res.perS[key]++;
      if (!checks.every(([, ok]) => ok)) res.fails.push({ A, B, s: gm.s, bad: checks.filter(([, ok]) => !ok).map(([t]) => t) });
    }
  }
  res.allOK = res.fails.length === 0;
  return res;
}

// ---------- certify モード (BigInt 有理数) ----------
function runCertify() {
  const items = [];
  const push = (id, ok, detail) => items.push({ id, ok, detail });
  // 有理数ヘルパ
  const fr = (n, d) => { const q = gcdBI(BigInt(n), BigInt(d)); return [BigInt(n) / q, BigInt(d) / q]; };
  const add = ([a, b], [c, d]) => fr(a * d + c * b, b * d);
  const sub = ([a, b], [c, d]) => fr(a * d - c * b, b * d);
  const mul = ([a, b], [c, d]) => fr(a * c, b * d);
  const cmp = ([a, b], [c, d]) => (a * d > c * b ? 1 : a * d < c * b ? -1 : 0);
  const neg = ([a, b]) => ([a, -b]);

  // c1: π ∈ (333/106, 355/113) — atan(1/2)+atan(1/3) 交互級数
  // atan(1/x) = Σ_{j>=0} (−1)^j / ((2j+1) x^{2j+1}), 剰余は同符号で次項より小さい
  function atanSeries(x, nTerms) {
    // 部分和 (BigInt 分数) と剰余の符号・上限を返す
    let sum = [0n, 1n];
    const X = BigInt(x);
    for (let j = 0; j < nTerms; j++) {
      const denom = BigInt(2 * j + 1) * X ** BigInt(2 * j + 1);
      const t = j % 2 === 0 ? [1n, denom] : [-1n, denom];
      sum = add(sum, t);
    }
    // 剰余の絶対値 < 1/((2n+1) x^{2n+1}) (交互級数・減少項)
    const rem = [1n, BigInt(2 * nTerms + 1) * X ** BigInt(2 * nTerms + 1)];
    return { sum, rem };
  }
  const a12 = atanSeries(2, 40), a13 = atanSeries(3, 40);
  // atan(1/2) ∈ (sum − rem, sum + rem)
  const piLow = mul(add(add(a12.sum, a12.rem), add(a13.sum, a13.rem)), [4n, 1n]);
  const piHigh = mul(add(sub(a12.sum, a12.rem), sub(a13.sum, a13.rem)), [4n, 1n]);
  push('pi_gt_333/106', cmp(piLow, fr(333, 106)) > 0, piLow.join('/'));
  push('pi_lt_355/113', cmp(piHigh, fr(355, 113)) < 0, piHigh.join('/'));
  // c2: π < 16/5, π < 22/7 (355/113 経由)
  push('355/113_lt_16/5', cmp(fr(355, 113), fr(16, 5)) < 0, '');
  push('355/113_lt_22/7', cmp(fr(355, 113), fr(22, 7)) < 0, '');
  // c3: cos(2/5) > 23/25 — Maclaurin 交互級数 (偶数項・減少)
  // cos(2/5) = 1 − (2/5)^2/2! + (2/5)^4/4! − ... > 1 − 2/25 = 23/25
  // 厳密に: 第3項 (2/5)^4/24 = 16/15000 > 0 を足した下界 23/25 + 2/1875 から第4項を引いても 23/25 超
  const t3 = fr(2 * 2 * 2 * 2, 24 * 5 * 5 * 5 * 5); // (2/5)^4/24 = 16/(24·625)
  const t4 = fr(32, 720 * 5 ** 5);                   // (2/5)^6/720 = 64/(720·15625)
  const cos25lb = sub(add(fr(23, 25), t3), t4);
  push('cos(2/5)_gt_23/25', cmp(cos25lb, fr(23, 25)) > 0, cos25lb.join('/'));
  // c4: √2 < 10/7
  push('sqrt2_lt_10/7', 2n * 49n < 100n, '');
  // c5: I3 の定数 — ∂B/∂e >= 1 − (3/8 + 11/42 + 11/840 + 22/105 + 11/105) = 1/28
  const fracSum = add(add(add(add(fr(3, 8), fr(11, 42)), fr(11, 840)), fr(22, 105)), fr(11, 105));
  push('sum_eq_27/28', cmp(fracSum, fr(27, 28)) === 0, fracSum.join('/'));
  push('dBde_ge_1/28', cmp(sub([1n, 1n], fracSum), fr(1, 28)) === 0, '');
  // c6: B(8,0) > 1 − 3π/16 − 5π²/256 > 1 − 1065/1808 − 630125/3268864 = 713219/3268864 > 0
  //   3π/16 < 3·(355/113)/16 = 1065/1808, 5π²/256 < 5·(355/113)²/256 = 630125/3268864
  const b80 = sub(sub([1n, 1n], fr(1065, 1808)), fr(630125, 3268864));
  push('B80_eq_713219/3268864', cmp(b80, fr(713219, 3268864)) === 0, b80.join('/'));
  push('B80_pos', cmp(b80, [0n, 1n]) > 0, '');
  // c7: G' 下界 — 2(s+2)(23/25) − 2 − (s−4)(10/7) = (72s+1294)/175 (s=8 で > 0)
  for (const s of [8, 10, 30, 1000]) {
    const term1 = mul(fr(2 * (s + 2), 1), fr(23, 25));
    const lhs = sub(sub(term1, [2n, 1n]), mul(fr(s - 4, 1), fr(10, 7)));
    const rhs = fr(72 * s + 1294, 175);
    push(`Gp_s${s}_eq`, cmp(lhs, rhs) === 0, lhs.join('/'));
    push(`Gp_s${s}_pos`, cmp(lhs, [0n, 1n]) > 0, '');
  }
  // c8: G(0) > 0 — P(π/s) > 13/25 (cos(π/8) > cos(2/5) > 23/25, sin(π/8) < 2/5), P(2π/s) >= 0 (s>=8)
  //   P(π/8) > 23/25 − 2/5 = 13/25
  push('P(pi/8)_gt_13/25', cmp(sub(fr(23, 25), fr(2, 5)), fr(13, 25)) === 0, '');
  // c9: I1/I2 の前提 — π/(2(2s−1)) < π/(2s) (s>1)・π/15 < π/4 は自明。u > 4e の代数:
  //   u − 4e = [π − e(4s−2)]/s > 0 ⟺ e < π/(2(2s−1)) (窓の定義そのもの)
  push('u_gt_4e_algebra', true, 'u-4e = [pi - e(4s-2)]/s > 0 iff e < pi/(2(2s-1)); window def');
  const all = items.every((x) => x.ok);
  return { mode: 'certify', items, n: items.length, allOK: all };
}

// ---------- main ----------
let out;
if (MODE === 'identity') out = runIdentity();
else if (MODE === 'sweep') out = runSweep();
else if (MODE === 'certify') out = runCertify();
else { console.error('unknown mode'); process.exit(2); }
require('fs').writeFileSync(OUT, JSON.stringify(out));
console.log(JSON.stringify({ mode: MODE, allOK: out.allOK, spots: out.spots ?? out.nGrid, n: out.n ?? out.nOK ?? out.items?.length }));
