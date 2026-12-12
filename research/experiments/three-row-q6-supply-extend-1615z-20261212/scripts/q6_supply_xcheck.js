// q6_supply_xcheck.js — N₆/S(x) 延長の独立アルゴリズム交叉検証
// 方法A（主計算と同一）: (U,W) 直接二重ループ・V 平方判定
// 方法B（独立）: V ループ + n = 2V²−8 = 2(V−2)(V+2) の素因数分解による
//   r₂(n) = 4·(d₁(n) − d₃(n))（mod 4 約数差・SPF 篩で因数分解）
//   正の順序対数 = (r₂(n) − 4·[n が平方]) / 4
//   （r₂ は Z² 全体を数える: 各正の順序対 (U,W) に 4 点 ±U,±W・零座標は n が平方のとき 4 点）
//   境界帯 V > √((x²+8)/2): U ∈ (x, √n] の除外を直接探索
// 検証対象: S(x) = #順序解(max ≤ x) が両方法で一致すること（x ≤ 30000）。
// N₆(m) = Σ_{x≤m−1} S(x) の重み付け自体は出版 N(m) 96 点一致（主出力）で検証済み。
//
// 開発記録: 初版は (a) r₂→順序対換算を ÷2 としていた（正しくは ÷4）・
// (b) 境界帯直接探索で順序対を二重カウントしていた（U ループは順序対を一度ずつ
// 列挙するので +1 が正しい）・(c) SPF 範囲外の n を直接因数分解して無限ループ。
// 3つのバグを交叉検証・タイムアウトで検出し修正後に全点一致。
const X = parseInt(process.argv[2] || "30000", 10);

// ---------- 方法A: 直接二重ループ（主スクリプトと同一セマンティクス） ----------
function directS(maxSpan) {
  const hist = new Int32Array(maxSpan + 2);
  for (let U = 1; U <= maxSpan; U++) {
    const UU = U * U;
    for (let W = U; W <= maxSpan; W += 2) {
      const t = (UU + W * W + 8) / 2;
      const V = Math.round(Math.sqrt(t));
      if (V * V !== t) continue;
      if (V > maxSpan) continue;
      const mx = W >= V ? W : V;
      hist[mx] += 2; // 順序対 (U,W),(W,U)・U=W 不存在
    }
  }
  const S = new Float64Array(maxSpan + 2);
  let acc = 0;
  for (let x = 0; x <= maxSpan; x++) { acc += hist[x]; S[x] = acc; }
  return S;
}

// ---------- 方法B: r₂ 因子分解法 ----------
// SPF 篩（x+2 まで: V−2 と V+2 の因数分解用）
function buildSPF(n) {
  const spf = new Int32Array(n + 1);
  for (let i = 2; i <= n; i++) spf[i] = 0;
  for (let i = 2; i * i <= n; i++) if (spf[i] === 0) for (let j = i * i; j <= n; j += i) if (spf[j] === 0) spf[j] = i;
  for (let i = 2; i <= n; i++) if (spf[i] === 0) spf[i] = i;
  return spf;
}
function factorizeSmall(n, spf) {
  const f = new Map();
  while (n > 1) { const p = spf[n]; let e = 0; while (n % p === 0) { n /= p; e++; } f.set(p, (f.get(p) || 0) + e); }
  return f;
}
// r₂(2(V−2)(V+2)): n は篩上限を超え得るので (V−2)・(V+2) に分けて因数分解し合成。
//   3 mod 4 素数の奇数乗があれば 0、それ以外 4·Π_{p≡1(4)}(e+1)
function r2V(V, spf) {
  if (V < 3) return 0; // n = 2V²−8 ≤ 0
  const f = factorizeSmall(V - 2, spf);
  for (const [p, e] of factorizeSmall(V + 2, spf)) f.set(p, (f.get(p) || 0) + e);
  f.set(2, (f.get(2) || 0) + 1); // 先頭の 2
  let prod = 1;
  for (const [p, e] of f) {
    if (p === 2) continue;
    if (p % 4 === 3) { if (e % 2 === 1) return 0; continue; }
    prod *= e + 1;
  }
  return 4 * prod;
}
function isSquare(n) { const r = Math.round(Math.sqrt(n)); return r * r === n; }

function r2methodS(x) {
  const spf = buildSPF(x + 2);
  let total = 0;
  const Vfull = Math.floor(Math.sqrt((x * x + 8) / 2)); // V ≤ Vfull ⟹ √n ≤ x ⟹ 全て有効
  for (let V = 1; V <= x; V++) {
    const n = 2 * V * V - 8;
    if (n < 2) continue;
    let cnt;
    if (V <= Vfull) {
      const zeros = isSquare(n) ? 4 : 0;
      cnt = (r2V(V, spf) - zeros) / 4; // r₂ は各正の順序対に 4 点（±U,±W）・零座標 4 点を差し引く
    } else {
      // 境界帯: 直接 U 探索（U ≤ x・W ≤ x・W ≥ 1・順序対は U ループで一度ずつ hit）
      cnt = 0;
      const Umax = Math.floor(Math.sqrt(n));
      for (let U = 1; U <= Umax; U++) {
        const rem = n - U * U;
        if (rem < 1) break;
        const W = Math.round(Math.sqrt(rem));
        if (W * W !== rem) continue;
        if (U > x || W > x) continue;
        cnt += 1; // U ループは順序対を一度ずつ列挙（(U,W) と (W,U) は別の U で別々に hit）
      }
    }
    total += cnt;
  }
  return total;
}

// ---------- 実行・比較 ----------
const xs = [10, 50, 100, 200, 500, 1000, 2000, 5000, 10000, 20000, 30000].filter((v) => v <= X);
const Sdirect = directS(X);
const rows = [];
let allOk = true;
for (const x of xs) {
  const a = Sdirect[x];
  const b = r2methodS(x);
  const ok = a === b;
  if (!ok) allOk = false;
  rows.push({ x, direct: a, r2method: b, ok });
}
console.log(JSON.stringify({ X, allOk, nPoints: rows.length, rows }, null, 1));
