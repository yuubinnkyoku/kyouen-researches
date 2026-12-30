id: K8195
title: CAPS falling 基底係数の完全符号構造と交互支配 — 定理C7 (Num₆ 閉形式 3(j²−5j+8)(t−j)+(j−1)(j−2)(j−3)、定義域全域で厳密に正、特に Num₆(j,j)=(j−1)(j−2)(j−3)、A_{k−3}>0 の全称確定)・定理C7' (r≤k−4 の括弧形式 A_r=(−1)^{k−r+1}·binom(j+k−r−5,k−r−1)·[(t−3)(k−r)−(2j−8)]/(r!(k−r))、括弧は全域厳密正で A_r·(−1)^{k−r}<0、完全符号表: j≥6 は負スタート厳密交互・j=5 は 0 の後正スタート交互・j=4 は ++ の後交互)・定理C9 (交互支配: N>N_alt(j,k,t) で部分分数項が上から単調減少、交互級数見積りにより j≥6: g_j(k)<11−3j (C4a の明示的 w₀=⌊N_alt/t⌋+2 つき構造化+二側評価・単極近似の厳密誤差界)、j=5: g₅(k)>−4 (C4c 構造化)、j=4: g₄(k)>−1 (C4b 構造化))・手証明 (全称)
kind: theorem
status: proved
topics: [fixed-width, caps-counting, verification]
aliases: []
relations:
- type: extends
  target: K8194
  note: 完全係数公式 (C6)・部分分数分解 (C6b) の直接の帰結として符号構造を完全決定。2項係数差の閉形式を括弧形式に因数分解し、Num₆ の閉形式で A_{k−3}>0 を全称化。交互支配により K8194 の残課題1 (C4a の明示的 w₀) を解決
- type: extends
  target: K8192
  note: C4a (j≥6 全列下から)・C4b (j=4 上から)・C4c (j=5 上から) の「十分大きな w」を明示的 w₀=⌊N_alt/t⌋+2 で置き換えた構造的版を与える。C4c の Num₆(5,t)=24(t−4)>0 は C7 の j=5 特殊化。H4 回帰 (t≥j+5 で w≥13) に対しタイトネスは観測で w₀^alt−3 以内 (169点中36点厳密)
- type: extends
  target: K8191
  note: C2 (k=2 の −κ/(N−3)) は C9 の k=2 端点ケースとして回収 (符号つき)。O3 (有限 w での k=3 符号の j 依存性) は N≤N_alt の有限 w 帯の現象で C9 のレジーム外、k=3 の N_alt=3+Num₆/(6κ) が厳密な横断点 (j≥6)
- type: related
  target: K8185
  note: 補題M (g₄ の w 単調減少) の一般 j 側の代替構造: 単調性でなく交互支配による符号制御。j=4 の k=2,3 は無条件に g₄>−1 (C9 補足)
- type: related
  target: K8189
  note: M5 (g₅(k)≥−4) の構造化: k≥3 で明示的 w₀ 以降 g₅(k)>−4 を二側評価つきで保証、k=2 は厳密に −4
artifacts:
- path: research/experiments/caps-sign-structure-20261230/README.md
  role: proof
  note: 定理C7/C7'/C9 の完全手証明 (Num₆ の t-係数比較、binom 列比による括弧因数分解、括弧の全域正性 4(t−3)>2t−4、N_alt 単調性補題・交互級数見積り補題・j 別の二側評価)、完全符号表、新規性、検証器ゲート説明、エピステミック開示
- path: research/experiments/caps-sign-structure-20261230/scripts/verify_sign_structure.py
  role: verifier
  note: G0-G6 fail-closed 検証 (標準ライブラリのみ、int/Fraction 厳密、0.1秒、16,144 チェック 0 失敗)。G1/G2 は証明グレード多項式係数検査、G4 は明示 w₀ での単調性・二側評価の厳密検査
- path: research/experiments/caps-sign-structure-20261230/output/output_sign_structure.json
  role: evidence
  note: 全ゲート報告 (all_pass: true、n_checks: 16144、n_failures: 0、G6 タイトさ統計込み)
- path: research/experiments/caps-sign-structure-20261230/MANIFEST.sha256
  role: manifest
scope: 定理C7/C7'/C9 は全称 (手証明、j≥4, t≥j, 2≤k≤t、w≥4)。C9 は N>N_alt のレジームの定理で N≤N_alt の有限 w 帯の符号には主張しない (K8191 O3 の有限 w 例外と整合)。G1/G2 は証明グレード機械検査 (恒等式の係数完全比較)、G3/G4/G5 は有限グリッドの厳密検査で一般ケースは手証明が担う。sympy による別エンジン独立対照 (Num₆ 恒等式・括弧形式 k=5..12 全 r≤k−4・C9 二側評価 5スポット) ALL TRUE。G6 のタイトさ統計 (min 0・中央値 1・max 3・36/169 厳密) は観察報告で全域主張しない。w₀^alt は十分条件で最小横断点の特徴づけではない。11×11 判定 (verdicts 不消費)・ゲーム勝敗・w=3 には主張しない。check.py/build.py 未実行 (PC到達不可、標準開示)。
evidence: 機械検証 G0-G6 ALL PASS (標準ライブラリのみ、int/Fraction 厳密、16,144 チェック 0 失敗、0.1秒): G0 部分分数和が直接 g と Fraction 厳密一致 (108点、K8194 C6b 回帰)、G1 Num₆ 閉形式の t-多項式係数恒等式 (j=4..40) + j²−5j+8>0 + Num₆(j,j)=(j−1)(j−2)(j−3) + 全域正性 (j=4..60×t=j..j+10 の660点)、G2 括弧形式≡2項係数形式を (t,j) 多項式係数完全比較 (k=5..12・全 r≤k−4 の44恒等式) + 括弧全域正性 (3,520点)、G3 完全符号表 (A_r·(−1)^{k−r}<0・A_{k−3}>0・A_{k−2} の j 分類・j≥6 厳密交互、6,495チェック)、G4 w₀^alt と +1 で非零項の r-単調性 + j≥6: g<11−3j と二側評価 (590ケース) + j=5: g>−4 と二側評価・k=2 は g=−4 厳密 (60ケース) + j=4: g>−1 と二側評価 (50ケース)、G5 k=2 閉形式全 j・k=3 の j=4/5 無条件版 (w=4..16、1,872チェック)、G6 有効性ゲート + タイトさ観察報告 (232チェック)。

# K8195: falling 基底係数の完全符号構造と交互支配

## 設定

K8185〜K8194 と同じ。N = t(w−1)、M := N−3、κ := (j−5)(t−j+1)、
Num₆ := 3t·j² − 15t·j + 24t − 2j³ + 9j² − 13j − 6。
K8194 C6/C6b: R'(k) = Σ_{r=0}^{k−2} A_r·M^{\underline r}、
g_j(k) = 11−3j + Σ_{r=0}^{k−2} B_r/D_r(N)、B_r = (k−1)!A_r、D_r = ∏_{i=r}^{k−2}(N−3−i)。

## 定理C7 (Num₆ 閉形式・全称)

Num₆(t,j) = 3(j²−5j+8)(t−j) + (j−1)(j−2)(j−3) > 0 (t≥j≥4 全域)。
特に Num₆(j,j) = (j−1)(j−2)(j−3)。A_{k−3} > 0 が全称確定。

## 定理C7' (括弧形式・普遍符号交替・全称)

r ≤ k−4: A_r = (−1)^{k−r+1}·binom(j+k−r−5,k−r−1)·[(t−3)(k−r)−(2j−8)]/(r!(k−r))、
括弧は全域厳密正 ((t−3)(k−r) ≥ 4t−12 > 2t−4 ≥ 2j−8)。
よって A_r·(−1)^{k−r} < 0。完全符号表: j≥6 は −,+,−,+,… の厳密交互、
j=5 は 0,+,−,+,…、j=4 は +,+,−,+,−,…。

## 定理C9 (交互支配・全称・j≥4)

N_alt := max{(2+r)+|B_{r−1}|/|B_r| : 隣接非ゼロペア} とすると
N > N_alt (w ≥ ⌊N_alt/t⌋+2) で非零部分分数項は上から単調減少:
- j≥6: −t_{k−2} ≤ S ≤ −t_{k−2}+t_{k−3} < 0 ⟹ g_j(k) < 11−3j (C4a 構造化、
  |S−(−κ(k−1)/(N−k−1))| ≤ t_{k−3} は単極近似の厳密誤差界)
- j=5 (k≥3): t_{k−3}−t_{k−4} ≤ S ≤ t_{k−3} ⟹ g₅(k) > −4 (C4c 構造化、k=2 は厳密に −4)
- j=4: t_{k−2}+t_{k−3}−t_{k−4} ≤ S ≤ t_{k−2}+t_{k−3} ⟹ g₄(k) > −1 (C4b 構造化)
k=3 の j≥6 は N_alt = 3+Num₆/(6κ) が厳密な横断点。j=4/5 の k=2,3 は無条件。

## 新規性

- Num₆ 閉形式・全域正性 (K8192 は j=5 の値のみ言及)。
- 係数の完全符号表 (K8194 は閉形式のみで符号未確定)。
- C4a/b/c の明示的 w₀ による構造化 + 二側評価。粗い三角形不等式版と異なり、
  交互級数の見積りで打ち切り誤差を鋭く制御 (k=6, t=j=6 で粗版 377 → 交互版 9、観測 8)。

## 残課題

1. N ≤ N_alt の有限 w 帯での符号地図 (K8191 O3 の例外構造の完全記述)。
2. 二側評価を t→∞ レジーム (K8187 W1・τ_j(w)) に接続し τ_j(w) の上界評価へ。
3. j≥6 の行全体 (全 k 一斉) の w₀ の一括評価 (max_k N_alt の構造)。

## 検証

検証器 scripts/verify_sign_structure.py (stdlibのみ、int/Fraction 厳密):
16,144 チェック 0 失敗 (0.1秒)。G1/G2 証明グレード、G4 明示 w₀ の厳密検査。
sympy 独立対照 ALL TRUE。
