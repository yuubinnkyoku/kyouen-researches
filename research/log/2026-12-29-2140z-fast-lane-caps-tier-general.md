# 2026-12-29 2140z fast lane: caps-tier-general (K8086候補)

## 実行内容

2135z セッション第3成果。K8078 TIER4 (m=3) の一般化として、below-Φ(m+1)
ティア (d ≥ m クラス) を**すべての m ≥ 3** で決定した。

- 一般dラダー閉形式 LAD (d=2..9 engine対照 4,224点)
- 比較恒等式 I1-I4 (Pascal代数、m=3..9 機械対照、K8078 の R31/T₂/D11/D12
  と厳密一致)
- 符号補題 R3m/T_m/SL_m/MG_m (コーナー証明、各 1,863点)
- **定理TIER-general (全称)**: max{B : d ≥ m, B < Φ(m+1)} = B(3,1^{m−1})
  (m ≥ 4, w ≥ m, t ≥ 3)。角落ちなし。
- **系**: 全 m ≥ 3 でティア = B(3,1^{m−1})、唯一の例外 (4,3,3) (TIER4の
  角落ち)。角落ちは R3m の m=3 失敗点 (2m−3)(m−1) = 6 < 10 に正確に一致。
  Φ(k) 直下 (k ≥ 4) はすべて d = k−1 サブチャンピオン (3,1^{k−2}) が担う。
- no-tie 有限検証: 3,120 rung、タイ 0、min 正 D = 1 (d=3 の「着地が窓直近」
  構造の一般 m 不変性、K8069 NT帰納修復探索への入力)

検証: 12ゲート fail-closed ALL PASS (verify_tier_general.py、
output/tier_general_verification.json)。

## 主張しないこと

no-tie の全称性 (有限)、below-Φ(m+1) ティアの d ≤ m−1 側 (クロス除数問題)、
d=2 NT帰納の修復 (K8069 conjectured のまま)、w < m、11×11、ゲーム勝敗。
check.py / build.py は今回の実行環境から PC に到達できなかったため未実行
(標準開示)。

## 次回候補

1. d ≤ m−1 側の below-Φ(m+1) ティア (クロス除数 floor(S/m') vs
   floor(S/m) 問題)
2. NT帰納修復 (D=1 着地構造が入力)
3. TIER5 の d=4 サブチャンピオンのさらなる精密化
