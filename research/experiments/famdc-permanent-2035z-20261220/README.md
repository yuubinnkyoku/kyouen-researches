# famdc-permanent — famD/famC 永久性の全称決定 (K2746, session 2035z)

K2743 (FAMDRIFT) が [CONJECTURED] とした「famD ep− 永久・famC ep+ 永久」を
手証明（全偶数 s ≥ 12）+ 独立機械認証で確定した kit。

## 主張（PROOF.md に手証明）

- **(A)** famD は ep− 窓にちょうど 1 根（全 k ≥ 7）— ep− 永久型。
- **(B)** famD は ep+ 窓に根なし。
- **(C)** famC は ep− 窓に根なし。
- **(D)** famC は ep+ 窓に根を持つのは k ≥ 11 のみ — ep+ 永久型。
  デビュー k=11 は右端値 D⁺(θ_hi) = 1+cos(b/2)−sin(b/2)−2cos(5b/2)
  （b = π/(2s−1)）の符号反転（s=18 → s=20、マージン 6.6e-4 のカミソリ）から
  閉形式で予言される。
- **(E)** ε*·s² → π²/2（famD）・π²（famC）。機械括弧
  famD ε* ∈ (π²/(2s²)(1−π/s), π²/(2s²))（s ≤ 400）・
  famC ε* ∈ (π²/s², π²/s²(1+3π/s))（20 ≤ s ≤ 400）。

## ファイル

- `PROOF.md` — 手証明（全 s ≥ 12）。単調性はすべて厳密不等式。
- `permd.js` — 機械認証器。BigInt 区間演算（scale 2^160・方向付き丸め・
  π は atan(1/2)+atan(1/3) 交替級数の剰余つき区間・sin/cos は
  Maclaurin + Lagrange 剰余）。`node permd.js certify|roots|enum|all`。
- `outputs/permd-certify.json` — allOK: true, 16,118 checks, 0 failures。
  端点 s ≤ 1000・括弧 s ≤ 400・単調性原料 s ≤ 100・famC ep− は
  dD⁻/dε < 0 の 8 分割全区間認証（相関膨張に強い導関数方式）+ s ≤ 100 直接 64 分割交叉確認。
- `outputs/permd-roots.json` — 2 分法厳密包含（s ≤ 120）。
- `outputs/permd-enum.json` — float 交叉確認。K2743 寿命表と完全一致
  （famD ep− k=7..30 / famC ep+ k=11..30 / 他は空）+ 漸近 limits。
- `MANIFEST-sha256.txt` — 各ファイルの SHA-256。

## 再現

```
node permd.js all     # 3 outputs を書く（~2.7 秒）
node permd.js certify # allOK: true を確認
```

決定性: 2 回実行で outputs は byte 一致（2026-12-20 セッション内で確認済み）。

## 教訓（実装上の注意）

1. **区間演算の相関膨張**: cos ε + sin ε のような同一変数の和は素朴な
   区間加法で下端が緩む（[0,w] 上 cos の下端 cos(w) < 1）。famC ep− の
   窓内正値は直接分割でなく ε 導関数（マージン ~π/s、spurious ~3ε_w）
   で認証する。g(sθ) ≥ 1 は h(0)=1 + h′ > 0 で証明する。
2. **fmtIv の小数部バグ**: 2^160 スケールの剰余をそのまま小数桁として
   表示すると真値の 2^160/10^48 ≈ 1.4615 倍に見える。検証器の
   pass/fail 判定（raw BigInt 比較）には影響しないが、出力文字列は
   誤る。小数部は floor(r·10^48/SCALE) とする。
