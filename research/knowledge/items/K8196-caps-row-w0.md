id: K8196
title: CAPS 交互支配閾値の閉形式と行全体の明示的 w₀ — 定理C10 (最上位ペア支配: N_alt(j,k,t) = k+(k−2)Num₆(t,j)/(6κ(j,t))、全称・j≥6、証明は2つの上界 ρ_r<3rj/10・ρ_{k−3}≤(k−3)(j−2)/2 と2つの恒等式 μ(j)−3j/10=(j²−5j+20)/(5(j−5))>0・μ(j)−(j−2)/2=(j−1)/(j−5)>0 による)・系C10b (行全体の閉形式 w₀^row(j,t)=⌊(t+(t−2)Num₆/(6κ))/t⌋+2、w≥w₀^row で全列 2≤k≤t が g_j(k)<11−3j、C4a の行レベル完全構造化)・系C10c (t 非依存の行境界 w≥3+⌊ν₀(j)⌋、ν₀(j)=(j−1)(j−2)(j−3)/(6(j−5))、j=6,7 で w≥13)・Num₆/(6κ) の t 単調減少 (ν₀(j) から μ(j)=Q/(2(j−5)) へ)・手証明 (全称)
kind: theorem
status: proved
topics: [fixed-width, caps-counting, verification]
aliases: []
relations:
- type: extends
  target: K8195
  note: 交互支配閾値 N_alt (ペアごとの max として定義) が単一閉形式 k+(k−2)Num₆/(6κ) を持つことを確定し、C9 の列ごとの w₀ を行全体の一括 w₀^row に統合。Num₆ 閉形式 (C7) と括弧形式 (C7') が証明の全成分
- type: extends
  target: K8192
  note: C4a「j≥6 全列が十分大きな w で下から」の行レベル完全閉形式化。H4 回帰 (t≥j+5 で w≥13) に対し j=6,7 の t 非依存境界が w≥13 で整合、一般 j は t 依存の w₀^row が鋭い
- type: related
  target: K8187
  note: τ_j(w) (楔の開始点、k=t・t→∞ レジーム) とは逆方向 (固定 k・w→∞) の行レベル構造だが、Num₆/(6κ) の t 単調減少 (ν₀→μ) は t 依存性の綱引きを完全記述し、w*(j) 判定 (W3) と対をなす w 側の行境界を与える
artifacts:
- path: research/experiments/caps-row-w0-20261230/README.md
  role: proof
  note: 定理C10・系C10b/C10c の完全手証明 (内部ペアの 3rj/10 境界、境界ペアの (k−3)(j−2)/2 境界、μ の2恒等式、Num₆/(6κ) の単調減少と挟み撃ち μ≤Num₆/(6κ)≤ν₀)、新規性、検証器ゲート説明、エピステミック開示
- path: research/experiments/caps-row-w0-20261230/scripts/verify_row_w0.py
  role: verifier
  note: G1-G5 fail-closed 検証 (標準ライブラリのみ、int/Fraction 厳密、0.2秒、17,895 チェック 0 失敗)。G1 は N_alt 閉形式の 2,445点厳密一致、G2 は証明成分の恒等式・単調性・不等式
- path: research/experiments/caps-row-w0-20261230/output/output_row_w0.json
  role: evidence
  note: 全ゲート報告 (all_pass: true、n_checks: 17895、n_failures: 0、G3 タイトさ統計込み)
- path: research/experiments/caps-row-w0-20261230/MANIFEST.sha256
  role: manifest
scope: 定理C10・系C10b/C10c は全称 (手証明、j≥6, t≥j, 2≤k≤t、w≥4)。G1/G2 は有限グリッドの厳密検査・恒等式検査で一般ケースは手証明が担う。sympy による別エンジン独立対照 (μ の2恒等式・導関数符号・因数分解・f(0)=ν₀) ALL TRUE。G3 のタイトさ統計 (min 1・中央値 2・max 4) は観察報告で全域主張しない。w₀^row は十分条件で行閾値の特徴づけではない。j=4/5 への行レベル拡張は本項では扱わない。11×11 判定 (verdicts 不消費)・ゲーム勝敗・w=3 には主張しない。check.py/build.py 未実行 (PC到達不可、標準開示)。
evidence: 機械検証 G1-G5 ALL PASS (標準ライブラリのみ、int/Fraction 厳密、17,895 チェック 0 失敗、0.2秒): G1 N_alt(ペアmax)≡閉形式を j=6..20×t=j..j+8・{50,100}×k=3..20 の2,445点で厳密一致、G2 証明成分 (μ 恒等式と j²−5j+20・j²−4j+6・j²−7j+18 の正性を j=6..200、Num₆/(6κ) の t 単調減少と ≥μ(j) を j=6..39・窓30、ρ_r<3rj/10 を内部ペアのグリッド、ρ_{k−3}≤(k−3)(j−2)/2 をグリッド、Num₆/(6κ)≤ν₀(j) をグリッド) 12,619チェック、G3 w₀^row と +1 で全列 g<11−3j (j=6..12×t=j..j+5、924チェック) + 観測行閾値との有効性ゲート、G4 t 非依存境界 3+⌊ν₀(j)⌋ で全列下回り (j=6..14、622チェック) + j=6,7 で w≥13 の H4 整合、G5 N_alt の k 厳密増加 (j=6..20)・k=3 単一ペア整合・k=2 無条件下回り (1,285チェック)。

# K8196: N_alt の閉形式と行全体の明示的 w₀

## 設定

K8185〜K8195 と同じ。Q := j²−5j+8、P := (j−1)(j−2)(j−3)、s := t−j、
μ(j) := Q/(2(j−5))、ν₀(j) := P/(6(j−5))。
Num₆ = 3Qs+P (K8195 C7)、κ = (j−5)(s+1)。
Num₆/(6κ) = (3Qs+P)/(6(j−5)(s+1)) は s について厳密減少
(d/ds = −(j²−4j+6)/(6(s+1)²) < 0) で μ(j) ≤ Num₆/(6κ) ≤ ν₀(j)。

## 定理C10 (最上位ペア支配・全称・j≥6)

N_alt(j,k,t) = k+(k−2)Num₆/(6κ) (3≤k≤t)。k=2 は対なし (g < 11−3j 常に)。
内部ペアは ρ_r < 3rj/10 < (k−2)μ(j)・(k−r−2)、境界ペアは
ρ_{k−3} ≤ (k−3)(j−2)/2 < (k−2)μ(j)・1 で最上位ペアに敗れる。

## 系C10b (行全体の閉形式 w₀・全称)

w₀^row(j,t) := ⌊(t+(t−2)Num₆/(6κ))/t⌋+2 ≥ で全列 2≤k≤t が g_j(k) < 11−3j。
(N_alt の k 厳密増加により max_k は k=t。)

## 系C10c (t 非依存の行境界・全称)

w ≥ 3+⌊ν₀(j)⌋ で全 t≥j・全列で g_j(k) < 11−3j。j=6,7 で w≥13。

## 新規性

- N_alt の単一閉形式 (K8195 はペア max の定義のみ)。
- C4a の行レベル完全閉形式化 (非構成的 → 列ごと → 行全体の一括式)。
- j だけで決まる全 t 有効境界 3+⌊ν₀(j)⌋。
- Num₆/(6κ) の挟み撃ち μ ≤ · ≤ ν₀ (t 依存性の完全記述)。

## 残課題

1. j=4/5 の行レベル版 (g > −1 / g > −4 の行全体一括 w₀)。
2. N ≤ N_alt の有限 w 帯の符号地図 (K8191 O3 の完全記述)。
3. τ_j(w) 上界への接続 (K8187 残課題)。

## 検証

検証器 scripts/verify_row_w0.py (stdlibのみ、int/Fraction 厳密):
17,895 チェック 0 失敗 (0.2秒)。sympy 独立対照 ALL TRUE。
