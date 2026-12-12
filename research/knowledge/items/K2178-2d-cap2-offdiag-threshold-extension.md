---
id: K2178
title: "cap2 非対角しきい値の延長: cap2(a,a+1) = 2a を a=7,8,9 に（SAT 2,098n・12,907n・658,311n・(9,10) の証人は DFS 順序で (9,11) の~33倍深い・全 witness 両述語+行列式検証）+ cap2(a,a+2) = 2a を a=6..9 に + DFS 証人の非入れ子性（埋め込み+新列2点拡張が 0 通り）"
kind: computation
status: computed
topics: [circle-4, collinear-4, 2d-grid, capacity, restricted-capacity, sharp-threshold, explicit-witness, complete-enumeration, diagonal-law]
aliases: [cap2 offdiagonal extension, cap2 7x8 14, cap2 8x9 16, cap2 9x10 18, cap2 a a+1 threshold a=2..9, cap2 a a+2]
relations:
- type: extends
  target: K2168
  note: "K2168 の非対角シャープしきい値 cap2(a,a+1)=2a（a=2..6・b=a+2 は a=2..5）を a=7,8,9（b=a+1）と a=6..9（b=a+2）に延長。対角 a=10,11 は 1030z セッションが並行実行中（本項は触れない）。"
- type: depends_on
  target: K2164
  note: "colprof5k2（v5 系多語マスク・全 n 健全・1055z 第三者検証済みキットと sha256 照合）を使用。較正 (6,7)@12 SAT 407n が出版値と完全一致。"
artifacts:
- path: research/experiments/2d-smallrows-cap2-offdiag-20261212/README.md
  role: proof
  note: 主張表・較正・再現手順・証人の深さの観察の全体記録
- path: research/experiments/2d-smallrows-cap2-offdiag-20261212/output/k5_9x10_18.json
  role: data
  note: (9,10)@18 SAT 658,311n・witness 検証済み——cap2(9,10)=18 の下限（しきい値の a=9 延長の根拠）
- path: research/experiments/2d-smallrows-cap2-offdiag-20261212/output/k5_7x8_14.json
  role: data
  note: (7,8)@14 SAT 2,098n・witness 検証済み——cap2(7,8)=14 の下限
- path: research/experiments/2d-smallrows-cap2-offdiag-20261212/output/k5_8x9_16.json
  role: data
  note: (8,9)@16 SAT 12,907n・witness 検証済み——cap2(8,9)=16 の下限
- path: research/experiments/2d-smallrows-cap2-offdiag-20261212/output/k5_9x11_18.json
  role: data
  note: (9,11)@18 SAT 19,582n・witness 検証済み——cap2(9,11)=18 の下限（b=a+2 側）
- path: research/experiments/2d-smallrows-cap2-offdiag-20261212/scripts/nest_test.js
  role: code
  note: DFS 証人の非入れ子性プローブ（(7,8)→(8,9)・(8,9)→(9,10) とも 0 拡張）
scope: >-
  曲線4点ゲーム（q=4）2D格子の制限付き容量 cap2(a,b)（各列高々2点）。
  T=2a の SAT witness（完全検証）と自明上界 2a の挟み撃ちによる
  単点値の確定。全称予想 cap2(a,b)=2a ∀b≥a+1（K2168 予想）は
  未証明のまま（本項は a=7,8,9〔b=a+1〕と a=6..9〔b=a+2〕の有限延長）。
---

## 主結果

### 1. シャープしきい値の延長（b=a+1）

| (a,b) | T=2a | 結果 | 帰結 |
|---|---|---|---|
| (7,8) | 14 | **SAT 2,098n**（witness 両述語+行列式検証・全列ちょうど2点） | **cap2(7,8) = 14 = 2a** |
| (8,9) | 16 | **SAT 12,907n**（同上） | **cap2(8,9) = 16 = 2a** |
| (9,10) | 18 | **SAT 658,311n**（同上・1,800s 予算内完走） | **cap2(9,10) = 18 = 2a** |

出版済み a=2..6 と合わせ、**cap2(a,a+1)=2a は a=2..9 で確定**。

**証人の深さの観察**: (9,10)@18 の最初の SAT 証人は DFS 658,311n
到達後に発見された。(9,11)@18（幅が1広い）は 19,582n で発見——
**幅が1狭いと証人は探索順序で ~33倍深い位置にある**。対角
(9,9)@18 UNSAT 748,423n（出版・第三者検証済み）と同規模の木で
あり、cap2(9,10) の決着（17 ならしきい値の破綻・18 なら延長）には
この規模の探索を要した。b=a+1 側の T=2a は全列ちょうど2点を強制
するため、(9,10) と (9,11) は同じ列構造で行幅だけが異なる——
行幅の減少が witness の DFS 深度を33倍にする非自明な現象。

### 2. b=a+2 側の延長

| (a,b) | T=2a | 結果 | 帰結 |
|---|---|---|---|
| (6,8) | 12 | SAT 35n | **cap2(6,8) = 12 = 2a** |
| (7,9) | 14 | SAT 97n | **cap2(7,9) = 14 = 2a** |
| (8,10) | 16 | SAT 255n | **cap2(8,10) = 16 = 2a** |
| (9,11) | 18 | SAT 19,582n | **cap2(9,11) = 18 = 2a** |

出版済み a=2..5 と合わせ **cap2(a,a+2)=2a は a=2..9 で確定**。

### 3. DFS 証人の非入れ子性（観察）

(7,8) 証人を (8,9) 盤に埋め込んで新列に 2 点追加する全ペア走査は
**0 通り**、(8,9)→(9,10) も 0 通り（nest_test.js）。DFS が返す
証人は帰納構成の種にならない。全称予想 cap2(a,a+1)=2a の証明には
構造化された witness 族の構成が別途必要（予想は K2168 のまま）。

## エピステミック状態

- cap2(7,8)=14・cap2(8,9)=16・cap2(9,10)=18・cap2(6,8)=12・
  cap2(7,9)=14・cap2(8,10)=16・cap2(9,11)=18: 完全列挙（SAT witness
  完全検証 + 自明上界 2a）。単点値で全称主張ではない。
- 全称予想（∀a）は未証明・本項で変化なし（有限延長のみ）。
- 11×11 空盤は UNKNOWN のまま。verdicts 不消費。check.py/build.py
  未実行（repo checkout なし・慣例開示）。

## 未解決（次回候補）

1. 構造化 witness 族による cap2(a,a+1)=2a の帰納構成（非入れ子性
   観察の先）。証人の深さ33倍現象の理論説明。
2. 対角 a=10,11（1030z セッション実行中）の結果との統合。
3. b=a+1 側の a=10（(10,11)@20）——(9,10) の658k nodes から外挿
   すると ~5M nodes 規模で長時間予算が必要。
