# 2026-12-02 K番号衝突の解消（高速レーン・統合作業）

## 発見

main に同名 id が衝突していた（SCHEMA の id 一意性違反）。

- **id: K1520** が 2 項目: K1520-ghost-theorem-and-linear-blindness（941f65e4 が先発）と K1520-polar-pair-identity-and-arithmetic-blindness（51091f6c が後発）
- **id: K1521** が 2 項目: K1521-pair-stabilizer-orders（fe8b0ebd・w50 高速レーンが先発）と K1521-moment-hierarchy-degenerates（9a5ef900 が後発）

## 再採番（AGENTS.md「K番号」規約: 後発を移す）

| 旧 | 新 | 備考 |
|---|---|---|
| K1520-polar-pair-identity-and-arithmetic-blindness | **K1523** | 先発の K1520-ghost-theorem-and-linear-blindness は番号維持 |
| K1521-moment-hierarchy-degenerates | **K1524** | 先発の K1521-pair-stabilizer-orders（w50）は番号維持 |

## 参照の更新

- K1524（旧K1521-moment）: relations の target: K1520 → K1523、scope 内の K1520 → K1523
- K1519-movoid-obstruction-status: 本文の K1520（極性対の恒等式への言及、2箇所）→ K1523
- docs/FINITE_RING_STATUS.md: 「極性対の恒等式（K1520）」→（K1523）

## 更新しなかったもの

- research/log/ の歴史 log（旧番号での言及は当時の一次記録。特に 9a5ef900 の commit message は旧仮番号「K1521（モーメント階層）」で言及しているが、正本は K1524）
- 実験 kit 内のファイル（同様に一次資料）
- README.md / research/knowledge/generated/（build.py の派生物。直接編集しない規約）

## 開示

- tools/knowledge/check.py・build.py は sandbox に repo 全体が無く未実行（K1489/K1504/K1505/K1506 と同じ慣例的開示）。generated の再生成は次回の統合時に実施されるべき。
- 旧ファイル 2 件は削除済み（rename 相当）。今後の参照は K1523 / K1524 を使用すること。

標準11×11空盤・19 roots・二石root {60,27}・第三手 {100,108}・全closure class は全時点UNKNOWN・verdict不消費・本項はk-chain測定なし（新規WIN/LOSS行なし）。
