# 2026-12-30 16:40Z fast lane — K8166/K8167 ID二重使用の解消 (改番2件・監査ログ)

## 検出

2026-12-30 16:35Z の ID 監査 (search_code filename クエリ + list_commits path で出版時刻確認) で
2件の ID 二重使用を確認した。

| ID | 先出版 | 後出版 | 判定 |
|---|---|---|---|
| K8166 | K8166-caps-bt4-closedforms (2026-12-30T15:30:54Z, commit 3a7b1321, fast lane 1531z) | K8166-s11-span-dfs-searcher (2026-12-30T15:53:55Z, commit 91f9998e, 1514z long-term lane による K8071→K8166 改番) | s11 側を K8173 に再改番 |
| K8167 | K8167-frontier-maximal-family-parity-or (2026-12-30T15:38:08Z, commit 6151ffe0, clutter/parity lane) | K8167-caps-ladder-threshold (2026-12-30T15:43:45Z, commit c9840e62, fast lane 1542z) | caps 側を K8172 に再改番 |

## 背景

- K8167 衝突: 1542z fast lane は出版前に search_code で K8167 の空きを確認したが、
  clutter/parity lane が 15:38:08Z に K8167-K8168 (frontier-maximal-family-parity-or,
  incremental-minimal-clutter-cross-containment) を出版した直後 (5分差) であった。
  K8169 item に「K8167二重使用の衝突状態・統合時再採番待ち」と記録済みだったものを本監査で解消。
- K8166 衝突: 1514z long-term lane の K8000-K8169 全番号スイープ (15:53:55Z) は
  K8071 の二重使用 (caps-w4-b22window vs s11-span-dfs-searcher) を解消する際に
  s11 側の再採番先として K8166 を選んだが、K8166-caps-bt4-closedforms が
  23分前 (15:30:54Z) に出版済みであったため新たな二重使用が発生していた。
  同 lane の監査ログ research/log/2026-12-30-1514z-k8071-collision-audit.md は不改変。

## 実施内容 (repo 規約「後出版の再採番」・K8059/K8060・K8149→K8161・K8071 の先例と同じ運用)

1. **K8172-caps-ladder-threshold.md 新設** (旧 K8167-caps-ladder-threshold.md から
   id のみ変更 + 本文頭に改番記録)。数学的内容は無変更。
2. **K8173-s11-span-dfs-searcher.md 新設** (旧 K8166-s11-span-dfs-searcher.md から
   id のみ変更 + 既存の改番記録に第2回記録を追記)。数学的・技術的内容は無変更。
3. **参照更新**: K8169/K8170/K8171 の各 item における caps-ladder-threshold への
   relation target (K8167→K8172) と本文中の K8167 表記 (合計 17箇所) を更新。
   いずれも caps 側の意味で使用されていたことを grep で確認済み
   (K8166 表記はすべて caps-bt4-closedforms または s11 改番記録の言及で、
   caps-bt4-closedforms を指すものは不変・s11 記録は item 本文内のみ)。
4. **旧ファイル削除**: K8167-caps-ladder-threshold.md と K8166-s11-span-dfs-searcher.md を削除。
5. **不改変の明記**:
   - research/experiments/caps-ladder-threshold-20261230/ の README・verify スクリプト・
     出力 JSON 内の K8167 表記は出版時の一次資料として不改変 (AGENTS.md の experiment 方針)。
     - research/experiments/saturation-s11-dfs-20261229/ 内の K8071 表記も同様に不改変
     (1514z 監査と同じ扱い)。
   - 過去の log (1542z/1600z/1610z/1514z 等) は歴史記録として不改変。
   - clutter/parity lane の K8167-frontier-maximal-family-parity-or.md・K8168 と
     その kit (facet-free-core-contrast-20261231 等) には一切触れていない。

## 採番の空き確認

K8172-K8176 は search_code (filename クエリ) で 0 件を確認済み。
K8173 も同様。push 直前に最新 main を再取得して衝突がないことを確認した。

## 今後の指針

- K8166 は caps-bt4-closedforms、K8167 は frontier-maximal-family-parity-or、
  K8172 は caps-ladder-threshold、K8173 は s11-span-dfs-searcher を指す。
- 今後の ID 監査では「再採番先の番号も直前の list_commits で再確認する」こと
  (K8166 の再発は再採番先の空き確認漏れによるものである)。

## エピステミック状態

11×11 空盤 UNKNOWN (不変)。verdicts 不消費。本監査は番号管理のみで数学的内容に変更なし。
check.py/build.py 未実行 (PC 到達不可・scheduled task・標準開示)。
