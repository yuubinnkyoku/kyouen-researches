---
id: K3773
title: "Row_4 UB領域 (k≥5, t<0, τ₂≥0) の P 帯法則予想: τ = τ₂ − 4(k−4) + 2m、m は 1 の実効個数 (bulk: min(ones, k−4)、ones=0 では 2 不足補正 min(twos,k−6)−(k−6)、twos=0 かつ ones≤k−7 では m=ones−1)。全 UB 組成 s≤30 (20,960) で 0 ミスマッチ、新規範囲 s∈[31,36] (57,667) で 43 ミスマッチ (すべて 1s/2s 不足境界)。SPEC 不在は s≤36 (78,627 組成) に拡大。k=5・k=6 は例外込みで完全分類 (ストレス含め 0 失敗) となり、law_row4.py (k≤4) + C クラス AS と合わせ Row_4 は k≤6 全域が閉形式予想で完全記述"
kind: proposition
status: computed
date: 2026-12-29
topics:
  - grundy
  - stabilization
  - diagonal-coordinates
  - all-compositions
  - closed-form
  - p-band
aliases:
  - Row_4 UB P-band law
  - 1-shortage law
relations:
  - type: extends
    target: K3772
    note: UB 領域「SPEC なし・AS or P(τ)」観察の P 帯位置 τ を閉形式で特定。センサスは s≤30 y≤60 で再確認 + s≤36 y≤70 に拡大 (OTHER 0)
  - type: related
    target: K3771
    note: 1020z レーンの Row_4 マスター分類定理レーンへの実験的基盤。1 不足・2 代替・3 代替の階層構造と境界ミスマッチ全件ダンプを提供
  - type: related
    target: K3767
    note: C クラス (t<0, τ₂<0) all-σ と本項の UB 領域 P 帯法則で k≥5 の t<0 全域を被覆
artifacts:
  - path: research/experiments/row4-census-0910z-20261229/NOTES-ub.md
    role: notes
  - path: research/experiments/row4-census-0910z-20261229/law_ub.py
    role: law
  - path: research/experiments/row4-census-0910z-20261229/verify_ub.py
    role: verifier
    note: フィット (s≤30, 0/20,960) + ストレス (s∈[31,36], 43/57,667) 検証
  - path: research/experiments/row4-census-0910z-20261229/ub_band.py
    role: census
  - path: research/experiments/row4-census-0910z-20261229/ub_summary.py
    role: verifier
  - path: research/experiments/row4-census-0910z-20261229/output/ub_xtab_s30.txt
    role: output
    note: (k,τ₂,ones,twos)→(form,τ) 証拠クロス集計
  - path: research/experiments/row4-census-0910z-20261229/output/ub_stress_mismatches.txt
    role: output
    note: ストレス 43 失敗の全件ダンプ (証明レーン用境界データ)
  - path: research/experiments/row4-census-0910z-20261229/output/verify_ub.txt
    role: output
experiment: research/experiments/row4-census-0910z-20261229/
---

# K3773: Row_4 UB 領域 P 帯法則予想

**スコープ**: pinned engine model 447f639d セマンティクス内。
Row_4(X,y) = H(y+B(X)−4, X, y)、τ₂ = s−k−2n+4。
UB 領域 = k≥5 ∧ t<0 ∧ τ₂≥0 (k≥5 では τ₂≥0 ⟹ t<0)。

## 法則 (予想、law_ub.py)

形式 = P(τ) (τ≥0 のとき)、τ<0 なら AS。τ = τ₂ − 4(k−4) + 2m。
m は 1 の実効個数:

- bulk: m = min(ones, k−4)
- ones=0: m = min(twos, k−6) − (k−6) (2 不足補正)
- twos=0 ∧ 1≤ones≤k−7: m = ones−1 (2 なし不足補正)

例外 (s≤30 で完備): k=5 all-{1,2} 表 ((2^j,1^(5−j))→AS、j=4 のみ P(0))、
k=5 ファミリー (n, n+τ₂−2, 1,1,1) n≥4 τ₂≤2 → P(τ₂)、
k=6 ファミリー (n,n,1,1,1,1) n≥4 τ₂=2 → P(0)、k=6 (2⁴,1²)→AS。

等価表現: τ = τ₄ − 2d、τ₄ = τ₂−2(k−4)、d = (k−4)−m (1 不足。
2s も不足すると d は k−4 を超え得る)。

## 検証

- フィット (全 UB 組成 s≤30, y≤60): 20,960 組成、**0 ミスマッチ**、OTHER 0。
- ストレス (新規 s∈[31,36], y≤70): 57,667 組成、43 ミスマッチ
  (k=9: 35, k=8: 6, k=10: 2)、OTHER 0。全ミスマッチは 1s/2s 不足境界
  (ones+twos≤2 ∧ k≥8、深部 τ₂ の ones=0,twos=0) で、不足補正が
  k≤9 フィットのオフセットよりさらに深くなる領域。全件ダンプ保存。

## 含意

- SPEC 不在 (UB の形式は AS or P(τ) のみ) が s≤36・78,627 組成に拡大。
- k=5・k=6 はストレス範囲でも 0 失敗 → **k≤6 全域が閉形式予想で完全記述**
  (law_row4.py: k≤4 + C クラス AS + 本項 UB 法則)。
- 残る未解決: k≥7 の不足階層 (2s→3s→…代替の再帰構造)。境界データ
  (ub_stress_mismatches.txt) が証明レーン (K3771) の出発点。

## 限界

- 全称証明なし。ストレス 43 失敗は法則の境界で、bulk 法則の反例ではない
  (不足補正の深部拡張が未特定)。

pinned engine model 447f639d セマンティクス内のみ。11×11 空盤は管轄外
(UNKNOWN 不変)。verdicts 不消費。全行 adoption-pending scratch。WIN/LOSS
判定は chain owner 専権。check.py/build.py 未実行 (PC 到達不可・scheduled task)。
