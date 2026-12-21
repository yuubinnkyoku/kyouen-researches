---
id: K1835
title: hi円（q≥3）の窓カウントスペクトラムは完全 — すべての count 0..m が軸平行矩形で実現・除外1・3点は常に実現（証明付き）— lo/hi 境界は縦横ペア合同条件の特徴付け
kind: proposition
status: proved
topics:
- geometry
aliases: [hi circle complete spectrum, pair congruence lemma, hi円完全スペクトラム, ペア合同補題]
relations:
- type: related
  target: K1830
  note: K1830 が適用外と明示した hi円（q≥3）側を完全決定。lo/hi 境界の正体: 縦ペアは 2b≡0 (mod q)・横ペアは 2a≡0 (mod q) を要求し、q≥3・gcd(a,b,q)=1 では両立不可能（奇数q: q|a,q|b⟹gcd≥q・偶数q=2u≥4: u|a,u|b⟹gcd≥u）。q≤2 はまさに「両ペア可能」世界（q=1 自明・q=2 の3組すべて）で、サイズ2類と穴が存在できるのはそこだけ。K1830 拡張E は hi円では接点なしで無条件に成り立つ
- type: related
  target: K1828
  note: 円窓種類数の観測された穴（m=4 の {3}・m=8 の {5,7}）は lo限定現象であることの一般証明の hi側。hi円は完全スペクトラムで穴なし
- type: related
  target: K1829
  note: すべての hi円が単独極値点を持つ（シングルトン軸の端類）。K1829 の同値（除外1⟺単独極値点）を 72,688 hi円+738 lo円で再検証・違反0
artifacts:
- path: research/experiments/hi-circle-complete-spectrum-20261207/README.md
  role: proof
  note: ペア合同補題・両立不可能性・完全スペクトラム定理の証明・機械検証・lo/hi境界の特徴付けの正本
- path: research/experiments/hi-circle-complete-spectrum-20261207/scripts/hi_census.js
  role: verifier
  note: K1830と同一母集団規約の検証器（fail-closed: K1829同値assert・軸定理assert・完全スペクトラムassert・両ペア可能性assert）
- path: research/experiments/hi-circle-complete-spectrum-20261207/output/hi_census_pop.json
  role: data
  note: Pop(·;8,100) の検証結果（18,184 hi円: 14,320 全xシングルトン+3,864 全yシングルトン・全assert違反0・m≥3 3,000円すべてが m−1・m−3 両実現）
- path: research/experiments/hi-circle-complete-spectrum-20261207/output/hi_census_out.json
  role: data
  note: 範囲外拡張（100<r²≤400）の検証結果（54,504 hi円・全assert違反0・m=9・12 でも完全スペクトラム）
- path: research/experiments/hi-circle-complete-spectrum-20261207/output/hi_census_check0.json
  role: data
  note: 再実装カットモデルのCHECK0検証（m≥3 hi円37円の決定論サンプルで全整数矩形角位置のブルート掃引が4重スペクトラムに包含・0不一致・fail-closed）
scope: q≥3・gcd(a,b,q)=1 の完全格子円の全半径についての一般定理（証明は人手）。機械検証は q≤8・r²≤400（K1830と同一規約）の補強。正方形窓は扱わない。標準11×11空盤の局面には影響しない
evidence: 証明（ペア合同補題: 同一x値の2点は (X,±Y) で両立に 2b≡0 (mod q) が必要・両軸ペアの両立不可能性: gcd条件と矛盾・シングルトン軸から完全スペクトラム: 左端 x_t+1 の矩形がちょうどt点除外）+ fail-closed機械検証（72,688 hi円で軸定理・完全スペクトラム・両ペア可能性とも違反0・K1829同値は738 lo円含め違反0・lo円211/211がK1830出版母集団と一致）
---

# hi円の窓カウントスペクトラムは完全（証明付き）・lo/hi 境界の特徴付け

## 主張（proved）

1. **補題（ペア合同）**: 完全格子円（中心 (a/q,b/q)・gcd(a,b,q)=1）の
   2点が同一 x値を持つ ⟺ それらが (X,Y)・(X,−Y)（Y≠0）で、
   両方が格子点であるには **2b ≡ 0 (mod q)** が必要十分（Y ≡ −b かつ
   −Y ≡ −b ⟺ 2b ≡ 0）。横ペア（同一 y値）は同様に **2a ≡ 0 (mod q)**。
   類サイズは高々2（直線と円の交点は高々2）なので、ペア不可能な軸の
   類はすべてシングルトン。
2. **定理（hi円の完全スペクトラム）**: q ≥ 3 のとき 2a ≡ 0 と 2b ≡ 0
   (mod q) は両立しない（奇数 q: q|a, q|b ⟹ gcd ≥ q ≥ 3。偶数 q = 2u ≥ 4:
   u|a, u|b ⟹ gcd ≥ u ≥ 2。いずれも gcd(a,b,q)=1 と矛盾）。ゆえに
   x軸か y軸の一方の類はすべてシングルトンであり、その軸の下位 t 類を
   左端（下端）で切る矩形がちょうど t 点を除外する。**すべての
   count t ∈ {0,1,…,m} が実現される**。特に除外1点（t=m−1）・
   除外3点（t=m−3・m≥3）は接点の有無にかかわらず常に実現。
3. **系**: すべての hi円は単独極値点を持ち（K1829 の m−1 側は常に充足）・
   K1830 拡張E は hi円では無条件・「単独極値点+他の全カットが太い」型の
   反例機構（一般点集合では除外1⟹除外k がすべての k≥2 で偽になりうる）
   は hi円では根本的に発生不能・K1828/K1830 で観測された穴は lo限定。
4. **lo/hi 境界の特徴付け**: q ≤ 2 は「両ペア合同が成り立つ」世界
   （q=1 自明・q=2 の gcd-1 の3組 (0,1),(1,0),(1,1) すべて）であり、
   サイズ2類・接点なし配置・穴が存在できるのはそこだけ。K1830 補題1
   （類サイズ 0/2）はこの世界の内部構造。

## 機械検証

fail-closed検証器（K1830 と同一母集団規約・カット4重スペクトラムも
K1830 v2 と同一意味論を再実装）が全円で assert:
- 軸定理: 2b≢0 (mod q) ⟹ x類すべてシングルトン（違反0）・
  2a≢0 ⟹ y類すべてシングルトン（違反0）・両ペア可能な q≥3 は存在せず
  （違反0）。
- 完全スペクトラム: 全 hi円で count 0..m がすべて実現（違反0）。
- K1829 同値: 738 lo円 + 72,688 hi円で違反0。lo 211円は K1830 出版
  母集団と一致。
- 母集団: Pop(·;8,100) hi 18,184円（xシングルトン 14,320 +
  yシングルトン 3,864・m別 {2:15184, 3:912, 4:1936, 5:24, 6:116, 8:12}）・
  範囲外 100<r²≤400 hi 54,504円（43,410 + 11,094・m=9・12 も出現し
  完全スペクトラム）。m≥3 の hi円 15,324円すべてが m−1・m−3 両実現
  （m−3のみ、m−1なしは0円）。

## 限界

- 定理は全 q≥3・全半径の一般証明。機械検証は有限母集団への補強。
- 正方形窓は別問題（矩形スペクトラム完全は正方形カウントの完全性を
  含意しない）。
- 標準 11×11 空盤・19 roots・二石 root {60,27}・第三手 {100,108}・
  全 closure class は全時点 UNKNOWN・verdict 不消費・check.py/build.py
  未実行（repo全体未取得・慣例開示）・パソコン到達不可
  （scheduled task 実行）。
