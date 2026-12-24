# 高速レーン 1308z (2026-12-24): KAP-SCALE — κ値の行内スカラー分解、§10-4 は1ビットに帰着

K3189 (C2b-ALL) 出版に続く同一セッションの第3成果。
K3187 残課題 §10-4（κ₁ 単独の値公式、RHO-TRANSFER 最後の
代数要素）への構造的攻撃。

## ステップ 1: 節分解

PHI-EQV（K3187）の核心「φ(y) = y^q/y は GF(q)* 倍で不変」を読み
替えると、任意の y ∈ K* は一意に y = kap·g2^{cls(y)}（kap ∈ GF(q)*）
と分解される。アンカー Y_i に適用し、行ごとのスカラー kap_i を
抽出。これが「クラス情報を超えた K レベル情報」の正体の候補。

## ステップ 2: Y-PROD

ANCHOR-PHASE（K3188）の x±-ペアリングと D-FORM（K3187）から
Y₁Y₂ = W·C²（C≠0）/ W·A²（C=0）を証明。W = n²−4NuNv は正規化の
下でフレーム定数（K レベルで数値確認）。最初の試み（NU-SQ）は
W と Wk = Cn+2A·Nu を混同して失敗——Y-PROD で救済。

## ステップ 3: KAP-SCALE とラップ

κ₁ の定義に節分解を代入すると、κ₁ = (kap_1^{ρa}/kap_2^a)·N(g2)^{w₁}、
w₁ = (c₁^{ρa}−c₂^a−h)/(q+1) ∈ ℤ（PHI クラスシフトの q+1 倍数分）。
g2 の位数 q²−1 ゆえ g2^{k(q+1)} = N(g2)^k が残り、χ(N(g2)) = −1
（CHI-ETA）で χ に (−1)^w が寄与。census で w ∈ {−1, 0}。
κ の値は行内スカラー比と既知定数の冪に完全分解された。

## ステップ 4: 積公式と SCALE-C2B

Y-PROD から即座に kap₁kap₂ = W·P/g2^{c₁+c₂}（KAP-PROD-R）。
r_a = kap₁/kap₂ とおくと χ(κ₁κ₂) = χ(r_a)χ(r_{ρa})(−1)^{w₁+w₂}
なので、C2b-ALL（χ(κ₁κ₂) = −1）から純行不変量の χ-恒等式
χ(r_a)χ(r_{ρa})(−1)^{w₁+w₂} = −1 が従う（SCALE-C2B）。
ROW-ID・PARTNER-SYM も初等的に証明。

## ステップ 5: §10-4 の帰着と負探索

KAP-SCALE + KAP-PROD-R により κ₁ 値公式 ⟺ 行あたり1ビット
u_a = χ(kap₁^a) = χ(N(Y₁^a))·(−1)^{c₁^a}。18因子標準行不変量
プールの ≤3 因子積の全列挙で u_a・χ(kap₂)・χ(r) のいずれにも
51 行すべてに適合する候補なし（最良 8〜10/51）——
u_a の公式は単純文字積の外にある（有限負探索、非存在証明ではない）。
副産物の観察: N(Nu) = 1 が 46/51 行（例外 5 行は未説明）。

## ステップ 6: 検証

probe_kappa_scale.py（q=5..23、51 行・27 ペア）: W-CONST、Y-PROD、
KAP-PROD-R、K-DECOMP（κ は ratio 法で独立再計算と照合）、ROW-ID、
PARTNER-SYM、CHI-NG2、SCALE-C2B の全 8 検証族 **0 失敗**。
行データは出版済み anchor_invariants.json と 51/51 一致。
注意: 素数横断でペアキー（行番号組）が衝突するため、ペア集計は
素数ごとに seen を分ける（このバグで一時 24/27 になった）。

## 出版

- キット: research/experiments/oddq-kapscale-1308z-20261224/
  （README, notes, scripts×2, outputs×3, MANIFEST×2）
- K3190（新規）: KAP-SCALE + Y-PROD + KAP-PROD-R + SCALE-C2B
  + ROW-ID/PARTNER-SYM + §10-4 帰着
- K3187（更新）: §10-4 に K3190 進捗注記（閉鎖ではない）、
  relations に K3190 追加
- claim: research/claims/2026-12-24-1308z-oddq-kapscale.md

## 残課題（次回）

1. u_a = χ(kap₁^a) の公式（§10-4 の最後の1ビット。方向:
   N(Y₁) = θ^{c₁}Y₁² の K レベル構造、接線点との関係）。
2. チャート rank-1 恒等式（1100z §8-4）。
3. q=29..47 への KAP-SCALE 拡大検証（K3188 §残課題4 と共通）。
4. N(Nu) = 1（46/51）の説明（規約依存の観察）。
