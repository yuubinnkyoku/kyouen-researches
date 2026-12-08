---
id: K1837
title: 2-thin点集合（全x類・y類サイズ≤2）にはexcl-3反例が存在しない（m≥5・K1836定理T3からの系・証明付き）— 非退化円錐曲線の格子点への帰結・仮定≤2はP10（max類サイズ3）でタイト・50万ランダム2-thin集合で機械確証
kind: proposition
status: proved
topics:
- geometry
aliases: [two-thin excl3 corollary, conic lattice points excl3, 2-thin no counterexample]
relations:
- type: follows_from
  target: K1836
  note: 定理T3（薄類では 反例⟺DC構造）とDC構造の定義（4つの第2類 ≥ 3、薄類でちょうど3）からの直接送。2-thin（全類 ≤2）は薄類であり、DC構造の第2類条件と矛盾するため反例になり得ない
- type: related
  target: K1830
  note: lo円（半整数中心）の類サイズ 0/2（接点のみ1）は2-thinの特殊例。K1830の矩形窓定理は円に対してさらに強い完全特徴付けを与える
- type: related
  target: K1835
  note: hi円（q≥3）は縦横いずれかの軸が全単独類（1-thin側）。完全スペクトラム {0..m} が証明済みで、本系の含意は自明に満たされる
- type: related
  target: K1834
  note: m ≤ 9 では一般点集合でも反例なし（K1834定理2）。本系の新規な内容は m ≥ 10 の2-thin集合。P10（K1836）のmax類サイズは3であり、仮定を ≤3 に弱められない（タイト）
artifacts:
- path: research/experiments/general-point-set-excl3-thin-counting-20261208/README.md
  role: proof
  note: 系の定式化・円錐曲線への帰結・機械確証（50万サンプル・陽性対照込み）の正本
- path: research/experiments/general-point-set-excl3-thin-counting-20261208/scripts/twocorr.js
  role: verifier
  note: ランダム2-thin集合サンプラー+CE検出器。決定論的PRNG・類行列ブロック和スペクトラム（補題A）。P10/K1834 witness の陽性対照で検出力確認
- path: research/experiments/general-point-set-excl3-thin-counting-20261208/output/twocorr_50k.json
  role: data
  note: m=5..14 各50,000サンプル・計50万集合で反例0・count m−1実現率91.7〜99.0%（非空虚）
---

# 2-thin系: 全類サイズ ≤ 2 なら excl-3 反例は不可能

## 命題

**系（2-thin）**: P ⊂ Z² を有限点集合、m = |P| ≥ 5 とし、
すべての x類・すべての y類のサイズが ≤ 2 であるとする（2-thin）。
このとき P は excl-3 反例ではない。すなわち矩形窓で
count m−1 が実現されれば count m−3 も実現される。

## 証明

P は薄類（全類 ≤ 3）である。P が反例なら、K1836 定理T3（⟹方向）
により P は DC構造を持つ。DC構造の定義は4つの第2類
X_2, X_{r−1}, Y_2, Y_{s−1} のサイズ ≥ 3 を含み（薄類ではちょうど3）、
これは全類 ≤ 2 と矛盾する。ゆえに反例は存在しない。∎

（T3の仮定は m ≥ 5。m ≤ 9 は K1834 定理2により一般点集合で反例がない
ため、本系は全 m で成立する。新規な内容は m ≥ 10。）

## タイト性

仮定「≤ 2」は「≤ 3」に弱められない。witness P10（K1836・m=10）は
x類・y類サイズ (1,3,2,3,1)、max類サイズ 3 の反例である。
「反例は必ず max類サイズ ≥ 4」という主張（K1834定理3）は既に否定済みで、
正しい境界は「反例は必ずサイズちょうど3の第2類を4個持つ」（T3）であり、
本系はその対偶側の読み方を与える。

## 帰結（円錐曲線）

非退化円錐曲線（円・楕円・放物線・双曲線）は任意の軸平行直線と
高々2点で交わる。ゆえにその格子点集合は 2-thin であり、
m ≥ 5 なら excl-3 反例になり得ない。

- 円の矩形窓については K1830（lo・接点二分法で穴 {m−1,m−3} 両側不実現
  または両側実現）と K1835（hi・完全スペクトラム {0..m}）が
  より強い完全特徴付けを持つ。本系はこれを一般点集合の言語で
  下から支える: 円に限らず「各軸平行線が ≤ 2 点を含む」設定
  （円錐曲線全般、2本以下の非軸平行直線の和集合、
  縦横とも単射な格子点配置など）では反例メカニズム
  （DC構造の第2類=3）が構造的に排除される。
- hi円は縦横いずれかの軸が全単独類（K1835 ペア合同補題）なので
  本系の前提を満たさないが、完全スペクトラムにより含意は自明に成立。

## 機械確証（corroboration・定理の証明の代替ではない）

- ランダム 2-thin 集合（m=5..14 各50,000・グリッド上のランダム貪欲配置（行・列 cap 2・一様性は主張しない）
  拒否サンプリング・決定論的PRNG）計50万集合で反例 0。
  91.7〜99.0% が count m−1 を実現しており、検証は非空虚。
- 陽性対照: P10（max類サイズ3）と K1834 witness は
  同一検出器で正しく反例検出される（検出力の確認）。

## 限界

- 本系は矩形窓の主張。正方形窓は別問題（K1833 の交差構造）。
- 「類サイズ ≤ 2」は十分条件であり、2-thinでない集合の大部分も
  もちろん反例ではない（T3: DC構造がなければ反例でない）。
- 標準 11×11 空盤・19 roots・二石 root {60,27}・第三手 {100,108}・
  全 closure class は全時点 UNKNOWN・verdict 不消費。
  check.py/build.py 未実行（repo全体未取得・慣例開示）・
  パソコン到達不可（scheduled task 実行）。
