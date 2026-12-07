---
id: K1833
title: 一般点集合では count m−1 は count m−3 を含意しない（正方形窓）— 5点十字形が最小反例（証明付き）・矩形窓では反例なしで予想として残る・K1830 拡張E の一般点集合への拡張を限定
kind: proposition
status: proved
topics:
- geometry
aliases: [cross counterexample, square window excluded-3, 十字形反例, general point set excluded13]
relations:
- type: related
  target: K1829
  note: 十字形は4つの単独極値点（全極値類がサイズ1）を持つので count m−1 が実現される点は K1829 (a) と整合。K1829 は m−3 について主張せず、その一般化の正方形窓版が偽であることを本項が確定
- type: related
  target: K1830
  note: K1830 拡張E（lo円: 接点 ⟹ m−1 と m−3 の両方実現・正方形窓構成）は一般点集合の正方形窓には拡張できない（本項の十字形が証明付き反例）。lo円の補題1（類サイズ 0/2・サイズ1⟺接点）が十字形のサイズ3中間類を排除するのが境界。矩形窓版は一般に反例なし（予想）
artifacts:
- path: research/experiments/general-point-set-excluded13-20261207/README.md
  role: proof
  note: 命題1（十字形の正方形窓で count 2 不可・D4対称3orbitペア分析の証明）・命題2（m=5 の最小性）・計算事実（完全列挙3スコープ）・m=12 疎な反例 witness・予想3（矩形）・事故記録の正本
- path: research/experiments/general-point-set-excluded13-20261207/scripts/excluded13_general_search.py
  role: verifier
  note: 主系（cross/exhaustive/random モード・fail-closed・スコープ別 JSON 出力）
- path: research/experiments/general-point-set-excluded13-20261207/scripts/excluded13_general_indep.js
  role: verifier
  note: 仕様のみから再実装した独立検証器（十字形・m=12 witness の直接 assert・完全列挙3スコープ再走・固有シード乱数ストレス）・全数値が主系と一致
- path: research/experiments/general-point-set-excluded13-20261207/output/excluded13_cross.json
  role: data
  note: 十字形の矩形・正方形スペクトラム（正方形は除外3が欠落）と witness
- path: research/experiments/general-point-set-excluded13-20261207/output/excluded13_exh_5x5_m56.json
  role: data
  note: 5×5 m=5,6 全230,230集合・矩形反例0・正方形反例は十字形のみ
- path: research/experiments/general-point-set-excluded13-20261207/output/excluded13_exh_5x5_m7.json
  role: data
  note: 5×5 m=7 全480,700集合・反例0
- path: research/experiments/general-point-set-excluded13-20261207/output/excluded13_exh_6x6_m5.json
  role: data
  note: 6×6 m=5 全376,992集合・正方形反例は十字形のみ
- path: research/experiments/general-point-set-excluded13-20261207/output/excluded13_random_m12.json
  role: data
  note: 12×12 m=12 乱数2000集合中の正方形反例 witness W12（矩形では反例でない）
- path: research/experiments/general-point-set-excluded13-20261207/output/excluded13_indep.json
  role: data
  note: JS独立実装の全検証結果（十字形・W12・完全列挙3スコープ・乱数ストレス）
scope: 命題1・2は証明付き（人手証明+機械witness検査）。一意性・m=12 witness は宣言された有限スコープの計算事実。矩形含意は予想（証明なし・有限証拠のみ）。標準11×11の局面には影響しない
evidence: 証明（README: D4対称による3orbitペア分析で「2点を含む正方形は必ず第3点を含む」）+ 2独立実装の完全一致（完全列挙1,087,922集合・乱数18,000集合・十字形とW12の直接検証・違反0）+ v1の2バグ（正方形辺キャップ・意味逆転）を検出修復した事故記録
---

# 一般点集合の正方形窓では count m−1 ⟹ count m−3 は偽（5点十字形・証明付き）

## 主張

1. **命題1（proved）**: 十字形 C = {(0,1),(1,0),(1,1),(1,2),(2,1)}（m=5）は
   正方形窓で count 4（=m−1）を実現するが **count 2（=m−3）をどんな
   n×n 正方形でも実現しない**。証明: C の点対は D4 対称で3orbit
   （中心+腕・隣接腕・対向腕）に分類され、いずれも「両点を含む正方形は
   必ず第3点を含む」（対向腕は中心座標を挟み込み、隣接腕は2座標とも
   中心を挟み込み、中心+腕は n≥2 から x または y の隣接腕を捕まえる）。
   ゆえに正方形の C 点数は 2 を取らない。矩形では [1,2)×[0,2) が
   ちょうど2点を含み、**失敗は正方形制約（幅=高さ）固有**。
2. **命題2（proved）**: 3 ≤ m ≤ 4 では count m−3 ∈ {0,1} が常に実現される
   ので反例は存在しない。よって **m=5 が反例可能な最小サイズで、十字形が
   それを達成する最小反例**。
3. **計算事実**: 並進正規化した全列挙（5×5 m=5,6: 230,230・5×5 m=7:
   480,700・6×6 m=5: 376,992）で、正方形反例は **十字形のみ**（span ≤ 5）。
   矩形反例は 0。
4. **m=12 疎な反例 witness**: 12×12 乱数探索で正方形反例 W12（12点・
   約1/8000の頻度）を発見・2実装で直接検証。W12 は矩形では反例でない
   （矩形スペクトラムは除外1・3とも実現）。
5. **予想3（conjectured・証明なし）**: 任意の有限 P ⊂ Z²（m ≥ 5）で
   「ある矩形がちょうど1点除外 ⟹ ある矩形がちょうど3点除外」。
   有限証拠: 完全列挙 1,087,922 集合 + 乱数 18,000 集合で反例 0。
   証明方向の構造的事実: 除外1実現 ⟺ ある極値類のサイズが1、
   かつ x類と y類の交わりは高々1点。

## K1829・K1830 との関係

- 十字形は全極値類がサイズ1（4つの単独極値点）なので count m−1 実現は
  K1829 と整合。K1829 が残した m−3 の側を本項が決定: **正方形窓では
  一般に含意しない**。
- K1830 拡張E（lo円・正方形窓構成で m−1 と m−3 両方実現）は一般点集合に
  拡張できない。境界は lo円補題1: 十字形はサイズ3の中間 x類・y類を持つが、
  lo円の類は 0/2（接点のみ1）なのでこの病変が起こせない。
- 矩形版の含意は一般に反例が見つかっておらず、K1830 拡張E の m−3 側を
  lo円から一般点集合に拡張する予想として残る。

## 機械検証

2独立実装（Python主系・JS独立: 仕様のみから再実装）が全数値で一致:
十字形の正方形スペクトラム（除外 {0,1,2,4,5}・3 欠落）・矩形スペクトラム
（完全）・完全列挙3スコープの集合数・excl-1 実現数・反例数と形状（すべて
で十字形のみ）・W12 の直接検証・乱数ストレス（JSは固有シードで0反例）。
fail-closed。v1 の2バグ（正方形の辺を bounding box にキャップして大きな
正方形を漏らす・CE条件の意味逆転）は検査で捕捉・修復し README に開示。

## 限界

- 一意性（十字形が span ≤ 5・m ≤ 7 で唯一）は計算事実であり一般証明ではない。
  m=8 以上・大 span は乱数サンプリングのみ（m=12 witness の存在が
  穴残りを示す）。
- 予想3は予想。一般証明は未解決（オープン）。
- 標準 11×11 空盤・19 roots・二石 root {60,27}・第三手 {100,108}・
  全 closure class は全時点 UNKNOWN・verdict 不消費・check.py/build.py
  未実行（repo全体未取得・慣例開示）・パソコン到達不可（scheduled task 実行）。
