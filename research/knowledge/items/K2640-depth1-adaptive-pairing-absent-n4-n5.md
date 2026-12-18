---
id: K2640
title: 深さ1適応ペア（最初の応手だけ自由で以後は固定ペア）は4×4の後手と5×5の全初手で存在しない（3×3中央初手は全相手手を被覆）
kind: proposition
status: computed
topics:
- rules
- first-moves
- verification
aliases:
- depth-1 adaptive pairing
- 深さ1適応ペア
relations:
- type: depends_on
  target: K2636
  note: 根を S0 ∪ {x, r(x)} として各固定ペアの勝敗を静的危険条件で判定した (補題は任意の安全な根に成り立つ)
- type: extends
  target: K2637
  note: 固定ペア (深さ0) の全数センサスを、最初の応手だけを自由に選べる深さ1の戦略クラスへ拡張
- type: related
  target: K0015
  note: 5×5 の先手必勝戦略は「1手だけ適応的な固定ペア」では書けない
- type: related
  target: K0014
  note: 4×4 の後手必勝戦略も同様に書けない
- type: related
  target: K0013
  note: 3×3 は中央初手に対する全8通りの相手手を深さ1で被覆する (深さ0で十分)
artifacts:
- path: research/experiments/fixed-pairing-strategy-census-20261219/README.md
  role: source
  note: 深さ1適応ペアの定義・結果表・実装と検証
- path: research/experiments/fixed-pairing-strategy-census-20261219/scripts/pair_ref.cpp
  role: verifier
  note: 参照実装の adhoc モード (全相手手 x・全応手 r について残りの点のゼロ危険マッチングを全数探索)
- path: research/experiments/fixed-pairing-strategy-census-20261219/scripts/adaptive_pairing.cpp
  role: verifier
  note: Brief から独立作成された別実装 (solve モード)。枝刈り探索と全列挙の一致検証を含む
- path: research/experiments/fixed-pairing-strategy-census-20261219/output/adhoc_depth1.log
  role: data
  note: 参照実装による 3×3・4×4・5×5 の結果
- path: research/experiments/fixed-pairing-strategy-census-20261219/output/adaptive_wp7_n5.json
  role: data
  note: 独立実装による 5×5 の6初手の結果 (各初手 24相手手 × 23応手をすべて実行、被覆 0)
- path: research/experiments/fixed-pairing-strategy-census-20261219/output/compare_brute_n4.log
  role: data
  note: 独立実装の枝刈り探索と全列挙の 4×4 全120根での一致 (不一致 0、発見 0)
- path: research/experiments/fixed-pairing-strategy-census-20261219/output/adaptive_selftest.log
  role: log
  note: 独立実装の自己検証 (F_n・安全局面数・静的判定対逐次判定)
- path: research/experiments/fixed-pairing-strategy-census-20261219/MANIFEST-sha256.txt
  role: manifest
  note: 実験ディレクトリ内の全ファイルのsha256 (自己エントリなし)
scope: 標準q=4・通常プレイの正方形盤 B_n (n ≤ 5)。深さ1適応ペア = ペアを打つ側の最初の応手 r(x) だけを相手の初手 x に応じて選び、以後は x ごとの固定ペア M_x で応じる戦略
evidence: 有限計算。2実装 (参照実装の adhoc モード、Brief から独立作成された adaptive_pairing.cpp) が 4×4・5×5 で一致
---

# 深さ1適応ペアは 4×4 と 5×5 では勝てない

## 定義

ペアを打つ側 P の root 石 S0 (先手なら初手 c、後手なら空) の後、相手の初手 x に対して
P は自由な応手 r(x) を選び、それ以降は x ごとに固定した相方 M_x で応じる。これが勝利戦略に
なるのは、各 x について「S0 ∪ {x, r(x)} を根とする残りの点の固定点なし対合 M_x で危険なしの
ものが存在する」とき (補題 K2636 は任意の安全な根に成り立つ)。

## 結果

| 盤 | P | 根 S0 | 相手の初手 x | 被覆される x |
|---|---|---|---|---:|
| 3×3 | 先手 | 中央 (1,1) | 8 | **8** |
| 4×4 | 後手 | ∅ | 16 | **0** |
| 5×5 | 先手 | (2,0), (1,1), (2,2) (勝ち初手) | 各24 | **0** |
| 5×5 | 先手 | (0,0), (1,0), (2,1) (負け初手) | 各24 | 0 (勝敗とも整合) |

4×4 と 5×5 では、どの x に対しても r の選び方によらず残りの点の固定ペアは破れる。
すなわち K0014・K0015 の勝利戦略は「1手だけ適応的な固定ペア」では書けない。

奇数盤の後手は、x と r の後の自由点が n²−2 個 (奇数) なので深さ1適応ペアを定義できず、
偶数盤の先手も同様 (n²−3 個、奇数)。よって意味のあるのは偶数盤の後手と奇数盤の先手だけ。

## 根拠

- 参照実装 `pair_ref.cpp` の adhoc モード: 各 (x, r) について根 S0 ∪ {x, r} で残りの点の
  ゼロ危険マッチングを枝刈り全数探索 (`output/adhoc_depth1.log`)。
- 独立実装 `adaptive_pairing.cpp`: 5×5 の6初手で各 24 × 23 = 552 根をすべて実行
  (`output/adaptive_wp7_n5.json`)。4×4 は枝刈り探索と全列挙 (brute) を全120根で比較し
  不一致 0 (`output/compare_brute_n4.log`)。
- 両実装の判定機構は静的判定と逐次判定の一致検証を通っている (K2637)。

## 限界

- n ≤ 5。8×8 の後手 (後手必勝・深さ0では 0) については深さ1で存在するか未決定。
- 深さ2以上の適応ペア、あるいは「一部の点だけをペアにする」戦略クラスは別の問題。
