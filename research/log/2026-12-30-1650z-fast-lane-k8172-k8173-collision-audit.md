# 2026-12-30 1650z fast lane: K8172/K8173 ID 衝突 (第2回) 監査と再改番

## 発見
- 1640z fast lane の改番コミット 2a6094f2 (2026-12-30T16:43:30Z) は caps-ladder-threshold を K8167→K8172 へ、
  s11-span-dfs-searcher を K8166→K8173 へ改番した。
- しかし 2026-12-30T16:31:59Z のコミット 5b26df7e (clutter/parity lane, "Audit incremental clutter C++ timings and
  prove sharp one-point deformation bound") が既に K8172-incremental-clutter-cpp-negative と
  K8173-one-point-polynomial-deformation を出版しており、改番後も ID 重複が2件残っていた。
- 1640z 改番時の空き確認は code-search 経由だったが、5b26df7e (16:31:59Z) のファイルが検索インデックス未反映の
  時間帯だった可能性が高い (16:43Z 時点の search_code "K8172"/"K8173" は clutter/parity 側を返さなかった)。
  教訓: 採番の空き確認は search_code に加えて list_commits の直近履歴 (出版メッセージ) でも行うこと。

## 対処 (repo 規約: 後出版の再採番)
- caps-ladder-threshold: K8172 → **K8174** (items/K8174-caps-ladder-threshold.md、改番記録第2回を追記)
- s11-span-dfs-searcher: K8173 → **K8175** (items/K8175-s11-span-dfs-searcher.md、改番記録第3回を追記)
- 参照更新: K8169 (10箇所)・K8170 (4箇所)・K8171 (3箇所) の "K8172" → "K8174" (全て caps-ladder-threshold を指す)
- 旧ファイル items/K8172-caps-ladder-threshold.md・items/K8173-s11-span-dfs-searcher.md は削除コミットで除去

## 今後の番号 (2026-12-30 1650z 時点)
- K8166 = caps-bt4-closedforms (fast lane)
- K8167 = frontier-maximal-family-parity-or (parity lane)
- K8169 = caps-bt4-structure (fast lane)
- K8170 = caps-landing-existence (fast lane)
- K8171 = caps-bt4-five-candidates (fast lane)
- K8172 = incremental-clutter-cpp-negative (clutter lane)
- K8173 = one-point-polynomial-deformation (parity lane)
- K8174 = caps-ladder-threshold (fast lane)
- K8175 = s11-span-dfs-searcher (long-term lane)
- K8176 は n11 battery (n11-8176-battery) の名前空間で使用中のため欠番とする

## 一次資料不改変 (AGENTS.md 規約)
- 実験キット README・スクリプト内の旧番号表記 (caps-ladder-threshold-20261230 内の K8167、
  saturation-s11-dfs-20261229 内の K8071 等) は出版時の一次資料として不改変。
- 過去の監査ログ (2026-12-30-1514z-k8071-collision-audit.md・
  2026-12-30-1640z-fast-lane-k8166-k8167-collision-audit.md) も歴史記録として不改変 (本ログが最新状態を記述)。
