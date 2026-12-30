id: K8166
title: CAPS below-Φ(4) ティアの d≥2 側 (BT4) — 補題S (S閉形式)・補題V・命題δ (B = Φ(4)−ceil(V/d))・系(3,3) (V=4C(N−3,t−1)+12, 常にbelow-Φ(4))・ラダー族閉形式 V_L(j)・正規化テーブル13ファミリー・BT4候補集合・勝者マップ1566レース (クロスタイ0) (K8086 クロス除数問題 m=3 行の d≥2 側)
kind: theorem
status: proved
topics: [fixed-width, caps-counting, verification]
aliases: []
relations:
- type: extends
  target: K8165
  note: d=1 側 (定理I4-map・NT4・d=1公式) に続き d≥2 側の全称閉形式一式を供給し、B値そのものの閉形式 B = Φ(4)−ceil(V/d) を確立。H7a で K8165 定理I4-map (d1勝者ラダー) を1566レース回帰。K8165 H8c の「ラダー j∈{4,5,6}」観察は t≤22 の局所現象と判明 (w=4 では t≥31 で L(8)→L(9)→L(10) と非自明遷移、H8c 自体は全j候補のため矛盾なし)。K8165 の S(1,1,2) 恒等式 (B(1,1,2) ≥ Φ(4)+4) が d=3 非候補除外の中核
- type: extends
  target: K8067
  note: G5 恒等式 (B(2,2) ≥ Φ(4)+1) により d=2 の (2,2) が候補から除外されることを候補集合の構成要素として使用 (K8165 S(1,1,2) と対で d=2・d=3 のクラス最大値がともに候補外)
- type: related
  target: K8086
  note: クロス除数問題 m=3 行の d≥2 側 (BT4) を供給。d=1 側 (K8165) と本項目で below-Φ(4) ティアの両側が閉形式化。残る全称課題は候補集合十分性 (d=4 t≥29 未掃引含む) と勝者比較 ρ₄ vs δ₂
- type: related
  target: K8069
  note: engine 規約 (raw_S/B/Φ) をそのまま使用
artifacts:
- path: research/experiments/caps-bt4-closedforms-20261230/README.md
  role: proof
  note: 補題S・V・命題δ・系(3,3)・ラダー族・クリーン形式・正規化テーブルの全称主張と構成、候補集合・勝者マップの観察grade明記、d=4 t≥29 未掃引の限界明記
- path: research/experiments/caps-bt4-closedforms-20261230/scripts/verify_bt4_closedforms.py
  role: verifier
  note: H1-H7 fail-closed 機械検証 (標準ライブラリのみ、17.9秒)
- path: research/experiments/caps-bt4-closedforms-20261230/scripts/derive_bt4_tables.py
  role: generator
  note: 正規化テーブル独立導出器 (Pascal下変換のみ、浮動小数点なし、13ファミリー+champ4、検証器TABLESと項単位完全一致)
- path: research/experiments/caps-bt4-closedforms-20261230/output/bt4_closedforms_verification.json
  role: evidence
  note: 全ゲート報告 (status: "ALL GATES PASS")
- path: research/experiments/caps-bt4-closedforms-20261230/MANIFEST.sha256
  role: manifest
scope: 行プロファイル軸。補題S・V・命題δ・系(3,3)・ラダー族 V_L(j)・クリーン形式・正規化テーブルは全称恒等式 (w ≥ 4, t ≥ 3, max deficit ≤ t)。候補集合 {L(j): 2≤j≤t} ∪ {(2,3),(2,4),(3,3),(1,1,3)} ∪ {spine} と勝者マップは観察grade (full enum t=3..12 w=4..8、掃引 t≤28 w≤10、t=29..60 は d=2 w≤10 + d=3 w≤6、計457レース一致; d=4 は t≥29 未掃引)。クロスタイ0 (ρ₄=δ₂ 不成立) は1566レースの有限観察。11×11 判定 (verdicts 不消費)、ゲーム勝敗、w=3 (m=3 未定義) には主張しない。check.py/build.py 未実行 (PC到達不可、標準開示)。
evidence: 機械検証 H1-H7 ALL PASS (17.9秒): H1 engine回帰、H2 補題S 12432点、H3 補題V 12432点、H4 ラダー3948点+クリーン形式+正規化テーブル (t≤60, w≤30)、H5 δ=ceil(V/d) 15120点+champ4 V=0厳密+(3,3)偶奇、H6a full enum t=3..12 w=4..8 (50レース+d≥5側spine 40点)、H6b d=2,3,4掃引 t=10..28 w=4..10 (133レース)、H6c t=29..60 d=2全掃引w≤10+d=3全掃引w≤6 (224レース)、H7 勝者マップ1566レース (d≥2勝者: L(5) 693, L(4) 378, (1,1,3) 277, (2,4) 113, (2,3) 54, L(6) 13, L(9) 12, L(8) 11, (3,3) 8, L(10) 7, spine 0; ティア勝者 d1 1006 vs d≥2 560, クロスタイ0) + K8165 I4-map回帰。導出器13ファミリー OK + 検証器TABLES項単位完全一致 (独立クロスチェック)。
---

q ≥ 4 (t = q−1)、w ≥ 4、N = t(w−1)。K8165 が below-Φ(4) ティアの
d=1 側を確定したのに続き、**d≥2 側 (BT4) の全称閉形式一式**と
B 値そのものの閉形式を確立する。deficit 列 j₁..j_d、E = Σjᵢ、
k = N+t−E、k−rᵢ = N+jᵢ−E。

**補題S (全称)**: S(j₁..j_d) = Σᵢ[2C(N+jᵢ−E,t) + (t−jᵢ)C(N+jᵢ−E,t−1)]
− 2d(w−d) + dt − E。

**補題V (全称)**: V := dΦ(4) − S = 2d·C(N−3,t) + d(t−1)C(N−3,t−1)
− Σᵢ[2C(N+jᵢ−E,t) + (t−jᵢ)C(N+jᵢ−E,t−1)] + 7d − 2d² + E
(w の線形項相殺)。

**命題δ (全称)**: B = Φ(4) − ceil(V/d)、below-Φ(4) ⟺ V ≥ 1。

**系(3,3) (全称・新規で最も簡潔)**: Vandermonde 圧縮で
V_(3,3) = 4C(N−3,t−1) + 12 (常に偶数)、δ_(3,3) = 2C(N−3,t−1) + 6、
(3,3) は常に below-Φ(4)。正規化テーブルでは全係数が定数になる特異構造。

**ラダー族 (全称)**: L(j) = (j,1) に対し V_L(j) = 4C(N−3,t) +
2(t−1)C(N−3,t−1) − 2C(N−1,t) − (t−j)C(N−1,t−1) − 2C(N−j,t)
− (t−1)C(N−j,t−1) + j + 7。クリーン形式:
V_(2,3) = C(N−3,t−1)−(t−3)C(N−3,t−2)+11、
V_(2,4) = 4C(N−3,t−1)−(t−4)C(N−4,t−3)+12、
V_(1,1,3) = 4C(N−3,t−1)+(t−3)(C(N−4,t−2)−C(N−4,t−3))+8。

**正規化テーブル (全称)**: 13カタログ {L(4..8), (2,3), (2,4), (2,5), (3,3),
(1,1,3), (1,2,3), (1,1,4), (1,1,1,2)} を base N−8・poly(t)·C(N−8,t+koff)
形に正規化。導出は Pascal 下変換のみ (derive_bt4_tables.py、独立導出器と
検証器ハードコードの項単位完全一致)。

**候補集合 (観察・3重クロスチェック)**: d≥2 側最小 B は常に
{L(j): 2≤j≤t} ∪ {(2,3),(2,4),(3,3),(1,1,3)} ∪ {spine} で達成。
d=2 の (2,2) は K8067 G5、d=3 の (1,1,2) は K8165 で全称除外済み。
限界: d=4 は t≥29 未掃引、十分性の全称証明が残課題。

**勝者マップ (観察・1566レース)**: 全レースでティア存在。
ティア勝者 d1 1006 vs d≥2 560、**クロスタイ 0** (ρ₄ = δ₂ は不成立、
ティア内勝者は常に一意)。w=4 では勝者ラダー j* が非自明遷移
(L(8) t=31..41 → L(9) t=42..53 → L(10) t=54..60)。
K8165 H8c の j∈{4,5,6} は t≤22 の局所現象。

全クラス below-Φ(4) ティア閉形式への残り: 候補集合十分性の全称証明と
勝者比較 ρ₄ < δ₂ の全称化。
