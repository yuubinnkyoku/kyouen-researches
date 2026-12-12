---
id: K2168
title: "cap2 制限容量（各列高々2点）の対角線法則: cap2(a,a) = 2a−1（a=1..9・SAT 側と系列値が新規）+ 非対角シャープしきい値 cap2(a,a+1) = 2a（a=2..6・b=a+2 でも確認）+ 応用 cap(9,9) ≥ 17（連鎖下界 16 から更新）"
kind: computation
status: computed
topics: [circle-4, collinear-4, 2d-grid, capacity, restricted-capacity, column-profile, diagonal-law, sharp-threshold, explicit-witness, complete-enumeration, cross-verification, manifest-correction]
aliases: [cap2 diagonal series, restricted capacity at-most-2 per column, colprof4k2, colprof5k2]
relations:
- type: related
  target: K2167
  note: "UNSAT 側（T=2a・全列2点）は K2167 の全列2点完全列挙と同一計算（T=2a・列高々2点 ⟺ 全列ちょうど2点。a=1..8 で colprof5k2 と colfull2p の nodes/sumPruned/checks が完全一致の交叉検証済み）。本項の新規性は (1) SAT 側（k≤2 証人）と系列値 cap2(a,a)=2a−1 の確定、(2) 非対角しきい値、(3) cap(9,9)≥17 応用。"
- type: extends
  target: K2160
  note: "cap(9,9) ≥ 17 は連鎖下界 a+7=16 の更新（上界は補題Sで 21 のまま）。a≤6 では cap(a,a)=2a−1=cap2(a,a)（対角線 cap は a=6 まですべて k≤2 の世界で達成可能）。a=7 は cap(7,7)=14 > 13=cap2(7,7) で3点列が初めて必須になる最初の対角サイズ（K2156 の対角線法則反例と接続）。"
- type: depends_on
  target: K2159
  note: "補題S（列内ペア和の全局相異なる性）に基づく sum-pruning と needed-sums lookahead が両エンジンの枝刈り。上限 cap2 ≤ 2a は kmax・列数から自明。"
- type: related
  target: K2164
  note: "colprof4k2 は v4 単語マスク系（n ≤ 64 健全領域・K2164 監査）。a ≤ 8 の k2_* 実行は n=a² ≤ 64 で健全。a=9 は n=81 のため colprof5k2（v5 多語マスク・全 n 健全）で実行。"
- type: related
  target: K2170
  note: "しきい値 a=7..9 延伸と b 方向全称化（埋め込み定理 cap2(a,b)=2a・∀b≥a+1・a=2..9）は K2170 が完了。"
artifacts:
- path: research/experiments/2d-cap2-diagonal-20261212/README.md
  role: proof
  note: 定義・主結果表・紙定理・独立証人検証・予想・開示の全体記録
- path: research/experiments/2d-cap2-diagonal-20261212/scripts/colprof4k2.js
  role: code
  note: v4 系 kmax=2 エンジン（対角 a=1..8・非対角しきい値・n≤64 健全）
- path: research/experiments/2d-cap2-diagonal-20261212/scripts/colprof5k2.js
  role: code
  note: v5 系 kmax=2 エンジン（a=9 本命・(7,7)/(8,8) 両エンジン一致）。出版後に CLI ログタイポ（res.cumPruned・JSON 出力への影響なし）を特定し、出版バイトで全校正ケースを再現済み
- path: research/experiments/2d-cap2-diagonal-20261212/output/k5_9x9_17.json
  role: data
  note: (9,9)@17 SAT 79,518n 証人（cap(9,9)≥17 の根拠・witnessVerified=true）
- path: research/experiments/2d-cap2-diagonal-20261212/MANIFEST-sha256
  role: data
  note: 全成果物の sha256。colprof5k2 エントリは 2026-12-12 に e263215a→6cc4cd73 へ訂正（出版バイトの実ハッシュ・経緯は本文参照）
scope: >-
  曲線4点ゲーム（q=4）2D格子 a×b 盤の制限付き容量 cap2(a,b)
  （各列高々2点という追加制約下の valid 最大点数）について:
  (1) 対角線法則 cap2(a,a)=2a−1 の a=1..9 での完全確定
  （SAT 証人 + T=2a UNSAT 完全列挙の挟み撃ち）、(2) 幅を 1
  増やすだけで T=2a が可能になる非対角シャープしきい値
  cap2(a,a+1)=2a（a=2..6・b=a+2 でも SAT 確認）、(3) 無制限 cap への
  応用 cap(9,9)≥17。全称主張は予想として明確に区別。
---

## 主結果

### 1. 対角線法則 cap2(a,a) = 2a−1（a=1..9・完全確定）

| a | cap2(a,a) | SAT@2a−1 nodes | UNSAT@2a nodes | UNSAT エンジン |
|---|---|---|---|---|
| 1 | 1 | 1 | 1（自明: 1×1 盤に2点不可） | colprof4k2 |
| 2 | 3 | 2 | 1（自明・K2169 紙証明） | colprof4k2 |
| 3 | 5 | 3 | 10 | colprof4k2 |
| 4 | 7 | 42 | 53 | colprof4k2 |
| 5 | 9 | 171 | 339 | colprof4k2 |
| 6 | 11 | 350 | 2,320 | colprof4k2 |
| 7 | 13 | 936 | 15,452 | 両エンジン一致 |
| 8 | 15 | 12,060 | 102,907 | 両エンジン一致 |
| 9 | 17 | 79,518 | 748,423 | colprof5k2（v5・n=81） |

- (7,7)@14・(8,8)@16 は colprof4k2 と colprof5k2 で nodes 完全一致
  （マスク実装が異なる 2 エンジンの探索木一致による相互検証）。
- UNSAT 側は K2167（全列2点完全列挙・colfull2p）とも nodes/sumPruned/checks
  まで一致（a=1..8）。
- 全 18 個の SAT 証人（対角 9 + 非対角 9）を 4×4 行列式
  det[[x²+y², x, y, 1]] = 0 の独立 Python 検証器で再検証: 盤内・
  重複なし・各列 ≤ 2 点・違反 0。

### 2. 非対角シャープしきい値 cap2(a,a+1) = 2a（a=2..6・1115z に a=7..9 へ延伸済み → K2170）

| (a,b) | T=2a | nodes | b=a+2 も |
|---|---|---|---|
| (2,3) | 4 | 2 | SAT 2n |
| (3,4) | 6 | 5 | SAT 3n |
| (4,5) | 8 | 13 | SAT 4n |
| (5,6) | 10 | 220 | SAT 20n |
| (6,7) | 12 | 407 | — |

上限 2a は自明（kmax・a）なので cap2(a,a+1)=2a が確定。

> **2026-12-12 1115z 追記（K2170）**: a=7,8,9 に延伸（(7,8)@14 SAT 2,098n・(8,9)@16 SAT
> 12,907n・(9,10)@18 SAT 658,311n・b=a+2 も (6,8)・(7,9)・(8,10) で SAT）。埋め込み定理に
> より各 a=2..9 について cap2(a,b)=2a（∀b≥a+1）も確定。
対角線 b=a は T=2a が失敗する唯一の近傍幅で、cap2(a,a)=2a−1 との
差はちょうど 1。全列2点 UNSAT（対角）と全列2点 SAT（b=a+1）の対比は、
対角線障害が混合列共円により「ちょうど b=a でのみ」発現することを示す。

### 3. cap への応用: cap(9,9) ≥ 17

cap2(9,9)=17 は無制限 cap(9,9) ≥ 17 を与える（従来の連鎖下界
a+7=16（K2160）から更新・上界は補題Sで 21）。a=8 は連鎖下界 15 と
同値。a≤6 では cap(a,a)=2a−1=cap2(a,a)。

## データ完全性の記録（manifest 訂正）

- 出版時のハッシュ記録では scripts/colprof5k2.js を出版前ローカル
  ビルドの sha256（e263215a…）で記載していたが、実際に出版された
  バイトは 6cc4cd73…（git blob 8b725ac6）。両者の差は CLI ログの
  タイポ（res.cumPruned・ログ行に undefined と表示されるのみで
  return オブジェクト・JSON 出力・探索に影響なし）。
- 訂正後に出版バイトで全校正を実行し、記録を完全再現:
  (5,5)@10 UNSAT 339n・(7,7)@14 UNSAT 15,452n・(8,8)@16 UNSAT
  102,907n・(9,9)@17 SAT 79,518n witnessVerified=true。
  MANIFEST-sha256 は 2026-12-12 に訂正コミット済み。

## エピステミック状態

- cap2(a,a)=2a−1（a=1..9）・cap2(a,a+1)=2a（a=2..6）: 健全完全
  列挙（v4 は n≤64 健全領域・v5 は全 n 健全）+ 独立証人検証。
- cap(9,9) ≥ 17: cap2 証人による構成的下限（上界 21 は補題S）。
- 予想（開放・全称ではない）: cap2(a,a)=2a−1（∀a≥1）・
  cap2(a,b)=2a（∀b≥a+1）。補題Sだけでは T=2a を排除できない
  （a 個の相異なるペア和は a≥3 で [1,2a−3] に収まる）。対角線での
  障害は混合列共円によるもので、一般証明は未解決。
- 開示: k2_12x6_18・k2_14x6_18 は TIMEOUT（証拠不使用・非掲載）。
  k2_6x14_18 は nodes=1 の自明 UNSAT（非掲載）。check.py/build.py
  未実行（repo checkout なし・慣例開示）。

## 未解決（次回候補）

1. a=10, 11 の対角線（(10,10)@19/@20・(11,11)@21/@22）。a=10 の
   UNSAT は約 5M nodes 見込み（環境リセットで喪失した再実行案件）。
2. 【解決済み 2026-12-12 1115z・K2170】非対角しきい値の a=7..9 への延伸:
   cap2(7,8)=14（SAT 2,098n）・cap2(8,9)=16（SAT 12,907n）・
   cap2(9,10)=18（SAT 658,311n）に確定。
3. 対角線障害の一般証明（混合列共円の構造定理化）。
