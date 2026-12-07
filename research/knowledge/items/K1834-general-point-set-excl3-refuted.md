---
id: K1834
title: 矩形窓では count m−1 は count m−3 を含意しない（一般有限点集合）— 最小反例は m=10（3非同型witness・無限族は m−2 も落とす）・全類サイズ≤3なら含意は真
kind: proposition
status: proved
topics:
- geometry
aliases: [excl3 refutation, rectangle window excluded-3 counterexample, 予想3反例, general point set excl3]
relations:
- type: refutes
  target: K1833
  note: K1833 の予想3（矩形窓: 除外1点 ⟹ 除外3点・一般有限点集合 m≥5）を反例で否定。K1833 の命題1・2（正方形窓・十字形）と計算事実には影響しない
- type: related
  target: K1829
  note: 反例はすべて単独極値点（count m−1 実現）を持ち K1829 (a) と整合。K1829 が主張しない m−3 側の矩形含意が偽であることを確定
- type: related
  target: K1830
  note: K1830 拡張E の m−3 側は lo円から一般点集合（矩形窓）へは拡張できないことが確定。lo円補題1（類サイズ 0/2・接点のみ1）が「厚み4の周辺類」という反例の病変を排除する境界であるという K1833 の予測と整合（反例は必ずサイズ≥4の類を持つ）
artifacts:
- path: research/experiments/general-point-set-excl3-refutation-20261208/README.md
  role: proof
  note: 定理1（反例 witness W10/W10B/W10C・スペクトラム）・定理2（m*=10 のケースツリー証明）・定理3（類≤3 修正版・タイト性）・FAM(k,l) 無限族のストリップ論法証明（m−3 と m−2 の両方を落とす）・補題A/B/C・前回見逃し理由・事故記録の正本
- path: research/experiments/general-point-set-excl3-refutation-20261208/scripts/excl3_refute_check.py
  role: verifier
  note: 主系（クラス格子→2次元累積和→全連続ブロック列挙でスペクトラム完全計算・整数窓直接スキャン交叉検証・fail-closed）
- path: research/experiments/general-point-set-excl3-refutation-20261208/scripts/excl3_suite.py
  role: verifier
  note: witness 群検証・5×5 m=5..9（3,825,480集合）・6×6 m=5,6（2,324,784集合）完全列挙・乱数 m=9..12 span30 2シード×60,000、すべて反例0（m≤9 最小性と整合）
- path: research/experiments/general-point-set-excl3-refutation-20261208/scripts/excl3_refute_indep.js
  role: verifier
  note: 仕様のみから再実装した独立検証器（全 witness の CE 判定・スペクトラム・直接スキャン一致が主系と完全一致・陰性/陽性コントロール assert 内蔵）
- path: research/experiments/general-point-set-excl3-refutation-20261208/output/excl3_refute_out.json
  role: data
  note: witness 群のスペクトラム（W10 系は 7=m−3 のみ欠落・W9A/9B は反例でないことも記録）
- path: research/experiments/general-point-set-excl3-refutation-20261208/output/excl3_suite_out.json
  role: data
  note: W10B/W10C 追加検証・完全列挙2スコープ・乱数8セルの全結果（反例0）
- path: research/experiments/general-point-set-excl3-refutation-20261208/output/excl3_refute_indep_out.json
  role: data
  note: JS独立実装の全検証結果（主系と完全一致）
- path: research/experiments/general-point-set-excl3-refutation-20261208/output/excl3_thin_corroboration.json
  role: data
  note: 類≤3 乱数 476,564 集合（単独極値あり）で定理3違反0
scope: 定理1（反例の存在）は証明付き（witness は2独立実装の完全ブロック列挙+整数窓直接スキャンで機械検証、FAM 族は紙証明）。定理2（m*=10）と定理3（類≤3⟹含意真）はケースツリーの人手証明（完全列挙 m≤9・乱数が補裏付け、独立監査歓迎）。正方形窓版（K1833 命題1・2）には影響しない。標準11×11の局面には影響しない
evidence: witness 3非同型（W10: x類サイズ (1,1,2,1,4)・W10B: b=1型二重単独極値・W10C: c=2型）のスペクトラム {0..6,8,9,10}（7=m−3 のみ欠落）を2独立実装が完全一致で確認 + FAM(k,l)={(0,l+1)}∪([1..k]×[1..l])（k,l≥4）のストリップサイズ論法による紙証明（フレーム和は {0,1}∪[4,m] にしか落ちない）+ 定理2のケースツリー（D1..D8: 単独カット禁止・剥離補題C・スロット制約で m≤9 の全枝が閉じる）+ 完全列挙 6,150,264 集合・乱数 480,000+476,564 集合で反例・違反0 + 手解析の見落し2件（ρ_{r−1}=3 カット・X_2∩Y_s≤1 スロット）をコードが捕捉した事故記録
---

# 矩形窓の除外1点⟹除外3点は偽（一般点集合・最小反例 m=10）

## 主張

1. **定理1（proved・K1833 予想3の否定）**: count m−1 が実現可能かつ
   count m−3 が実現不可能な有限点集合 P ⊂ Z² が存在する。m=10 の
   3つの非同型 witness:
   - **W10**: `{(0,0),(1,0),(2,0),(2,9),(3,9),(4,9),(5,0),(5,9),(5,4),(5,5)}`
     （x類サイズ (1,1,2,1,4) 型）。スペクトラム {0,1,2,3,4,5,6,8,9,10}。
   - **W10B**（b=1 型・二重単独極値）: `{(0,0),(1,0),(1,9),(1,4),(2,9),(3,9),(4,0),(4,9),(4,5),(5,0)}`
   - **W10C**（c=2 型）: `{(0,0),(1,0),(1,1),(1,9),(2,9),(3,9),(5,1),(5,9),(5,3),(5,4)}`
   いずれも矩形スペクトラムは 7 = m−3 のみ欠落。
2. **無限族（proved・紙証明）**: FAM(k,l) = {(0,l+1)} ∪ ([1..k]×[1..l])、
   k,l ≥ 4 はすべて反例（m = kl+1 ≥ 17）。しかも **count m−2 も実現しない**。
   ゆえに「除外1点 ⟹ 除外2点 or 3点」の弱い修正版も偽。
3. **定理2（proved・ケースツリー）**: m ≤ 9 では反例は存在しない。
   **最小反例サイズは m\* = 10**。
4. **定理3（proved・予想3の正しい修正版）**: P の全 x類・全 y類のサイズが
   3 以下なら count m−1 ⟹ count m−3 は **真**。タイト: 反例は必ず
   サイズ ≥ 4 の類を持つ（W10 は X_r = 4 で達成）。

## 証明の骨格

- **ブロック同値（補題A）**: count k 実現 ⟺ 類格子（0/1行列）の連続
  ブロックがちょうど k 個の1を含む。count m−j ⟺ サイズ j の
  フレーム（4周辺ストリップ和集合）が存在。
- **剥離補題（補題C）**: 単独極値点を3回剥ぐと必ずサイズ3のフレームが
  得られる。ゆえに反例では剥離の各段階で単独極値が尽きる構造が必要で、
  これがケースツリーの主要な閉じ手段。
- **定理2のケースツリー**: D1（前置/後置ストリップ和 ≠ 3）・D2（b∉{2,3}）・
  D4/D5（剥離で下界が出る）・D6（c,d ∉ {2,3}）・D8（スロット制約
  |X_i∩Y_j| ≤ 1）で m ≤ 9 の全枝が矛盾またはフレーム顕在化で閉じる。
- **FAM の紙証明**: ストリップサイズは L: {1,1+l,…}, R: {l,2l,…},
  B: {k,2k,…}, T: {1,k+1,…} で、和集合は {0,1}∪[4,m] にしか落ちない
  （k,l ≥ 4）。

## K1833 との関係（予想3の決着）

K1833 予想3「矩形窓で除外1点 ⟹ 除外3点（一般有限点集合 m≥5）」は
本項の反例で **否定** された。K1833 の命題1（十字形・正方形窓）・
命題2（m=5 最小性・正方形）・完全列挙の計算事実は不影響。K1833 の
「矩形では反例なし」という予想の証拠（完全列挙 m≤7・乱数 m=8..12）は
m\*=10 の反例構造（周辺類の厚み ≥ 4）が両スコープで密度ほぼ0だった
ため見逃されていた（12×12 乱数 m=10..12 を 60,000×2シード引き直しても
反例0・完全列挙は 5×5/6×6 で m≤9 のみ）。

正しい修正版は定理3: 類サイズ ≤ 3（lo円補題1が課す条件に近い）なら
含意は成立する。境界の役割は K1833 が予測した通り。

## 機械検証

2独立実装（Python主系・JS独立: 仕様のみから再実装）が全 witness の
CE判定・スペクトラム・整数窓直接スキャン一致で完全一致。完全列挙
（5×5 m=5..9: 3,825,480・6×6 m=5,6: 2,324,784）と乱数（m=9..12
span30・2シード×60,000・計480,000）で反例0（定理2と整合）。類≤3
乱数 476,564 集合で定理3違反0。fail-closed・陰性/陽性コントロール
（十字形は反例でない・W10系は反例である）を assert。

## 限界

- 定理2・3のケースツリーは長い（README の D1..D8 展開）。各枝は
  フレーム列挙かスロット不足に帰着するが、独立監査を歓迎する。
- witness の同型分類（3型の非同型性）は目視判定で、全数の列挙はしていない。
- 標準 11×11 空盤・19 roots・二石 root {60,27}・第三手 {100,108}・
  全 closure class は全時点 UNKNOWN・verdict 不消費・check.py/build.py
  未実行（repo全体未取得・慣例開示）・パソコン到達不可（scheduled task 実行）。
