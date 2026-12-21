# colprof5 健全性バッテリー 1632z（2026-12-12）— 独立実装との判定一致 15/15

## 目的

1627z 長期レーンキュー（(7,12)@19/@20・(7,13)@19/@20 による
cap(7,12)/cap(7,13) ∈ [18,20] ギャップクローズ・K2163 未解決2）は
colprof5（列プロファイル容量エンジン・出版キット 2d-a8-row-1415z-20261212・
sha256 894cb0ff…）に依存する。本バッテリーはその結果の証拠力を強めるため、
**出版 JS とコード共有ゼロの独立 Python 実装**で小盤面の判定境界
15 点の SAT/UNSAT 完全一致を確認したもの。

## 独立実装（scripts/battery_indep.py）

- 共円判定: 外接円 Cramer 整数算術（ablib.js の Ptolemy 等式・
  verify_witness.py の 4×4 行列式とも別手法）。
- 探索: 点集合の DFS（禁制クアッド包含で枝刈り・残り点数での
  可行枝刈りのみ）。colprof5 の列プロファイル分解とは構造が異なる。
- UNSAT は全列挙の完了による（nodes 計数付き）。

## 結果: 15 点すべて AGREE・0 fails

| 盤面 | 点 | 独立 | colprof5 |
|---|---|---|---|
| (4,5)@9 | SAT | SAT(3136n) | SAT(506n) |
| (4,5)@10 | UNSAT | UNSAT(14113n) | UNSAT(1n) |
| (4,5)@11 | UNSAT | UNSAT(8296n) | UNSAT(1n) |
| (5,5)@10 | UNSAT | UNSAT(124520n) | UNSAT(6305n) |
| (5,5)@11 | UNSAT | UNSAT(81399n) | UNSAT(1214n) |
| (5,5)@12 | UNSAT | UNSAT(53348n) | UNSAT(1n) |
| (4,6)@11 | UNSAT | UNSAT(72944n) | UNSAT(1n) |
| (4,6)@12 | UNSAT | UNSAT(44548n) | UNSAT(1n) |
| (4,6)@13 | UNSAT | UNSAT(26626n) | UNSAT(1n) |
| (5,6)@12 | UNSAT | UNSAT(535914n) | UNSAT(5266n) |
| (5,6)@13 | UNSAT | UNSAT(359655n) | UNSAT(1n) |
| (3,8)@9 | SAT | SAT(23n) | SAT(3n) |
| (3,8)@10 | UNSAT | UNSAT(126674n) | UNSAT(1n) |
| (6,6)@13 | UNSAT | UNSAT(3134288n) | UNSAT(39652n) |
| (6,6)@14 | UNSAT | UNSAT(2200060n) | UNSAT(1n) |

- colprof5 の nodes=1/0 は根での紙上界刈り（T が既知上界を超える場合の
  即時 UNSAT）。独立実装の全列挙 UNSAT と一致。
- SAT witness は (a) 独立実装の witness が独立述語で違反 0、
  (b) colprof5 witness が出版独立検証器 verify_witness.py（4×4 行列式族・
  sha256 9c1346e3…）で WITNESS-OK、の二重確認。

## 較正

- (7,7)@14 colprof5 SAT nodes=28,074（1555z レーン出版値と完全一致）。
- エンジン pin: colprof5.js 894cb0ff…・ablib.js 04d82a10…・
  twod_capacity3.js 86fc5e20…（出版キットから fetch・sha256 一致）。

## エピステミック状態

- 本バッテリーは有限 15 点の判定一致であり、colprof5 の全称健全性証明では
  ない（colfull6 の補題A/B と同様に、有限検証と全称証明を区別する）。
  ただし 1627z キューの結果は (i) 本バッテリー・(ii) 出版較正・
  (iii) witness は verify_witness.py 相互検証（SAT の場合）の三重支えを持つ。
- 11×11 空盤は UNKNOWN のまま・verdicts 不消費・WIN/LOSS 裁定は chain owner
  専限・check.py/build.py 未実行（repo checkout なし・慣例開示）・
  パソコン到達不可（scheduled task 実行）。

## ファイル

- `scripts/battery_indep.py` — 独立実装 + バッテリー本体
- `output/battery_output.txt` — 全トランスクリプト（15 AGREE + witness 検証）
- `MANIFEST-sha256.txt` — SHA-256
