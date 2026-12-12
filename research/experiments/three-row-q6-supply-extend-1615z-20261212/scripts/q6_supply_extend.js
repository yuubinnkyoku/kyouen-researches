// q6_supply_extend.js — 3×m・q=6: K2043 計数公式による N₆(m) の大規模延長と
// 定数レベル（C₆ = lim N₆/m² 予想・供給 S(x)/x → c* 予想）の経験的精密化。
//
// 入力（すべて出版済み）:
//   K2043 円構造定理: 6点円テンプレート 2V²=U²+W²+8（U,V,W ≥ 1・U ≡ W (mod 2)・順序対）
//     計数公式 N₆c(m) = Σ_{解, max ≤ m−1} (m − max)
//   K2051 供給線形定理: S(N) = #順序解(max ≤ N) = Θ(N)（無条件）・等分布予想 S(x) ~ c*x
//   K1667 出版 F 表 m=5..100（sanity 交叉検証用: N₆(m) の完全再現確認）
//
// 本スクリプトの計算はすべて決定的・整数（Float64 は 2⁵³ 未満の整数のみ）。
// 出力は有限確認 + 統計的フィット（予想の精密化であって証明ではない）。
// 独立アルゴリズム交叉検証は q6_supply_xcheck.js（r₂ 因子分解法・11点一致）。
const fs = require("fs");
const path = require("path");

const X = parseInt(process.argv[2] || "100000", 10); // 最大スパン（max ≤ X の順序解を全列挙）
const pub = JSON.parse(fs.readFileSync(process.argv[3] || path.join(__dirname, "..", "input", "f3xm_q6_m5_100_published.json"), "utf8"));

// ---------- テンプレート順序解の全列挙（U ≤ W・重み 2 = 順序対 (U,W),(W,U)） ----------
// セマンティクスは出版キット q6_delta_theta.js enumerateSolutions と同一
// （partA で出版 N(m) 96/96 再現済み）。U = W は (V−U)(V+U) = 4 の正整数解なし → 不存在。
const maxHist = new Int32Array(X + 2); // maxHist[mx] = max が mx の順序解数
let nSolsOrdered = 0;
let nSolsUW = 0;
for (let U = 1; U <= X; U++) {
  const UU = U * U;
  for (let W = U; W <= X; W += 2) { // W ≡ U (mod 2)（混合パリティは 2V²−8 の偶数性で自動不能）, W ≥ U
    const t = (UU + W * W + 8) / 2; // U ≡ W (mod 2) ⟹ 整数
    const V = Math.round(Math.sqrt(t));
    if (V * V !== t) continue;
    if (V > X) continue; // V ≥ 2 は自動（t ≥ 5）
    const mx = W >= V ? W : V; // max(U,V,W) = max(W,V)（W ≥ U）
    maxHist[mx] += 2;
    nSolsOrdered += 2;
    nSolsUW++;
  }
}

// ---------- 供給 S(x) = #順序解(max ≤ x) と累積 N₆(m) = Σ_{x ≤ m−1} S(x) ----------
// 恒等式（出納替え・厳密）: N₆(m) = Σ_{解, max ≤ m−1} (m − max) = Σ_{x=1}^{m−1} S(x)
const S = new Float64Array(X + 2);
let acc = 0;
for (let x = 0; x <= X + 1; x++) { if (x <= X) acc += maxHist[x]; S[x] = acc; }
const B = new Float64Array(X + 2); // B[x] = Σ_{y ≤ x} S(y)
let acc2 = 0;
for (let x = 0; x <= X + 1; x++) { acc2 += S[x]; B[x] = acc2; }
const N6 = (m) => B[m - 1]; // m ≤ X + 1

// ---------- Sanity 1: 出版 N(m) (m=5..100) の完全再現 ----------
let sanMismatches = 0;
const sanFail = [];
for (const r of pub.rows) {
  const mine = N6(r.m);
  if (mine !== r.N) { sanMismatches++; if (sanFail.length < 5) sanFail.push({ m: r.m, mine, pub: r.N }); }
}

// ---------- Sanity 2: 供給の既知点再現（出版キット partF: 48, 232, 494, 2456） ----------
const supplyKnown = [[100, 48], [500, 232], [1000, 494], [5000, 2456]].map(([x, s]) => ({ x, mine: S[x], known: s, ok: S[x] === s }));

// ---------- 出力表 ----------
const Spts = [10, 50, 100, 200, 500, 1000, 2000, 5000, 10000, 20000, 30000, 50000, 70000, 100000].filter((x) => x <= X);
const supply = Spts.map((x) => ({ x, S: S[x], S_over_x: S[x] / x }));

const Mpts = [100, 200, 500, 1000, 2000, 5000, 10000, 20000, 30000, 50000, 70000, 100000, X + 1].filter((m) => m >= 5 && m <= X + 1);
const trend = Mpts.map((m) => {
  const n = N6(m);
  // δ₁(m) = N₆·[20/(m(m−1))]³（K2204）・δ₁·m⁴ = N₆·8000·m/(m−1)³
  return { m, N6: n, N_over_m2: n / (m * m), d1_m4: (n * 8000 * m) / Math.pow(m - 1, 3) };
});

// ---------- 最小二乗フィット（正規方程式をガウス消去で直接解く） ----------
// モデル: y = c0 + c1/x + c2/x²（3 パラメータ）
function fit3(xs, ys, xMin) {
  const pts = xs.map((x, i) => [x, ys[i]]).filter(([x]) => x >= xMin);
  const G = [[0, 0, 0], [0, 0, 0], [0, 0, 0]];
  const Y = [0, 0, 0];
  for (const [x, y] of pts) {
    const b = [1, 1 / x, 1 / (x * x)];
    for (let i = 0; i < 3; i++) { for (let j = 0; j < 3; j++) G[i][j] += b[i] * b[j]; Y[i] += b[i] * y; }
  }
  const M = [G[0].concat(Y[0]), G[1].concat(Y[1]), G[2].concat(Y[2])];
  for (let i = 0; i < 3; i++) {
    let p = i;
    for (let r = i + 1; r < 3; r++) if (Math.abs(M[r][i]) > Math.abs(M[p][i])) p = r;
    [M[i], M[p]] = [M[p], M[i]];
    for (let r = 0; r < 3; r++) {
      if (r === i) continue;
      const f = M[r][i] / M[i][i];
      for (let c = i; c < 4; c++) M[r][c] -= f * M[i][c];
    }
  }
  const c = [M[0][3] / M[0][0], M[1][3] / M[1][1], M[2][3] / M[2][2]];
  let sse = 0, maxAbs = 0;
  for (const [x, y] of pts) {
    const e = y - (c[0] + c[1] / x + c[2] / (x * x));
    sse += e * e; if (Math.abs(e) > maxAbs) maxAbs = Math.abs(e);
  }
  return { nPts: pts.length, c0: c[0], c1: c[1], c2: c[2], rms: Math.sqrt(sse / pts.length), maxAbsResid: maxAbs };
}

// S(x)/x のフィット（細かいサンプル・S(x)/x は振動する点も記録）
const fitSxXs = [], fitSxYs = [];
for (let x = 200; x <= X; x += Math.max(1, Math.floor(X / 2000))) { fitSxXs.push(x); fitSxYs.push(S[x] / x); }
const fitSupply = fit3(fitSxXs, fitSxYs, Math.max(200, Math.floor(X / 10)));

// N₆(m)/m² のフィット
const fitN6Xs = [], fitN6Ys = [];
for (let m = 200; m <= X + 1; m += Math.max(1, Math.floor(X / 2000))) { fitN6Xs.push(m); fitN6Ys.push(N6(m) / (m * m)); }
const fitN6 = fit3(fitN6Xs, fitN6Ys, Math.max(200, Math.floor(X / 10)));

// ---------- Richardson 外挿（誤差 O(1/m) を仮定: R = 2f(2m) − f(m)） ----------
const richardson = [];
const dyadic = [Math.floor(X / 32), Math.floor(X / 16), Math.floor(X / 8), Math.floor(X / 4), Math.floor(X / 2), X].filter((v) => v >= 100);
for (let i = 1; i < dyadic.length; i++) {
  const m1 = dyadic[i - 1], m2 = dyadic[i];
  const f1 = N6(m2) / (m2 * m2), f0 = N6(m1) / (m1 * m1);
  const s1 = S[m2] / m2, s0 = S[m1] / m1;
  richardson.push({ m: m2, f: f1, richN: 2 * f1 - f0, s: s1, richS: 2 * s1 - s0 });
}

// ---------- S(x)/x の揺れ（窓ごとの min/max/mean） ----------
const windows = [];
for (let lo = Math.floor(X / 10); lo < X; lo = lo * 2) {
  const hi = Math.min(X, lo * 2);
  let mn = Infinity, mx = -Infinity, sum = 0, cnt = 0;
  for (let x = lo; x <= hi; x++) { const v = S[x] / x; if (v < mn) mn = v; if (v > mx) mx = v; sum += v; cnt++; }
  windows.push({ lo, hi, min: mn, max: mx, mean: sum / cnt });
}

// ---------- Cesàro 補題の数値確認: N₆(m)/m² vs (S(m−1)/(m−1))/2 ----------
// 補題（初等・本キット README で証明）: S(x)/x → c ⟹ N₆(m)/m² → c/2。
// 逆は一般に不成立（平均の収束は S(x)/x の収束を含意しない・実際 S(x)/x は振動）。
const cesaro = Mpts.filter((m) => m >= 1000).map((m) => {
  const s = S[m - 1] / (m - 1);
  return { m, supplyHalf: s / 2, N_over_m2: N6(m) / (m * m), diff: N6(m) / (m * m) - s / 2 };
});

const out = {
  meta: {
    date: "2026-12-12",
    script: "q6_supply_extend.js",
    X,
    nSolsUW,
    nSolsOrdered,
    note: "決定的全列挙（K2043 テンプレート・順序対セマンティクスは出版キット partA 96/96 検証と同一・r₂ 独立法との交叉検証は q6_supply_xcheck.js）",
  },
  sanityPublishedN: { allMatch: sanMismatches === 0, nPoints: pub.rows.length, failures: sanFail },
  sanitySupplyKnown: supplyKnown,
  supply,
  trend,
  fitSupply,
  fitN6,
  richardson,
  windows,
  cesaro,
};
console.log(JSON.stringify(out, null, 1));
