---
id: K1829
title: 有限点集合の包含窓で m−1 個を実現するのは単独極値点が存在するとき（単独極値点補題・証明付き）— K1828 の q≤2 側の漸近穴（m=4 の {3}・m=8 の {7}）を完全説明、m=8 の {5} は残課題
kind: proposition
status: proved
topics:
- geometry
aliases: [unique extreme point lemma, 単独極値点補題, m-1 count realizability]
relations:
- type: related
  target: K1828
  note: K1828 の包含窓における q≤2 側の穴（m=4 lo 99円の {3}・m=8 lo 70円の {7}）を説明。m=8 の {5} 欠落は本補題の対象外で経験的観察のまま
- type: related
  target: K0299
  note: q≥3 は穴なし（kinds_n=M_n+1）なので本補題の m−1 話題は q≤2 側のスペクトラム構造に効く
- type: related
  target: K1830
  note: 残課題だった m=8 の count 5 欠落（除外ちょうど3点）は K1830 で解決・証明付き。lo円では接点 ⟺ 単独極値点（K1830 補題1）なので本補題と K1830 の除外1・3点定理が同一の接点機構で m−1・m−3 の実現を完全に決定する
- type: related
  target: K1833
  note: 本補題の m−1 特徴付けを一般点集合の正方形窓 m−3 へ拡張できないことを K1833 が証明付きで確定（5点十字形が最小反例・十字形は4つの単独極値点を持ち本補題と整合）。矩形窓版の含意は反例なしで予想として残る
artifacts:
- path: research/experiments/point-set-extreme-lemma-20261207/README.md
  role: proof
  note: 補題の主張・証明・K1828観測との対応・機械検証・範囲と限界の正本
- path: research/experiments/point-set-extreme-lemma-20261207/scripts/extreme_lemma_test.js
  role: verifier
  note: 母集団 m≥2 全18,395円で「m−1 実現 ⟺ 単独極値点」を全数検証・違反0（fail-closed）
- path: research/experiments/point-set-extreme-lemma-20261207/scripts/hole_probe.js
  role: verifier
  note: lo クラス包含窓の欠落 count 全数特定（m=4: {3} のみ・m=8: {5,7}）
- path: research/experiments/point-set-extreme-lemma-20261207/scripts/hole_probe2.js
  role: verifier
  note: 欠落集合の n∈[19,32] 定常性の掃引（m=4 は n≥20 で常に {3}・m=8 は常に {5,7}）
- path: research/experiments/point-set-extreme-lemma-20261207/output/extreme_lemma_test_output.json
  role: data
  note: 検証結果（tested 18395・違反 0・m別集計）
- path: research/experiments/point-set-extreme-lemma-20261207/output/hole_probe_output.json
  role: data
  note: 欠落 count ヒストグラムと例（n=19,20,32）
- path: research/experiments/point-set-extreme-lemma-20261207/output/hole_probe2_output.json
  role: data
  note: 欠落 count の n∈[19,32] 全掃引
scope: 有限 Z² 点集合の一般定理（円に依存しない）。機械検証は K1828 母集団 Pop(·;8,100) の m≥2 全18,395円・n=32 に限る
evidence: 証明（README: (a) 方向カットの合併論法・(b) 明示窓構成）+ 母集団全数機械検証 18,395円違反0 + K1828 観測との交叉整合（m=4 単独極値点なし99円=穴のあるlo99円・m=8 単独極値点あり12円=hi12円）
---

# 単独極値点補題: 包含窓で m−1 個を実現する条件

## 主張（proved）

P を Z² の有限点集合（m = |P| ≥ 2）とする。4方向の極値
（min-x・max-x・min-y・max-y）のいずれかでその値を達成する点が
ちょうど1点であるとき P は「単独極値点を持つ」という。

1. **(a)** 単独極値点を持たないなら、**どの n×n 整数正方形窓も
   ちょうど m−1 個の点を含まない（任意の n で）**。
2. **(b)** n ≥ span(P)（包含窓）で単独極値点を持つなら、
   ちょうど m−1 個の点を含む窓が存在する（明示構成
   W = [minx+1, minx+1+n) × [maxy−n+1, maxy+1)、p を単独 min-x 点とする場合）。

よって包含窓では **count m−1 の実現 ⟺ 単独極値点の存在**。

証明は実験 README に記す。(a) の鍵: 窓からの除外は4つの方向カット
{ x<a }, { x≥a+n }, { y<b }, { y≥b+n } の合併で、各カットは空ならば
対応する極値 x 類（≥2点）を含むため、除外数は 0 か ≥2 に限る。

## K1828 の観測の説明（応用）

- **m=4 の lo 99円の包含窓での穴 {3}**: 母集団で単独極値点を持たない m=4 円は
  ちょうど 99 円（すべて q≤2）で、K1828 の kinds=4 の lo 99円と完全一致。
  (a) により count 3 は実現不可能で、残る 0,1,2,4 は実現され kinds=4。
  欠落集合は n ∈ [20,32] の全窓で常に {3} のみ。
- **m=8 の lo 70円の穴 {5,7} のうち 7**: 単独極値点を持つ m=8 円は
  ちょうど 12 円で K1828 の hi クラスと完全一致。lo 全70円は持たず、
  (a) により count 7 は実現不可能。**count 5 の欠落は本補題では説明されず
  経験的観察として残る**（残課題: カット類の偶奇構造）。
- m=16 の全7円は単独極値点を持たず count 15 は包含窓で実現不可能。
  m=2,3,6 の全円は持ち、m−1 が実現される（K1828 の m=2,6 lo の
  フルスペクトラムと整合）。

## 機械検証

母集団 Pop(·; Q=8, R2=100) の m ≥ 2 全 18,395 円について n=32（包含）で
「spectrum が m−1 を含む ⟺ 単独極値点を持つ」を全数検証、**違反 0**。
m 別: m=2: 15196/15196・m=3: 912/912・m=4: 1944/1944（99円が両方不成立）・
m=6: 124/124・m=8: 12/12（70円が両方不成立）・m=12: 2/2・m=16: 0/0。

## 限界

補題は一般点集合の定理だが、機械検証は K1828 母集団に限る。
(b) の包含条件は最適ではない可能性（K1828 の m=8 の n=19 先行消滅）。
m=8 の count 5 欠落の一般特徴付けは open。
